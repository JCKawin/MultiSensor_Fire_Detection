"""Time every ONNX file in ./models on this machine.

Designed for a Raspberry Pi 5. The CSV is not comparable to a laptop number
unless merge_pi_results.py joins them and the hardware column is kept.
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort
import psutil
import yaml

THREADS = (1, 2, 4)
WARMUP = 20
RUNS = 200


def _temp_c() -> str:
    try:
        completed = subprocess.run(
            ["vcgencmd", "measure_temp"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        return f"unavailable:{exc.__class__.__name__}"
    text = completed.stdout.strip()
    # vcgencmd prints "temp=48.2'C"
    if text.startswith("temp="):
        return text.split("=", 1)[1].split("'")[0]
    return text


def _percentiles_ms(samples_s: list[float]) -> tuple[float, float, float]:
    ms = np.asarray(samples_s, dtype=float) * 1000.0
    return (
        float(np.percentile(ms, 50)),
        float(np.percentile(ms, 95)),
        float(np.percentile(ms, 99)),
    )


def _run_one(path: Path, shape: list[int], dtype: str, threads: int) -> dict:
    options = ort.SessionOptions()
    options.intra_op_num_threads = threads
    options.inter_op_num_threads = 1
    session = ort.InferenceSession(
        str(path), sess_options=options, providers=["CPUExecutionProvider"]
    )
    input_name = session.get_inputs()[0].name
    np_dtype = np.float32 if dtype == "float32" else np.float16
    blob = np.zeros(shape, dtype=np_dtype)
    for _ in range(WARMUP):
        session.run(None, {input_name: blob})
    proc = psutil.Process()
    proc.cpu_percent(interval=None)
    peak = proc.memory_info().rss
    samples = []
    temp_before = _temp_c()
    for _ in range(RUNS):
        rss = proc.memory_info().rss
        if rss > peak:
            peak = rss
        t0 = time.perf_counter()
        session.run(None, {input_name: blob})
        samples.append(time.perf_counter() - t0)
    temp_after = _temp_c()
    p50, p95, p99 = _percentiles_ms(samples)
    return {
        "model": path.name,
        "threads": threads,
        "lat_p50_ms": p50,
        "lat_p95_ms": p95,
        "lat_p99_ms": p99,
        "peak_rss_mb": peak / (1024 * 1024),
        "cpu_percent": proc.cpu_percent(interval=None),
        "temp_before_c": temp_before,
        "temp_after_c": temp_after,
        "hardware": "raspberry-pi-5",
        "warmup": WARMUP,
        "runs": RUNS,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", type=Path, default=Path("models"))
    parser.add_argument("--spec", type=Path, default=Path("models.yaml"))
    parser.add_argument("--out", type=Path, default=Path("pi_results.csv"))
    args = parser.parse_args()
    spec = yaml.safe_load(args.spec.read_text(encoding="utf-8")) or {}
    rows = []
    for path in sorted(args.models.glob("*.onnx")):
        if path.name not in spec:
            raise SystemExit(f"{path.name} is missing from {args.spec}")
        shape = spec[path.name]["shape"]
        dtype = spec[path.name].get("dtype", "float32")
        for threads in THREADS:
            rows.append(_run_one(path, shape, dtype, threads))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else ["model"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {args.out}")


if __name__ == "__main__":
    main()
