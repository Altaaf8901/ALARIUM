from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping
from contextlib import AbstractContextManager, contextmanager
from types import TracebackType
from typing import Self

from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    MetaData,
    Numeric,
    Table,
    Text,
    create_engine,
    func,
    insert,
    literal,
    select,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.engine import Connection, Engine
from sqlalchemy.exc import (
    DBAPIError,
    IntegrityError,
    InterfaceError,
    OperationalError,
    ProgrammingError,
    SQLAlchemyError,
)
from sqlalchemy.exc import (
    TimeoutError as SQLAlchemyTimeoutError,
)

from alarium.core.enums import Domain, MarketType
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    ForecastResolution,
    MarketSnapshot,
    OrderRequest,
    Settlement,
)
from alarium.data.errors import (
    LedgerConflictError,
    LedgerError,
    LedgerSchemaError,
    LedgerUnavailableError,
)
from alarium.data.interfaces import Ledger
from alarium.data.postgres_mapping import (
    decision_from_row,
    decision_to_row,
    forecast_from_row,
    forecast_to_row,
    order_from_row,
    order_to_row,
    receipt_from_row,
    receipt_to_row,
    resolution_from_row,
    resolution_to_row,
    settlement_from_row,
    settlement_to_row,
    snapshot_from_rows,
    snapshot_to_rows,
)
from alarium.data.reporting import CalibrationReadRow, CalibrationReportFilters

EXPECTED_SCHEMA_VERSION = 2

metadata = MetaData()

schema_versions = Table(
    "schema_versions",
    metadata,
    Column("version", Integer, primary_key=True),
    Column("description", Text, nullable=False),
    Column("applied_at", DateTime(timezone=True), nullable=False),
)

