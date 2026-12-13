"""Known window features for a straight line."""

import numpy as np

from fireharness.features import feature_vector


def test_line_features():
    # v = t_s, so the slope is 1 per second and the mean is 2.
    t_ms = np.array([0, 1000, 2000, 3000, 4000], dtype=np.int64)
    values = np.array([0, 1, 2, 3, 4], dtype=float)
    feats = feature_vector(t_ms, values, baseline=0.0, k_sigma=1.0)
    assert feats["mean"] == 2
    assert feats["min"] == 0
    assert feats["max"] == 4
    assert abs(feats["slope"] - 1.0) < 1e-9
    assert abs(feats["std"] - np.std(values)) < 1e-9
    assert abs(feats["rate_of_change_max"] - 1.0) < 1e-9
    # threshold = 0 + 1 * std. std of 0..4 is sqrt(2). Values above that count.
    std = float(np.std(values))
    expected = float(np.mean(values > std))
    assert feats["persistence"] == expected
