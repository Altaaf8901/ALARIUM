from decimal import Decimal

import pytest
from pydantic import ValidationError

from alarium.core.enums import RejectionCode
from alarium.reporting import (
    AccuracyCoveragePoint,
    CalibrationBucket,
    CalibrationReport,
    RejectionReasonFrequency,
)


def make_buckets() -> tuple[CalibrationBucket, ...]:
    return tuple(
        CalibrationBucket(
            bucket_index=index,
            lower_bound=Decimal(index) / Decimal("10"),
            upper_bound=Decimal(index + 1) / Decimal("10"),
            includes_upper_bound=index == 9,
            count=0,
            mean_probability=None,
            observed_positive_rate=None,
            absolute_calibration_gap=None,
        )
        for index in range(10)
    )


def make_report(**updates: object) -> CalibrationReport:
    values: dict[str, object] = {
        "total_rows": 4,
        "total_decisions": 4,
        "bet_count": 3,
        "no_bet_count": 1,
        "decision_coverage": Decimal("0.75"),
        "settled_count": 3,
        "unresolved_count": 1,
        "correct_count": 2,
        "incorrect_count": 1,
        "accuracy": Decimal("0.666666"),
        "brier_score": Decimal("0.18"),
        "binary_log_loss": Decimal("0.55"),
        "mean_forecast_probability": Decimal("0.62"),
        "observed_positive_rate": Decimal("0.50"),
        "expected_calibration_error": Decimal("0.12"),
        "calibration_buckets": make_buckets(),
        "rejection_reason_frequencies": (
            RejectionReasonFrequency(reason=RejectionCode.EDGE_TOO_SMALL, count=1),
        ),
        "accuracy_coverage_curve": (
            AccuracyCoveragePoint(
                sample_count=3,
                coverage=Decimal("0.75"),
                accuracy=Decimal("0.666666"),
            ),
        ),
    }
    values.update(updates)
    return CalibrationReport.model_validate(values)


def test_constructs_valid_contracts() -> None:
    bucket = CalibrationBucket(
        bucket_index=0,
        lower_bound=Decimal("0.0"),
        upper_bound=Decimal("0.1"),
        includes_upper_bound=False,
        count=2,
        mean_probability=Decimal("0.04"),
        observed_positive_rate=Decimal("0.5"),
        absolute_calibration_gap=Decimal("0.46"),
    )
    frequency = RejectionReasonFrequency(reason=RejectionCode.HIGH_UNCERTAINTY, count=2)
    point = AccuracyCoveragePoint(
        sample_count=2,
        coverage=Decimal("0.5"),
        accuracy=Decimal("1"),
    )

    assert bucket.bucket_index == 0
    assert frequency.reason is RejectionCode.HIGH_UNCERTAINTY
    assert point.sample_count == 2
    assert make_report().total_rows == 4


@pytest.mark.parametrize(
    "model",
    [
        CalibrationBucket(
            bucket_index=0,
            lower_bound=Decimal("0"),
            upper_bound=Decimal("0.1"),
            includes_upper_bound=False,
            count=0,
            mean_probability=None,
            observed_positive_rate=None,
            absolute_calibration_gap=None,
        ),
        RejectionReasonFrequency(reason=RejectionCode.NO_QUOTE, count=0),
        AccuracyCoveragePoint(sample_count=1, coverage=Decimal("1"), accuracy=Decimal("1")),
        make_report(),
    ],
)
def test_models_are_frozen(model: object) -> None:
    field_name = "unexpected"

    with pytest.raises(ValidationError, match="frozen"):
        setattr(model, field_name, True)


@pytest.mark.parametrize(
    ("model", "values"),
    [
        (CalibrationBucket, {"unexpected": True}),
        (RejectionReasonFrequency, {"reason": RejectionCode.NO_QUOTE, "count": 0, "x": 1}),
        (AccuracyCoveragePoint, {"sample_count": 1, "coverage": 1, "accuracy": 1, "x": 1}),
    ],
)
def test_contracts_reject_extra_fields(model: type[object], values: dict[str, object]) -> None:
    with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
        model.model_validate(values)  # type: ignore[attr-defined]

    with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
        make_report(unexpected=True)


