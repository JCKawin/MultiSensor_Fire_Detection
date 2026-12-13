"""Loader check for one SB112 smoke session. Skips when the parquet is absent."""

from pathlib import Path

import pytest

from fireharness.io import assert_session_schema, load_session, samples_from_session

PEEK = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "processed"
    / "sb112"
    / "sessions"
    / "sb112_smoke_2022-03-11.parquet"
)


def test_sb112_smoke_session_loads_ten_samples():
    if not PEEK.is_file():
        pytest.skip("SB112 parquet is not in this checkout")
    frame = load_session(PEEK)
    assert_session_schema(frame)
    assert str(frame["label_severity"].dtype) == "Int8"
    assert frame["label_severity"].isna().all()
    assert set(frame["label_event"].unique().tolist()) == {-1}
    assert set(frame["source_dataset"].unique().tolist()) == {"sb112"}
    assert set(frame["session_id"].unique().tolist()) == {"sb112_smoke_2022-03-11"}
    assert set(frame["sensor_id"].unique().tolist()) == {"gas_smoke"}
    assert set(frame["unit"].unique().tolist()) == {"ppm"}
    assert len(frame) == 92
    samples = samples_from_session(frame)
    assert len(samples) >= 10
    first = samples[:10]
    assert first[0].t_ms == 0
    assert first[0].values["gas_smoke"] == pytest.approx(13.508959770202637)
    assert "mq2_adc" not in set(frame["sensor_id"])
    assert not any(str(sensor).startswith("flame_ch") for sensor in frame["sensor_id"])
