from __future__ import annotations

import os
from copy import deepcopy
from decimal import Decimal
from importlib import resources
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, ConfigDict, Field

from alarium.core.enums import ExecutionMode
from alarium.core.models import Probability


class SettingsModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class ExecutionSettings(SettingsModel):
    mode: ExecutionMode = ExecutionMode.PAPER
    live_enabled: bool = False
    require_manual_approval: bool = True
    allowed_jurisdictions: tuple[str, ...] = ()
    allowed_venues: tuple[str, ...] = ()


class RiskSettings(SettingsModel):
    reference_bankroll: Decimal = Field(default=Decimal("10000"), gt=0)
    kelly_multiplier: Probability = Decimal("0.10")
    max_position_fraction: Probability = Decimal("0.0025")
    max_event_exposure_fraction: Probability = Decimal("0.01")
    daily_loss_limit_fraction: Probability = Decimal("0.02")
    min_conservative_edge: Decimal = Field(default=Decimal("0.01"), ge=0)
    min_stake: Decimal = Field(default=Decimal("1.00"), gt=0)
    max_quote_age_seconds: int = Field(default=30, ge=0)
    max_forecast_age_seconds: int = Field(default=300, ge=0)
    max_uncertainty_score: Probability = Decimal("0.20")
    min_source_quality: Probability = Decimal("0.80")


class AppSettings(SettingsModel):
    app_name: str = "ALARIUM"
    environment: str = "development"
    log_level: str = "INFO"
    execution: ExecutionSettings = ExecutionSettings()
    risk: RiskSettings = RiskSettings()
    database_url: str | None = None


def _deep_merge(base: dict[str, Any], overlay: dict[str, Any]) -> dict[str, Any]:
    result = deepcopy(base)
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def _parse_yaml(text: str, source: str) -> dict[str, Any]:
    parsed = yaml.safe_load(text) or {}
    if not isinstance(parsed, dict):
        raise ValueError(f"configuration root must be a mapping: {source}")
    return parsed


def _read_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"configuration file not found: {path}")
    return _parse_yaml(path.read_text(encoding="utf-8"), str(path))


def _packaged_base_settings() -> dict[str, Any]:
    resource = resources.files("alarium.defaults").joinpath("base.yaml")
    return _parse_yaml(resource.read_text(encoding="utf-8"), "alarium.defaults/base.yaml")


def load_settings(config_path: str | Path | None = None) -> AppSettings:
    """Load packaged fail-safe defaults, an optional overlay, and environment overrides."""
    data = _packaged_base_settings()

    selected = config_path or os.getenv("ALARIUM_CONFIG")
    if selected:
        selected_path = Path(selected).expanduser()
        if not selected_path.is_absolute():
            selected_path = Path.cwd() / selected_path
        data = _deep_merge(data, _read_yaml(selected_path.resolve()))

    if value := os.getenv("ALARIUM_ENVIRONMENT"):
        data["environment"] = value
    if value := os.getenv("ALARIUM_LOG_LEVEL"):
        data["log_level"] = value
    if value := os.getenv("ALARIUM_DATABASE_URL"):
        data["database_url"] = value
    if value := os.getenv("ALARIUM_EXECUTION_MODE"):
        data.setdefault("execution", {})["mode"] = value
    if value := os.getenv("ALARIUM_LIVE_ENABLED"):
        data.setdefault("execution", {})["live_enabled"] = value.lower() in {
            "1",
            "true",
            "yes",
            "on",
        }

    return AppSettings.model_validate(data)
