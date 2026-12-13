# TASK 04 — UNIFIED HARNESS (rows H4.1, X5.6)

Binding contract: `harness/SCHEMA.md`. Read it fully before coding.

## H4.1 Skeleton
Create (package name `fireharness`, installed editable into the harness env):
```
harness/
  fireharness/
    __init__.py
    schema.py        # dataclasses from SCHEMA.md §3 (Decision, SensorSample, FrameRef)
    io.py            # load_session(parquet), load_coco(json), iterate_replay(session, frames)
    replay.py        # ReplayEngine
    metrics.py       # all metrics in §Metrics below
    profiling.py     # latency/memory/CPU/FLOPs helpers
    adapters/        # one file per system: wraps the system into the interfaces
    plots.py
  tests/
  tools/hwbench.py
  configs/
  pi_bench/
```
### Interfaces (copy exactly from SCHEMA.md §3; abstract base classes in `schema.py`)
`VisionDetector.predict(frame)`, `SensorModel.predict(window)`, `FusionModel.predict(frame_feats, sensor_feats)`, `System.step(sensor_sample, frame_or_None) -> Decision`, `System.reset()`.

### ReplayEngine requirements
- Input: one sensor session parquet + a frame index (`frames.csv`: `frame_id,t_ms,path`) or none.
- Emits events in strictly increasing `t_ms`. At each sensor sample calls `system.step(sample, frame)`, where `frame` is the most recent frame with `t_ms ≤ sample.t_ms` ONLY if `Decision.wake_vision` was true on the previous step, else `None` (this is how vision duty cycle is enforced). Systems that always use vision set `always_vision=True` in their config; the engine then always passes frames.
- Counts `vision_calls`, `vision_frames_available`, and logs every Decision to `decisions.parquet`.
- Deterministic: no wall-clock use; simulated time from `t_ms`.
- Optional `inject_fault` argument: `{"type":"mpu_down","t_start_ms":..., "t_end_ms":...}` during which `frame` is always None and `Decision.mpu_commands` are ignored. Needed for robustness experiments with the human's data later.

### Metrics (implement exactly; document formulas in docstrings)
- `precision, recall, F1, macro-F1` (sklearn ok); `PR-AUC`, `ROC-AUC`.
- `mAP@0.5`, `mAP@0.5:0.95` via pycocotools on COCO format.
- `time_to_detect_ms`: for each session with a labeled event onset `t_on`, first `t ≥ t_on` where `alarm` is true; undetected = `inf` (report median over detected AND the miss rate separately). Detections before `t_on` count as false alarms, not as zero-time detects.
- `false_alarms_per_hour`: number of alarm rising edges within negative sessions (label_event==0 for the whole session) divided by total negative duration in hours. An alarm that persists counts once; require ≥ 10 s of `alarm=false` before counting a new one.
- `vision_duty_cycle` = `vision_calls / total_sensor_steps` (also report in % of wall time estimated with measured per-inference latency).
- `localization_error_deg`: median and p95 of `|pan_pred − pan_true|` and `|tilt_pred − tilt_true|` where labels exist; else null.
- `severity_accuracy` and `severity_mae` over ordinal severity labels (SCHEMA §4).
- `latency_ms` p50/p95/p99 from ≥200 timed runs after 20 warm-ups; `peak_rss_mb` via psutil sampled every 10 ms in a thread; `cpu_percent` mean via psutil.
- `energy_j`: Linux Intel RAPL (`/sys/class/powercap/intel-rapl*/energy_uj`) if readable; otherwise `null` and note "N/A".
Every metrics.json also stores: `git_commit`, `config`, `hardware`, `threads`, `seed`, `date`.

### Tests (pytest, must pass before marking H4.1 WORKING)
- `test_metrics.py`: hand-made 10-sample cases with known answers for F1, time_to_detect (including pre-onset alarm and never-detected), false_alarms_per_hour (persistent alarm counts once; 10 s refractory), duty cycle.
- `test_replay.py`: ordering, frame gating (frame only after wake_vision), fault injection.
- `test_schema.py`: each processed dataset loader returns required columns/dtypes.
- Run `pytest -q`; save output to `results/H4.1/pytest.log`.

## X5.6 pi_bench package
Create `harness/pi_bench/` that runs ON THE RASPBERRY PI 5 with no repo dependencies beyond pip packages:
- `README.md`: exact setup commands for Raspberry Pi OS (64-bit): `python3 -m venv`, `pip install onnxruntime numpy opencv-python-headless psutil pyyaml`, optional `ncnn`. Camera instructions for CSI Camera v2 on Pi 5 using `picamera2` (note the Pi 5 needs the correct camera ribbon adapter).
- `bench_models.py`: for each `.onnx` in `./models/` (human copies exports here), runs 20 warm-up + 200 timed inferences with threads ∈ {1,2,4}, input shapes from a `models.yaml`, saves `pi_results.csv` with latency p50/p95/p99, peak RSS, CPU %, and temperature (`vcgencmd measure_temp`) before/after.
- `power_log.py`: reads an INA219/INA226 over I2C (library named in README) at 10 Hz and writes `power.csv`; accepts `--label` to mark runs; a second mode reads a USB power meter if the human provides a serial protocol (leave a TODO stub).
- `sleep_wake_test.md`: step-by-step protocol to measure Pi 5 states S1 (booted, camera/model off) and S2 (halted, wake via power-button pin/GPIO): what to measure (idle power, wake-to-first-inference latency), 10 repetitions, how to compute means/std. Include a warning to verify wake-from-halt on the installed OS version before relying on it.
- Provide `merge_pi_results.py` (laptop side) that joins `pi_results.csv` into `results/` tables and flags laptop-vs-Pi latency ratio per model.
