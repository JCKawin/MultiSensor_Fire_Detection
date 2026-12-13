"""Loaders for sensor sessions, COCO vision sets, and replay alignment."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from fireharness.schema import (
    COCO_CATEGORIES,
    SESSION_COLUMNS,
    FrameRef,
    SensorSample,
)

_STRING_COLS = ("sensor_id", "unit", "session_id", "source_dataset")


def assert_session_schema(frame: pd.DataFrame) -> None:
    """Raise ValueError if a session frame misses a column or has a bad dtype."""
    missing = [c for c in SESSION_COLUMNS if c not in frame.columns]
    if missing:
        raise ValueError(f"session missing columns: {missing}")
    if not pd.api.types.is_integer_dtype(frame["t_ms"]):
        raise ValueError(f"t_ms must be integer, got {frame['t_ms'].dtype}")
    if not pd.api.types.is_float_dtype(frame["value"]):
        raise ValueError(f"value must be float, got {frame['value'].dtype}")
    if not pd.api.types.is_integer_dtype(frame["label_event"]):
        raise ValueError(f"label_event must be integer, got {frame['label_event'].dtype}")
    # Nullable Int8 comes back as Int8 or as a float if nulls were not preserved.
    sev = frame["label_severity"]
    if not (
        pd.api.types.is_integer_dtype(sev)
        or isinstance(sev.dtype, pd.Int8Dtype)
        or str(sev.dtype) == "Int8"
    ):
        raise ValueError(f"label_severity must be nullable integer, got {sev.dtype}")


def _cast_session(frame: pd.DataFrame) -> pd.DataFrame:
    out = frame.copy()
    missing = [c for c in SESSION_COLUMNS if c not in out.columns]
    if missing:
        raise ValueError(f"session missing columns: {missing}")
    out["t_ms"] = out["t_ms"].astype("int64")
    out["value"] = out["value"].astype("float32")
    out["label_event"] = out["label_event"].astype("int8")
    out["label_severity"] = out["label_severity"].astype("Int8")
    for col in _STRING_COLS:
        out[col] = out[col].astype("string")
    return out[list(SESSION_COLUMNS)]


def load_session(path: str | Path) -> pd.DataFrame:
    """Load one session parquet and return the canonical column set."""
    frame = pd.read_parquet(path)
    return _cast_session(frame)


def write_session(frame: pd.DataFrame, path: str | Path) -> None:
    """Write a session parquet after casting to the canonical dtypes."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    _cast_session(frame).to_parquet(path, index=False)


def assert_coco_schema(doc: dict) -> None:
    """Raise ValueError if a COCO dict misses the keys required by SCHEMA.md."""
    for key in ("images", "annotations", "categories"):
        if key not in doc:
            raise ValueError(f"COCO missing key: {key}")
    image_keys = {"id", "file_name", "width", "height", "source", "sequence_id"}
    for image in doc["images"]:
        missing = image_keys - set(image)
        if missing:
            raise ValueError(f"COCO image {image.get('id')} missing {sorted(missing)}")
    ann_keys = {"id", "image_id", "category_id", "bbox", "area", "iscrowd"}
    known_images = {image["id"] for image in doc["images"]}
    for ann in doc["annotations"]:
        missing = ann_keys - set(ann)
        if missing:
            raise ValueError(f"COCO annotation {ann.get('id')} missing {sorted(missing)}")
        if ann["image_id"] not in known_images:
            raise ValueError(f"annotation {ann['id']} points at unknown image {ann['image_id']}")
        if ann["iscrowd"] != 0:
            raise ValueError(f"annotation {ann['id']} iscrowd must be 0")
        if len(ann["bbox"]) != 4:
            raise ValueError(f"annotation {ann['id']} bbox must be [x, y, w, h]")
    names = {c["id"]: c["name"] for c in doc["categories"]}
    for expected in COCO_CATEGORIES:
        if names.get(expected["id"]) != expected["name"]:
            raise ValueError(
                f"category {expected['id']} must be {expected['name']!r}, got {names.get(expected['id'])!r}"
            )


def load_coco(path: str | Path) -> dict:
    """Load a COCO JSON file and check the schema."""
    with Path(path).open(encoding="utf-8") as handle:
        doc = json.load(handle)
    assert_coco_schema(doc)
    return doc


def load_frames_index(path: str | Path | None) -> list[FrameRef]:
    """Load ``frames.csv`` (frame_id, t_ms, path), sorted by time."""
    if path is None:
        return []
    frame = pd.read_csv(path)
    for col in ("frame_id", "t_ms", "path"):
        if col not in frame.columns:
            raise ValueError(f"frames.csv missing column {col}")
    frame = frame.sort_values("t_ms", kind="mergesort")
    return [
        FrameRef(frame_id=str(row.frame_id), t_ms=int(row.t_ms), path=str(row.path))
        for row in frame.itertuples(index=False)
    ]


def samples_from_session(frame: pd.DataFrame) -> list[SensorSample]:
    """Collapse long-format rows into one SensorSample per timestamp.

    Rows must already satisfy the session schema. Within one timestamp the
    last row for a sensor_id wins. Missing sensors are simply absent; callers
    treat absence as NaN and not as an error.
    """
    assert_session_schema(frame)
    ordered = frame.sort_values(["t_ms"], kind="mergesort")
    samples: list[SensorSample] = []
    for t_ms, group in ordered.groupby("t_ms", sort=True):
        values: dict[str, float] = {}
        for row in group.itertuples(index=False):
            value = float(row.value)
            values[str(row.sensor_id)] = value
        samples.append(SensorSample(t_ms=int(t_ms), values=values))
    return samples


def latest_frame(frames: list[FrameRef], t_ms: int) -> FrameRef | None:
    """Most recent frame with ``frame.t_ms <= t_ms``, or None."""
    chosen: FrameRef | None = None
    for frame in frames:
        if frame.t_ms <= t_ms:
            chosen = frame
        else:
            break
    return chosen


def load_frame(path: str | Path) -> np.ndarray:
    """Load an image as RGB uint8 HxWx3. ``.npy`` is accepted for fixtures."""
    path = Path(path)
    if path.suffix.lower() == ".npy":
        arr = np.load(path)
        if arr.ndim != 3 or arr.shape[2] != 3:
            raise ValueError(f"{path} must be HxWx3, got {arr.shape}")
        return arr
    try:
        import cv2

        bgr = cv2.imread(str(path), cv2.IMREAD_COLOR)
        if bgr is not None:
            return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    except Exception:
        pass
    from PIL import Image

    return np.asarray(Image.open(path).convert("RGB"))


def iterate_replay(
    session: pd.DataFrame, frames: list[FrameRef] | None = None
) -> list[tuple[SensorSample, FrameRef | None]]:
    """Pair each sensor sample with the latest frame at or before its time.

    This does not apply the wake-up gate. ReplayEngine does that.
    """
    index = frames or []
    return [
        (sample, latest_frame(index, sample.t_ms)) for sample in samples_from_session(session)
    ]
