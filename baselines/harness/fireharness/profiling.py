"""Latency, memory, CPU, and energy helpers.

Laptop numbers are not Pi numbers. ``hardware_label()`` describes the machine
and the torch backend (CPU on Windows, ROCm when that build can see a GPU).
Energy is Intel RAPL package energy when the sysfs files exist. It is null
on Windows, and it is not GPU energy.
"""

from __future__ import annotations

import os
import sys
import threading
import time
from glob import glob

import numpy as np
import psutil

from fireharness.device import hardware_label

# Filled at import from the live interpreter, so a Linux ROCm process does not
# keep the Windows string that used to be hard-coded here.
HARDWARE = hardware_label()


def _percentiles(samples_s: list[float]) -> dict[str, float]:
    ms = np.asarray(samples_s, dtype=float) * 1000.0
    return {
        "p50_ms": float(np.percentile(ms, 50)),
        "p95_ms": float(np.percentile(ms, 95)),
        "p99_ms": float(np.percentile(ms, 99)),
        "n": int(len(ms)),
    }


def measure_latency(fn, n_warmup: int = 20, n_runs: int = 200) -> dict[str, float]:
    """Time ``fn`` after ``n_warmup`` calls. Default is 20 warm-ups and 200 runs.

    The returned percentiles are in milliseconds. Thread count is whoever
    the caller set before import of the numeric library; this function does
    not change OMP_NUM_THREADS because that variable is read at library load.
    """
    for _ in range(n_warmup):
        fn()
    samples = []
    for _ in range(n_runs):
        t0 = time.perf_counter()
        fn()
        samples.append(time.perf_counter() - t0)
    return _percentiles(samples)


def peak_rss_mb(fn, interval_s: float = 0.01) -> float:
    """Peak resident set of this process while ``fn`` runs.

    A daemon thread samples psutil every ``interval_s`` (default 10 ms).
    The value is in megabytes (1024*1024 bytes).
    """
    proc = psutil.Process(os.getpid())
    peak = proc.memory_info().rss
    stop = threading.Event()

    def _sample() -> None:
        nonlocal peak
        while not stop.is_set():
            rss = proc.memory_info().rss
            if rss > peak:
                peak = rss
            stop.wait(interval_s)

    thread = threading.Thread(target=_sample, daemon=True)
    thread.start()
    try:
        fn()
    finally:
        stop.set()
        thread.join(timeout=1.0)
    return peak / (1024 * 1024)


def cpu_percent(fn, interval_s: float = 0.1) -> float:
    """Mean process CPU percent while ``fn`` runs.

    psutil's first call is a baseline and is discarded. The mean is over
    the remaining samples. On a machine with N logical CPUs the value can
    exceed 100.
    """
    proc = psutil.Process(os.getpid())
    proc.cpu_percent(interval=None)
    samples: list[float] = []
    stop = threading.Event()

    def _sample() -> None:
        while not stop.is_set():
            samples.append(proc.cpu_percent(interval=None))
            stop.wait(interval_s)

    thread = threading.Thread(target=_sample, daemon=True)
    thread.start()
    try:
        fn()
    finally:
        stop.set()
        thread.join(timeout=1.0)
    if not samples:
        return 0.0
    return float(np.mean(samples))


def energy_j() -> tuple[float | None, str]:
    """Read Linux Intel RAPL energy in joules, if the sysfs files exist.

    The reading is the sum of energy_uj across package domains, converted
    by / 1e6. Sub-domains (rapl:N:M) are skipped so DRAM is not added twice.
    When the files are absent the result is null. On Windows that is
    "N/A (no RAPL on this OS)".
    """
    paths = sorted(glob("/sys/class/powercap/intel-rapl:*/energy_uj"))
    if not paths:
        if sys.platform.startswith("linux"):
            return None, "N/A (RAPL sysfs not readable)"
        return None, "N/A (no RAPL on this OS)"
    total_uj = 0
    for path in paths:
        # Only the package domain (rapl:N), not the sub-domains (rapl:N:M),
        # so dram is not added on top of the package total.
        name = path.replace("\\", "/").split("/")[-2]
        if name.count(":") != 1:
            continue
        with open(path, encoding="ascii") as handle:
            total_uj += int(handle.read().strip())
    return total_uj / 1e6, "intel-rapl energy_uj sum of package domains"
