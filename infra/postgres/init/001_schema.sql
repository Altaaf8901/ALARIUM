BEGIN;

CREATE TABLE IF NOT EXISTS market_snapshots (
    snapshot_id TEXT PRIMARY KEY,
    event_id TEXT NOT NULL,
    contract_id TEXT NOT NULL,
    domain TEXT NOT NULL,
    market_type TEXT NOT NULL,
    event_start_at TIMESTAMPTZ NOT NULL,
    captured_at TIMESTAMPTZ NOT NULL,
    jurisdiction TEXT NOT NULL,
    settlement_rules_hash CHAR(64) NOT NULL,
    source_quality NUMERIC(9, 8) NOT NULL CHECK (source_quality BETWEEN 0 AND 1),
    outcome_ids JSONB NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS market_snapshots_contract_time_idx
    ON market_snapshots (contract_id, captured_at DESC);

CREATE TABLE IF NOT EXISTS price_quotes (
    quote_id TEXT PRIMARY KEY,
    snapshot_id TEXT NOT NULL REFERENCES market_snapshots(snapshot_id),
    venue_id TEXT NOT NULL,
    outcome_id TEXT NOT NULL,
    decimal_odds NUMERIC(20, 8) NOT NULL CHECK (decimal_odds > 1),
    available_size NUMERIC(20, 2) NOT NULL CHECK (available_size >= 0),
    commission_rate NUMERIC(9, 8) NOT NULL CHECK (commission_rate >= 0 AND commission_rate < 1),
    observed_at TIMESTAMPTZ NOT NULL,
    received_at TIMESTAMPTZ NOT NULL,
    currency CHAR(3) NOT NULL,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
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
    probability_mean NUMERIC(9, 8) NOT NULL CHECK (probability_mean BETWEEN 0 AND 1),
    probability_lower NUMERIC(9, 8) NOT NULL CHECK (probability_lower BETWEEN 0 AND 1),
    probability_upper NUMERIC(9, 8) NOT NULL CHECK (probability_upper BETWEEN 0 AND 1),
    market_probability NUMERIC(9, 8) NOT NULL CHECK (market_probability BETWEEN 0 AND 1),
    uncertainty_score NUMERIC(9, 8) NOT NULL CHECK (uncertainty_score BETWEEN 0 AND 1),
    explanation_codes JSONB NOT NULL DEFAULT '[]'::jsonb,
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
    action TEXT NOT NULL,
    quote_id TEXT REFERENCES price_quotes(quote_id),
    venue_id TEXT,
    offered_decimal_odds NUMERIC(20, 8),
    mean_net_ev NUMERIC(20, 10),
    conservative_net_ev NUMERIC(20, 10),
    proposed_stake NUMERIC(20, 2) NOT NULL DEFAULT 0,
    approved_stake NUMERIC(20, 2) NOT NULL DEFAULT 0,
    rejection_reasons JSONB NOT NULL DEFAULT '[]'::jsonb,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (proposed_stake >= 0),
    CHECK (approved_stake >= 0)
);

CREATE INDEX IF NOT EXISTS decisions_event_time_idx
    ON decisions (event_id, created_at DESC);

CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    decision_id TEXT NOT NULL REFERENCES decisions(decision_id),
    mode TEXT NOT NULL,
    quote_id TEXT NOT NULL REFERENCES price_quotes(quote_id),
    venue_id TEXT NOT NULL,
    requested_stake NUMERIC(20, 2) NOT NULL CHECK (requested_stake > 0),
    requested_decimal_odds NUMERIC(20, 8) NOT NULL CHECK (requested_decimal_odds > 1),
    submitted_at TIMESTAMPTZ NOT NULL,
    status TEXT NOT NULL,
    filled_stake NUMERIC(20, 2) NOT NULL DEFAULT 0 CHECK (filled_stake >= 0),
    filled_decimal_odds NUMERIC(20, 8),
    executed_at TIMESTAMPTZ,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS settlements (
    settlement_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(order_id),
    result TEXT NOT NULL,
    stake NUMERIC(20, 2) NOT NULL CHECK (stake >= 0),
    decimal_odds NUMERIC(20, 8),
    pnl NUMERIC(20, 2) NOT NULL,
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
    payload JSONB NOT NULL DEFAULT '{}'::jsonb
);

COMMENT ON TABLE audit_events IS
    'Append-only audit stream. Corrections must be new rows; historical rows are never updated.';

COMMIT;
