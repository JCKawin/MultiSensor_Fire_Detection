"""Loader check for the Blattmann smoke-IoT peek. Skips when the parquet is absent."""

from pathlib import Path

import pandas as pd
import pytest

from fireharness.io import assert_session_schema, load_session, samples_from_session

PEEK = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "processed"
    / "smoke_iot"
    / "sessions"
    / "smoke_iot_s0001_peek.parquet"
)

EXPECTED = {
    "temp_c_generic",
    "hum_pct_generic",
    "tvoc_ppb",
    "eco2_ppm",
    "h2_raw",
    "ethanol_raw",
    "pressure_hpa",
    "pm1",
    "pm25",
    "src:NC0.5",
    "src:NC1.0",
    "src:NC2.5",
    "src:CNT",
}


def test_smoke_iot_peek_loads_ten_samples():
    if not PEEK.is_file():
        pytest.skip("smoke_iot peek parquet is not in this checkout")
    frame = load_session(PEEK)
    assert_session_schema(frame)
    assert str(frame["label_severity"].dtype) == "Int8"
    assert frame["label_severity"].isna().all()
    assert set(frame["label_event"].unique().tolist()) == {0}
    assert set(frame["source_dataset"].unique().tolist()) == {"smoke_iot"}
    samples = samples_from_session(frame)
    assert len(samples) == 100
    first = samples[:10]
    assert [sample.t_ms for sample in first] == [i * 1000 for i in range(10)]
    assert set(first[0].values) == EXPECTED
    assert "mq2_adc" not in first[0].values
    assert "ir_obj_c" not in first[0].values
    assert not any(key.startswith("flame_ch") for key in first[0].values)
    assert pd.isna(frame["label_severity"].iloc[0])
