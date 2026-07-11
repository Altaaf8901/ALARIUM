from __future__ import annotations

import json
from decimal import Decimal

from alarium.reporting.calibration import CalibrationReport


def _format_decimal(value: Decimal | None) -> str:
    if value is None:
        return "n/a"
    formatted = format(value, "f")
    if "." in formatted:
        formatted = formatted.rstrip("0").rstrip(".")
    return "0" if formatted in {"", "-0"} else formatted


def render_calibration_report_text(report: CalibrationReport) -> str:
    """Render a calibration report as deterministic structured plain text."""
    lines = [
        "ALARIUM Calibration Report",
        "",
        "Summary",
        f"Total rows: {report.total_rows}",
        f"Total decisions: {report.total_decisions}",
        f"BET count: {report.bet_count}",
        f"NO_BET count: {report.no_bet_count}",
        f"Decision coverage: {_format_decimal(report.decision_coverage)}",
        f"Settled count: {report.settled_count}",
        f"Unresolved count: {report.unresolved_count}",
        f"Correct count: {report.correct_count}",
        f"Incorrect count: {report.incorrect_count}",
        "",
        "Scoring",
        f"Accuracy: {_format_decimal(report.accuracy)}",
        f"Brier score: {_format_decimal(report.brier_score)}",
        f"Binary log loss: {_format_decimal(report.binary_log_loss)}",
        f"Mean forecast probability: {_format_decimal(report.mean_forecast_probability)}",
        f"Observed positive-outcome rate: {_format_decimal(report.observed_positive_rate)}",
        f"Expected calibration error: {_format_decimal(report.expected_calibration_error)}",
        "",
        "Calibration Buckets",
        "Bucket | Interval | Count | Mean probability | Observed positive rate | Absolute gap",
    ]
    for bucket in report.calibration_buckets:
        closing_bracket = "]" if bucket.includes_upper_bound else ")"
        interval = (
            f"[{_format_decimal(bucket.lower_bound)}, "
            f"{_format_decimal(bucket.upper_bound)}{closing_bracket}"
        )
        lines.append(
            " | ".join(
                (
                    str(bucket.bucket_index),
                    interval,
                    str(bucket.count),
                    _format_decimal(bucket.mean_probability),
                    _format_decimal(bucket.observed_positive_rate),
                    _format_decimal(bucket.absolute_calibration_gap),
                )
            )
        )

    lines.extend(("", "Rejection Reasons"))
    if report.rejection_reason_frequencies:
        lines.append("Reason | Count")
        lines.extend(
            f"{frequency.reason.value} | {frequency.count}"
            for frequency in report.rejection_reason_frequencies
        )
    else:
        lines.append("None")

    lines.extend(("", "Accuracy vs Coverage"))
    if report.accuracy_coverage_curve:
        lines.append("Sample count | Coverage | Accuracy")
        lines.extend(
            " | ".join(
                (
                    str(point.sample_count),
                    _format_decimal(point.coverage),
                    _format_decimal(point.accuracy),
                )
            )
            for point in report.accuracy_coverage_curve
        )
    else:
        lines.append("None")

    return "\n".join(lines) + "\n"


def render_calibration_report_json(report: CalibrationReport) -> str:
    """Render a calibration report as deterministic indented JSON."""
    return (
        json.dumps(
            report.model_dump(mode="json"),
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        )
        + "\n"
    )
