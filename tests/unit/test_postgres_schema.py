import re
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[2] / "infra" / "postgres" / "init" / "001_schema.sql"

LEDGER_TABLES = (
    "market_snapshots",
    "price_quotes",
    "forecasts",
    "decisions",
    "orders",
    "execution_receipts",
    "settlements",
)

IMMUTABLE_TABLES = (
    "schema_versions",
    *LEDGER_TABLES,
    "audit_events",
)


def _schema() -> str:
    return SCHEMA_PATH.read_text(encoding="utf-8")


def _compact(value: str) -> str:
    return " ".join(value.split())


def _table_body(schema: str, table_name: str) -> str:
    match = re.search(
        rf"CREATE TABLE IF NOT EXISTS {table_name} \((.*?)\n\);",
        schema,
        flags=re.DOTALL,
    )
    if match is None:
        raise AssertionError(f"table not found in schema: {table_name}")
    return match.group(1)


def test_schema_declares_canonical_version_and_expected_tables() -> None:
    schema = _schema()

    assert schema.startswith("BEGIN;\n")
    assert schema.rstrip().endswith("COMMIT;")
    assert "VALUES (1, 'append-only PostgreSQL ledger foundation')" in schema

    declared_tables = set(re.findall(r"CREATE TABLE IF NOT EXISTS ([a-z_]+) \(", schema))
    assert declared_tables == {
        "schema_versions",
        *LEDGER_TABLES,
        "audit_events",
    }


def test_snapshot_quotes_preserve_deterministic_tuple_order() -> None:
    schema = _schema()
    snapshots = _compact(_table_body(schema, "market_snapshots"))
    quotes = _compact(_table_body(schema, "price_quotes"))

    assert "jsonb_array_length(outcome_ids) >= 2" in snapshots
    assert "quote_position INTEGER NOT NULL CHECK (quote_position >= 0)" in quotes
    assert "UNIQUE (snapshot_id, quote_position)" in quotes


def test_orders_and_execution_receipts_are_separate_immutable_records() -> None:
    schema = _schema()
    orders = _compact(_table_body(schema, "orders"))
    receipts = _compact(_table_body(schema, "execution_receipts"))

    for column in (
        "event_id TEXT NOT NULL",
        "contract_id TEXT NOT NULL",
        "outcome_id TEXT NOT NULL",
        "quote_id TEXT NOT NULL REFERENCES price_quotes(quote_id)",
        "venue_id TEXT NOT NULL",
        "requested_stake NUMERIC NOT NULL",
        "requested_decimal_odds NUMERIC NOT NULL",
        "submitted_at TIMESTAMPTZ NOT NULL",
    ):
        assert column in orders

    assert "mode TEXT NOT NULL DEFAULT 'paper' CHECK (mode = 'paper')" in orders
    assert "status TEXT" not in orders
    assert "filled_stake" not in orders
    assert "filled_decimal_odds" not in orders
    assert "executed_at" not in orders

    for column in (
        "receipt_id TEXT PRIMARY KEY",
        "order_id TEXT NOT NULL REFERENCES orders(order_id)",
        "status TEXT NOT NULL",
        "filled_stake NUMERIC NOT NULL",
        "filled_decimal_odds NUMERIC",
        "executed_at TIMESTAMPTZ NOT NULL",
        "message TEXT NOT NULL DEFAULT ''",
    ):
        assert column in receipts


def test_schema_uses_domain_compatible_checks_without_decimal_rounding() -> None:
    schema = _schema()
    compact = _compact(schema)

    assert re.search(r"\bNUMERIC\s*\(", schema) is None

    for value in (
        "sports",
        "politics",
        "weather",
        "economics",
        "entertainment",
        "esports",
        "other",
        "binary",
        "moneyline",
        "spread",
        "total",
        "prop",
        "multi_outcome",
        "NO_BET",
        "BET",
        "HEDGE",
        "ARBITRAGE",
        "rejected",
        "proposed",
        "filled",
        "partially_filled",
        "cancelled",
        "win",
        "loss",
        "void",
        "push",
    ):
        assert f"'{value}'" in compact

    assert "char_length(currency) = 3" in compact
    assert "settlement_rules_hash ~ '^[0-9A-Fa-f]{64}$'" in compact
    assert "ON DELETE CASCADE" not in schema.upper()


def test_every_ledger_table_rejects_mutation() -> None:
    compact = _compact(_schema())

    for table_name in IMMUTABLE_TABLES:
        expected = _compact(
            f"""
            CREATE OR REPLACE TRIGGER {table_name}_reject_mutation
            BEFORE UPDATE OR DELETE OR TRUNCATE ON {table_name}
            FOR EACH STATEMENT
            EXECUTE FUNCTION reject_append_only_mutation();
            """
        )
        assert expected in compact


def test_ledger_inserts_are_audited_without_recursive_audit_trigger() -> None:
    compact = _compact(_schema())

    identifier_columns = {
        "market_snapshots": "snapshot_id",
        "price_quotes": "quote_id",
        "forecasts": "forecast_id",
        "decisions": "decision_id",
        "orders": "order_id",
        "execution_receipts": "receipt_id",
        "settlements": "settlement_id",
    }

    for table_name, identifier_column in identifier_columns.items():
        expected = _compact(
            f"""
            CREATE OR REPLACE TRIGGER {table_name}_audit_insert
            AFTER INSERT ON {table_name}
            FOR EACH ROW
            EXECUTE FUNCTION record_ledger_insert('{identifier_column}');
            """
        )
        assert expected in compact

    assert "audit_events_audit_insert" not in compact
    assert "schema_versions_audit_insert" not in compact
    assert "record_payload JSONB := to_jsonb(NEW)" in compact
    assert "current_user, 'INSERT', TG_TABLE_NAME, record_id, record_payload" in compact
