# TASK 02 — DATASETS (rows D2.1–D2.9)

Binding schemas are in `harness/SCHEMA.md`. Catalog is `datasets/CATALOG.md` (pre-filled leads; update row in place, add new rows below the table).

## Per-dataset procedure (apply to every row)
1. **Locate.** Search the name + `dataset download`. Prefer official page, Zenodo, Kaggle, Hugging Face, GitHub release, Roboflow Universe, institutional site. Open it. Record exact URL.
2. **Verify.** Confirm it exists, content matches the lead, and note version/date. If it does not exist, set catalog `download status = NOT_FOUND` and move on.
3. **License.** Copy the license text to `datasets/raw/<name>/LICENSE.txt` and note redistribution terms. If unclear → `LICENSE_UNCLEAR`, do not process beyond a 100-sample peek.
4. **Credentials.** If login/token/form needed → MANUAL_STEPS.md block, status `NEEDS_HUMAN`, continue.
5. **Subset first.** Download ≈2,000 images or one sensor file. Run the checks below. Only then download the rest if free disk allows (keep ≥15% free).
6. **SOURCE.txt** in `raw/<name>/`: URL, retrieval date (ISO), version, SHA256 of each downloaded archive (`sha256sum`), download command used.
7. **Checks (write results into the catalog row and `datasets/<name>_checks.md`):**
   - Vision: #images, #boxes per class, image size distribution, annotation format, presence of train/val/test split, % images with no object (hard negatives). Draw boxes on 20 random images → `datasets/raw/<name>/_preview/*.jpg`; note visible label errors.
   - Sensor: sampling rate (median Δt, jitter), gaps >5×Δt, units, NaN %, label type (per sample vs per event), sensor models, number of sessions, class balance.
8. **Convert** to the unified schema in `datasets/processed/<name>/` (rules below), then write a loader test in `harness/tests/test_loader_<name>.py` that loads 10 samples and asserts schema.
9. **Catalog row**: fill all columns; relevance 1–5 and `best use` ∈ {vision-pretrain, vision-eval, sensor-pretrain, sensor-eval, nuisance, fusion-proxy, none}.

## Conversion rules
- Vision → COCO JSON (`images`, `annotations`, `categories` = `fire`=1, `smoke`=2). Background images included with no annotations. Splits: group by source video/sequence/scene id when available, else by source site; seed 42; 70/15/15. Save `splits.json` (lists of image ids) and never re-split later.
- Sensor → Parquet per session (`sessions/<session_id>.parquet`) + `sessions.csv`, columns exactly as in SCHEMA.md §2. Map vendor column names to canonical `sensor_id` values listed there; unknown sensors keep `source_name:<original>`. Split by SESSION, never by window.
- Keep a `column_map.yaml` per dataset documenting every mapping.

## Rows
### D2.1 D-Fire — search `D-Fire dataset fire smoke YOLO de Venâncio`. Expect YOLO-format txt labels; convert to COCO. Mark as primary vision pretrain/eval set.
### D2.2 FASDD — search `FASDD fire and smoke detection dataset`. Likely very large: subset first; check overlap with D-Fire (D2.9).
### D2.3 Smoke Detection IoT — search `smoke detection dataset Kaggle IoT TVOC eCO2 Raw H2 Ethanol`. Sensor columns map to canonical ids per SCHEMA §2; document that it lacks MQ-2, flame array and MLX90614 (set `relevance` accordingly).
### D2.4 NIST — search `NIST smoke alarm fire test data multi-sensor time series`, `NIST fire calorimetry database`, `NIST residential fire experiments data`. Identify any with temperature, gas concentration, smoke obscuration time series; use test-fire type as label.
### D2.5 UCI gas sensors — search `UCI gas sensor array dynamic gas mixtures`, `UCI gas sensor array drift dataset`, `MQ-2 dataset`, `MQ series sensor dataset fire`.
### D2.6 Other vision — Corsican Fire Database, BoWFire, MIVIA fire/smoke, FIgLib/HPWREN, Pyronear datasets (Hugging Face/GitHub), plus the top-5 Roboflow Universe/Kaggle "fire smoke" sets by size. For each Roboflow/Kaggle set record whether it re-packages D-Fire (hash check in D2.9).
### D2.7 Thermal/IR — FLAME, FLAME 2, FLAME 3, other RGB+thermal fire sets; thermopile-array (AMG8833, MLX90640) fire data from papers/repos. Search explicitly for `MLX90614 dataset` and record "none found" with queries if so.
### D2.8 Multimodal image+sensor — run ≥12 distinct queries (e.g. `synchronized camera and gas sensor fire dataset`, `multimodal fire dataset sensor video`, `indoor fire experiment video temperature smoke dataset`). Output `datasets/multimodal_search.md` listing each query and result. If none usable, state it plainly.
### D2.9 Dedupe + leakage
1. Compute perceptual hashes (`imagehash.phash`, 64-bit) for all processed vision images across datasets.
2. Flag pairs with Hamming distance ≤ 6 as near-duplicates. Write `datasets/leakage_report.md`: per dataset pair, count of duplicates, and the % of each dataset's TEST images that appear in another dataset's TRAIN.
3. Produce `datasets/processed/clean_test_ids.json`: a test set with cross-dataset duplicates removed. All final experiments must use this.
