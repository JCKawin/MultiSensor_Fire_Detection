# SYSTEM CATALOG

Agent: update rows in place; add rows for anything new. Names are LEADS from memory; verify.

Columns: `ID | System | Category | Repo/URL (opened) | Commit/tag | License | Env file | Smoke test | Metric evidence | Params | GFLOPs | lat p50 1t/4t (ms, hardware) | Export | Status | Deviations`

| ID | System | Category | Repo/URL | Commit | License | Env | Smoke | Metric evidence | Params | GFLOPs | Latency | Export | Status | Deviations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S3.A1a | Color-rule fire (Chen-style) | traditional vision | https://ieeexplore.ieee.org/document/1421401 | n/a | PDF not opened | | | | n/a | n/a | | n/a | NEEDS_HUMAN | Abstract only. DOI 10.1109/ICIP.2004.1421401. Rules not copied. |
| S3.A1b | Multi-criteria sensor detector | traditional sensor | reimpl | n/a | n/a | | | | n/a | n/a | | n/a | TODO | |
| S3.A1c | EN 54-style heat/flame logic | traditional | reimpl | n/a | n/a | | | | n/a | n/a | | n/a | TODO | |
| S3.A2 | LR/SVM/RF/XGBoost/LightGBM/MLP | classical ML | sklearn etc. | | | | | | | | | | TODO | |
| S3.A3a | FireNet / tiny-FireNet | light CNN | UNVERIFIED | | | | | | | | | | TODO | |
| S3.A3b | MobileNetV3-S / EfficientNet-Lite0 | light CNN | | | | | | | | | | | TODO | |
| S3.A3c | InceptionV3-onFire | CNN | UNVERIFIED | | | | | | | | | | TODO | |
| S3.A4a | YOLOv5n/s | detector | | | | | | | | | | | TODO | |
| S3.A4b | YOLOv8n/s, YOLO11n/s | detector | | | AGPL-3.0? verify | | | | | | | | TODO | |
| S3.A4c | YOLOv10n, YOLOv12n | detector | | | | | | | | | | | TODO | |
| S3.A4d | NanoDet-Plus | detector | | | | | | | | | | | TODO | |
| S3.A4e | RT-DETR-S/R18 | detector | | | | | | | | | | | TODO | |
| S3.A5 | Early/late/MMTM fusion | fusion (PROXY) | MMTM official repo UNVERIFIED | | | | | | | | | | TODO | |
| S3.B1 | RT-DETRv2, D-FINE, RF-DETR, DEIM, YOLO-NAS, EfficientDet-Lite | detector | | | | | | | | | | | TODO | |
| S3.B2 | 1D-CNN, GRU, LSTM, TCN, Transformer, PatchTST, TimesNet, Mamba | time series | | | | | | | | | | | TODO | |
| S3.B3 | AE, IsolationForest, OC-SVM, CUSUM, EWMA | anomaly | | | | | | | | | | | TODO | |
| S3.B4 | Cross-attn, MBT, FiLM, gated, Perceiver | fusion (PROXY) | | | | | | | | | | | TODO | |
| S3.B5a | Neurosurgeon-style partition | split computing | reimpl/UNVERIFIED | | | | | | | | | | TODO | |
| S3.B5b | BranchyNet-style early exit | early exit | | | | | | | | | | | TODO | |
| S3.B5c | Cascade reference (sensor gate → vision) | cascade | reimpl | | | | | | | | | | TODO | |
| S3.B5d | SPINN / BottleNet++ | split computing | UNVERIFIED | | | | | | | | | | TODO | |
| S3.D1a | Firmata (B0 raw forwarding) | MCU–MPU | | | | | | | | | | | TODO | |
| S3.D1b | micro-ROS / OpenAMP / Portenta RPC / ESPHome / Zephyr IPC | MCU–MPU (docs) | | | | | | | | | | | TODO | |
| S3.D2 | TFLite Micro / ESP-DL / Edge Impulse / MCUNet | TinyML | | | | | | | | | | | TODO | |
| S3.D3 | Pyronear pyro-engine + ≥8 GitHub fire projects | open-source systems | | | | | | | | | | | TODO | |
| S3.C1 | Grounding DINO, YOLO-World, OWLv2, Florence-2, SAM 2 | foundation | | | | | | | | | | | TODO | |
| S3.C2 | Small VLMs (≥3, search current) | VLM | | | | | | | | | | | TODO | |
| S3.C3 | Chronos / TimesFM / Moirai | TS foundation | | | | | | | | | | | TODO | |
| S3.C4 | Quantization/distillation variants | edge opt. | | | | | | | | | | | TODO | |
| S3.C5 | Thermal-specific methods | thermal | | | | | | | | | | | TODO | |
| S3.C6 | Newest ≤12-month methods | various | | | | | | | | | | | TODO | |
