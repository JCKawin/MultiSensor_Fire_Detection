"""Unified fire-detection benchmark harness.

Interfaces match baselines/harness/SCHEMA.md section 3. Do not change that
contract here; log impossibilities in DECISIONS.md.
"""

from fireharness.schema import (
    Decision,
    FrameRef,
    FusionModel,
    SensorModel,
    SensorSample,
    System,
    VisionDetector,
)

__all__ = [
    "Decision",
    "FrameRef",
    "FusionModel",
    "SensorModel",
    "SensorSample",
    "System",
    "VisionDetector",
]
