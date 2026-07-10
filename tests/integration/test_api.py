from datetime import datetime

from fastapi.testclient import TestClient

from alarium.api.app import create_app
from alarium.config import AppSettings
from alarium.core.models import Forecast, MarketSnapshot, PortfolioState


def test_health_endpoint(settings: AppSettings) -> None:
    client = TestClient(create_app(settings))
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["live_enabled"] is False


def test_value_decision_endpoint(
    settings: AppSettings,
    market: MarketSnapshot,
    forecast: Forecast,
    portfolio: PortfolioState,
    now: datetime,
) -> None:
    client = TestClient(create_app(settings))
    response = client.post(
        "/v1/decisions/value",
        json={
            "market": market.model_dump(mode="json"),
            "forecast": forecast.model_dump(mode="json"),
            "portfolio": portfolio.model_dump(mode="json"),
            "as_of": now.isoformat(),
        },
    )
    assert response.status_code == 200
    assert response.json()["action"] == "BET"
