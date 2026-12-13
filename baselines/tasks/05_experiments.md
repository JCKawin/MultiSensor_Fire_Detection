# TASK 05 — EXPERIMENTS + REPORT (rows X5.1–X5.5, R6.1)

General rules: every run → `results/<run_id>/` with `config.yaml`, `env.txt` (`pip freeze`+hardware), `metrics.json`, `log.txt`, plots PNG + CSV. `run_id` = `<ID>_<model>_<YYYYMMDD-HHMM>`. Fixed seeds {0,1,2}; report mean±std over seeds for anything trained. Use only `clean_test_ids.json` for vision test data and session-level test splits for sensor data.

## X5.1 Vision accuracy–latency
All detectors/classifiers from S3.A3, A4, B1, C1 (zero-shot rows flagged). Output `results/X5.1/table.csv` columns: `model, input_px, params_M, GFLOPs, size_MB, mAP50, mAP50_95, F1_fire, F1_smoke, lat_p50_ms_1t, lat_p50_ms_4t, peak_rss_MB, license, trained_on`. Plot: mAP50 vs latency (4 threads), marker size = params.

## X5.2 Sensor models
All models from S3.A1, A2, B2, B3, C3 on every sensor dataset with usable labels. Columns: `model, dataset, macroF1, PR_AUC, false_alarms_per_hour, time_to_detect_median_ms, miss_rate, params, lat_ms`. Datasets lacking MQ-2/flame/MLX90614 are annotated "different sensor set" in the table caption.

## X5.3 Cascade duty-cycle curve
From `cascade_sweep.csv` build the Pareto front of (vision_duty_cycle, F1) and (vision_duty_cycle, false_alarms_per_hour). Mark the points B3 (vision always on, duty=1.0) and B2 (sensor-only, duty=0). Write `results/X5.3/README.md` stating in 5 lines what the curve shows and its limits (public data; sensor and vision paired by label only if image+sensor sets are not synchronized → `PROXY` label).

## X5.4 Fusion (PROXY)
Compare early/late/MMTM-adapted/cross-attn/MBT/FiLM/gated on proxy pairs, 3 seeds. Every artifact is titled `PROXY, NOT EVIDENCE`. Add `limitations` paragraph: pairing by label cannot test temporal alignment or real nuisance correlation.

## X5.5 Quantization/export
Table from S3.C4: baseline FP32 vs FP16 vs INT8 (ONNX Runtime / PyTorch / NCNN) for the best detectors and sensor models: accuracy delta, size, latency 1t/4t.

## R6.1 Final report (`report/BASELINES_REPORT.md`)
Fill the template in that file. Rules:
- Every number cites a `results/<run_id>` path or a bib key.
- Section 8 "What I still need the human to provide" must list: own recordings schema (point to SCHEMA.md §5), Pi 5 measurements (pi_bench), MLX90614/flame hardware specifics, severity scale decision.
- Section 9 "Recommended baselines for the paper" ranks ≤10 baselines with a one-line reason each, using results and the gap analysis.
- Include a "Reproducibility" section with the exact command to rebuild each environment and rerun each experiment (a `Makefile` or `run_all.sh` at `baselines/` root; test it on one fast experiment).
- Finish by updating STATUS.md: all rows with final status; add a line listing every `BLOCKED`/`NEEDS_HUMAN` item.
