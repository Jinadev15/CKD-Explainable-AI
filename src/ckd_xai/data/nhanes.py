"""Download and merge the NHANES August 2021 - August 2023 public files."""

import logging
import shutil
import urllib.request
from functools import reduce
from pathlib import Path

import pandas as pd

from ckd_xai.config import RAW_DIR

log = logging.getLogger(__name__)

BASE_URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles"
FILES = ("DEMO_L", "ALB_CR_L", "BIOPRO_L", "BMX_L", "BPQ_L", "DIQ_L", "BPXO_L", "SMQ_L", "MCQ_L")
XPT_MAGIC = b"HEADER RECORD*******LIBRARY HEADER RECORD"


def download(raw_dir: Path = RAW_DIR, *, force: bool = False) -> None:
    """Fetch each missing file. The CDC site answers unknown paths with an HTML page and
    status 200, so the content is checked before it replaces anything."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        target = raw_dir / f"{name}.xpt"
        if target.exists() and not force:
            continue
        partial = target.with_suffix(".part")
        log.info("Downloading %s", name)
        try:
            with (
                urllib.request.urlopen(f"{BASE_URL}/{name}.xpt", timeout=60) as response,
                partial.open("wb") as handle,
            ):
                shutil.copyfileobj(response, handle)
            with partial.open("rb") as handle:
                if handle.read(len(XPT_MAGIC)) != XPT_MAGIC:
                    raise ValueError(f"{name}: the server did not return a SAS transport file")
            partial.replace(target)
        finally:
            partial.unlink(missing_ok=True)


def read_file(path: Path) -> pd.DataFrame:
    """Read one transport file and repair zeros.

    pandas decodes the SAS transport zero as 5.4e-79. No NHANES variable is that small,
    so anything below 1e-70 is a zero.
    """
    frame = pd.read_sas(path, format="xport", encoding="ISO-8859-1")
    numbers = frame.select_dtypes("number")
    frame[numbers.columns] = numbers.mask(numbers.abs() < 1e-70, 0.0)
    return frame


def load_merged(raw_dir: Path = RAW_DIR) -> pd.DataFrame:
    """Join all files on the participant number, one row per person."""
    missing = [name for name in FILES if not (raw_dir / f"{name}.xpt").exists()]
    if missing:
        raise FileNotFoundError(
            f"Missing NHANES files in {raw_dir}: {', '.join(missing)}. Run `ckd-xai download`."
        )
    frames = [read_file(raw_dir / f"{name}.xpt") for name in FILES]
    # Survey weights repeat across the laboratory files: keep the first copy of each column.
    seen: set[str] = set()
    for i, frame in enumerate(frames):
        frames[i] = frame.drop(columns=[c for c in frame if c in seen and c != "SEQN"])
        seen |= set(frame.columns)
    return reduce(
        lambda left, right: left.merge(right, on="SEQN", how="outer", validate="one_to_one"),
        frames,
    )
