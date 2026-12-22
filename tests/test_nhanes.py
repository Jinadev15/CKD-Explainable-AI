import io

import pandas as pd
import pytest

from ckd_xai.data import nhanes


def test_download_rejects_an_html_page_and_leaves_nothing_behind(tmp_path, monkeypatch):
    monkeypatch.setattr(
        nhanes.urllib.request, "urlopen", lambda *a, **k: io.BytesIO(b"<html>Not found</html>")
    )
    with pytest.raises(ValueError, match="SAS transport"):
        nhanes.download(tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_sas_zero_artifact_becomes_zero(tmp_path, monkeypatch):
    frame = pd.DataFrame({"SEQN": [1.0, 2.0], "A": [5.397605346934028e-79, 0.01]})
    monkeypatch.setattr(nhanes.pd, "read_sas", lambda *a, **k: frame)
    assert nhanes.read_file(tmp_path)["A"].tolist() == [0.0, 0.01]


def test_missing_files_are_named(tmp_path):
    with pytest.raises(FileNotFoundError, match="DEMO_L"):
        nhanes.load_merged(tmp_path)
