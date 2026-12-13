#!/usr/bin/env bash
# Rebuild the harness env on Linux.
# ROCm present (rocminfo or /opt/rocm): torch 2.15.0+rocm10.0.
# Otherwise: the CPU wheel, same as Windows.
# Override the index with FIRE_TORCH_INDEX.
set -euo pipefail
cd "$(dirname "$0")"

uv venv .venv --python 3.11
uv pip install --python .venv -e .

INDEX="${FIRE_TORCH_INDEX:-}"
if [[ -z "$INDEX" ]]; then
  if command -v rocminfo >/dev/null 2>&1 || [[ -d /opt/rocm ]]; then
    INDEX="https://download.pytorch.org/whl/rocm10.0"
    echo "ROCm detected. Installing torch==2.15.0 torchvision==0.29.2 from ${INDEX}"
    if [[ -f /opt/rocm/.info/version ]]; then
      echo "Host ROCm version: $(head -n 1 /opt/rocm/.info/version)"
      echo "The wheel brings the ROCm 10.0 userspace. The kernel driver still has to match."
    fi
  else
    INDEX="https://download.pytorch.org/whl/cpu"
    echo "No ROCm found. Installing the CPU wheel."
  fi
fi

uv pip install --python .venv torch==2.15.0 torchvision==0.29.2 --index-url "$INDEX"
uv pip freeze --python .venv > requirements.lock.txt
.venv/bin/python -m fireharness.device
