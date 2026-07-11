from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from alarium.core.enums import DecisionAction, Domain, MarketType, RejectionCode
from alarium.core.models import Decision, Forecast, ForecastResolution
from alarium.data.reporting import CalibrationReadRow
from alarium.reporting import calculate_calibration_report
from alarium.settlement.metrics import brier_score, log_loss

NOW = datetime(2026, 7, 11, 12, tzinfo=UTC)


def make_row(
    probability: str,
    outcome: int | None = None,
    *,
    decision_id: str = "decision-1",
    action: DecisionAction = DecisionAction.NO_BET,
    created_at: datetime = NOW,
    reasons: tuple[RejectionCode, ...] = (),
) -> CalibrationReadRow:
    forecast_id = f"forecast-{decision_id}-{probability}"
    probability_decimal = Decimal(probability)
    forecast = Forecast(
        forecast_id=forecast_id,
        contract_id="contract-1",
        outcome_id="yes",
        as_of=created_at,
        model_version="model@1",
        feature_version="features@1",
        trained_through=created_at - timedelta(days=1),
        probability_mean=probability_decimal,
        probability_lower=probability_decimal,
        probability_upper=probability_decimal,
        market_probability=Decimal("0.5"),
        uncertainty_score=Decimal("0.1"),
    )
    decision = Decision(
        decision_id=decision_id,
        snapshot_id="snapshot-1",
        forecast_id=forecast_id,
        event_id="event-1",
        contract_id="contract-1",
        outcome_id="yes",
        created_at=created_at,
        action=action,
        approved_stake=Decimal("1") if action is DecisionAction.BET else Decimal("0"),
        rejection_reasons=reasons,
    )
    resolution = (
        ForecastResolution(
            resolution_id=f"resolution-{decision_id}-{probability}",
            forecast_id=forecast_id,
            observed_outcome=outcome,
            resolved_at=created_at + timedelta(hours=1),
        )
        if outcome is not None
        else None
    )
    return CalibrationReadRow(
        decision=decision,
        forecast=forecast,
        resolution=resolution,
        domain=Domain.SPORTS,
        market_type=MarketType.BINARY,
    )


def test_empty_input_returns_empty_report() -> None:
    report = calculate_calibration_report(iter(()))

    assert (report.total_rows, report.total_decisions) == (0, 0)
    assert (report.bet_count, report.no_bet_count) == (0, 0)
    assert (report.settled_count, report.unresolved_count) == (0, 0)
    assert (report.correct_count, report.incorrect_count) == (0, 0)
    assert report.decision_coverage is None
    assert report.accuracy is report.brier_score is report.binary_log_loss is None
    assert report.mean_forecast_probability is report.observed_positive_rate is None
    assert report.expected_calibration_error is None
    assert len(report.calibration_buckets) == 10
    assert all(
        bucket.count == 0
        and bucket.mean_probability is None
        and bucket.observed_positive_rate is None
        and bucket.absolute_calibration_gap is None
        for bucket in report.calibration_buckets
    )
    assert report.rejection_reason_frequencies == ()
    assert report.accuracy_coverage_curve == ()


def test_population_action_counts_and_decision_coverage() -> None:
    rows = [
        make_row("0.8", decision_id="same", action=DecisionAction.BET),
        make_row("0.7", decision_id="same", action=DecisionAction.NO_BET),
        make_row("0.6", decision_id="hedge", action=DecisionAction.HEDGE),
        make_row("0.4", decision_id="arb", action=DecisionAction.ARBITRAGE),
    ]
    report = calculate_calibration_report(rows)

    assert report.total_rows == 4
    assert report.total_decisions == 3
    assert (report.bet_count, report.no_bet_count) == (1, 1)
    assert report.decision_coverage == Decimal("0.5")
    assert calculate_calibration_report(rows[2:]).decision_coverage is None


def test_unresolved_rows_only_affect_population_and_rejection_counts() -> None:
    rows = [
        make_row("0.8", 1, decision_id="settled"),
        make_row(
            "0.2",
            decision_id="unresolved",
            reasons=(RejectionCode.NO_QUOTE, RejectionCode.NO_QUOTE),
        ),
    ]
    report = calculate_calibration_report(rows)

    assert (report.total_rows, report.settled_count, report.unresolved_count) == (2, 1, 1)
    assert sum(bucket.count for bucket in report.calibration_buckets) == 1
    assert len(report.accuracy_coverage_curve) == 1
    assert report.rejection_reason_frequencies[0].count == 2


