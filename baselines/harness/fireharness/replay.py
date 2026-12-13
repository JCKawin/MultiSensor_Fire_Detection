"""Deterministic replay. Time comes from t_ms, never from the wall clock."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

import pandas as pd

from fireharness.io import iterate_replay, load_frame, load_frames_index, load_session
from fireharness.schema import Decision, System


@dataclass
class ReplayResult:
    decisions: list[Decision]
    vision_calls: int
    vision_frames_available: int
    total_sensor_steps: int
    decisions_path: str | None = None

    @property
    def vision_duty_cycle(self) -> float:
        if self.total_sensor_steps == 0:
            return 0.0
        return self.vision_calls / self.total_sensor_steps


def _fault_active(fault: dict | None, t_ms: int) -> bool:
    if not fault:
        return False
    if fault.get("type") != "mpu_down":
        raise ValueError(f"unsupported fault type: {fault.get('type')}")
    return int(fault["t_start_ms"]) <= t_ms <= int(fault["t_end_ms"])


def decisions_to_frame(decisions: list[Decision]) -> pd.DataFrame:
    rows = []
    for decision in decisions:
        row = asdict(decision)
        row["mpu_commands"] = (
            None if decision.mpu_commands is None else str(decision.mpu_commands)
        )
        row["meta"] = None if decision.meta is None else str(decision.meta)
        rows.append(row)
    return pd.DataFrame(rows)


class ReplayEngine:
    """Step a System over one session.

    A frame is passed only when a frame exists at or before the sample and
    either the system sets ``always_vision`` or the previous decision set
    ``wake_vision``. The first step has no previous decision, so vision is
    off unless ``always_vision`` is set.

    During an ``mpu_down`` fault the frame is always None and
    ``Decision.mpu_commands`` is dropped before it is logged.
    """

    def __init__(self, frame_loader=load_frame):
        self.frame_loader = frame_loader

    def run(
        self,
        system: System,
        session: pd.DataFrame | str | Path,
        frames: pd.DataFrame | str | Path | list | None = None,
        inject_fault: dict | None = None,
        decisions_path: str | Path | None = None,
    ) -> ReplayResult:
        if not isinstance(session, pd.DataFrame):
            session = load_session(session)
        if isinstance(frames, (str, Path)):
            frame_index = load_frames_index(frames)
        elif isinstance(frames, pd.DataFrame):
            tmp_cols = frames
            frame_index = load_frames_index_df(tmp_cols)
        elif isinstance(frames, list):
            frame_index = sorted(frames, key=lambda item: item.t_ms)
        else:
            frame_index = []

        system.reset()
        prev_wake = False
        decisions: list[Decision] = []
        vision_calls = 0
        vision_frames_available = 0

        for sample, frame_ref in iterate_replay(session, frame_index):
            if frame_ref is not None:
                vision_frames_available += 1
            fault = _fault_active(inject_fault, sample.t_ms)
            want_frame = frame_ref is not None and (system.always_vision or prev_wake)
            image = None
            if want_frame and not fault:
                image = self.frame_loader(frame_ref.path)
                vision_calls += 1
            decision = system.step(sample, image)
            if fault:
                decision.mpu_commands = None
            if decision.t_ms != sample.t_ms:
                decision.t_ms = sample.t_ms
            decisions.append(decision)
            prev_wake = bool(decision.wake_vision)

        path_str = None
        if decisions_path is not None:
            path = Path(decisions_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            decisions_to_frame(decisions).to_parquet(path, index=False)
            path_str = str(path)

        return ReplayResult(
            decisions=decisions,
            vision_calls=vision_calls,
            vision_frames_available=vision_frames_available,
            total_sensor_steps=len(decisions),
            decisions_path=path_str,
        )


def load_frames_index_df(frame: pd.DataFrame):
    from fireharness.schema import FrameRef

    for col in ("frame_id", "t_ms", "path"):
        if col not in frame.columns:
            raise ValueError(f"frames table missing column {col}")
    ordered = frame.sort_values("t_ms", kind="mergesort")
    return [
        FrameRef(frame_id=str(row.frame_id), t_ms=int(row.t_ms), path=str(row.path))
        for row in ordered.itertuples(index=False)
    ]
