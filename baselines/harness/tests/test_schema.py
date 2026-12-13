"""Processed-dataset loaders return the columns and dtypes in SCHEMA.md."""

import json
from pathlib import Path

import pandas as pd

from fireharness.io import assert_coco_schema, assert_session_schema, load_coco, load_session, write_session
from fireharness.schema import SESSION_COLUMNS


def _frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "t_ms": [0, 0],
            "sensor_id": ["dht_temp_c", "mq2_adc"],
            "value": [25.0, 100.0],
            "unit": ["degC", "adc_raw"],
            "session_id": ["s1", "s1"],
            "label_event": [0, 1],
            "label_severity": [0, pd.NA],
            "source_dataset": ["synthetic", "synthetic"],
        }
    )


def test_session_roundtrip_dtypes(tmp_path: Path):
    path = tmp_path / "s1.parquet"
    write_session(_frame(), path)
    loaded = load_session(path)
    assert list(loaded.columns) == list(SESSION_COLUMNS)
    assert_session_schema(loaded)
    assert str(loaded["t_ms"].dtype) == "int64"
    assert str(loaded["value"].dtype) == "float32"
    assert str(loaded["label_event"].dtype) == "int8"
    assert str(loaded["label_severity"].dtype) == "Int8"
    assert loaded["label_severity"].iloc[1] is pd.NA or pd.isna(loaded["label_severity"].iloc[1])
    assert list(loaded["sensor_id"]) == ["dht_temp_c", "mq2_adc"]


def test_coco_accepts_background_image_and_rejects_a_missing_key(tmp_path: Path):
    doc = {
        "images": [
            {
                "id": 1,
                "file_name": "a.jpg",
                "width": 8,
                "height": 8,
                "source": "synthetic",
                "sequence_id": "seq",
            },
            {
                "id": 2,
                "file_name": "bg.jpg",
                "width": 8,
                "height": 8,
                "source": "synthetic",
                "sequence_id": "seq",
            },
        ],
        "annotations": [
            {
                "id": 1,
                "image_id": 1,
                "category_id": 1,
                "bbox": [1, 1, 2, 2],
                "area": 4,
                "iscrowd": 0,
            }
        ],
        "categories": [
            {"id": 1, "name": "fire"},
            {"id": 2, "name": "smoke"},
        ],
    }
    path = tmp_path / "coco.json"
    path.write_text(json.dumps(doc), encoding="utf-8")
    loaded = load_coco(path)
    assert_coco_schema(loaded)
    assert loaded["images"][1]["id"] == 2
    broken = dict(doc)
    del broken["categories"]
    try:
        assert_coco_schema(broken)
    except ValueError as exc:
        assert "categories" in str(exc)
    else:
        raise AssertionError("missing categories must fail")
