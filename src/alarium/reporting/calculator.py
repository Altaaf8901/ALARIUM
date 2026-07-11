from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from decimal import Decimal

from alarium.core.enums import DecisionAction
from alarium.data.reporting import CalibrationReadRow
from alarium.reporting.calibration import (
    AccuracyCoveragePoint,
    CalibrationBucket,
    CalibrationReport,
    RejectionReasonFrequency,
)
from alarium.settlement.metrics import brier_score, log_loss

_HALF = Decimal("0.5")
_TEN = Decimal("10")


def _is_correct(row: CalibrationReadRow) -> bool:
    assert row.resolution is not None
    prediction = 1 if row.forecast.probability_mean >= _HALF else 0
    return prediction == row.resolution.observed_outcome


def _settled_sort_key(row: CalibrationReadRow) -> tuple[object, ...]:
    assert row.resolution is not None
    return (
        row.decision.created_at,
        row.decision.decision_id,
        row.forecast.forecast_id,
        row.forecast.probability_mean,
        row.resolution.observed_outcome,
    )


def _calibration_buckets(rows: tuple[CalibrationReadRow, ...]) -> tuple[CalibrationBucket, ...]:
    grouped: list[list[CalibrationReadRow]] = [[] for _ in range(10)]
    for row in rows:
        probability = row.forecast.probability_mean
        bucket_index = min(int(probability * _TEN), 9)
        grouped[bucket_index].append(row)

    buckets: list[CalibrationBucket] = []
    for index, bucket_rows in enumerate(grouped):
        count = len(bucket_rows)
        if count:
            divisor = Decimal(count)
            mean_probability = (
                sum((row.forecast.probability_mean for row in bucket_rows), Decimal("0")) / divisor
            )
            observed_positive_rate = (
                sum(
                    (
                        Decimal(row.resolution.observed_outcome)
                        for row in bucket_rows
                        if row.resolution
                    ),
                    Decimal("0"),
                )
                / divisor
            )
            gap = abs(mean_probability - observed_positive_rate)
        else:
            mean_probability = None
            observed_positive_rate = None
            gap = None
        buckets.append(
            CalibrationBucket(
                bucket_index=index,
                lower_bound=Decimal(index) / _TEN,
                upper_bound=Decimal(index + 1) / _TEN,
                includes_upper_bound=index == 9,
                count=count,
                mean_probability=mean_probability,
                observed_positive_rate=observed_positive_rate,
                absolute_calibration_gap=gap,
            )
        )
    return tuple(buckets)


def _accuracy_coverage_curve(
    rows: tuple[CalibrationReadRow, ...],
) -> tuple[AccuracyCoveragePoint, ...]:
    ranked = sorted(
        rows,
        key=lambda row: (
            -abs(row.forecast.probability_mean - _HALF),
            row.decision.created_at,
            row.decision.decision_id,
            row.forecast.forecast_id,
            row.forecast.probability_mean,
        ),
    )
    total = Decimal(len(ranked))
    correct = 0
    points: list[AccuracyCoveragePoint] = []
    for sample_count, row in enumerate(ranked, start=1):
        correct += _is_correct(row)
        points.append(
            AccuracyCoveragePoint(
                sample_count=sample_count,
                coverage=Decimal(sample_count) / total,
                accuracy=Decimal(correct) / Decimal(sample_count),
            )
        )
    return tuple(points)


def calculate_calibration_report(rows: Iterable[CalibrationReadRow]) -> CalibrationReport:
    """Calculate a deterministic calibration report without mutating the supplied rows."""
    materialized = tuple(rows)
    settled = tuple(sorted((row for row in materialized if row.resolution), key=_settled_sort_key))
    settled_count = len(settled)
    bet_count = sum(row.decision.action is DecisionAction.BET for row in materialized)
    no_bet_count = sum(row.decision.action is DecisionAction.NO_BET for row in materialized)
    classified_count = bet_count + no_bet_count
    correct_count = sum(_is_correct(row) for row in settled)
    buckets = _calibration_buckets(settled)
    reason_counts = Counter(
        reason for row in materialized for reason in row.decision.rejection_reasons
    )

    if settled_count:
        divisor = Decimal(settled_count)
        probabilities = [float(row.forecast.probability_mean) for row in settled]
        outcomes = [row.resolution.observed_outcome for row in settled if row.resolution]
        mean_probability = (
            sum((row.forecast.probability_mean for row in settled), Decimal("0")) / divisor
        )
        observed_rate = sum((Decimal(outcome) for outcome in outcomes), Decimal("0")) / divisor
        expected_calibration_error = sum(
            (
                Decimal(bucket.count) / divisor * bucket.absolute_calibration_gap
                for bucket in buckets
                if bucket.absolute_calibration_gap is not None
            ),
            Decimal("0"),
        )
        accuracy = Decimal(correct_count) / divisor
        brier = Decimal(str(brier_score(probabilities, outcomes)))
        binary_log_loss = Decimal(str(log_loss(probabilities, outcomes)))
    else:
        mean_probability = None
        observed_rate = None
        expected_calibration_error = None
        accuracy = None
        brier = None
        binary_log_loss = None

    return CalibrationReport(
        total_rows=len(materialized),
        total_decisions=len({row.decision.decision_id for row in materialized}),
        bet_count=bet_count,
        no_bet_count=no_bet_count,
        decision_coverage=(
            Decimal(bet_count) / Decimal(classified_count) if classified_count else None
        ),
        settled_count=settled_count,
        unresolved_count=len(materialized) - settled_count,
        correct_count=correct_count,
        incorrect_count=settled_count - correct_count,
        accuracy=accuracy,
        brier_score=brier,
        binary_log_loss=binary_log_loss,
        mean_forecast_probability=mean_probability,
        observed_positive_rate=observed_rate,
        expected_calibration_error=expected_calibration_error,
        calibration_buckets=buckets,
        rejection_reason_frequencies=tuple(
            RejectionReasonFrequency(reason=reason, count=count)
            for reason, count in sorted(reason_counts.items(), key=lambda item: item[0].value)
        ),
        accuracy_coverage_curve=_accuracy_coverage_curve(settled),
    )
