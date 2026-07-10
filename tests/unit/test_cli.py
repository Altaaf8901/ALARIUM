from typer.testing import CliRunner

from alarium.cli import app

runner = CliRunner()


def test_version_command() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert result.stdout.strip() == "0.1.0"


def test_demo_command_produces_paper_fill() -> None:
    result = runner.invoke(app, ["demo"])
    assert result.exit_code == 0
    assert '"action": "BET"' in result.stdout
    assert '"status": "filled"' in result.stdout
