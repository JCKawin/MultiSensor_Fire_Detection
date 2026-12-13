# TASK 03 — EXISTING SYSTEMS (rows S3.*)

## Procedure per system (apply to every row; catalog is `systems/CATALOG.md`)
1. **Find.** Locate the official repo/paper page. Open it. Confirm it exists, is the official implementation (or the most-used faithful one), has a license, and note last-commit date. Search for a newer/better alternative; record the choice in DECISIONS.md.
2. **Folder.** `systems/<ID>_<name>/`. `git clone` into `repo/`, `git checkout <commit>`, record the hash. Copy `systems/_templates/README_LOCAL.md` to the folder and fill it as you go.
3. **Env.** Own env (`uv venv` or conda) + lockfile (`env.lock.txt`). Write `setup.sh` that rebuilds from zero. Test it by deleting the env and rerunning once.
4. **Smoke test.** `run_smoke_test.sh` runs the system on ≤20 samples from `datasets/processed/` (or a bundled sample) and exits 0 only if outputs are produced and finite.
5. **Metric.** Evaluate on the held-out test split (use `clean_test_ids.json` when it exists) via the harness adapter (H4.1) and save `results/<ID>/metrics.json`.
6. **Cost.** Record params, FLOPs (use `fvcore`/`thop`/`ptflops`/`onnx_tool`, say which), model size MB, latency p50/p95/p99 over ≥200 runs after 20 warm-ups, at batch 1, with threads=1 and threads=4, peak RSS. Label hardware.
7. **Export.** ONNX (opset recorded) for every neural model; NCNN and/or TFLite where tooling is available. Save in `systems/<ID>/export/` (gitignored). Verify the ONNX output matches PyTorch within 1e-3 on 10 samples.
8. **Compare to paper.** In README_LOCAL.md "Reproduction table": paper number | your number | gap | reason guess. Never tune to close the gap.
9. **Catalog row** + STATUS row. `WORKING` only with log path evidence. Timebox 45 min; then `PARTIAL`/`BLOCKED` with exact error.

## Tier A (do first, in this order)
### S3.A1 Rule-based (implement from papers; no repo expected)
- `vision_color_rule`: Chen-2004-style RGB/HSV rule set + frame-difference flicker cue. Write rules exactly as the paper states, with citation per rule. Deviations in README.
- `sensor_multicriteria`: fixed threshold + rate-of-rise + persistence over (temperature, smoke/gas, flame). Parameters in `config.yaml`; tune ONLY on the validation split with a grid search of ≤200 combos; log the grid.
- `en54_style`: heat detector (fixed threshold + rate-of-rise class A1/A2-style logic) and flame flicker-band logic (flicker 1–15 Hz band-energy detector). State clearly it is "EN 54-inspired", not certified.
### S3.A2 Classical ML (sensor)
Features per window (window 5 s, hop 1 s, also try 10 s): mean, std, min, max, slope (linear fit), EWMA, rate-of-change max, persistence (samples above baseline+kσ). Models: LogisticRegression, SVM-RBF, RandomForest, XGBoost, LightGBM, small MLP (sklearn). Use `GroupKFold` by session. Output feature importance. Report macro-F1, PR-AUC, false-alarm/hour on negatives.
### S3.A3 Lightweight CNN classifiers
FireNet and tiny-FireNet (reproduce from paper/repo), MobileNetV3-small, EfficientNet-Lite0, InceptionV3-onFire (if code exists). Fine-tune on D-Fire crops/images (classes fire/smoke/none), ≤5 epochs, input 224 (and 128 as a low-res variant). Record accuracy–latency–size.
### S3.A4 Real-time detectors
Models: YOLOv5n/s, YOLOv8n/s, YOLO11n/s, YOLOv10n, YOLOv12n (if exists), NanoDet-Plus, RT-DETR-S/R18. Start from pretrained COCO weights; fine-tune on D-Fire train split, 640 px (also 320 px), short schedule fitting the 2 h rule (if GPU-less: ≤10 epochs on a 2k-image subset and log it in TODO_LONG_RUNS.md for a full run). Evaluate mAP@0.5 and @0.5:0.95 on test. NOTE license: Ultralytics = AGPL-3.0; record it.
Also: look for existing fire/smoke pretrained weights (Hugging Face, Pyronear) — verify provenance and training data before using.
### S3.A5 Fusion on PROXY data
Build proxy pairs: for each vision scenario label, sample a sensor session with the same label; pair randomly with seed 42. Models: early fusion (concat features), late fusion (average / stacking), MMTM adapted (official code if available; sensor branch = 1D-CNN or MLP producing a channel-shaped vector; document how the squeeze/excite dimensions were adapted). EVERY output file/plot title includes `PROXY, NOT EVIDENCE`.

