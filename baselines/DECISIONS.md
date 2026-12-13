# DECISIONS LOG

Agent: append an entry whenever you choose between options, deviate from a paper, or skip something. Format:

```
### <date> <ID> — <title>
- Options considered:
- Chosen:
- Reason:
- Impact on results/claims:
```

### 2026-12-14 E0 — harness Python and compute device
- Options considered: root project Python 3.14; harness Python 3.11; PyTorch CUDA wheel; PyTorch CPU wheel; ONNX Runtime DirectML in place of the CPU build.
- Chosen: Python 3.11 venv at `baselines/harness/.venv`. CPU PyTorch from the official CPU index. `onnxruntime` CPU build kept. DirectML not installed.
- Reason: 3.11 is installed and matches tasks/00_environment.md. The GPU is an AMD Radeon RX 7600S, and `nvidia-smi` is absent, so a CUDA wheel cannot run. DirectML replaces the `onnxruntime` package the threads=1/4 benchmark needs.
- Impact on results/claims: detector fine-tunes that exceed 2 h are deferred in TODO_LONG_RUNS.md. Latency tables are CPU thread counts on this laptop. They are not Pi 5 numbers and not GPU numbers. `energy_j` is null because Windows has no Intel RAPL.

### 2026-12-14 E0 — dataset disk location
- Options considered: download archives onto E: next to the repo; download onto D:.
- Chosen: large archives go to `D:\fire-research-data\` and are junctioned into `baselines/datasets/raw/<name>` when a dataset is fetched.
- Reason: E: has about 148 GB free on a 1 TB volume, which is under the protocol's 15% floor (about 154 GB). D: has about 248 GB free.
- Impact on results/claims: none on metrics. Full FASDD / FLAME / Roboflow dumps are not downloaded onto E:.

### 2026-12-14 H4 — literature does not gate Tier A code
- Options considered: follow STATUS.md order and finish L1.1–L1.8 before the harness; write the harness and Tier A first, with literature in parallel.
- Chosen: implement the harness and the systems before the literature sweep. The report's gap section still waits on L1.8.
- Reason: the approved plan is to implement baselines and existing architectures. Tier A rule systems and the harness contract do not need the reading table. Paper numbers are still entered only after the page is opened.
- Impact on results/claims: no metric is cited from an unverified paper. STATUS.md rows L1.* stay TODO until that pass is done.

### 2026-12-14 E0 — CPU on Windows, ROCm on Linux
- Options considered: one torch pin for both machines; DirectML on the Windows RX 7600S; a ROCm wheel on Windows; separate install indexes with one runtime device helper.
- Chosen: `setup.ps1` installs torch 2.15.0 / torchvision 0.29.2 from `https://download.pytorch.org/whl/cpu`. `setup.sh` installs the same versions from `https://download.pytorch.org/whl/rocm10.0` when `rocminfo` or `/opt/rocm` is present, and the CPU index otherwise. `FIRE_TORCH_INDEX` overrides the index. `fireharness.device.select_device()` picks the GPU when `torch.cuda.is_available()` is true. On a ROCm build that device type is still `cuda`, and the backend label is `rocm` because `torch.version.hip` is set. `FIRE_DEVICE=cpu` forces CPU. Torch is not a pyproject dependency, so a later `uv pip install -e .` does not replace the wheel.
- Reason: Official ROCm 10.0 wheels exist for this torch version (`torch-2.15.0+rocm10.0` cp311 and `torchvision-0.29.2+rocm10.0` py3-none, index opened 2026-12-14). PyTorch documents that the ROCm build reuses the CUDA API. Windows has no matching ROCm wheel. The host kernel driver still has to work with the ROCm 10.0 userspace the wheel installs.
- Impact on results/claims: every metrics line includes the backend from `hardware_label()`. A Windows number is CPU. A Linux number is ROCm only when the probe says so. The ONNX 1e-3 check stays on the CPU execution provider on both machines. GPU matmul in hwbench is recorded separately and is skipped on the CPU build.

### 2026-12-14 H4 — ONNX exporter
- Options considered: legacy TorchScript exporter (`dynamo=False`); torch.export ONNX exporter (`dynamo=True`), which needs `onnxscript`.
- Chosen: `dynamo=True` with `onnxscript==0.7.2`.
- Reason: On torch 2.15.0+cpu the legacy exporter emits a deprecation warning and is the path scheduled for removal. The dynamo export of a linear layer matched PyTorch within 1e-3 on 10 samples (`tests/test_export.py`).
- Impact on results/claims: none on detection metrics. Later neural exports use this helper, so a failure still blocks that system's export rather than being hidden.

