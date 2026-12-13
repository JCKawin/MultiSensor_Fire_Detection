"""Hand-computed cases for the metric formulas."""

import math

import numpy as np

from fireharness.metrics import (
    classification_scores,
    count_alarm_events,
    false_alarms_per_hour,
    localization_error_deg,
    ranking_scores,
    severity_scores,
    summarize_time_to_detect,
    time_to_detect_ms,
    vision_duty_cycle,
)


def test_f1_known_counts():
    # Positives: tp=1, fp=0, fn=1 -> precision 1, recall 0.5, F1 = 2/3.
    # Class 0: tp=2, fp=1, fn=0 -> precision 2/3, recall 1, F1 = 0.8.
    # Macro-F1 = (2/3 + 0.8) / 2.
    scores = classification_scores([1, 1, 0, 0], [1, 0, 0, 0])
    assert scores["precision"] == 1.0
    assert scores["recall"] == 0.5
    assert scores["f1"] == 2 / 3
    assert scores["macro_f1"] == ((2 / 3) + 0.8) / 2


def test_time_to_detect_ignores_pre_onset_and_reports_misses():
    # Alarm at 500 ms is before onset. It must not become a 0 ms detection.
    delay = time_to_detect_ms(1000, [(500, True), (1500, True)])
    assert delay == 500
    missed = time_to_detect_ms(1000, [(500, True)])
    assert math.isinf(missed)
    never = time_to_detect_ms(1000, [(1000, False), (2000, False)])
    assert math.isinf(never)
    at_onset = time_to_detect_ms(1000, [(1000, True)])
    assert at_onset == 0
    summary = summarize_time_to_detect([delay, missed])
    assert summary["median_ms"] == 500
    assert summary["miss_rate"] == 0.5
    assert summary["n_detected"] == 1


def test_false_alarms_persistent_counts_once_and_refractory_is_10s():
    # One hour, alarm stays true: one episode.
    persistent = [(0, True), (1_800_000, True), (3_600_000, True)]
    assert count_alarm_events(persistent) == 1
    # Quiet from t=1000 to t=11000 is exactly 10 s, so the second edge counts.
    separated = [(0, True), (1000, False), (11_000, False), (11_001, True)]
    assert count_alarm_events(separated) == 2
    # Quiet of 5 s is inside the refractory window.
    close = [(0, True), (1000, False), (6000, True)]
    assert count_alarm_events(close) == 1
    rate = false_alarms_per_hour(
        [
            {"duration_s": 3600, "alarms": persistent},
            {"duration_s": 3600, "alarms": [(0, False), (3_600_000, False)]},
        ]
    )
    assert rate == 0.5


def test_duty_cycle():
    assert vision_duty_cycle(4, 10) == 0.4
    assert vision_duty_cycle(0, 0) == 0.0


def test_ranking_perfect_and_single_class():
    scores = ranking_scores([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9])
    assert scores["roc_auc"] == 1.0
    assert scores["pr_auc"] == 1.0
    empty = ranking_scores([1, 1, 1], [0.2, 0.4, 0.6])
    assert empty["roc_auc"] is None
    assert empty["pr_auc"] is None


def test_localization_and_severity_skip_missing_labels():
    loc = localization_error_deg(
        [
            {"pan_pred": 10, "pan_true": 0, "tilt_pred": None, "tilt_true": None},
            {"pan_pred": 0, "pan_true": 0, "tilt_pred": 3, "tilt_true": 1},
        ]
    )
    assert loc["pan_median"] == 5
    assert loc["pan_p95"] == np.percentile([10, 0], 95)
    assert loc["tilt_median"] == 2
    assert loc["n_tilt"] == 1
    none = localization_error_deg([{"pan_pred": 1, "pan_true": None}])
    assert none["pan_median"] is None
    sev = severity_scores([0, 1, None], [0, 2, 9])
    assert sev["n"] == 2
    assert sev["severity_accuracy"] == 0.5
    assert sev["severity_mae"] == 0.5
    skipped = severity_scores([None, None], [1, 1])
    assert skipped["severity_accuracy"] is None
    assert skipped["n"] == 0
