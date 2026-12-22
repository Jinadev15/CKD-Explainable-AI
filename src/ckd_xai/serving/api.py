"""HTTP API. Also serves the built dashboard at the root path."""

import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated, Any, Literal

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, create_model, model_validator

from ckd_xai import __version__
from ckd_xai.config import MODEL_PATH, REPORT_PATH, STATIC_DIR
from ckd_xai.data.features import CLINIC_FEATURES, FEATURES
from ckd_xai.serving.service import ModelUnavailableError, RiskService

REQUIRED = {"age", "sex"}


class _PersonBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="after")
    def _pressures_are_ordered(self) -> "_PersonBase":
        systolic, diastolic = getattr(self, "systolic", None), getattr(self, "diastolic", None)
        if systolic is not None and diastolic is not None and systolic <= diastolic:
            raise ValueError("systolic pressure must be higher than diastolic pressure")
        return self


def _person_fields() -> dict[str, Any]:
    """One validated field per model input, generated from the feature registry."""
    fields: dict[str, Any] = {}
    for name in CLINIC_FEATURES:
        spec = FEATURES[name]
        kind: Any
        if spec.limits:
            low, high = spec.limits
            description = f"{spec.label}, {spec.unit}"
            kind = Annotated[float, Field(ge=low, le=high, allow_inf_nan=False)]
        else:
            description = spec.label
            kind = Literal[spec.levels]
        required = name in REQUIRED
        fields[name] = (
            kind if required else kind | None,
            Field(... if required else None, description=description),
        )
    return fields


Person = create_model("Person", __base__=_PersonBase, **_person_fields())


class Contribution(BaseModel):
    feature: str
    label: str
    log_odds: float
    odds_ratio: float
    answered: bool


class Assessment(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    risk: float
    threshold: float
    flagged: bool
    average_risk: float
    contributions: list[Contribution]
    notes: list[str]
    model_version: str


def _service(request: Request) -> RiskService:
    service = request.app.state.service
    if service is None:
        raise HTTPException(503, request.app.state.problem)
    return service


def create_app(
    model_path: Path = MODEL_PATH, report_path: Path = REPORT_PATH, static_dir: Path = STATIC_DIR
) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.service, app.state.problem = None, ""
        try:
            app.state.service = RiskService.load(model_path)
        except ModelUnavailableError as error:
            app.state.problem = str(error)
        yield

    app = FastAPI(
        title="CKD Explainable AI",
        version=__version__,
        description="Research model. Not a diagnostic tool.",
        lifespan=lifespan,
    )

    @app.get("/api/v1/health")
    def health(request: Request) -> dict[str, Any]:
        ready = request.app.state.service is not None
        return {"status": "ok" if ready else "degraded", "detail": request.app.state.problem}

    @app.get("/api/v1/report")
    def report() -> dict[str, Any]:
        if not report_path.exists():
            raise HTTPException(503, "No report found. Run `ckd-xai train`.")
        return json.loads(report_path.read_text(encoding="utf-8"))

    @app.post("/api/v1/assess", response_model=Assessment)
    def assess(
        person: Person,  # type: ignore[valid-type]
        service: Annotated[RiskService, Depends(_service)],
    ) -> dict[str, Any]:
        return service.assess(person.model_dump())  # type: ignore[attr-defined]

    if (static_dir / "index.html").exists():
        app.mount("/", StaticFiles(directory=static_dir, html=True), name="dashboard")
    return app
