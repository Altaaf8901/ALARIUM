import json
from datetime import UTC, datetime
from pathlib import Path
from typing import cast

import pytest
from click import unstyle
from click.testing import Result
from typer.testing import CliRunner

from alarium.cli import app
from alarium.config import AppSettings
from alarium.core.enums import DecisionAction, Domain, MarketType
from alarium.data.reporting import CalibrationReportFilters
from alarium.reporting import cli as reporting_cli

runner = CliRunner()


def plain_output(result: Result) -> str:
    return unstyle(result.output)


def test_version_command() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert result.stdout.strip() == "0.1.0"


def test_demo_command_produces_paper_fill() -> None:
    result = runner.invoke(app, ["demo"])
    assert result.exit_code == 0
    assert '"action": "BET"' in result.stdout
    assert '"status": "filled"' in result.stdout


class FakeReader:
    def __init__(self, *, read_error: Exception | None = None) -> None:
        self.calls: list[str] = []
        self.filters: CalibrationReportFilters | None = None
        self.read_error = read_error

    def ping(self) -> bool:
        self.calls.append("ping")
        return True

    def validate_schema(self) -> None:
        self.calls.append("validate_schema")

    def read_calibration_rows(
        self,
        filters: CalibrationReportFilters | None = None,
    ) -> tuple[()]:
        self.calls.append("read_calibration_rows")
        self.filters = filters
        if self.read_error is not None:
            raise self.read_error
        return ()

    def dispose(self) -> None:
        self.calls.append("dispose")


def install_fake_reader(
    monkeypatch: pytest.MonkeyPatch,
    reader: FakeReader,
    *,
    database_url: str | None = "postgresql://reporting",
) -> list[str]:
    created_urls: list[str] = []
    monkeypatch.setattr(
        reporting_cli,
        "load_settings",
        lambda config: AppSettings(database_url=database_url),
    )

    def create_reader(url: str) -> FakeReader:
        created_urls.append(url)
        return reader

    monkeypatch.setattr(reporting_cli, "_create_postgres_reader", create_reader)
    return created_urls


def test_root_help_includes_report_and_report_without_command_shows_help() -> None:
    root_result = runner.invoke(app, ["--help"])
    report_result = runner.invoke(app, ["report"])

    assert root_result.exit_code == 0
    assert "report" in root_result.stdout
    assert report_result.exit_code in {0, 2}
    assert "Generate read-only analytical reports." in report_result.output


def test_calibration_help_lists_every_option() -> None:
    result = cast(Result, runner.invoke(app, ["report", "calibration", "--help"]))
    output = plain_output(result)

    assert result.exit_code == 0
    for option in (
        "--format",
        "--created-at-from",
        "--created-at-before",
        "--model-version",
        "--domain",
        "--market-type",
        "--action",
        "--config",
    ):
        assert option in output


def test_missing_database_url_exits_before_creating_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    reader = FakeReader()
    created_urls = install_fake_reader(monkeypatch, reader, database_url=None)

    result = runner.invoke(app, ["report", "calibration"])

    assert result.exit_code != 0
    assert "requires PostgreSQL configuration" in result.stderr
    assert "ALARIUM_DATABASE_URL" in result.stderr
    assert created_urls == []
    assert reader.calls == []


@pytest.mark.parametrize("format_args", [[], ["--format", "text"]])
def test_text_execution_uses_read_only_reader_lifecycle(
    monkeypatch: pytest.MonkeyPatch,
    format_args: list[str],
) -> None:
    reader = FakeReader()
    created_urls = install_fake_reader(monkeypatch, reader)

    result = runner.invoke(app, ["report", "calibration", *format_args])

    assert result.exit_code == 0
    assert result.stdout.startswith("ALARIUM Calibration Report\n")
    assert not result.stdout.endswith("\n\n")
    assert created_urls == ["postgresql://reporting"]
    assert reader.calls == ["ping", "validate_schema", "read_calibration_rows", "dispose"]


def test_json_execution_is_valid_deterministic_and_has_one_newline(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    first_reader = FakeReader()
    install_fake_reader(monkeypatch, first_reader)
    first = runner.invoke(app, ["report", "calibration", "--format", "json"])
    second_reader = FakeReader()
    install_fake_reader(monkeypatch, second_reader)
    second = runner.invoke(app, ["report", "calibration", "--format", "json"])

    assert first.exit_code == second.exit_code == 0
    assert first.stdout == second.stdout
    assert first.stdout.endswith("\n") and not first.stdout.endswith("\n\n")
    assert "ALARIUM Calibration Report" not in first.stdout
    payload = json.loads(first.stdout)
    assert payload["total_rows"] == 0
    assert payload["calibration_buckets"] and len(payload["calibration_buckets"]) == 10


def test_all_filters_are_passed_in_one_typed_instance(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    reader = FakeReader()
    seen_config: list[Path | None] = []

    def load_test_settings(config: Path | None) -> AppSettings:
        seen_config.append(config)
        return AppSettings(database_url="postgresql://db")

    monkeypatch.setattr(
        reporting_cli,
        "load_settings",
        load_test_settings,
    )
    monkeypatch.setattr(reporting_cli, "_create_postgres_reader", lambda url: reader)
    config_path = tmp_path / "overlay.yaml"
    args = [
        "report",
        "calibration",
        "--created-at-from",
        "2026-07-01T00:00:00+05:30",
        "--created-at-before",
        "2026-07-02T00:00:00Z",
        "--model-version",
        "  model@1  ",
        "--domain",
        "sports",
        "--market-type",
        "binary",
        "--action",
        "NO_BET",
        "--config",
        str(config_path),
    ]

    result = runner.invoke(app, args)

    assert result.exit_code == 0
    assert seen_config == [config_path]
    assert isinstance(reader.filters, CalibrationReportFilters)
    assert reader.filters.created_at_from == datetime.fromisoformat("2026-07-01T00:00:00+05:30")
    assert reader.filters.created_at_before == datetime(2026, 7, 2, tzinfo=UTC)
    assert reader.filters.model_version == "model@1"
    assert reader.filters.domain is Domain.SPORTS
    assert reader.filters.market_type is MarketType.BINARY
    assert reader.filters.action is DecisionAction.NO_BET


@pytest.mark.parametrize(
    ("option", "value", "message"),
    [
        ("--created-at-from", "2026-07-01T00:00:00", "timezone offset"),
        ("--created-at-before", "not-a-date", "valid ISO 8601"),
    ],
)
def test_invalid_datetimes_are_clear_parameter_errors(
    monkeypatch: pytest.MonkeyPatch,
    option: str,
    value: str,
    message: str,
) -> None:
    reader = FakeReader()
    install_fake_reader(monkeypatch, reader)

    result = cast(Result, runner.invoke(app, ["report", "calibration", option, value]))
    output = plain_output(result)

    assert result.exit_code != 0
    assert option in output
    assert message in output
    assert reader.calls == []


@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("--format", "xml"),
        ("--domain", "invalid"),
        ("--market-type", "invalid"),
        ("--action", "invalid"),
    ],
)
def test_invalid_enum_options_are_rejected(option: str, value: str) -> None:
    result = runner.invoke(app, ["report", "calibration", option, value])

    assert result.exit_code != 0


def test_reader_is_disposed_when_read_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    reader = FakeReader(read_error=RuntimeError("controlled read failure"))
    install_fake_reader(monkeypatch, reader)

    result = runner.invoke(app, ["report", "calibration"])

    assert result.exit_code != 0
    assert isinstance(result.exception, RuntimeError)
    assert reader.calls == ["ping", "validate_schema", "read_calibration_rows", "dispose"]
