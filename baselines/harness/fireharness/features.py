"""Window features shared by the sensor baselines.

Window length and hop are in milliseconds. The default pair is 5 s windows
with a 1 s hop. A 10 s window is selected by the caller.

For a window of values v[i] at times t_s[i] in seconds:

- mean, std (population, ddof=0), min, max
- slope: ordinary least-squares slope of v against t_s
- ewma: last value of the exponential weighted mean with the given alpha
- rate_of_change_max: max over i of (v[i] - v[i-1]) / (t_s[i] - t_s[i-1])
- persistence: fraction of samples strictly above baseline + k_sigma * std

If baseline is omitted it is the median of the window. Missing values are
dropped per feature. An empty window returns NaN for every feature.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

FEATURE_NAMES = (
    "mean",
    "std",
    "min",
    "max",
    "slope",
    "ewma",
    "rate_of_change_max",
    "persistence",
)


def _ols_slope(t_s: np.ndarray, values: np.ndarray) -> float:
    if len(values) < 2:
        return float("nan")
    t_centered = t_s - t_s.mean()
    denom = float(np.dot(t_centered, t_centered))
    if denom == 0.0:
        return 0.0
    return float(np.dot(t_centered, values - values.mean()) / denom)


def _ewma_last(values: np.ndarray, alpha: float) -> float:
    if len(values) == 0:
        return float("nan")
    acc = float(values[0])
    for value in values[1:]:
        acc = alpha * float(value) + (1.0 - alpha) * acc
    return acc


def _rate_max(t_s: np.ndarray, values: np.ndarray) -> float:
    if len(values) < 2:
        return float("nan")
    dt = np.diff(t_s)
    dv = np.diff(values)
    valid = dt > 0
    if not np.any(valid):
        return float("nan")
    return float(np.max(dv[valid] / dt[valid]))


def feature_vector(
    t_ms: np.ndarray,
    values: np.ndarray,
    *,
    baseline: float | None = None,
    k_sigma: float = 3.0,
    ewma_alpha: float = 0.3,
) -> dict[str, float]:
    """Features for one sensor over one window. ``t_ms`` and ``values`` align."""
    mask = ~np.isnan(values.astype(float))
    t_s = t_ms[mask].astype(float) / 1000.0
    v = values[mask].astype(float)
    if len(v) == 0:
        return {name: float("nan") for name in FEATURE_NAMES}
    std = float(np.std(v, ddof=0))
    base = float(np.median(v) if baseline is None else baseline)
    thresh = base + k_sigma * std
    return {
        "mean": float(np.mean(v)),
        "std": std,
        "min": float(np.min(v)),
        "max": float(np.max(v)),
        "slope": _ols_slope(t_s, v),
        "ewma": _ewma_last(v, ewma_alpha),
        "rate_of_change_max": _rate_max(t_s, v),
        "persistence": float(np.mean(v > thresh)),
    }


def iter_windows(
    frame: pd.DataFrame,
    sensor_id: str,
    window_ms: int = 5000,
    hop_ms: int = 1000,
):
    """Yield (window_end_ms, sub-frame) for one sensor.

    A window covering (end - window_ms, end] is emitted at each hop, starting
    at the first sample time rounded up to a hop boundary plus one window.
    """
    part = frame.loc[frame["sensor_id"].astype(str) == sensor_id].sort_values("t_ms")
    if part.empty:
        return
    t_min = int(part["t_ms"].iloc[0])
    t_max = int(part["t_ms"].iloc[-1])
    end = t_min + window_ms
    while end <= t_max + hop_ms:
        start = end - window_ms
        chunk = part.loc[(part["t_ms"] > start) & (part["t_ms"] <= end)]
        if not chunk.empty:
            yield end, chunk
        end += hop_ms
        if end > t_max + window_ms:
            break
