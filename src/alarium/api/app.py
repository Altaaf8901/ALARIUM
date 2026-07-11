from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from alarium import __version__
from alarium.api.schemas import EvaluateValueRequest
from alarium.config import AppSettings, load_settings
from alarium.core.models import Decision
from alarium.data.in_memory import InMemoryLedger
from alarium.data.interfaces import Ledger
from alarium.data.postgres import PostgresLedger
from alarium.services.decision_service import DecisionService


def create_app(
    settings: AppSettings | None = None,
    *,
    ledger: Ledger | None = None,
    take_ledger_ownership: bool = False,
) -> FastAPI:
    selected = settings if settings is not None else load_settings()
    service = DecisionService(selected)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        owns_ledger = take_ledger_ownership

        if ledger is not None:
            selected_ledger = ledger
        elif selected.database_url is not None:
            selected_ledger = PostgresLedger(selected.database_url)
            owns_ledger = True
        else:
            selected_ledger = InMemoryLedger()
            owns_ledger = True

        app.state.ledger = selected_ledger

        try:
            if isinstance(selected_ledger, PostgresLedger):
                selected_ledger.ping()
                selected_ledger.validate_schema()

            yield
        finally:
            if owns_ledger and isinstance(selected_ledger, PostgresLedger):
                selected_ledger.dispose()

    app = FastAPI(
        title="ALARIUM API",
        version=__version__,
        description="Paper-first probabilistic market decision service.",
        lifespan=lifespan,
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
