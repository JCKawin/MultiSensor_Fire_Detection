"""Laptop microbench.

(a) 2048x2048 fp32 matmul, 1 thread and all threads, each in its own
    process so OMP_NUM_THREADS is read at library load. GFLOPS = 2*N**3/time/1e9.
    The reported time is the median of 5 runs.
(b) Write a 1 GB temporary file and read it back. Report MB/s.
(c) Print JSON and save baselines/results/hwbench.json.

Usage: python tools/hwbench.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

N = 2048
RUNS = 5
RESULTS_PATH = Path(__file__).resolve().parents[2] / "results" / "hwbench.json"


def _matmul_child() -> None:
    import numpy as np

    rng = np.random.default_rng(0)
    left = rng.random((N, N), dtype=np.float32)
    right = rng.random((N, N), dtype=np.float32)
    np.dot(left, right)  # warmup, not timed
    samples = []
    for _ in range(RUNS):
        t0 = time.perf_counter()
        np.dot(left, right)
        samples.append(time.perf_counter() - t0)
    samples.sort()
    median = samples[len(samples) // 2]
    gflops = (2 * (N**3)) / median / 1e9
    print(json.dumps({"median_s": median, "gflops": gflops, "n": N, "runs": RUNS}))


def _run_matmul(threads: int) -> dict:
    env = os.environ.copy()
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[key] = str(threads)
    completed = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--matmul"],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )
    line = completed.stdout.strip().splitlines()[-1]
    payload = json.loads(line)
    payload["threads"] = threads
    return payload


def _disk_mbs() -> dict:
    size = 1024 * 1024 * 1024
    block = b"\0" * (1024 * 1024)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "hwbench.bin"
        t0 = time.perf_counter()
        with path.open("wb") as handle:
            remaining = size
            while remaining:
                chunk = block if remaining >= len(block) else block[:remaining]
                handle.write(chunk)
                remaining -= len(chunk)
            handle.flush()
            os.fsync(handle.fileno())
        write_s = time.perf_counter() - t0
        t1 = time.perf_counter()
        with path.open("rb") as handle:
            while handle.read(1024 * 1024):
                pass
        read_s = time.perf_counter() - t1
    mb = size / (1024 * 1024)
    return {
        "write_MBps": mb / write_s,
        "read_MBps": mb / read_s,
        "bytes": size,
    }


def _gpu_matmul() -> dict:
    """2048 fp32 matmul on the selected torch device, if it is a GPU.

    Skipped on the CPU wheel. The CPU numbers above stay the protocol's
    thread benchmark. This block is extra and is labeled with the backend.
    """
    try:
        from fireharness.device import describe, select_device
    except Exception as exc:
        return {"skipped": True, "reason": f"device helper unavailable: {exc}"}
    info = describe()
    if info["backend"] == "cpu":
        return {
            "skipped": True,
            "reason": "CPU build (no CUDA/ROCm device)",
            "backend": "cpu",
            "torch": info["torch"],
        }
    import torch

    device = select_device()
    left = torch.randn(N, N, device=device)
    right = torch.randn(N, N, device=device)
    torch.mm(left, right)
    torch.cuda.synchronize()
    samples = []
    for _ in range(RUNS):
        t0 = time.perf_counter()
        torch.mm(left, right)
        torch.cuda.synchronize()
        samples.append(time.perf_counter() - t0)
    samples.sort()
    median = samples[len(samples) // 2]
    return {
        "skipped": False,
        "backend": info["backend"],
        "gpu_name": info["gpu_name"],
        "median_s": median,
        "gflops": (2 * (N**3)) / median / 1e9,
        "n": N,
        "runs": RUNS,
    }


def main() -> None:
    if "--matmul" in sys.argv:
        _matmul_child()
        return
    threads_all = os.cpu_count() or 1
    one = _run_matmul(1)
    many = _run_matmul(threads_all)
    disk = _disk_mbs()
    try:
        from fireharness.device import hardware_label

        hardware = hardware_label()
    except Exception:
        hardware = sys.platform
    payload = {
        "hardware": hardware,
        "matmul_1_thread": one,
        "matmul_all_threads": many,
        "gpu_matmul": _gpu_matmul(),
        "disk": disk,
        "formula": "GFLOPS = 2 * N**3 / median_seconds / 1e9",
    }
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