def test_classification_uses_inclusive_half_threshold_and_scores() -> None:
    rows = [
        make_row("0.5", 1, decision_id="half-positive"),
        make_row("0.5", 0, decision_id="half-negative"),
        make_row("0.49", 0, decision_id="below"),
    ]
    report = calculate_calibration_report(rows)
    probabilities = [0.49, 0.5, 0.5]
    outcomes = [0, 0, 1]

    assert (report.correct_count, report.incorrect_count) == (2, 1)
    assert report.accuracy == Decimal(2) / Decimal(3)
    assert report.brier_score == Decimal(str(brier_score(probabilities, outcomes)))
    assert report.binary_log_loss == Decimal(str(log_loss(probabilities, outcomes)))


def test_endpoint_probabilities_are_passed_to_scoring_utilities() -> None:
    report = calculate_calibration_report(
        [make_row("0", 0, decision_id="zero"), make_row("1", 1, decision_id="one")]
    )

    assert report.brier_score == Decimal("0.0")
    assert report.binary_log_loss == Decimal(str(log_loss([0.0, 1.0], [0, 1])))


def test_settled_means_buckets_and_expected_calibration_error() -> None:
    rows = [
        make_row("0.2", 0, decision_id="a"),
        make_row("0.4", 1, decision_id="b"),
        make_row("0.9", decision_id="unresolved"),
    ]
    report = calculate_calibration_report(rows)

    assert report.mean_forecast_probability == Decimal("0.3")
    assert report.observed_positive_rate == Decimal("0.5")
    assert report.calibration_buckets[2].absolute_calibration_gap == Decimal("0.2")
    assert report.calibration_buckets[4].absolute_calibration_gap == Decimal("0.6")
    assert report.expected_calibration_error == Decimal("0.4")


@pytest.mark.parametrize(
    ("probability", "bucket_index"),
    [("0", 0), ("0.1", 1), ("0.5", 5), ("0.9", 9), ("1", 9)],
)
def test_bucket_boundaries(probability: str, bucket_index: int) -> None:
    report = calculate_calibration_report([make_row(probability, 1)])

    assert [bucket.count for bucket in report.calibration_buckets][bucket_index] == 1
    assert sum(bucket.count for bucket in report.calibration_buckets) == 1


def test_rejection_frequencies_include_every_occurrence_and_are_sorted() -> None:
    rows = [
        make_row(
            "0.2",
            reasons=(RejectionCode.NO_QUOTE, RejectionCode.EDGE_TOO_SMALL),
        ),
        make_row("0.8", 1, decision_id="b", reasons=(RejectionCode.NO_QUOTE,)),
    ]
    frequencies = calculate_calibration_report(rows).rejection_reason_frequencies

    assert [(item.reason, item.count) for item in frequencies] == [
        (RejectionCode.EDGE_TOO_SMALL, 1),
        (RejectionCode.NO_QUOTE, 2),
    ]


def test_accuracy_coverage_ranking_ties_and_cumulative_accuracy() -> None:
    rows = [
        make_row("0.1", 0, decision_id="least-id", created_at=NOW + timedelta(hours=1)),
        make_row("0.9", 0, decision_id="b", created_at=NOW),
        make_row("0.9", 1, decision_id="a", created_at=NOW),
        make_row("0.6", 1, decision_id="near", created_at=NOW - timedelta(hours=1)),
    ]
    curve = calculate_calibration_report(rows).accuracy_coverage_curve

    assert [point.sample_count for point in curve] == [1, 2, 3, 4]
    assert [point.accuracy for point in curve] == [
        Decimal("1"),
        Decimal("0.5"),
        Decimal(2) / Decimal(3),
        Decimal("0.75"),
    ]
    assert curve[-1].coverage == Decimal("1")


def test_input_order_does_not_affect_report_or_mutate_models() -> None:
    rows = [
        make_row("0.8", 1, decision_id="a"),
        make_row("0.3", 0, decision_id="b"),
        make_row("0.6", decision_id="c"),
    ]
    original_rows = list(rows)
    original_dumps = [row.model_dump() for row in rows]

    assert calculate_calibration_report(rows) == calculate_calibration_report(reversed(rows))
    assert rows == original_rows
    assert [row.model_dump() for row in rows] == original_dumps
