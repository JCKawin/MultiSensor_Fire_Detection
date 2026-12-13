"""ONNX export check. A neural model is exported only when this passes.

The check is the max absolute difference between PyTorch and ONNX Runtime
on 10 samples. The allowed difference is 1e-3.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

ATOL = 1e-3
N_CHECK = 10


def max_abs_diff(reference: np.ndarray, other: np.ndarray) -> float:
    """Max |reference - other| over all elements."""
    ref = np.asarray(reference, dtype=np.float64)
    got = np.asarray(other, dtype=np.float64)
    if ref.shape != got.shape:
        raise ValueError(f"shape mismatch {ref.shape} vs {got.shape}")
    return float(np.max(np.abs(ref - got)))


def export_onnx(module, sample, path: str | Path, opset: int = 17) -> dict:
    """Export ``module`` and compare ORT against PyTorch on ``N_CHECK`` copies.

    ``sample`` is one input tensor. The check repeats it with small noise
    so the comparison is not a single lucky vector. Returns the opset and
    the max absolute difference. Raises if the difference exceeds 1e-3.
    """
    import torch

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # The numeric check is against ONNX Runtime's CPU provider, on both
    # Windows and Linux. A module left on a ROCm device would disagree with
    # that session, so the comparison always runs on CPU.
    module = module.cpu().eval()
    sample = sample.detach().cpu()
    torch.onnx.export(
        module,
        sample,
        str(path),
        opset_version=opset,
        input_names=["input"],
        output_names=["output"],
        dynamo=True,
    )
    import onnxruntime as ort

    session = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    input_name = session.get_inputs()[0].name
    worst = 0.0
    rng = np.random.default_rng(0)
    with torch.no_grad():
        for i in range(N_CHECK):
            noise = torch.from_numpy(
                rng.normal(0.0, 0.01, size=tuple(sample.shape)).astype(np.float32)
            )
            batch = sample + noise if i else sample
            reference = module(batch).detach().cpu().numpy()
            got = session.run(None, {input_name: batch.numpy()})[0]
            worst = max(worst, max_abs_diff(reference, got))
    if worst > ATOL:
        raise AssertionError(f"ONNX max abs diff {worst} exceeds {ATOL}")
    return {"opset": opset, "max_abs_diff": worst, "path": str(path), "n_samples": N_CHECK}