market_snapshots = Table(
    "market_snapshots",
    metadata,
    Column("snapshot_id", Text, primary_key=True),
    Column("event_id", Text, nullable=False),
    Column("contract_id", Text, nullable=False),
    Column("domain", Text, nullable=False),
    Column("market_type", Text, nullable=False),
    Column("event_start_at", DateTime(timezone=True), nullable=False),
    Column("captured_at", DateTime(timezone=True), nullable=False),
    Column("jurisdiction", Text, nullable=False),
    Column("settlement_rules_hash", Text, nullable=False),
    Column("source_quality", Numeric, nullable=False),
    Column("outcome_ids", JSONB, nullable=False),
    Column("metadata", JSONB, nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

price_quotes = Table(
    "price_quotes",
    metadata,
    Column("quote_id", Text, primary_key=True),
    Column("snapshot_id", Text, nullable=False),
    Column("quote_position", Integer, nullable=False),
    Column("venue_id", Text, nullable=False),
    Column("outcome_id", Text, nullable=False),
    Column("decimal_odds", Numeric, nullable=False),
    Column("available_size", Numeric, nullable=False),
    Column("commission_rate", Numeric, nullable=False),
    Column("observed_at", DateTime(timezone=True), nullable=False),
    Column("received_at", DateTime(timezone=True), nullable=False),
    Column("currency", Text, nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

forecasts = Table(
    "forecasts",
    metadata,
    Column("forecast_id", Text, primary_key=True),
    Column("contract_id", Text, nullable=False),
    Column("outcome_id", Text, nullable=False),
    Column("as_of", DateTime(timezone=True), nullable=False),
    Column("model_version", Text, nullable=False),
    Column("feature_version", Text, nullable=False),
    Column("trained_through", DateTime(timezone=True), nullable=False),
    Column("probability_mean", Numeric, nullable=False),
    Column("probability_lower", Numeric, nullable=False),
    Column("probability_upper", Numeric, nullable=False),
    Column("market_probability", Numeric, nullable=False),
    Column("uncertainty_score", Numeric, nullable=False),
    Column("explanation_codes", JSONB, nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

forecast_resolutions = Table(
    "forecast_resolutions",
    metadata,
    Column("resolution_id", Text, primary_key=True),
    Column("forecast_id", Text, nullable=False, unique=True),
    Column("observed_outcome", Integer, nullable=False),
    Column("resolved_at", DateTime(timezone=True), nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

decisions = Table(
    "decisions",
    metadata,
    Column("decision_id", Text, primary_key=True),
    Column("snapshot_id", Text, nullable=False),
    Column("forecast_id", Text, nullable=False),
    Column("event_id", Text, nullable=False),
    Column("contract_id", Text, nullable=False),
    Column("outcome_id", Text, nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False),
    Column("action", Text, nullable=False),
    Column("quote_id", Text),
    Column("venue_id", Text),
    Column("offered_decimal_odds", Numeric),
    Column("mean_net_ev", Numeric),
    Column("conservative_net_ev", Numeric),
    Column("proposed_stake", Numeric, nullable=False),
    Column("approved_stake", Numeric, nullable=False),
    Column("rejection_reasons", JSONB, nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

orders = Table(
    "orders",
    metadata,
    Column("order_id", Text, primary_key=True),
    Column("decision_id", Text, nullable=False),
    Column("event_id", Text, nullable=False),
    Column("contract_id", Text, nullable=False),
    Column("outcome_id", Text, nullable=False),
    Column("mode", Text, nullable=False),
    Column("quote_id", Text, nullable=False),
    Column("venue_id", Text, nullable=False),
    Column("requested_stake", Numeric, nullable=False),
    Column("requested_decimal_odds", Numeric, nullable=False),
    Column("submitted_at", DateTime(timezone=True), nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

execution_receipts = Table(
    "execution_receipts",
    metadata,
    Column("receipt_id", Text, primary_key=True),
    Column("order_id", Text, nullable=False),
    Column("status", Text, nullable=False),
    Column("filled_stake", Numeric, nullable=False),
    Column("filled_decimal_odds", Numeric),
    Column("executed_at", DateTime(timezone=True), nullable=False),
    Column("message", Text, nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

settlements = Table(
    "settlements",
    metadata,
    Column("settlement_id", Text, primary_key=True),
    Column("order_id", Text, nullable=False),
    Column("result", Text, nullable=False),
    Column("stake", Numeric, nullable=False),
    Column("decimal_odds", Numeric),
    Column("pnl", Numeric, nullable=False),
    Column("settled_at", DateTime(timezone=True), nullable=False),
    Column("inserted_at", DateTime(timezone=True), nullable=False),
)

_LEDGER_TABLES = (
    market_snapshots,
    price_quotes,
    forecasts,
    forecast_resolutions,
    decisions,
    orders,
    execution_receipts,
    settlements,
)

_CONSTRAINT_IDENTIFIERS = {
    "market_snapshots_pkey": "snapshot_id",
    "price_quotes_pkey": "quote_id",
    "price_quotes_snapshot_id_quote_position_key": "quote_position",
    "forecasts_pkey": "forecast_id",
    "forecast_resolutions_pkey": "resolution_id",
    "forecast_resolutions_forecast_id_key": "forecast_id",
    "decisions_pkey": "decision_id",
    "orders_pkey": "order_id",
    "execution_receipts_pkey": "receipt_id",
    "settlements_pkey": "settlement_id",
}


class PostgresLedger:
    """Synchronous append-only PostgreSQL ledger using SQLAlchemy Core."""

    def __init__(
        self,
        database_url: str | None = None,
        *,
        engine: Engine | None = None,
        expected_schema_version: int = EXPECTED_SCHEMA_VERSION,
    ) -> None:
        if engine is None:
            if database_url is None:
                raise ValueError("database_url is required when engine is not provided")
            try:
                engine = create_engine(
                    database_url,
                    pool_pre_ping=True,
                )
            except SQLAlchemyError as exc:
                raise LedgerUnavailableError(
                    "could not configure PostgreSQL ledger engine"
                ) from exc
            self._owns_engine = True
        else:
            if database_url is not None:
                raise ValueError("provide database_url or engine, not both")
            self._owns_engine = False

        self._engine = engine
        self._connection: Connection | None = None
        self._expected_schema_version = expected_schema_version
        self._disposed = False

    @classmethod
    def _bound(
        cls,
        engine: Engine,
        connection: Connection,
        *,
        expected_schema_version: int,
    ) -> PostgresLedger:
        ledger = cls(
            engine=engine,
            expected_schema_version=expected_schema_version,
        )
        ledger._connection = connection
        return ledger

    def __enter__(self) -> Self:
        self._ensure_active()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.dispose()

    def dispose(self) -> None:
        if self._disposed:
            return
        if self._owns_engine:
            try:
                self._engine.dispose()
            except SQLAlchemyError as exc:
                raise self._translate_error(exc) from exc
        self._disposed = True

    def ping(self) -> bool:
        def operation(connection: Connection) -> bool:
            result = connection.execute(select(literal(1))).scalar_one()
            return int(result) == 1

        return self._read(operation)

    def validate_schema(self) -> None:
        def operation(connection: Connection) -> None:
            version = connection.execute(
                select(func.max(schema_versions.c.version))
            ).scalar_one_or_none()

            if version is None:
                raise LedgerSchemaError("schema_versions contains no applied version")

            actual_version = int(version)
            if actual_version != self._expected_schema_version:
                raise LedgerSchemaError(
                    "incompatible PostgreSQL ledger schema version: "
                    f"expected {self._expected_schema_version}, got {actual_version}"
                )

            for table in _LEDGER_TABLES:
                connection.execute(select(*table.c).limit(0))

        self._read(operation)

    def append_snapshot(self, snapshot: MarketSnapshot) -> None:
        snapshot_row, quote_rows = snapshot_to_rows(snapshot)

        def operation(connection: Connection) -> None:
            connection.execute(insert(market_snapshots), snapshot_row)
            if quote_rows:
                connection.execute(insert(price_quotes), list(quote_rows))

        self._write(
            operation,
            identifier_name="snapshot_id",
            identifier=snapshot.snapshot_id,
        )

    def get_snapshot(self, snapshot_id: str) -> MarketSnapshot | None:
        def operation(connection: Connection) -> MarketSnapshot | None:
            snapshot_row = (
                connection.execute(
                    select(market_snapshots).where(market_snapshots.c.snapshot_id == snapshot_id)
                )
                .mappings()
                .one_or_none()
            )
            if snapshot_row is None:
                return None

            quote_rows = (
                connection.execute(
                    select(price_quotes)
                    .where(price_quotes.c.snapshot_id == snapshot_id)
                    .order_by(price_quotes.c.quote_position)
                )
                .mappings()
                .all()
            )
            return snapshot_from_rows(snapshot_row, quote_rows)

        return self._read(operation)

    def append_forecast(self, forecast: Forecast) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(insert(forecasts), forecast_to_row(forecast))

        self._write(
            operation,
            identifier_name="forecast_id",
            identifier=forecast.forecast_id,
        )

    def get_forecast(self, forecast_id: str) -> Forecast | None:
        def operation(connection: Connection) -> Forecast | None:
            row = (
                connection.execute(select(forecasts).where(forecasts.c.forecast_id == forecast_id))
                .mappings()
                .one_or_none()
            )
            return None if row is None else forecast_from_row(row)

        return self._read(operation)

    def append_resolution(self, resolution: ForecastResolution) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(
                insert(forecast_resolutions),
                resolution_to_row(resolution),
            )

        self._write(
            operation,
            identifier_name="resolution_id",
            identifier=resolution.resolution_id,
            constraint_identifiers={
                "forecast_resolutions_pkey": resolution.resolution_id,
                "forecast_resolutions_forecast_id_key": resolution.forecast_id,
            },
        )

    def get_resolution(self, resolution_id: str) -> ForecastResolution | None:
        def operation(connection: Connection) -> ForecastResolution | None:
            row = (
                connection.execute(
                    select(forecast_resolutions).where(
                        forecast_resolutions.c.resolution_id == resolution_id
                    )
                )
                .mappings()
                .one_or_none()
            )
            return None if row is None else resolution_from_row(row)

        return self._read(operation)

    def append_decision(self, decision: Decision) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(insert(decisions), decision_to_row(decision))

        self._write(
            operation,
            identifier_name="decision_id",
            identifier=decision.decision_id,
        )

    def get_decision(self, decision_id: str) -> Decision | None:
        def operation(connection: Connection) -> Decision | None:
            row = (
                connection.execute(select(decisions).where(decisions.c.decision_id == decision_id))
                .mappings()
                .one_or_none()
            )
            return None if row is None else decision_from_row(row)

        return self._read(operation)

    def read_calibration_rows(
        self,
        filters: CalibrationReportFilters | None = None,
    ) -> tuple[CalibrationReadRow, ...]:
        effective_filters = filters or CalibrationReportFilters()
        statement = select(
            *(column.label(f"decision__{column.name}") for column in decisions.c),
            *(column.label(f"forecast__{column.name}") for column in forecasts.c),
            *(column.label(f"resolution__{column.name}") for column in forecast_resolutions.c),
            market_snapshots.c.domain.label("snapshot__domain"),
            market_snapshots.c.market_type.label("snapshot__market_type"),
        ).select_from(
            decisions.join(
                forecasts,
                decisions.c.forecast_id == forecasts.c.forecast_id,
            )
            .join(
                market_snapshots,
                decisions.c.snapshot_id == market_snapshots.c.snapshot_id,
            )
            .outerjoin(
                forecast_resolutions,
                forecasts.c.forecast_id == forecast_resolutions.c.forecast_id,
            )
        )

        if effective_filters.created_at_from is not None:
            statement = statement.where(decisions.c.created_at >= effective_filters.created_at_from)
        if effective_filters.created_at_before is not None:
            statement = statement.where(
                decisions.c.created_at < effective_filters.created_at_before
            )
        if effective_filters.model_version is not None:
            statement = statement.where(
                forecasts.c.model_version == effective_filters.model_version
            )
        if effective_filters.domain is not None:
            statement = statement.where(market_snapshots.c.domain == effective_filters.domain.value)
        if effective_filters.market_type is not None:
            statement = statement.where(
                market_snapshots.c.market_type == effective_filters.market_type.value
            )
        if effective_filters.action is not None:
            statement = statement.where(decisions.c.action == effective_filters.action.value)

        statement = statement.order_by(decisions.c.created_at.asc(), decisions.c.decision_id.asc())

        def operation(connection: Connection) -> tuple[CalibrationReadRow, ...]:
            rows = connection.execute(statement).mappings().all()
            reconstructed: list[CalibrationReadRow] = []
            for row in rows:
                decision_row = {
                    column.name: row[f"decision__{column.name}"] for column in decisions.c
                }
                forecast_row = {
                    column.name: row[f"forecast__{column.name}"] for column in forecasts.c
                }
                resolution_row = {
                    column.name: row[f"resolution__{column.name}"]
                    for column in forecast_resolutions.c
                }
                reconstructed.append(
                    CalibrationReadRow(
                        decision=decision_from_row(decision_row),
                        forecast=forecast_from_row(forecast_row),
                        resolution=(
                            None
                            if resolution_row["resolution_id"] is None
                            else resolution_from_row(resolution_row)
                        ),
                        domain=Domain(row["snapshot__domain"]),
                        market_type=MarketType(row["snapshot__market_type"]),
                    )
                )
            return tuple(reconstructed)

        return self._read(operation)

    def append_order(self, order: OrderRequest) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(insert(orders), order_to_row(order))

        self._write(
            operation,
            identifier_name="order_id",
            identifier=order.order_id,
        )

    def get_order(self, order_id: str) -> OrderRequest | None:
        def operation(connection: Connection) -> OrderRequest | None:
            row = (
                connection.execute(select(orders).where(orders.c.order_id == order_id))
                .mappings()
                .one_or_none()
            )
            return None if row is None else order_from_row(row)

        return self._read(operation)

    def append_receipt(self, receipt: ExecutionReceipt) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(
                insert(execution_receipts),
                receipt_to_row(receipt),
            )

        self._write(
            operation,
            identifier_name="receipt_id",
            identifier=receipt.receipt_id,
        )

    def get_receipt(self, receipt_id: str) -> ExecutionReceipt | None:
        def operation(connection: Connection) -> ExecutionReceipt | None:
            row = (
                connection.execute(
                    select(execution_receipts).where(execution_receipts.c.receipt_id == receipt_id)
                )
                .mappings()
                .one_or_none()
            )
            return None if row is None else receipt_from_row(row)

        return self._read(operation)

    def append_settlement(self, settlement: Settlement) -> None:
        def operation(connection: Connection) -> None:
            connection.execute(
                insert(settlements),
                settlement_to_row(settlement),
            )

        self._write(
            operation,
            identifier_name="settlement_id",
            identifier=settlement.settlement_id,
        )

    def get_settlement(self, settlement_id: str) -> Settlement | None:
        def operation(connection: Connection) -> Settlement | None:
            row = (
                connection.execute(
                    select(settlements).where(settlements.c.settlement_id == settlement_id)
                )
                .mappings()
                .one_or_none()
            )
            return None if row is None else settlement_from_row(row)

        return self._read(operation)

    def atomic(self) -> AbstractContextManager[Ledger]:
        return self._atomic()

    @contextmanager
    def _atomic(self) -> Iterator[Ledger]:
        self._ensure_active()

        if self._connection is not None:
            try:
                with self._connection.begin_nested():
                    yield self
            except SQLAlchemyError as exc:
                raise self._translate_error(exc) from exc
            return

        try:
            with self._engine.connect() as connection, connection.begin():
                yield self._bound(
                    self._engine,
                    connection,
                    expected_schema_version=self._expected_schema_version,
                )
        except SQLAlchemyError as exc:
            raise self._translate_error(exc) from exc

    def _read[T](self, operation: Callable[[Connection], T]) -> T:
        self._ensure_active()

        if self._connection is not None:
            try:
                return operation(self._connection)
            except LedgerError:
                raise
            except SQLAlchemyError as exc:
                raise self._translate_error(exc) from exc
            except (KeyError, TypeError, ValueError) as exc:
                raise LedgerSchemaError(
                    "PostgreSQL ledger row is incompatible with the domain model"
                ) from exc

        try:
            with self._engine.connect() as connection:
                return operation(connection)
        except LedgerError:
            raise
        except SQLAlchemyError as exc:
            raise self._translate_error(exc) from exc
        except (KeyError, TypeError, ValueError) as exc:
            raise LedgerSchemaError(
                "PostgreSQL ledger row is incompatible with the domain model"
            ) from exc

    def _write(
        self,
        operation: Callable[[Connection], None],
        *,
        identifier_name: str,
        identifier: str,
        constraint_identifiers: Mapping[str, str] | None = None,
    ) -> None:
        self._ensure_active()

        if self._connection is not None:
            try:
                operation(self._connection)
            except SQLAlchemyError as exc:
                raise self._translate_error(
                    exc,
                    identifier_name=identifier_name,
                    identifier=identifier,
                    constraint_identifiers=constraint_identifiers,
                ) from exc
            return

        try:
            with self._engine.begin() as connection:
                operation(connection)
        except SQLAlchemyError as exc:
            raise self._translate_error(
                exc,
                identifier_name=identifier_name,
                identifier=identifier,
                constraint_identifiers=constraint_identifiers,
            ) from exc

    def _ensure_active(self) -> None:
        if self._disposed:
            raise LedgerUnavailableError("PostgreSQL ledger engine is disposed")

    @staticmethod
    def _translate_error(
        exc: SQLAlchemyError,
        *,
        identifier_name: str | None = None,
        identifier: str | None = None,
        constraint_identifiers: Mapping[str, str] | None = None,
    ) -> LedgerError:
        sqlstate = _sqlstate(exc)

        if isinstance(exc, IntegrityError) and sqlstate == "23505":
            constraint_name = _constraint_name(exc)
            resolved_name = _CONSTRAINT_IDENTIFIERS.get(
                constraint_name or "",
                identifier_name or "identifier",
            )
            resolved_identifier = (
                constraint_identifiers.get(constraint_name, identifier or "unknown")
                if constraint_identifiers is not None and constraint_name is not None
                else identifier or "unknown"
            )
            if constraint_name == "forecast_resolutions_forecast_id_key":
                return LedgerConflictError(f"forecast_id already resolved: {resolved_identifier}")
            return LedgerConflictError(f"duplicate {resolved_name}: {resolved_identifier}")

        if (
            isinstance(
                exc,
                OperationalError | InterfaceError | SQLAlchemyTimeoutError,
            )
            or (sqlstate is not None and sqlstate.startswith("08"))
            or (isinstance(exc, DBAPIError) and exc.connection_invalidated)
        ):
            return LedgerUnavailableError("PostgreSQL ledger is unavailable")

        if isinstance(exc, ProgrammingError) or (
            sqlstate is not None and (sqlstate.startswith("42") or sqlstate.startswith("3F"))
        ):
            return LedgerSchemaError("PostgreSQL ledger schema is missing or incompatible")

        return LedgerError("PostgreSQL ledger operation failed")


def _sqlstate(exc: SQLAlchemyError) -> str | None:
    if not isinstance(exc, DBAPIError):
        return None

    value = getattr(exc.orig, "sqlstate", None)
    if value is None:
        value = getattr(exc.orig, "pgcode", None)
    return None if value is None else str(value)


def _constraint_name(exc: SQLAlchemyError) -> str | None:
    if not isinstance(exc, DBAPIError):
        return None

    diagnostics = getattr(exc.orig, "diag", None)
    if diagnostics is None:
        return None

    value = getattr(diagnostics, "constraint_name", None)
    return None if value is None else str(value)
