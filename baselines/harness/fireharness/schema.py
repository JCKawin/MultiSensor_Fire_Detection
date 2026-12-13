"""Dataclasses and model interfaces from SCHEMA.md section 3."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class SensorSample:
    t_ms: int
    values: dict[str, float]  # canonical sensor_id -> value (latest values)


@dataclass
class FrameRef:
    frame_id: str
    t_ms: int
    path: str


@dataclass
class Decision:
    t_ms: int
    alarm: bool
    severity: int  # 0..3 default; level count comes from configs/severity.yaml
    pan_deg: float | None = None
    tilt_deg: float | None = None
    wake_vision: bool = False  # request frames for the next step
    suspicion: float | None = None  # 0..1, MCU-side score if applicable
    mpu_commands: dict | None = None  # ignored while an mpu_down fault is active
    meta: dict | None = None


class VisionDetector(ABC):
    name: str

    @abstractmethod
    def predict(
        self, frame: np.ndarray
    ) -> list[tuple[int, float, tuple[float, float, float, float]]]:
        """Return (class_id, score, xyxy) detections."""


class SensorModel(ABC):
    name: str

    @abstractmethod
    def predict(self, window: pd.DataFrame) -> tuple[float, int]:
        """Return (score in 0..1, severity)."""


class FusionModel(ABC):
    name: str

    @abstractmethod
    def predict(
        self, frame_feats: np.ndarray, sensor_feats: np.ndarray
    ) -> tuple[float, int]:
        """Return (score in 0..1, severity)."""


class System(ABC):
    name: str
    always_vision: bool = False

    def reset(self) -> None:
        return None

    @abstractmethod
    def step(self, sample: SensorSample, frame: np.ndarray | None) -> Decision:
        """One simulated timestamp. ``frame`` is None unless vision is awake."""


# Column contract for sensor session parquet files (SCHEMA.md section 2).
SESSION_COLUMNS = (
    "t_ms",
    "sensor_id",
    "value",
    "unit",
    "session_id",
    "label_event",
    "label_severity",
    "source_dataset",
)

SESSIONS_CSV_COLUMNS = (
    "session_id",
    "source_dataset",
    "scenario",
    "is_negative",
    "duration_s",
    "t_onset_ms",
    "t_alarm_ref_ms",
    "location_pan_deg",
    "location_tilt_deg",
    "distance_cm",
    "split",
    "notes",
)

COCO_CATEGORIES = (
    {"id": 1, "name": "fire"},
    {"id": 2, "name": "smoke"},
)
