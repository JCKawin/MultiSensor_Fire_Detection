# TASK 00 — ENVIRONMENT (rows E0.1, E0.2)

## E0.1 Recon
0. In `~/fire-research/baselines/`: `git init`; the `.gitignore` already exists (keep it). Replace the "Laptop specs: FILL_ME" line in CLAUDE.md with `see env_report.md`.
1. Run every command in the table in `env_report.md`; paste real outputs into the "Value" column. If a command is missing, write `NOT INSTALLED`.
2. Install missing core tools ONLY if it needs no sudo password prompt: `uv` (official installer from astral.sh docs), `git-lfs`, `ffmpeg`, `aria2`. If sudo is required, add an entry to MANUAL_STEPS.md and continue with fallbacks (wget/curl).
3. Write 3–6 constraints into the last section of env_report.md. Examples of what to derive: "no GPU → skip fine-tuning of detectors larger than nano; use pretrained weights + short CPU fine-tune on a 2k-image subset"; "VRAM X GB → max batch size Y".
4. Set STATUS E0.1 → WORKING with evidence `env_report.md`.

## E0.2 Base env + hwbench
1. `cd harness && uv venv .venv --python 3.11` (use 3.10/3.12 if 3.11 unavailable; log in DECISIONS.md).
2. Install: numpy pandas pyarrow scikit-learn scipy matplotlib seaborn opencv-python-headless pillow imagehash psutil pyyaml tqdm pytest onnx onnxruntime huggingface_hub kaggle torch torchvision (pick the build matching env_report: CUDA wheel if NVIDIA GPU, CPU wheel otherwise, MPS on Apple silicon). Freeze: `uv pip freeze > harness/requirements.lock.txt`.
3. Create `harness/tools/hwbench.py` that: (a) times a 2048×2048 fp32 matmul in numpy with 1 thread and all threads (set via `OMP_NUM_THREADS`, run each in a subprocess), reports GFLOPS = 2·N³/time/1e9, median of 5 runs; (b) writes a 1 GB temp file then reads it back and reports MB/s; (c) prints a JSON object and also saves it to `results/hwbench.json`.
4. Run it, copy numbers into env_report.md.
5. STATUS E0.2 → WORKING with evidence `results/hwbench.json` and `harness/requirements.lock.txt`.
