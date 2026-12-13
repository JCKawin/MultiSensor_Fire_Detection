"""Metric formulas used by every baseline.

Each function documents the formula it implements. Missing labels produce
null metrics. They are never filled with a placeholder score.
"""

from __future__ import annotations

import math
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from sklearn.metrics import (
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

# A new alarm counts only after this much continuous alarm=false time.
REFRACTORY_MS = 10_000


def classification_scores(y_true, y_pred) -> dict[str, float]:
    """Precision, recall, F1, and macro-F1.

    Binary scores use the positive class (label 1). Macro-F1 is the
    unweighted mean of per-class F1. Both use sklearn's definition:
    F1 = 2 * precision * recall / (precision + recall), with zero when
    the denominator is zero.
    """
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    return {
        "precision": float(precision_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
    }


def ranking_scores(y_true, y_score) -> dict[str, float]:
    """PR-AUC (average precision) and ROC-AUC.

    Both need at least one positive and one negative label. Otherwise the
    value is null rather than a guessed 0.5.
    """
    y_true = np.asarray(y_true)
    y_score = np.asarray(y_score, dtype=float)
    if len(np.unique(y_true)) < 2:
        return {"pr_auc": None, "roc_auc": None}
    return {
        "pr_auc": float(average_precision_score(y_true, y_score)),
        "roc_auc": float(roc_auc_score(y_true, y_score)),
    }


def time_to_detect_ms(t_onset_ms: int, alarms: list[tuple[int, bool]]) -> float:
    """Delay from event onset to the first alarm at or after onset.

    Formula: min { t - t_onset | alarm(t) and t >= t_onset }, or +inf when
    no such t exists. An alarm with t < t_onset is not a detection and is
    not reported as a zero delay. ``alarms`` is a list of (t_ms, alarm).
    """
    hits = [t_ms - t_onset_ms for t_ms, alarm in alarms if alarm and t_ms >= t_onset_ms]
    if not hits:
        return math.inf
    return float(min(hits))


def summarize_time_to_detect(per_session_ms: list[float]) -> dict[str, float | None]:
    """Median delay over detected sessions, plus the miss rate.

    A session with delay +inf is a miss. The median ignores misses.
    Miss rate = (number of inf delays) / (number of sessions).
    """
    if not per_session_ms:
        return {"median_ms": None, "miss_rate": None, "n": 0, "n_detected": 0}
    detected = [v for v in per_session_ms if not math.isinf(v)]
    misses = len(per_session_ms) - len(detected)
    median = float(np.median(detected)) if detected else None
    return {
        "median_ms": median,
        "miss_rate": misses / len(per_session_ms),
        "n": len(per_session_ms),
        "n_detected": len(detected),
    }


def count_alarm_events(
    alarms: list[tuple[int, bool]], refractory_ms: int = REFRACTORY_MS
) -> int:
    """Count alarm episodes in one session.

    A rising edge counts. An alarm that stays true counts once. After an
    episode, the next rising edge counts only once ``alarm`` has been false
    continuously for ``refractory_ms`` (default 10 s). A rising edge inside
    that window does not count, and the quiet timer starts again when the
    alarm falls. The first rising edge in the series always counts.
    """
    count = 0
    in_alarm = False
    quiet_start: int | None = None
    armed = True
    for t_ms, alarm in alarms:
        if alarm and not in_alarm:
            if armed:
                count += 1
                armed = False
            in_alarm = True
            quiet_start = None
        elif (not alarm) and in_alarm:
            in_alarm = False
            quiet_start = t_ms
        elif not alarm:
            if quiet_start is None:
                quiet_start = t_ms
            if (not armed) and (t_ms - quiet_start) >= refractory_ms:
                armed = True
    return count


def false_alarms_per_hour(sessions: list[dict]) -> float | None:
    """Alarm episodes on negative sessions, divided by hours of negative time.

    Each session dict has ``duration_s`` and ``alarms`` (list of (t_ms, bool)).
    Only sessions that are negative for their whole duration belong here.
    Rate = (sum of episode counts) / (sum of duration_s / 3600).
    Returns null when the total duration is zero.
    """
    episodes = 0
    duration_s = 0.0
    for session in sessions:
        episodes += count_alarm_events(session["alarms"])
        duration_s += float(session["duration_s"])
    if duration_s <= 0:
        return None
    return episodes / (duration_s / 3600.0)


def vision_duty_cycle(vision_calls: int, total_sensor_steps: int) -> float:
    """Fraction of sensor steps that received a vision frame.

    Formula: vision_calls / total_sensor_steps. Zero when there are no steps.
    """
    if total_sensor_steps <= 0:
        return 0.0
    return vision_calls / total_sensor_steps


def _percentile(values: list[float], q: float) -> float | None:
    if not values:
        return None
    return float(np.percentile(np.asarray(values, dtype=float), q))


def localization_error_deg(
    rows: list[dict],
) -> dict[str, float | None]:
    """Median and p95 of absolute pan and tilt error, in degrees.

    Each row may contain pan_pred, pan_true, tilt_pred, tilt_true.
    A pair is used only when both the prediction and the label are present.
    When no pair exists the corresponding stats are null.
    """
    pan = []
    tilt = []
    for row in rows:
        if row.get("pan_pred") is not None and row.get("pan_true") is not None:
            pan.append(abs(float(row["pan_pred"]) - float(row["pan_true"])))
        if row.get("tilt_pred") is not None and row.get("tilt_true") is not None:
            tilt.append(abs(float(row["tilt_pred"]) - float(row["tilt_true"])))
    return {
        "pan_median": _percentile(pan, 50) if pan else None,
        "pan_p95": _percentile(pan, 95) if pan else None,
        "tilt_median": _percentile(tilt, 50) if tilt else None,
        "tilt_p95": _percentile(tilt, 95) if tilt else None,
        "n_pan": len(pan),
        "n_tilt": len(tilt),
    }


def severity_scores(y_true, y_pred) -> dict[str, float | None]:
    """Accuracy and MAE on ordinal severity.

    Rows with a null label are dropped. When nothing remains, both scores
    are null and ``n`` is 0. Accuracy = mean(pred == true). MAE = mean(|pred - true|).
    """
    pairs = [
        (int(t), int(p))
        for t, p in zip(y_true, y_pred)
        if t is not None and not (isinstance(t, float) and math.isnan(t)) and not pd.isna(t)
    ]
    if not pairs:
        return {"severity_accuracy": None, "severity_mae": None, "n": 0}
    true = np.array([t for t, _ in pairs], dtype=float)
    pred = np.array([p for _, p in pairs], dtype=float)
    return {
        "severity_accuracy": float(np.mean(true == pred)),
        "severity_mae": float(np.mean(np.abs(true - pred))),
        "n": int(len(pairs)),
    }


def coco_map(gt: dict, detections: list[dict]) -> dict[str, float | None]:
    """mAP@0.5 and mAP@0.5:0.95 via pycocotools.

    ``detections`` items have image_id, category_id, bbox [x,y,w,h], score.
    Returns nulls when the ground truth has no annotations to score.
    """
    if not gt.get("annotations"):
        return {"mAP50": None, "mAP50_95": None, "note": "no annotations"}
    if not detections:
        return {"mAP50": 0.0, "mAP50_95": 0.0, "note": "no detections"}
    try:
        from pycocotools.coco import COCO
        from pycocotools.cocoeval import COCOeval
    except ImportError as exc:
        raise ImportError(
            "pycocotools is required for mAP. Install it into the harness env."
        ) from exc
    import json
    import tempfile
    from pathlib import Path

    # COCO() wants a file. Keep the temp file so the eval can reopen it.
    with tempfile.TemporaryDirectory() as tmp:
        gt_path = Path(tmp) / "gt.json"
        gt_path.write_text(json.dumps(gt), encoding="utf-8")
        coco_gt = COCO(str(gt_path))
        coco_dt = coco_gt.loadRes(detections)
        evaluator = COCOeval(coco_gt, coco_dt, iouType="bbox")
        evaluator.evaluate()
        evaluator.accumulate()
        evaluator.summarize()
        # stats[0] is AP 0.50:0.95, stats[1] is AP 0.50.
        return {
            "mAP50": float(evaluator.stats[1]),
            "mAP50_95": float(evaluator.stats[0]),
            "note": None,
        }


def envelope(
    metrics: dict,
    *,
    git_commit: str,
    config: dict,
    hardware: str,
    threads: int | None,
    seed: int | None,
    energy_j: float | None = None,
    energy_note: str = "N/A",
) -> dict:
    """Wrap a metric dict with the fields every metrics.json must store."""
    return {
        "git_commit": git_commit,
        "config": config,
        "hardware": hardware,
        "threads": threads,
        "seed": seed,
        "date": datetime.now(timezone.utc).isoformat(),
        "energy_j": energy_j,
        "energy_note": energy_note,
        "metrics": metrics,
    }
