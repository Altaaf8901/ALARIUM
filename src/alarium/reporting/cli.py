from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Annotated, Protocol

import typer

from alarium.config import load_settings
from alarium.core.enums import DecisionAction, Domain, MarketType
from alarium.data.reporting import CalibrationReadRow, CalibrationReportFilters
from alarium.reporting import (
    calculate_calibration_report,
    render_calibration_report_json,
    render_calibration_report_text,
)


class _OutputFormat(StrEnum):
    JSON = "json"
    TEXT = "text"


class ManagedCalibrationReader(Protocol):
    def ping(self) -> bool: ...

    def validate_schema(self) -> None: ...

    def read_calibration_rows(
        self,
        filters: CalibrationReportFilters | None = None,
    ) -> tuple[CalibrationReadRow, ...]: ...

    def dispose(self) -> None: ...


def _create_postgres_reader(database_url: str) -> ManagedCalibrationReader:
    from alarium.data.postgres import PostgresLedger

    return PostgresLedger(database_url)


def _parse_datetime(value: str | None, option_name: str) -> datetime | None:
    if value is None:
        return None
    normalized = f"{value[:-1]}+00:00" if value.endswith(("Z", "z")) else value
    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as error:
        raise typer.BadParameter(
            "must be a valid ISO 8601 datetime",
            param_hint=option_name,
        ) from error
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise typer.BadParameter(
            "must include a timezone offset",
            param_hint=option_name,
        )
    return parsed


report_app = typer.Typer(
    help="Generate read-only analytical reports.",
    no_args_is_help=True,
)


@report_app.command("calibration")
def calibration(
    output_format: Annotated[
        _OutputFormat,
        typer.Option("--format", help="Output format."),
    ] = _OutputFormat.TEXT,
    created_at_from: Annotated[
        str | None,
        typer.Option("--created-at-from", help="Inclusive ISO 8601 lower boundary."),
    ] = None,
    created_at_before: Annotated[
        str | None,
        typer.Option("--created-at-before", help="Exclusive ISO 8601 upper boundary."),
    ] = None,
    model_version: Annotated[
        str | None,
        typer.Option("--model-version", help="Forecast model version."),
    ] = None,
    domain: Annotated[
        Domain | None,
        typer.Option("--domain", help="Market domain."),
    ] = None,
    market_type: Annotated[
        MarketType | None,
        typer.Option("--market-type", help="Market type."),
    ] = None,
    action: Annotated[
        DecisionAction | None,
        typer.Option("--action", help="Decision action."),
    ] = None,
    config: Annotated[
        Path | None,
        typer.Option("--config", help="Optional YAML overlay."),
    ] = None,
) -> None:
    """Generate a calibration report from persisted forecast decisions."""
    settings = load_settings(config)
    if not settings.database_url:
        typer.echo(
            "Calibration reporting requires PostgreSQL configuration through "
            "ALARIUM_DATABASE_URL or an application configuration file.",
            err=True,
        )
        raise typer.Exit(code=1)

    filters = CalibrationReportFilters(
        created_at_from=_parse_datetime(created_at_from, "--created-at-from"),
        created_at_before=_parse_datetime(created_at_before, "--created-at-before"),
        model_version=model_version,
        domain=domain,
        market_type=market_type,
        action=action,
    )
    reader = _create_postgres_reader(settings.database_url)
    try:
        reader.ping()
        reader.validate_schema()
        rows = reader.read_calibration_rows(filters)
        report = calculate_calibration_report(rows)
        rendered = (
            render_calibration_report_json(report)
            if output_format is _OutputFormat.JSON
            else render_calibration_report_text(report)
        )
        typer.echo(rendered, nl=False)
    finally:
        reader.dispose()
