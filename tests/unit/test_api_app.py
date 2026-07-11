from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.engine import Engine

from alarium.api.app import create_app
from alarium.config import AppSettings
from alarium.data.errors import LedgerSchemaError, LedgerUnavailableError
from alarium.data.in_memory import InMemoryLedger
from alarium.data.postgres import PostgresLedger

DATABASE_URL = "postgresql+psycopg://alarium:alarium@localhost/alarium"


def test_no_database_url_uses_in_memory_ledger() -> None:
    app = create_app(AppSettings())

    with TestClient(app):
        assert isinstance(app.state.ledger, InMemoryLedger)


def test_database_url_uses_postgres_and_validates_during_startup() -> None:
    engine = MagicMock(spec=Engine)

    with (
        patch(
            "alarium.data.postgres.create_engine",
            return_value=engine,
        ) as create_engine,
        patch.object(
            PostgresLedger,
            "ping",
            return_value=True,
        ) as ping,
        patch.object(PostgresLedger, "validate_schema") as validate_schema,
    ):
        app = create_app(AppSettings(database_url=DATABASE_URL))

        with TestClient(app):
            assert isinstance(app.state.ledger, PostgresLedger)

    create_engine.assert_called_once_with(
        DATABASE_URL,
        pool_pre_ping=True,
    )
    ping.assert_called_once_with()
    validate_schema.assert_called_once_with()


def test_explicit_ledger_takes_precedence_over_database_url() -> None:
    injected = InMemoryLedger()

    with patch("alarium.data.postgres.create_engine") as create_engine:
        app = create_app(
            AppSettings(database_url=DATABASE_URL),
            ledger=injected,
        )

        with TestClient(app):
            assert app.state.ledger is injected

    create_engine.assert_not_called()


def test_application_owned_postgres_is_disposed_during_shutdown() -> None:
    engine = MagicMock(spec=Engine)

    with (
        patch(
            "alarium.data.postgres.create_engine",
            return_value=engine,
        ),
        patch.object(PostgresLedger, "ping", return_value=True),
        patch.object(PostgresLedger, "validate_schema"),
    ):
        app = create_app(AppSettings(database_url=DATABASE_URL))

        with TestClient(app):
            assert isinstance(app.state.ledger, PostgresLedger)

    engine.dispose.assert_called_once_with()


def test_externally_injected_postgres_is_not_disposed() -> None:
    engine = MagicMock(spec=Engine)

    with patch(
        "alarium.data.postgres.create_engine",
        return_value=engine,
    ):
        ledger = PostgresLedger(DATABASE_URL)

    with (
        patch.object(ledger, "ping", return_value=True),
        patch.object(ledger, "validate_schema"),
        patch.object(
            ledger,
            "dispose",
            wraps=ledger.dispose,
        ) as dispose,
    ):
        app = create_app(AppSettings(), ledger=ledger)

        with TestClient(app):
            assert app.state.ledger is ledger

        dispose.assert_not_called()

    ledger.dispose()
    engine.dispose.assert_called_once_with()


def test_transferred_postgres_ownership_disposes_injected_ledger() -> None:
    engine = MagicMock(spec=Engine)

    with patch(
        "alarium.data.postgres.create_engine",
        return_value=engine,
    ):
        ledger = PostgresLedger(DATABASE_URL)

    with (
        patch.object(ledger, "ping", return_value=True),
        patch.object(ledger, "validate_schema"),
        patch.object(
            ledger,
            "dispose",
            wraps=ledger.dispose,
        ) as dispose,
    ):
        app = create_app(
            AppSettings(),
            ledger=ledger,
            take_ledger_ownership=True,
        )

        with TestClient(app):
            assert app.state.ledger is ledger

    dispose.assert_called_once_with()
    engine.dispose.assert_called_once_with()


def test_unavailable_database_fails_startup_and_disposes_owned_ledger() -> None:
    engine = MagicMock(spec=Engine)

    with (
        patch(
            "alarium.data.postgres.create_engine",
            return_value=engine,
        ),
        patch.object(
            PostgresLedger,
            "ping",
            side_effect=LedgerUnavailableError("PostgreSQL ledger is unavailable"),
        ),
        patch.object(PostgresLedger, "validate_schema") as validate_schema,
    ):
        app = create_app(AppSettings(database_url=DATABASE_URL))

        with (
            pytest.raises(
                LedgerUnavailableError,
                match="PostgreSQL ledger is unavailable",
            ),
            TestClient(app),
        ):
            pass

    validate_schema.assert_not_called()
    engine.dispose.assert_called_once_with()


@pytest.mark.parametrize(
    "message",
    [
        "PostgreSQL ledger schema is missing or incompatible",
        "incompatible PostgreSQL ledger schema version: expected 1, got 2",
    ],
)
def test_schema_failure_propagates_during_startup_and_disposes(
    message: str,
) -> None:
    engine = MagicMock(spec=Engine)

    with (
        patch(
            "alarium.data.postgres.create_engine",
            return_value=engine,
        ),
        patch.object(PostgresLedger, "ping", return_value=True),
        patch.object(
            PostgresLedger,
            "validate_schema",
            side_effect=LedgerSchemaError(message),
        ),
    ):
        app = create_app(AppSettings(database_url=DATABASE_URL))

        with pytest.raises(LedgerSchemaError, match=message), TestClient(app):
            pass

    engine.dispose.assert_called_once_with()
