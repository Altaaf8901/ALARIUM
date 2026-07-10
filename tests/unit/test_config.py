from decimal import Decimal
from pathlib import Path

import pytest

from alarium.config import load_settings


def test_packaged_defaults_load_outside_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    settings = load_settings()
    assert settings.execution.live_enabled is False
    assert settings.risk.kelly_multiplier == Decimal("0.10")


def test_yaml_overlay_merges_without_removing_safety_defaults(tmp_path: Path) -> None:
    overlay = tmp_path / "overlay.yaml"
    overlay.write_text(
        'environment: test\nrisk:\n  min_conservative_edge: "0.02"\n',
        encoding="utf-8",
    )
    settings = load_settings(overlay)
    assert settings.environment == "test"
    assert settings.risk.min_conservative_edge == Decimal("0.02")
    assert settings.execution.live_enabled is False


def test_environment_overrides_are_applied(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("ALARIUM_ENVIRONMENT", "ci")
    monkeypatch.setenv("ALARIUM_LIVE_ENABLED", "false")
    settings = load_settings()
    assert settings.environment == "ci"
    assert settings.execution.live_enabled is False
