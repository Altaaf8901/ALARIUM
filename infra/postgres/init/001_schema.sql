BEGIN;

CREATE TABLE IF NOT EXISTS schema_versions (
    version INTEGER PRIMARY KEY CHECK (version > 0),
    description TEXT NOT NULL CHECK (btrim(description) <> ''),
    applied_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO schema_versions (version, description)
VALUES (1, 'append-only PostgreSQL ledger foundation')
ON CONFLICT (version) DO NOTHING;

CREATE TABLE IF NOT EXISTS market_snapshots (
    snapshot_id TEXT PRIMARY KEY,
    event_id TEXT NOT NULL,
    contract_id TEXT NOT NULL,
    domain TEXT NOT NULL CHECK (
        domain IN (
            'sports',
            'politics',
            'weather',
            'economics',
            'entertainment',
            'esports',
            'other'
        )
    ),
    market_type TEXT NOT NULL CHECK (
        market_type IN (
            'binary',
            'moneyline',
            'spread',
            'total',
            'prop',
            'multi_outcome'
        )
    ),
    event_start_at TIMESTAMPTZ NOT NULL,
    captured_at TIMESTAMPTZ NOT NULL,
    jurisdiction TEXT NOT NULL,
    settlement_rules_hash TEXT NOT NULL CHECK (
        settlement_rules_hash ~ '^[0-9A-Fa-f]{64}$'
    ),
    source_quality NUMERIC NOT NULL CHECK (source_quality BETWEEN 0 AND 1),
    outcome_ids JSONB NOT NULL CHECK (
        jsonb_typeof(outcome_ids) = 'array'
        AND jsonb_array_length(outcome_ids) >= 2
    ),
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb CHECK (
        jsonb_typeof(metadata) = 'object'
    ),
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS market_snapshots_contract_time_idx
    ON market_snapshots (contract_id, captured_at DESC);

CREATE TABLE IF NOT EXISTS price_quotes (
    quote_id TEXT PRIMARY KEY,
    snapshot_id TEXT NOT NULL REFERENCES market_snapshots(snapshot_id),
    quote_position INTEGER NOT NULL CHECK (quote_position >= 0),
    venue_id TEXT NOT NULL,
    outcome_id TEXT NOT NULL,
    decimal_odds NUMERIC NOT NULL CHECK (decimal_odds > 1),
    available_size NUMERIC NOT NULL CHECK (available_size >= 0),
    commission_rate NUMERIC NOT NULL CHECK (
        commission_rate >= 0 AND commission_rate < 1
    ),
    observed_at TIMESTAMPTZ NOT NULL,
    received_at TIMESTAMPTZ NOT NULL,
    currency TEXT NOT NULL CHECK (char_length(currency) = 3),
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (snapshot_id, quote_position),
    CHECK (received_at >= observed_at)
);

CREATE INDEX IF NOT EXISTS price_quotes_lookup_idx
    ON price_quotes (venue_id, outcome_id, received_at DESC);

CREATE TABLE IF NOT EXISTS forecasts (
    forecast_id TEXT PRIMARY KEY,
    contract_id TEXT NOT NULL,
    outcome_id TEXT NOT NULL,
    as_of TIMESTAMPTZ NOT NULL,
    model_version TEXT NOT NULL,
    feature_version TEXT NOT NULL,
    trained_through TIMESTAMPTZ NOT NULL,
    probability_mean NUMERIC NOT NULL CHECK (probability_mean BETWEEN 0 AND 1),
    probability_lower NUMERIC NOT NULL CHECK (probability_lower BETWEEN 0 AND 1),
    probability_upper NUMERIC NOT NULL CHECK (probability_upper BETWEEN 0 AND 1),
    market_probability NUMERIC NOT NULL CHECK (market_probability BETWEEN 0 AND 1),
    uncertainty_score NUMERIC NOT NULL CHECK (uncertainty_score BETWEEN 0 AND 1),
    explanation_codes JSONB NOT NULL DEFAULT '[]'::jsonb CHECK (
        jsonb_typeof(explanation_codes) = 'array'
    ),
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (probability_lower <= probability_mean),
    CHECK (probability_mean <= probability_upper),
    CHECK (trained_through <= as_of)
);

CREATE INDEX IF NOT EXISTS forecasts_contract_time_idx
    ON forecasts (contract_id, outcome_id, as_of DESC);

CREATE TABLE IF NOT EXISTS decisions (
    decision_id TEXT PRIMARY KEY,
    snapshot_id TEXT NOT NULL REFERENCES market_snapshots(snapshot_id),
    forecast_id TEXT NOT NULL REFERENCES forecasts(forecast_id),
    event_id TEXT NOT NULL,
    contract_id TEXT NOT NULL,
    outcome_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL,
    action TEXT NOT NULL CHECK (
        action IN ('NO_BET', 'BET', 'HEDGE', 'ARBITRAGE')
    ),
    quote_id TEXT REFERENCES price_quotes(quote_id),
    venue_id TEXT,
    offered_decimal_odds NUMERIC,
    mean_net_ev NUMERIC,
    conservative_net_ev NUMERIC,
    proposed_stake NUMERIC NOT NULL DEFAULT 0 CHECK (proposed_stake >= 0),
    approved_stake NUMERIC NOT NULL DEFAULT 0 CHECK (approved_stake >= 0),
    rejection_reasons JSONB NOT NULL DEFAULT '[]'::jsonb CHECK (
        jsonb_typeof(rejection_reasons) = 'array'
    ),
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (action <> 'BET' OR approved_stake > 0),
    CHECK (action <> 'NO_BET' OR approved_stake = 0)
);

CREATE INDEX IF NOT EXISTS decisions_event_time_idx
    ON decisions (event_id, created_at DESC);

CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    decision_id TEXT NOT NULL REFERENCES decisions(decision_id),
    event_id TEXT NOT NULL,
    contract_id TEXT NOT NULL,
    outcome_id TEXT NOT NULL,
    mode TEXT NOT NULL DEFAULT 'paper' CHECK (mode = 'paper'),
    quote_id TEXT NOT NULL REFERENCES price_quotes(quote_id),
    venue_id TEXT NOT NULL,
    requested_stake NUMERIC NOT NULL CHECK (requested_stake > 0),
    requested_decimal_odds NUMERIC NOT NULL CHECK (requested_decimal_odds > 1),
    submitted_at TIMESTAMPTZ NOT NULL,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS orders_decision_time_idx
    ON orders (decision_id, submitted_at DESC);

CREATE TABLE IF NOT EXISTS execution_receipts (
    receipt_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(order_id),
    status TEXT NOT NULL CHECK (
        status IN (
            'rejected',
            'proposed',
            'filled',
            'partially_filled',
            'cancelled'
        )
    ),
    filled_stake NUMERIC NOT NULL CHECK (filled_stake >= 0),
    filled_decimal_odds NUMERIC,
    executed_at TIMESTAMPTZ NOT NULL,
    message TEXT NOT NULL DEFAULT '',
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (status <> 'filled' OR filled_stake > 0)
);

CREATE INDEX IF NOT EXISTS execution_receipts_order_time_idx
    ON execution_receipts (order_id, executed_at DESC);

CREATE TABLE IF NOT EXISTS settlements (
    settlement_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(order_id),
    result TEXT NOT NULL CHECK (result IN ('win', 'loss', 'void', 'push')),
    stake NUMERIC NOT NULL CHECK (stake >= 0),
    decimal_odds NUMERIC,
    pnl NUMERIC NOT NULL,
    settled_at TIMESTAMPTZ NOT NULL,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS audit_events (
    audit_id BIGSERIAL PRIMARY KEY,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    actor TEXT NOT NULL,
    event_type TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    payload JSONB NOT NULL DEFAULT '{}'::jsonb CHECK (
        jsonb_typeof(payload) = 'object'
    )
);

COMMENT ON TABLE audit_events IS
    'Append-only audit stream. Corrections must be new rows; historical rows are never updated.';

CREATE OR REPLACE FUNCTION reject_append_only_mutation()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    RAISE EXCEPTION
        'append-only table "%" rejects %',
        TG_TABLE_NAME,
        TG_OP
        USING ERRCODE = '55000';
    RETURN NULL;
END;
$$;

CREATE OR REPLACE FUNCTION record_ledger_insert()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    record_payload JSONB := to_jsonb(NEW);
    record_id TEXT;
BEGIN
    record_id := record_payload ->> TG_ARGV[0];

    IF record_id IS NULL OR record_id = '' THEN
        RAISE EXCEPTION
            'audit identifier column "%" is missing for table "%"',
            TG_ARGV[0],
            TG_TABLE_NAME
            USING ERRCODE = '23502';
    END IF;

    INSERT INTO audit_events (
        actor,
        event_type,
        entity_type,
        entity_id,
        payload
    )
    VALUES (
        current_user,
        'INSERT',
        TG_TABLE_NAME,
        record_id,
        record_payload
    );

    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER schema_versions_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON schema_versions
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER market_snapshots_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON market_snapshots
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER price_quotes_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON price_quotes
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER forecasts_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON forecasts
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER decisions_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON decisions
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER orders_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON orders
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER execution_receipts_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON execution_receipts
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER settlements_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON settlements
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER audit_events_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON audit_events
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER market_snapshots_audit_insert
AFTER INSERT ON market_snapshots
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('snapshot_id');

CREATE OR REPLACE TRIGGER price_quotes_audit_insert
AFTER INSERT ON price_quotes
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('quote_id');

CREATE OR REPLACE TRIGGER forecasts_audit_insert
AFTER INSERT ON forecasts
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('forecast_id');

CREATE OR REPLACE TRIGGER decisions_audit_insert
AFTER INSERT ON decisions
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('decision_id');

CREATE OR REPLACE TRIGGER orders_audit_insert
AFTER INSERT ON orders
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('order_id');

CREATE OR REPLACE TRIGGER execution_receipts_audit_insert
AFTER INSERT ON execution_receipts
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('receipt_id');

CREATE OR REPLACE TRIGGER settlements_audit_insert
AFTER INSERT ON settlements
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('settlement_id');

COMMIT;
