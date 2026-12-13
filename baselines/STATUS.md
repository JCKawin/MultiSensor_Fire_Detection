# STATUS (agent: update after every item; keep rows in this order)

**Plan summary (agent writes after Phase 0):** Windows 11 laptop, Ryzen 7 7435HS (8C/16T), 32 GB RAM, AMD Radeon RX 7600S (~4 GB). This OS uses the CPU torch wheel (`harness/setup.ps1`). The same code on Linux uses the ROCm 10.0 wheel when ROCm is installed (`harness/setup.sh`); `select_device()` is CPU here and the ROCm GPU there. Latency lines are labeled with that backend. E: is under the 15% free-disk floor, so large downloads go to D:. ffmpeg and aria2c are not installed (see MANUAL_STEPS.md). Literature does not gate Tier A; L1 rows stay TODO. Pi 5 is not attached, so pi_bench is written and not run.

| ID | Item | Task file | Status | Min | Evidence path | Notes |
|---|---|---|---|---|---|---|
| E0.1 | Hardware/software recon → env_report.md | tasks/00_environment.md | WORKING | ~20 | env_report.md | Windows equivalents of the Linux probes. ffmpeg and aria2c missing. |
| E0.2 | Base harness env + hwbench | tasks/00_environment.md | WORKING | ~40 | results/hwbench.json | Python 3.11, torch 2.15.0+cpu, 128.16/564.33 GFLOPS (1/16 threads). gpu_matmul skipped (CPU build). Linux ROCm path is setup.sh, not run here. |
| L1.1 | Literature: split/collaborative inference | tasks/01_literature.md | PARTIAL | ~45 | literature/reading_table.csv | 19 verified rows (seeds opened). arXiv API fielded queries run. Semantic Scholar HTTP 429. Google Scholar HTML not retrieved. OpenAlex 2023-2026 citers pulled; five topical citers per seed not completed. No dataset/system catalog row. |
| L1.2 | Literature: cascades / wake-up / event-triggered | tasks/01_literature.md | PARTIAL | ~25 | literature/reading_table.csv | 11 new verified rows (30 total in the table). Under the 15-row target. Five citers per seed not collected. Google Scholar HTML not retrieved. Closest opened gate: teja2026hierarchicalfire (ESP32 sensors, Pi, ESP32-CAM). |
| L1.3 | Literature: multimodal fusion | tasks/01_literature.md | PARTIAL | ~20 | literature/reading_table.csv | 7 new verified rows (37 total). Seeds opened except ImageBind, whose abstract opened but the full author list was not in the extract (arXiv:2305.05665, submitter Rohit Girdhar). Under the 15-row target. Five citers per seed not collected. |
| L1.4 | Literature: TinyML on MCUs | tasks/01_literature.md | PARTIAL | ~25 | literature/reading_table.csv | 11 new verified rows (48 total). Under the 15-row target. Five citers per seed not collected. MLPerf Tiny remaining authors were not extracted. ESP-DL README was not opened. |
| L1.5 | Literature: fire/smoke vision | tasks/01_literature.md | PARTIAL | ~20 | literature/reading_table.csv | 17 new verified rows (65 total). The 15-row target is met. Five citers per seed were not collected. Several Pi and zero-shot hits were left out because the opened page did not render a full author list. |
| L1.6 | Literature: multi-sensor/IoT/thermal fire + robotics | tasks/01_literature.md | PARTIAL | ~20 | literature/reading_table.csv | 10 new verified rows (75 total). Under the 15-row target. Five citers per seed were not collected. Several ESP32 and thermopile pages were left out because the author list or the year was not on the opened page. |
| L1.7 | Standards + MCU-MPU frameworks (cite only) | tasks/01_literature.md | PARTIAL | ~20 | literature/reading_table.csv | 13 cite-only verified rows (88 total). EN 54-5/7/10/20, the Wikipedia TF table, UL 268, NFPA 72, OpenAMP/RPMsg, micro-ROS, Firmata, Zephyr IPC, Portenta X8 RPC, ESPHome. Texts not downloaded. TF7 fuel was not on the opened table. Five citers per seed were not collected. |
| L1.8 | Gap analysis matrix | tasks/01_literature.md | PARTIAL | ~25 | literature/gap_analysis.md | 15-row matrix. 3 new verified rows (91 total). none found in 5 searches covers MCU aiming and a sleeping-Pi wake together. hashim2026firerover covers (a) plus partial (c) with the Pi awake. Five citers per seed were not collected. |
| H4.1 | Harness skeleton + SCHEMA conformance + tests | tasks/04_harness.md | WORKING | ~60 | results/H4.1/pytest.log | fireharness replay, metrics, ONNX check. |
| D2.1 | Vision: D-Fire | tasks/02_datasets.md | NEEDS_HUMAN | ~15 | datasets/dfire_checks.md | Repo 3890a75 opened. LICENSE is CC0 1.0; README keeps PublicDataset* under original providers. OneDrive images returned HTTP 401/403. No samples saved. |
| D2.2 | Vision: FASDD | tasks/02_datasets.md | PARTIAL | ~20 | datasets/fasdd_checks.md | ScienceDB V9 opened. CC BY-SA 4.0. 122,634 samples, 82,125,550,221 bytes. No per-zip URL, so the archive was not downloaded. Full pull is in TODO_LONG_RUNS.md. |
| D2.3 | Sensor: smoke-detection IoT dataset | tasks/02_datasets.md | PARTIAL | ~30 | datasets/smoke_iot_checks.md | Blattmann final.csv 62630 rows, sha256 b30443d7. MIT grant names software and documentation, so only a 100-row peek was converted. No MQ-2, flame array, or MLX90614. |
| D2.4 | Sensor: NIST fire/smoke-alarm data | tasks/02_datasets.md | PARTIAL | ~30 | datasets/nist_tn1947_checks.md | TN 1947 room zip converted, 90 sessions. Smoke-box zip, FR 4016 CSVs, and FCD files not downloaded. No MQ-2, flame array, or MLX90614. |
| D2.5 | Sensor: UCI gas-sensor (MOX/MQ) sets | tasks/02_datasets.md | PARTIAL | ~30 | datasets/uci_gas_checks.md | UCI 224 and 322 not downloaded (CC BY text vs research-only donor sentence). UCI 1081 counted and not converted. SB112 20 sessions converted. Zenodo record does not name MQ-2. |
| D2.6 | Vision: other fire/smoke (Corsican, BoWFire, MIVIA, FIgLib/Pyronear, Roboflow/Kaggle) | tasks/02_datasets.md | PARTIAL | ~45 | datasets/d26_vision_checks.md | Pyronear val shard converted, 1129 images. One FIgLib sequence stored unlabeled. Corsican, Roboflow, and Kaggle need a human. BoWFire has no license file. MIVIA HTML has no file link. |
| D2.7 | Thermal/IR sets (FLAME family, thermopile arrays) | tasks/02_datasets.md | PARTIAL | ~40 | datasets/d27_thermal_checks.md | FLAME 1/2/3 need an IEEE login; multi-GB zips not downloaded. FCDNet 3078 thermal frames converted. No fire-labeled AMG8833, MLX90640, or MLX90614 archive in the queries that were run. |
| D2.8 | Multimodal image+sensor search (expect none) | tasks/02_datasets.md | PARTIAL | ~40 | datasets/multimodal_search.md | MmodalFire article opened; Figshare zip blocked by a WAF challenge. MultimodalGas page opened and not downloaded. No on-disk camera plus MQ-2 plus MLX90614. |
| D2.9 | Cross-dataset dedupe + leakage report | tasks/02_datasets.md | PARTIAL | ~25 | datasets/leakage_report.md | 4288 images hashed. Cross-dataset Hamming ≤ 6 is 0. D-Fire and FASDD pixels are absent, so clean_test_ids.json is INCOMPLETE. 65/96 FCDNet test images match FCDNet train. |
| S3.A1 | Rule-based: color-rule vision, multi-criteria sensor, EN54-style heat/flame logic | tasks/03_systems.md | IN_PROGRESS | ~10 | MANUAL_STEPS.md | A1a needs the Chen 2004 PDF (IEEE login). No color thresholds were written. A1b and A1c are not started. |
| S3.A2 | Classical ML on sensor features | tasks/03_systems.md | TODO | | | |
| S3.A3 | Lightweight CNN fire classifiers | tasks/03_systems.md | TODO | | | |
| S3.A4 | Real-time detectors (YOLO family, NanoDet, RT-DETR-S) | tasks/03_systems.md | TODO | | | |
| S3.A5 | Fusion baselines (early/late/MMTM) on PROXY data | tasks/03_systems.md | TODO | | | |
| S3.B1 | Modern detectors (RT-DETRv2, D-FINE, RF-DETR, DEIM, …) | tasks/03_systems.md | TODO | | | |
| S3.B2 | Deep time-series models | tasks/03_systems.md | TODO | | | |
| S3.B3 | Anomaly/one-class sensor models | tasks/03_systems.md | TODO | | | |
| S3.B4 | Advanced fusion (cross-attn, MBT, FiLM, gated, Perceiver) | tasks/03_systems.md | TODO | | | |
| S3.B5 | Split-computing / early-exit / CASCADE reference | tasks/03_systems.md | TODO | | | |
| S3.D1 | MCU–MPU frameworks (Firmata B0 runnable; others documented) | tasks/03_systems.md | TODO | | | |
| S3.D2 | TinyML toolchain feasibility on ESP32-S3 | tasks/03_systems.md | TODO | | | |
| S3.D3 | Open-source fire systems (Pyronear etc.) comparison | tasks/03_systems.md | TODO | | | |
| S3.C1 | Open-vocab / foundation detectors zero-shot | tasks/03_systems.md | TODO | | | |
| S3.C2 | Small VLMs for fire verification + severity | tasks/03_systems.md | TODO | | | |
| S3.C3 | Time-series foundation models | tasks/03_systems.md | TODO | | | |
| S3.C4 | Quantization / export / distillation | tasks/03_systems.md | TODO | | | |
| S3.C5 | Thermal-specific methods | tasks/03_systems.md | TODO | | | |
| S3.C6 | Newest (≤12 mo) credible methods search | tasks/03_systems.md | TODO | | | |
| X5.1 | Experiment: vision accuracy–latency | tasks/05_experiments.md | TODO | | | |
| X5.2 | Experiment: sensor models | tasks/05_experiments.md | TODO | | | |
| X5.3 | Experiment: cascade duty-cycle curve | tasks/05_experiments.md | TODO | | | |
| X5.4 | Experiment: fusion (PROXY) | tasks/05_experiments.md | TODO | | | |
| X5.5 | Experiment: quantization/export | tasks/05_experiments.md | TODO | | | |
| X5.6 | pi_bench package for later Pi 5 runs | tasks/04_harness.md | PARTIAL | ~20 | harness/pi_bench/ | Package written. Not run: no Raspberry Pi on this machine. |
| R6.1 | Final report | tasks/05_experiments.md | TODO | | | |
