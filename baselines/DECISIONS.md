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

### 2026-12-14 H4 — ONNX exporter
- Options considered: legacy TorchScript exporter (`dynamo=False`); torch.export ONNX exporter (`dynamo=True`), which needs `onnxscript`.
- Chosen: `dynamo=True` with `onnxscript==0.7.2`.
- Reason: On torch 2.15.0+cpu the legacy exporter emits a deprecation warning and is the path scheduled for removal. The dynamo export of a linear layer matched PyTorch within 1e-3 on 10 samples (`tests/test_export.py`).
- Impact on results/claims: none on detection metrics. Later neural exports use this helper, so a failure still blocks that system's export rather than being hidden.

### 2026-12-14 H4 — Firmata loopback transport (planned, not built yet)
- Options considered: `socat` pty pair as written in tasks/03_systems.md; a Windows com0com pair; a localhost socket pair.
- Chosen: when S3.D1a is implemented, the host parser will be tested over a localhost socket pair.
- Reason: this machine is Windows and has no `socat`.
- Impact on results/claims: the row stays `PARTIAL(no hardware)` either way. The deviation will be repeated in that system's README_LOCAL.md.

