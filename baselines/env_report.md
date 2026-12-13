# ENV REPORT (agent fills every field with command output; no guesses)

Commands below are the Windows equivalents of the Linux commands in tasks/00_environment.md. `uname`, `lscpu`, and `free` are not on this machine. That substitution is recorded in DECISIONS.md (2026-12-14 E0).

| Field | Value | Command used |
|---|---|---|
| OS / kernel | Microsoft Windows 11 Home Single Language, Version 10.0.26300, Build 26300, 64-bit | `Get-CimInstance Win32_OperatingSystem` |
| CPU model / cores / threads | AMD Ryzen 7 7435HS, 8 cores, 16 logical processors, MaxClockSpeed 3100 MHz | `Get-CimInstance Win32_Processor` |
| RAM total / free | 31.74 GB total, 15.77 GB free at measurement time | `Win32_OperatingSystem TotalVisibleMemorySize / FreePhysicalMemory` |
| GPU / VRAM / driver | AMD Radeon RX 7600S, AdapterRAM 4293918720 bytes (about 4.0 GB as reported by Windows), driver 32.0.32015.12012. No NVIDIA device. | `Get-CimInstance Win32_VideoController`; `nvidia-smi` → command not found |
| CUDA / cuDNN / ROCm / Metal | No CUDA toolkit on PATH (`nvcc` not used; `nvidia-smi` missing). Harness torch is `2.15.0+cpu`, `torch.cuda.is_available()` is false. See `harness/requirements.lock.txt` after E0.2. | `python -c "import torch; print(torch.__version__, torch.cuda.is_available())"` inside `harness/.venv` |
| Free disk at the repo volume | C: 93.4 GB free (382.4 used). D: 248.0 GB free (264.0 used). E: 148.0 GB free (876.0 used). Repo is on E:. 15% of E: is about 154 GB, so E: is already under the protocol floor. | `Get-PSDrive -PSProvider FileSystem` |
| Python versions available | Default `python` is 3.14.3 (`pythoncore-3.14-64`). Also installed: Python 3.11.64-bit at `C:\Users\Asus\AppData\Local\Python\pythoncore-3.11-64\python.exe`. `uv` also has CPython 3.14.3. Harness venv uses 3.11.9. | `py -0p`; `uv venv --python 3.11` |
| Docker | Docker version 29.9.3, build 5457199 | `docker --version` |
| uv / conda | uv 0.11.3 (45da18ac3 2026-04-01). conda: NOT INSTALLED | `uv --version`; `conda --version` |
| git / git-lfs / ffmpeg / aria2c | git version 2.55.0.windows.5. git-lfs/3.7.1. ffmpeg: NOT INSTALLED. aria2c: NOT INSTALLED | `git --version`; `git lfs version`; `ffmpeg -version`; `aria2c --version` |
| Network reachability (HF, GitHub, Kaggle, arXiv, Zenodo) | HEAD https://huggingface.co 200. HEAD https://github.com 200. HEAD https://www.kaggle.com 404 (HEAD is not a reliable probe for this host; do not treat the site as down without a GET). HEAD https://arxiv.org 200. HEAD https://zenodo.org 200. | `Invoke-WebRequest -Method Head` |

## hwbench results (from harness/tools/hwbench.py)

Filled after `python tools/hwbench.py` writes `results/hwbench.json`.

| Metric | Value |
|---|---|
| fp32 matmul GFLOPS (1 thread / all threads) | 128.16 GFLOPS at 1 thread (median 0.134 s); 564.33 GFLOPS at 16 threads (median 0.030 s). N=2048, 5 runs, formula `2*N**3/time/1e9`. GPU matmul skipped: CPU build. |
| Sequential disk read MB/s | Read 3252 MB/s, write 1157 MB/s, on a 1 GB temp file. |

## Constraints that affect plan (agent writes 3–6 bullets)

- This Windows checkout uses the CPU wheel (`setup.ps1`). Linux with ROCm uses `setup.sh`, which installs torch 2.15.0 from the ROCm 10.0 index. Model code calls `fireharness.device.select_device()`. That is CPU here. On the ROCm build it is the GPU, reported by PyTorch as device type `cuda` with backend `rocm`. `FIRE_DEVICE=cpu` forces CPU on either OS.
- ONNX Runtime stays the CPU build. DirectML was not installed because it replaces that package. GPU timing is not reported.
- `energy_j` is null. Windows has no Intel RAPL sysfs. The note in every metrics file is `N/A (no RAPL on Windows)`.
- E: is under the 15% free-disk floor (148 GB free, floor about 154 GB). Large dataset archives go to `D:\fire-research-data\` (248 GB free). Do not download full FASDD, FLAME, or Roboflow dumps onto E:.
- ffmpeg and aria2c are not installed. Dataset downloads use `curl` / Python until those tools exist. Manual install steps are in `MANUAL_STEPS.md`.
- The harness is Python 3.11. The empty root project pins 3.14 and is not the baseline environment. Pi 5 numbers are not measured here; `harness/pi_bench/` is written for later.
