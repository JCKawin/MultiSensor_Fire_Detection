"""Pick the compute device for this machine.

Windows runs the CPU wheel. Linux with ROCm runs the ROCm wheel. PyTorch's
ROCm build reports the GPU through the CUDA API: ``torch.cuda.is_available()``
is true and ``torch.version.hip`` is set. The torch device type is ``cuda``
in that case, never ``rocm``.

Override with the environment variable ``FIRE_DEVICE``:

- ``auto`` (default): GPU when this torch build can see one, otherwise CPU
- ``cpu``: always CPU
- ``rocm``: GPU, and require a HIP build
- ``cuda`` or ``gpu``: GPU, HIP or NVIDIA

Install the matching wheel with ``setup.ps1`` (Windows) or ``setup.sh`` (Linux).
The verified indexes for torch 2.15.0 / torchvision 0.29.2 are:

- CPU: https://download.pytorch.org/whl/cpu
- ROCm 10.0: https://download.pytorch.org/whl/rocm10.0
  (``torch-2.15.0+rocm10.0`` cp311, ``torchvision-0.29.2+rocm10.0`` py3-none)
"""

from __future__ import annotations

import os
import platform

CPU_INDEX = "https://download.pytorch.org/whl/cpu"
ROCM_INDEX = "https://download.pytorch.org/whl/rocm10.0"
TORCH_SPEC = "torch==2.15.0"
VISION_SPEC = "torchvision==0.29.2"


def choose_backend(
    *,
    cuda_available: bool,
    hip: str | None,
    requested: str | None,
) -> tuple[str, str]:
    """Return ``(torch_device_type, backend_name)``.

    ``backend_name`` is ``cpu``, ``rocm``, or ``cuda``. ``torch_device_type``
    is only ``cpu`` or ``cuda``, because that is what ``torch.device`` accepts
    on a ROCm build.
    """
    hip_version = hip or None
    req = (requested or "auto").strip().lower()
    if req == "auto":
        if cuda_available and hip_version:
            return "cuda", "rocm"
        if cuda_available:
            return "cuda", "cuda"
        return "cpu", "cpu"
    if req == "cpu":
        return "cpu", "cpu"
    if req in {"cuda", "rocm", "gpu"}:
        if not cuda_available:
            raise RuntimeError(
                f"FIRE_DEVICE={req} but torch.cuda.is_available() is false. "
                "On Windows use setup.ps1 (CPU wheel). On Linux use setup.sh "
                "where ROCm is installed."
            )
        if req == "rocm" and not hip_version:
            raise RuntimeError(
                "FIRE_DEVICE=rocm but this PyTorch build has no torch.version.hip. "
                "Install the ROCm wheel with harness/setup.sh."
            )
        if hip_version:
            return "cuda", "rocm"
        return "cuda", "cuda"
    raise ValueError(
        f"FIRE_DEVICE must be auto, cpu, cuda, rocm, or gpu, not {requested!r}"
    )


def describe() -> dict:
    """Facts about the torch build that is imported in this process."""
    import torch

    hip = getattr(torch.version, "hip", None) or None
    cuda_ok = bool(torch.cuda.is_available())
    device_type, backend = choose_backend(
        cuda_available=cuda_ok,
        hip=hip,
        requested=os.environ.get("FIRE_DEVICE"),
    )
    gpu_name = None
    if cuda_ok:
        gpu_name = torch.cuda.get_device_name(0)
    return {
        "platform": platform.platform(),
        "system": platform.system(),
        "torch": torch.__version__,
        "backend": backend,
        "device_type": device_type,
        "hip": hip,
        "cuda": getattr(torch.version, "cuda", None),
        "gpu_name": gpu_name,
        "gpu_count": int(torch.cuda.device_count()) if cuda_ok else 0,
    }


def select_device():
    """``torch.device`` for training and inference in this process."""
    import torch

    info = describe()
    return torch.device(info["device_type"])


def hardware_label() -> str:
    """One line for metrics.json. Includes the backend so CPU and ROCm runs differ."""
    try:
        info = describe()
    except Exception as exc:  # torch missing or a broken GPU build
        return f"{platform.platform()}, torch unavailable ({exc.__class__.__name__})"
    gpu = info["gpu_name"] or "no GPU"
    extra = ""
    if info["backend"] == "rocm":
        extra = f", HIP {info['hip']}"
    elif info["backend"] == "cuda":
        extra = f", CUDA {info['cuda']}"
    return (
        f"{info['platform']}, torch {info['torch']}, "
        f"backend={info['backend']}, device={info['device_type']}, {gpu}{extra}"
    )


def torch_install_command(index_url: str) -> str:
    """pip/uv line for the wheel index. ``index_url`` is CPU_INDEX or ROCM_INDEX."""
    return (
        f"uv pip install {TORCH_SPEC} {VISION_SPEC} --index-url {index_url}"
    )


if __name__ == "__main__":
    import json

    print(json.dumps(describe(), indent=2))
    print(hardware_label())
