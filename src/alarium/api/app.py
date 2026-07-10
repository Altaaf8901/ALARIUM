from fastapi import FastAPI

from alarium import __version__
from alarium.api.schemas import EvaluateValueRequest
from alarium.config import AppSettings, load_settings
from alarium.core.models import Decision
from alarium.services.decision_service import DecisionService


def create_app(settings: AppSettings | None = None) -> FastAPI:
    selected = settings or load_settings()
    service = DecisionService(selected)
    app = FastAPI(
        title="ALARIUM API",
        version=__version__,
        description="Paper-first probabilistic market decision service.",
    )

    @app.get("/health")
    def health() -> dict[str, str | bool]:
        return {
            "status": "ok",
            "version": __version__,
            "environment": selected.environment,
            "live_enabled": selected.execution.live_enabled,
        }

    @app.post("/v1/decisions/value", response_model=Decision)
    def evaluate_value(payload: EvaluateValueRequest) -> Decision:
        return service.evaluate_value(
            market=payload.market,
            forecast=payload.forecast,
            portfolio=payload.portfolio,
            as_of=payload.as_of,
        )

    return app


app = create_app()