@pytest.mark.parametrize(
    "updates",
    [
        {"total_rows": -1},
        {"bet_count": -1},
        {"settled_count": -1},
        {"correct_count": -1},
    ],
)
def test_report_rejects_negative_counts(updates: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        make_report(**updates)


@pytest.mark.parametrize(
    "updates",
    [
        {"decision_coverage": Decimal("1.01")},
        {"accuracy": Decimal("-0.01")},
        {"brier_score": Decimal("1.01")},
        {"mean_forecast_probability": Decimal("1.01")},
        {"observed_positive_rate": Decimal("-0.01")},
        {"expected_calibration_error": Decimal("1.01")},
    ],
)
def test_report_rejects_invalid_bounded_values(updates: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        make_report(**updates)


def test_binary_log_loss_is_nonnegative_but_unbounded_above() -> None:
    assert make_report(binary_log_loss=Decimal("2.5")).binary_log_loss == Decimal("2.5")

    with pytest.raises(ValidationError):
        make_report(binary_log_loss=Decimal("-0.1"))


@pytest.mark.parametrize("bucket_count", [9, 11])
def test_report_requires_exactly_ten_buckets(bucket_count: int) -> None:
    buckets = make_buckets()
    invalid_buckets = buckets[:9] if bucket_count == 9 else (*buckets, buckets[-1])

    with pytest.raises(ValidationError):
        make_report(calibration_buckets=invalid_buckets)


def test_report_requires_ordered_bucket_indexes() -> None:
    buckets = list(make_buckets())
    buckets[0], buckets[1] = buckets[1], buckets[0]

    with pytest.raises(ValidationError, match="bucket indexes"):
        make_report(calibration_buckets=tuple(buckets))


def test_report_requires_fixed_decimal_intervals_and_final_inclusive_bound() -> None:
    buckets = list(make_buckets())
    buckets[4] = buckets[4].model_copy(update={"upper_bound": Decimal("0.51")})
    with pytest.raises(ValidationError, match="fixed calibration intervals"):
        make_report(calibration_buckets=tuple(buckets))

    buckets = list(make_buckets())
    buckets[8] = buckets[8].model_copy(update={"includes_upper_bound": True})
    with pytest.raises(ValidationError, match="only the final bucket"):
        make_report(calibration_buckets=tuple(buckets))


def test_bucket_boundaries_represent_zero_and_one() -> None:
    buckets = make_report().calibration_buckets

    assert buckets[0].lower_bound == Decimal("0.0")
    assert buckets[0].includes_upper_bound is False
    assert buckets[-1].upper_bound == Decimal("1.0")
    assert buckets[-1].includes_upper_bound is True


def test_empty_buckets_permit_none_aggregates() -> None:
    bucket = make_buckets()[3]

    assert bucket.count == 0
    assert bucket.mean_probability is None
    assert bucket.observed_positive_rate is None
    assert bucket.absolute_calibration_gap is None


def test_tuple_ordering_is_preserved() -> None:
    frequencies = (
        RejectionReasonFrequency(reason=RejectionCode.NO_QUOTE, count=2),
        RejectionReasonFrequency(reason=RejectionCode.HIGH_UNCERTAINTY, count=1),
    )
    curve = (
        AccuracyCoveragePoint(sample_count=1, coverage=Decimal("0.25"), accuracy=Decimal("1")),
        AccuracyCoveragePoint(sample_count=2, coverage=Decimal("0.5"), accuracy=Decimal("0.5")),
    )
    report = make_report(rejection_reason_frequencies=frequencies, accuracy_coverage_curve=curve)

    assert report.rejection_reason_frequencies == frequencies
    assert report.accuracy_coverage_curve == curve


def test_json_dump_is_stable_and_json_compatible() -> None:
    dumped = make_report().model_dump(mode="json")

    assert dumped == make_report().model_dump(mode="json")
    assert dumped["decision_coverage"] == "0.75"
    assert dumped["calibration_buckets"][0]["lower_bound"] == "0"
    assert dumped["rejection_reason_frequencies"][0] == {
        "reason": "EDGE_TOO_SMALL",
        "count": 1,
    }
