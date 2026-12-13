# Rebuild the harness env on Windows. Torch is the CPU wheel.
# ROCm wheels are manylinux-only. On Linux use setup.sh.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

uv venv .venv --python 3.11
uv pip install --python .venv -e . --link-mode=copy
uv pip install --python .venv torch==2.15.0 torchvision==0.29.2 --index-url https://download.pytorch.org/whl/cpu
uv pip freeze --python .venv | .\.venv\Scripts\python.exe -c "import sys,pathlib; pathlib.Path('requirements.lock.txt').write_text(sys.stdin.read(), encoding='utf-8')"
.\.venv\Scripts\python.exe -m fireharness.device
