import pytest

from alarium.settlement.metrics import brier_score, log_loss


def test_brier_score() -> None:
    assert brier_score([0.8, 0.3], [1, 0]) == pytest.approx(0.065)


def test_log_loss_rewards_correct_confidence() -> None:
    assert log_loss([0.9], [1]) < log_loss([0.6], [1])


def test_metrics_reject_mismatched_lengths() -> None:
    with pytest.raises(ValueError):
        brier_score([0.5], [1, 0])