### 2026-12-14 D2.3 — smoke IoT data license
- Options considered: treat the repo MIT grant as covering `data/final.csv`; treat the grant as software-only and stop at a 100-row peek; skip the file.
- Chosen: `LICENSE_UNCLEAR`. The full CSV stays at `D:\fire-research-data\smoke_iot\final.csv` for the checksum and the checks. Only the first 100 data rows were written to `datasets/processed/smoke_iot/`.
- Reason: The opened `LICENSE` and the Hackster © MIT badge point at the MIT license. The grant text says "this software and associated documentation files". No separate data license was on the repo or on the opened Kaggle page (license name "Other (specified in description)", empty URL). `tasks/02_datasets.md` says an unclear license stops at a 100-sample peek.
- Impact on results/claims: this file is not a training corpus and not a held-out metric. The peek is the first 100 rows of session `smoke_iot_s0001`, which the frozen session split assigns to test, and those rows are all label 0. A later confirmation that the CSV itself is under MIT can convert the rest without a new download. The session split recorded in `datasets/smoke_iot_checks.md` stays as written.

### 2026-12-14 D2.4 — NIST obscuration unit
- Options considered: convert `%/ft` to `%/m` and store `smoke_obsc_pct_per_m`; keep the file's unit under `src:Obsc_pct_per_ft`.
- Chosen: `src:Obsc_pct_per_ft`, unit `pct_per_ft`, for both the plain and the `smoothed` headers.
- Reason: the opened data page computes obscuration from a 5.00 ft path and reports `%/ft`. The canonical id is per meter. A conversion would be a derived series.
- Impact on results/claims: later code must not read this channel as `smoke_obsc_pct_per_m`.

### 2026-12-14 D2.4 — NIST session labels
- Options considered: mark every row of a foam file as a fire; mark cooking rows as fires because they sit in a smoke-alarm experiment; leave every sample unlabeled and set `is_negative` from the workbook scenario name.
- Chosen: `label_event=-1` on every row, `label_severity` null, `t_onset_ms` empty. Foam sessions `is_negative=0`. Broiling, frying, stir-frying, and toasting sessions `is_negative=1`.
- Reason: the TSV has no per-sample fire bit and no ignition column. The summary workbook header, opened this session, names flaming polyurethane foam, smoldering polyurethane foam, and four cooking activities. The data page also calls `FFoamG1T1` a flaming polyurethane foam experiment. Alarm times in that workbook were not copied into `t_alarm_ref_ms`.
- Impact on results/claims: session type is usable. A per-sample alarm metric is not. Repeats of one setup were not grouped, so the same scenario can appear in train and test. The frozen split is `datasets/nist_tn1947/session_index.csv`.

### 2026-12-14 D2.3 — unknown sensor id prefix
- Options considered: `source_name:<original>` as written in `tasks/02_datasets.md`; `src:<original>` as written in `harness/SCHEMA.md` section 2.
- Chosen: `src:NC0.5`, `src:NC1.0`, `src:NC2.5`, and `src:CNT`.
- Reason: SCHEMA.md is the binding contract and says not to edit it.
- Impact on results/claims: loaders and later sensor models must look up those `src:` ids. CNT is the sample counter, not an environmental channel.

### 2026-12-14 D2.5 — UCI 224 and 322 license text
- Options considered: treat the CC BY 4.0 badge as the only license and download both zips; treat the donor sentence as the only license and skip them; record both sentences and do not download.
- Chosen: do not download dataset 224 or dataset 322. Catalog status for the D2.5 lead is `LICENSE_UNCLEAR`.
- Reason: each opened page says the data can be used exclusively for research and that commercial purposes are fully excluded, and the same page says CC BY 4.0 allows sharing and adaptation for any purpose with credit. The CC BY deed was opened and says the deed is not the license. The legal-code page was not fetched. A CC BY badge was not treated as cancelling the donor sentence.
- Impact on results/claims: no drift features and no dynamic-mixture conductivity series are in `datasets/processed/`. The 351.9 MB mixtures zip was not fetched.

### 2026-12-14 D2.5 — UCI 1081 left as a zip
- Options considered: convert the 90 wide rows into sessions by inventing a 1 Hz clock from the page text; leave the zip unconverted.
- Chosen: count `gsalc.csv` and do not write parquet.
- Reason: the file has no time column. It is 90 lines of a gas label, a concentration, and 9000 response points. The page's 1 Hz stage description is not a column. The gases are not a fire test, and the sensors are not MQ-2.
- Impact on results/claims: UCI 1081 is a checksummed archive only. It is not a training or eval session.

### 2026-12-14 D2.5 — SB112 session labels and split
- Options considered: mark every 2022-03-11 sample as a fire; merge the five workbooks by timestamp into one session per day; keep one session per sheet and leave samples unlabeled.
- Chosen: `label_event=-1` and `label_severity` null on every row. Sheets dated 2022-03-11 have `is_negative=0`. The other three dates have `is_negative=1`. Split is by sheet, seed 42, and is frozen in `datasets/sb112/session_index.csv`.
- Reason: the Zenodo description says 08/03 through 10/03/2022 had no physical trigger and that 11/03/2022 did, and it does not give a timestamp for the trigger. Cell dates are March, not August. The workbooks are separate files, so each sheet is a session. The sensor rule splits by session.
- Impact on results/claims: day-level scenario is usable. A per-sample alarm metric is not. The trigger day is spread across train, val, and test because same-day sheets were not grouped. The first smoke value on 2022-03-11 is not treated as proof of the paper burn.

