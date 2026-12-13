"""Loader check for one NIST TN 1947 room session. Skips when the parquet is absent."""

from pathlib import Path

import pytest

from fireharness.io import assert_session_schema, load_session, samples_from_session

PEEK = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "processed"
    / "nist_tn1947"
    / "sessions"
    / "nist_tn1947_FFoamG1T1.parquet"
)


def test_nist_room_session_loads_ten_samples():
    if not PEEK.is_file():
        pytest.skip("NIST TN 1947 room parquet is not in this checkout")
    frame = load_session(PEEK)
    assert_session_schema(frame)
    assert str(frame["label_severity"].dtype) == "Int8"
    assert frame["label_severity"].isna().all()
    assert set(frame["label_event"].unique().tolist()) == {-1}
    assert set(frame["source_dataset"].unique().tolist()) == {"nist_tn1947"}
    assert set(frame["session_id"].unique().tolist()) == {"nist_tn1947_FFoamG1T1"}
    obsc = frame.loc[frame["sensor_id"] == "src:Obsc_pct_per_ft", "unit"]
    assert not obsc.empty
    assert set(obsc.unique().tolist()) == {"pct_per_ft"}
    assert "temp_c_generic" in set(frame["sensor_id"])
    assert "gas_co" in set(frame["sensor_id"])
    samples = samples_from_session(frame)
    assert len(samples) >= 10
    first = samples[:10]
    assert first[0].t_ms == 0
    assert [sample.t_ms for sample in first] == [i * 1000 for i in range(10)]
    assert set(first[0].values) == {"src:MIC_pA", "src:Trans_pct", "src:Obsc_pct_per_ft"}
    assert "mq2_adc" not in set(frame["sensor_id"])
    assert "ir_obj_c" not in set(frame["sensor_id"])
    assert not any(str(sensor).startswith("flame_ch") for sensor in frame["sensor_id"])
