import json
from decimal import Decimal

from alarium.core.enums import RejectionCode
from alarium.reporting import (
    AccuracyCoveragePoint,
    CalibrationBucket,
    CalibrationReport,
    RejectionReasonFrequency,
    render_calibration_report_json,
    render_calibration_report_text,
)


def make_buckets(*, populated: bool = False) -> tuple[CalibrationBucket, ...]:
    return tuple(
        CalibrationBucket(
            bucket_index=index,
            lower_bound=Decimal(index) / Decimal("10"),
            upper_bound=Decimal(index + 1) / Decimal("10"),
            includes_upper_bound=index == 9,
            count=2 if populated and index == 5 else 0,
            mean_probability=Decimal("0.5000") if populated and index == 5 else None,
            observed_positive_rate=Decimal("1.000") if populated and index == 5 else None,
            absolute_calibration_gap=Decimal("0.5000") if populated and index == 5 else None,
        )
        for index in range(10)
    )


def make_report(**updates: object) -> CalibrationReport:
    values: dict[str, object] = {
        "total_rows": 4,
        "total_decisions": 3,
        "bet_count": 2,
        "no_bet_count": 1,
        "decision_coverage": Decimal("0.6666666667"),
        "settled_count": 2,
        "unresolved_count": 2,
        "correct_count": 1,
        "incorrect_count": 1,
        "accuracy": Decimal("0.5000"),
        "brier_score": Decimal("0.2500"),
        "binary_log_loss": Decimal("2.500"),
        "mean_forecast_probability": Decimal("0.5000"),
        "observed_positive_rate": Decimal("0"),
        "expected_calibration_error": Decimal("0.0000001"),
        "calibration_buckets": make_buckets(populated=True),
        "rejection_reason_frequencies": (
            RejectionReasonFrequency(reason=RejectionCode.NO_QUOTE, count=2),
            RejectionReasonFrequency(reason=RejectionCode.EDGE_TOO_SMALL, count=1),
        ),
        "accuracy_coverage_curve": (
            AccuracyCoveragePoint(
                sample_count=2,
                coverage=Decimal("1"),
                accuracy=Decimal("0.5"),
            ),
            AccuracyCoveragePoint(
                sample_count=1,
                coverage=Decimal("0.5"),
                accuracy=Decimal("1"),
            ),
        ),
    }
    values.update(updates)
    return CalibrationReport.model_validate(values)


def assert_in_order(rendered: str, labels: list[str]) -> None:
    positions = [rendered.index(label) for label in labels]
    assert positions == sorted(positions)


def test_text_heading_sections_and_newline_are_stable() -> None:
    report = make_report()
    rendered = render_calibration_report_text(report)

    assert rendered.startswith("ALARIUM Calibration Report\n")
    assert rendered.endswith("\n") and not rendered.endswith("\n\n")
    assert_in_order(
        rendered,
        ["Summary", "Scoring", "Calibration Buckets", "Rejection Reasons", "Accuracy vs Coverage"],
    )
    assert rendered == render_calibration_report_text(report)


def test_summary_and_scoring_fields_use_required_order() -> None:
    rendered = render_calibration_report_text(make_report())

    assert_in_order(
        rendered,
        [
            "Total rows:",
            "Total decisions:",
            "BET count:",
            "NO_BET count:",
            "Decision coverage:",
            "Settled count:",
            "Unresolved count:",
            "Correct count:",
            "Incorrect count:",
        ],
    )
    assert_in_order(
        rendered,
        [
            "Accuracy:",
            "Brier score:",
            "Binary log loss:",
            "Mean forecast probability:",
            "Observed positive-outcome rate:",
            "Expected calibration error:",
        ],
    )


def test_text_formats_none_and_decimals_without_floats_or_exponents() -> None:
    rendered = render_calibration_report_text(
        make_report(decision_coverage=None, accuracy=None, brier_score=Decimal("0.0000001"))
    )

    assert "Decision coverage: n/a" in rendered
    assert "Accuracy: n/a" in rendered
    assert "Brier score: 0.0000001" in rendered
    assert "Binary log loss: 2.5" in rendered
    assert "Mean forecast probability: 0.5" in rendered
    assert "Observed positive-outcome rate: 0" in rendered
    numeric_values = (line.rsplit(": ", 1)[-1] for line in rendered.splitlines() if ": " in line)
    assert not any("e" in value.lower() for value in numeric_values)


def test_text_renders_all_buckets_in_order_with_correct_intervals() -> None:
    rendered = render_calibration_report_text(make_report())
    bucket_lines = [line for line in rendered.splitlines() if line[:1].isdigit() and "[" in line]

    assert len(bucket_lines) == 10
    assert [int(line.split(" | ", 1)[0]) for line in bucket_lines] == list(range(10))
    assert "0 | [0, 0.1)" in bucket_lines[0]
    assert "1 | [0.1, 0.2)" in bucket_lines[1]
    assert "9 | [0.9, 1]" in bucket_lines[-1]
    assert "5 | [0.5, 0.6) | 2 | 0.5 | 1 | 0.5" in bucket_lines[5]
    assert "0 | [0, 0.1) | 0 | n/a | n/a | n/a" in bucket_lines[0]


def test_text_preserves_rejection_and_coverage_tuple_order() -> None:
    rendered = render_calibration_report_text(make_report())

    assert rendered.index("NO_QUOTE | 2") < rendered.index("EDGE_TOO_SMALL | 1")
    assert rendered.index("2 | 1 | 0.5") < rendered.index("1 | 0.5 | 1")


def test_text_marks_empty_rejections_and_curve_as_none() -> None:
    rendered = render_calibration_report_text(
        make_report(rejection_reason_frequencies=(), accuracy_coverage_curve=())
    )

    rejection_section = rendered.split("Rejection Reasons\n", 1)[1].split(
        "\nAccuracy vs Coverage", 1
    )[0]
    coverage_section = rendered.split("Accuracy vs Coverage\n", 1)[1]
    assert rejection_section.strip() == "None"
    assert coverage_section == "None\n"


def test_json_matches_pydantic_dump_and_preserves_structure_and_order() -> None:
    report = make_report(accuracy=None)
    rendered = render_calibration_report_json(report)
    parsed = json.loads(rendered)
    expected = (
        json.dumps(
            report.model_dump(mode="json"),
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        )
        + "\n"
    )

    assert rendered == expected
    assert rendered.endswith("\n") and not rendered.endswith("\n\n")
    assert list(parsed) == list(CalibrationReport.model_fields)
    assert parsed["accuracy"] is None
    assert len(parsed["calibration_buckets"]) == 10
    assert [item["reason"] for item in parsed["rejection_reason_frequencies"]] == [
        "NO_QUOTE",
        "EDGE_TOO_SMALL",
    ]
    assert [item["sample_count"] for item in parsed["accuracy_coverage_curve"]] == [2, 1]
    assert set(parsed) == set(CalibrationReport.model_fields)
    assert rendered == render_calibration_report_json(report)


def test_renderers_do_not_mutate_report_or_nested_contracts() -> None:
    report = make_report()
    original = report.model_dump()

    render_calibration_report_text(report)
    render_calibration_report_json(report)

    assert report.model_dump() == original
