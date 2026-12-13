"""ONNX output matches PyTorch within 1e-3 on 10 samples."""

import torch
from torch import nn

from fireharness.export_utils import export_onnx


class _Tiny(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(4, 2)

    def forward(self, x):
        return self.fc(x)


def test_onnx_matches_pytorch(tmp_path):
    module = _Tiny().eval()
    sample = torch.zeros(1, 4)
    report = export_onnx(module, sample, tmp_path / "tiny.onnx", opset=17)
    assert report["opset"] == 17
    assert report["n_samples"] == 10
    assert report["max_abs_diff"] <= 1e-3
    assert (tmp_path / "tiny.onnx").exists()
