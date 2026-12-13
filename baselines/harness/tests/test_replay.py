"""Replay ordering, vision gating, and mpu_down fault injection."""

from pathlib import Path

import numpy as np
import pandas as pd

from fireharness.replay import ReplayEngine
from fireharness.schema import Decision, SensorSample, System


def _session() -> pd.DataFrame:
    # Two sensors, timestamps deliberately out of file order.
    rows = []
    for t_ms, temp in ((20, 30.0), (0, 20.0), (10, 25.0)):
        rows.append(
            {
                "t_ms": t_ms,
                "sensor_id": "dht_temp_c",
                "value": temp,
                "unit": "degC",
                "session_id": "s",
                "label_event": 0,
                "label_severity": 0,
                "source_dataset": "synthetic",
            }
        )
    return pd.DataFrame(rows)


class _Gate(System):
    name = "gate"
    always_vision = False

    def __init__(self):
        self.frames: list[bool] = []

    def reset(self) -> None:
        self.frames = []

    def step(self, sample: SensorSample, frame: np.ndarray | None) -> Decision:
        self.frames.append(frame is not None)
        # Wake vision only after the first sample, so the second step sees a frame
        # and the third does not.
        return Decision(
            t_ms=sample.t_ms,
            alarm=False,
            severity=0,
            wake_vision=(sample.t_ms == 0),
            mpu_commands={"pan": 1},
        )


class _Always(System):
    name = "always"
    always_vision = True

    def __init__(self):
        self.frames: list[bool] = []

    def reset(self) -> None:
        self.frames = []

    def step(self, sample: SensorSample, frame: np.ndarray | None) -> Decision:
        self.frames.append(frame is not None)
        return Decision(t_ms=sample.t_ms, alarm=False, severity=0, mpu_commands={"pan": 1})


def _frames(tmp: Path) -> pd.DataFrame:
    a = tmp / "a.npy"
    b = tmp / "b.npy"
    np.save(a, np.zeros((2, 2, 3), dtype=np.uint8))
    np.save(b, np.ones((2, 2, 3), dtype=np.uint8))
    return pd.DataFrame(
        {"frame_id": [1, 2], "t_ms": [0, 15], "path": [str(a), str(b)]}
    )


def test_ordering_and_wake_gate(tmp_path: Path):
    system = _Gate()
    result = ReplayEngine().run(
        system,
        _session(),
        frames=_frames(tmp_path),
        decisions_path=tmp_path / "decisions.parquet",
    )
    times = [d.t_ms for d in result.decisions]
    assert times == [0, 10, 20]
    # t=0: no previous wake. t=10: woken by t=0, frame at t=0 exists.
    # t=20: wake was not renewed, so the frame at t=15 is withheld.
    assert system.frames == [False, True, False]
    assert result.vision_calls == 1
    assert result.vision_frames_available == 3
    assert result.vision_duty_cycle == 1 / 3
    logged = pd.read_parquet(tmp_path / "decisions.parquet")
    assert list(logged["t_ms"]) == [0, 10, 20]


def test_fault_drops_frame_and_mpu_commands(tmp_path: Path):
    system = _Gate()
    result = ReplayEngine().run(
        system,
        _session(),
        frames=_frames(tmp_path),
        inject_fault={"type": "mpu_down", "t_start_ms": 10, "t_end_ms": 20},
    )
    assert system.frames == [False, False, False]
    assert result.vision_calls == 0
    assert result.decisions[0].mpu_commands == {"pan": 1}
    assert result.decisions[1].mpu_commands is None
    assert result.decisions[2].mpu_commands is None


def test_always_vision_still_obeys_fault(tmp_path: Path):
    system = _Always()
    result = ReplayEngine().run(
        system,
        _session(),
        frames=_frames(tmp_path),
        inject_fault={"type": "mpu_down", "t_start_ms": 20, "t_end_ms": 20},
    )
    assert system.frames == [True, True, False]
    assert result.vision_calls == 2
    assert result.decisions[2].mpu_commands is None