## Tier B
### S3.B1 Modern detectors
RT-DETRv2, D-FINE, RF-DETR, DEIM, YOLO-NAS (check license), EfficientDet-Lite. Same protocol as A4 (D-Fire fine-tune, 640 px). Output one table: mAP, params, GFLOPs, latency (1 and 4 threads), size.
### S3.B2 Deep time-series
1D-CNN, GRU, LSTM, TCN, small Transformer, PatchTST, TimesNet, a Mamba/SSM variant. Constrain: ≤ 500k params variants are mandatory; larger optional. Use Time-Series-Library or official repos where available.
### S3.B3 Anomaly / one-class
Autoencoder (dense and 1D-conv), Isolation Forest, One-Class SVM, CUSUM, EWMA control chart. Train on normal sessions only; threshold on validation; report false-alarm/hour and time-to-detect.
### S3.B4 Advanced fusion (PROXY)
Cross-attention fusion, MBT, FiLM, gated fusion, Perceiver-style. Use official code when present. Same PROXY labeling rules.
### S3.B5 Split computing / early exit / CASCADE (closest prior art)
1. `neurosurgeon_partition`: for a chosen CNN, profile per-layer latency and output size on this machine; with a simulated link (bandwidth ∈ {115200 baud UART, 1 Mbps, 10 Mbps}) compute the best split point per the Neurosurgeon latency model. Output a plot of total latency per split point.
2. `early_exit_fire`: add 1–2 exit heads to a MobileNet fire classifier (BranchyNet-style); report accuracy vs average compute across thresholds.
3. `cascade_reference` — implement as a plain, faithful reference, NOT the human's proposed method: sensor-only gate (best model from S3.A2 or B2) emits suspicion score s_t; vision verifier (best light detector from A4) runs only when s_t ≥ τ for ≥ k consecutive steps; vision turns off after m calm steps. Sweep τ ∈ 20 log-spaced values, k ∈ {1,3,5}, m ∈ {5,10,30}. Output: accuracy/F1, time-to-detect, false alarms/hour, and **vision duty cycle** (fraction of frames the vision model ran). Save as `results/S3.B5/cascade_sweep.csv` + Pareto plot.
4. If official code exists for SPINN/BottleNet++, reproduce a small-scale version; otherwise write "no official code" and cite.

## Tier D (architecture references)
### S3.D1 MCU–MPU frameworks
- **Firmata** (baseline B0): implement a host-side Python reader for an ESP32 sketch streaming raw samples. Without hardware, write the full sketch + host code, and a software loopback test (serial pty pair via `socat`) proving the protocol parses; mark `PARTIAL(no hardware)`. Record bytes/s at 100 Hz for 9 channels.
- **micro-ROS on ESP32**, **OpenAMP/RPMsg**, **Arduino Portenta X8 RPC**, **ESPHome**, **Zephyr IPC**: write `systems/S3.D1_frameworks/COMPARISON.md` with one section per framework: purpose, topology, transport, framing/CRC, message model, how a sensor feature packet would be sent, whether it can wake a sleeping host, limitations on ESP32-S3+Pi 5, doc URL (opened). Do not install what cannot run here.
### S3.D2 TinyML toolchain feasibility on ESP32-S3
For TFLite Micro, ESP-DL/ESP-NN, Edge Impulse, MCUNet: open official docs, confirm ESP32-S3 support, list RAM/flash/PSRAM limits, op support relevant to a 1D-CNN/MLP sensor model, and the build steps. If a toolchain installs cleanly (ESP-IDF or PlatformIO), compile one tiny sensor model for ESP32-S3 and record flash/RAM footprint. No flashing.
### S3.D3 Open-source fire systems
Find ≥8 GitHub projects (queries: `Pyronear pyro-engine Raspberry Pi`, `fire fighting robot ESP32`, `ROS firefighting robot`, `flame sensor servo arm Arduino`, `fire detection Raspberry Pi YOLO`). For each: stars, last commit, license, sensors, compute split, wake-up logic (y/n), fusion (y/n), servo control location. Run what runs offline. Write `systems/S3.D3_open_source/COMPARISON.md` as a table versus the human's L0/L1/L2 architecture.

## Tier C (best effort; 45 min each)
### S3.C1 Zero-shot foundation detectors
Grounding DINO, YOLO-World, OWLv2, Florence-2, SAM 2. Prompts: `fire`, `flame`, `smoke`, `candle flame`. Evaluate zero-shot on D-Fire test subset (500 images) and on negative images (500). Report mAP@0.5 (fire, smoke), false positive rate on negatives, latency.
### S3.C2 Small VLMs
Search which small VLMs are current (SmolVLM, Qwen2.5-VL small, PaliGemma, Moondream, others). Use ≥3. Prompt template (fixed, logged): "Is there a fire or flame in this image? Answer yes or no, then rate severity 0-3 and give the approximate horizontal position as left/center/right." Evaluate on 300 fire + 300 non-fire images. Report accuracy, parseable-answer %, latency, peak RAM, and whether it plausibly fits a Pi 5 (state the RAM comparison with 4/8 GB).
### S3.C3 Time-series foundation models
Chronos, TimesFM, Moirai, or current equivalents (search). Zero-shot forecast-residual anomaly score on sensor sessions; report AUROC and latency.
### S3.C4 Quantization/export/distillation
For the best 3 detectors and best 2 sensor models: FP16, INT8 static quantization (ONNX Runtime + PyTorch), NCNN FP16/INT8 if tooling works, and a distillation of the best larger detector into the nano one (≤1 h). Table: accuracy drop, size, latency (1 and 4 threads).
### S3.C5 Thermal-specific
Implement any credible low-resolution thermal fire method found in L1.6/D2.7 if code or full algorithm is available; else `SKIPPED(no code)`.
### S3.C6 Newest methods
Search for fire/smoke detection and edge cascaded multimodal inference papers from the last 12 months with open code. Add the 2–3 most credible via the standard procedure.