### 2026-12-14 D2.6 — Pyronear split and FIgLib labels
- Options considered: reshuffle Pyro-SDIS into a new 70/15/15 split; download only the official val shard and keep it; map a negative FIgLib filename offset to "no smoke".
- Chosen: convert the official val shard only. Leave FIgLib as an index of filename offsets with no class.
- Reason: the dataset card already defines train and val. The train shards were not downloaded. The FIgLib page defines the number in the file name as seconds from visible plume appearance and does not say every earlier frame is smoke-free.
- Impact on results/claims: Pyro-SDIS val can be used as a smoke-box eval set. It is not a fire-box set. FIgLib images are stored and are not a labeled training set.

### 2026-12-14 D2.6 — BoWFire zip not kept
- Options considered: finish the 291,275,697-byte download and peek 100 images; stop because the repository has no license file.
- Chosen: stop the transfer, delete the partial file, status `LICENSE_UNCLEAR`.
- Reason: master contains only a 65-byte README pointing at the downloads URL. The downloads API does not state a license. The transfer was about 120 KB/s.
- Impact on results/claims: BoWFire is not in `datasets/processed/`.

### 2026-12-14 D2.7 — FLAME archives left for a human
- Options considered: download FLAME 2's 8.3 GB or 126.45 GB frame zips; download only the 543-byte label file; stop at the login sentence.
- Chosen: `NEEDS_HUMAN`. No FLAME file was saved.
- Reason: each opened DataPort page says the files need a logged-in user. The useful labeled archives are hundreds of MB to tens of GB. FLAME 3's zip buttons do not print a size.
- Impact on results/claims: no FLAME pixels are in `datasets/processed/`.

### 2026-12-14 D2.7 — FCDNet split and class id
- Options considered: reshuffle the 3078 images 70/15/15; keep the bundled COCO file, which uses category id 0 and 306 images; map YOLO class 0 to COCO fire=1 and keep train/valid/test.
- Chosen: keep the official directories. Write COCO with fire=1 and an unused smoke=2.
- Reason: the folders already define the split. `annotations/instances_images.json` matches the valid folder (306 images, 320 boxes, max abs bbox difference 2e-5) and uses category id 0. SCHEMA categories are fire=1 and smoke=2. datasets/README.txt names the annotated class Fire.
- Impact on results/claims: the test set is the official 96 images. The README says augmentation made 3 versions of each source image, so near-duplicates stay inside this split. These frames are not an MLX90614 series.

### 2026-12-14 D2.8 — multimodal archives not started
- Options considered: download the Figshare MmodalFire item; download MultimodalGas; clone FireSentry; stop after the search log.
- Chosen: stop. MmodalFire is `NEEDS_HUMAN`. MultimodalGas and FireSentry are `SKIPPED`.
- Reason: a direct HEAD of the Figshare host returned HTTP 202 with `x-amzn-waf-action: challenge`, so the zip size was not read from a page body. The fetched Mendeley HTML states perfume and smoke classes and does not state a byte size. The FireSentry GitHub license field is null, and the set is an outdoor UAV forecast bundle.
- Impact on results/claims: no new multimodal files are in `datasets/processed/`. A later join of MmodalFire video and CSVs is not a label-only proxy if the files share the capture the article describes. That sharing is not verified until the CSVs are read.

### 2026-12-14 D2.9 — FCDNet test near-duplicates left in place
- Options considered: drop the 65 official FCDNet test images whose 64-bit phash is within Hamming 6 of an FCDNet train image; keep the official 96.
- Chosen: keep the official 96. `clean_test_ids.json` stays `INCOMPLETE`.
- Reason: D2.7 froze the official directories. The dataset README says augmentation made 3 versions of each source image. Cross-dataset hits at Hamming ≤ 6 were 0 on the pixels that exist. D-Fire and FASDD pixels are still absent.
- Impact on results/claims: an FCDNet test metric is not a clean held-out score. The JSON is not the final clean test set.

### 2026-12-14 S3.A1a — Chen 2004 rules not copied from memory
- Options considered: implement the commonly cited RGB/HSI inequalities without the PDF; stop until the PDF is on disk.
- Chosen: `NEEDS_HUMAN`. No threshold was written.
- Reason: IEEE Xplore shows "Sign In or Purchase" for DOI 10.1109/ICIP.2004.1421401. The abstract does not contain the rule equations. Secondary papers were not used as a substitute.
- Impact on results/claims: there is no color-rule score yet.

### 2026-12-14 H4 — Firmata loopback transport (planned, not built yet)
- Options considered: `socat` pty pair as written in tasks/03_systems.md; a Windows com0com pair; a localhost socket pair.
- Chosen: when S3.D1a is implemented, the host parser will be tested over a localhost socket pair.
- Reason: this machine is Windows and has no `socat`.
- Impact on results/claims: the row stays `PARTIAL(no hardware)` either way. The deviation will be repeated in that system's README_LOCAL.md.

