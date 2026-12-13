"""Device selection without a GPU. The live probe must agree with the rules."""

import os

import pytest

from fireharness.device import choose_backend, describe, select_device


def test_auto_cpu_when_nothing_is_visible():
    assert choose_backend(cuda_available=False, hip=None, requested=None) == ("cpu", "cpu")


def test_auto_rocm_uses_the_cuda_device_type():
    # PyTorch ROCm builds set hip and still call the device "cuda".
    assert choose_backend(cuda_available=True, hip="10.0.0", requested=None) == ("cuda", "rocm")


def test_auto_nvidia_when_cuda_has_no_hip():
    assert choose_backend(cuda_available=True, hip=None, requested="auto") == ("cuda", "cuda")


def test_cpu_override_wins_over_a_visible_gpu():
    assert choose_backend(cuda_available=True, hip="10.0.0", requested="cpu") == ("cpu", "cpu")


def test_rocm_request_without_a_device_fails():
    with pytest.raises(RuntimeError):
        choose_backend(cuda_available=False, hip=None, requested="rocm")


def test_rocm_request_on_an_nvidia_build_fails():
    with pytest.raises(RuntimeError):
        choose_backend(cuda_available=True, hip=None, requested="rocm")


def test_cuda_request_on_a_rocm_build_stays_labeled_rocm():
    assert choose_backend(cuda_available=True, hip="10.0.0", requested="cuda") == ("cuda", "rocm")


def test_unknown_request_fails():
    with pytest.raises(ValueError):
        choose_backend(cuda_available=False, hip=None, requested="mps")


def test_this_process_matches_the_installed_build():
    import torch

    info = describe()
    device_type, backend = choose_backend(
        cuda_available=bool(torch.cuda.is_available()),
        hip=getattr(torch.version, "hip", None) or None,
        requested=os.environ.get("FIRE_DEVICE"),
    )
    assert (info["device_type"], info["backend"]) == (device_type, backend)
    assert select_device().type == device_type
    # This checkout's Windows env is the CPU wheel. Linux ROCm is not asserted here.
    if os.name == "nt":
        assert backend == "cpu"
        assert select_device().type == "cpu"
