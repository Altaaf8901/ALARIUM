# Start here

This is the canonical ALARIUM v0.1.0 foundation. It replaces ad hoc project layouts and should
become the root of the official repository.

## First local setup

```bash
git init -b main
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
make verify
```

Read these documents in order:

1. `README.md` — mission, commands, and repository map.
2. `docs/PRODUCT_SPEC.md` — product boundaries and success measures.
3. `docs/ARCHITECTURE.md` — modules, trust boundaries, and invariants.
4. `docs/RISK_POLICY.md` — controls that may never be bypassed.
5. `docs/VALIDATION_PROTOCOL.md` — evidence required before promotion.
6. `docs/ROADMAP.md` — staged implementation sequence.

## Current state

V0 is formally closed as the paper foundation for subsequent milestones.

- Typed Python package and HTTP/CLI boundaries.
- Conservative value and arbitrage calculations.
- Market-price baseline, calibration utilities, and forecaster registry.
- Fractional-Kelly sizing, exposure caps, daily-loss limit, and kill switch.
- Freshness, source-quality, jurisdiction, venue, and live-mode firewall checks.
- Deterministic paper executor and settlement/scoring primitives.
- Append-only PostgreSQL ledger persistence and immutable forecast-resolution persistence.
- Read-only calibration reporting with deterministic metrics and CLI rendering.
- Repository hardening with full-history Gitleaks scanning, dependency auditing, safer CI
  credential handling, loopback-only local PostgreSQL exposure, and ignored local environment
  overrides.
- No live venue adapter and no committed credentials.

## Run a calibration report

Calibration reporting reads existing PostgreSQL records; it does not ingest outcomes or write to
the ledger. Start the local PostgreSQL service:

```bash
docker compose up -d postgres
```

Configure the local database URL:

```bash
export ALARIUM_DATABASE_URL='postgresql+psycopg://alarium:alarium@127.0.0.1:5432/alarium'
```

Render the default human-readable report:

```bash
alarium report calibration
```

Request deterministic machine-readable output:

```bash
alarium report calibration --format json
```

An empty report can be valid when no persisted decision rows match the selected filters.
Unresolved rows remain visible in population counts and rejection-reason frequencies, but they
do not affect scored metrics. Reporting remains read-only, execution remains paper-only, and the
safe default remains `ALARIUM_LIVE_ENABLED=false`.

## Current milestone

Provider-neutral contracts for the frozen NBA Regular Season full-game moneyline family are defined
in `src/alarium/data/source_contracts.py`.

The V1 source roles are conditionally selected for later licensed preflight: The Odds API and
SportsDataIO for the two independent price roles, and Sportradar NBA API v8 for the authoritative
event and outcome role. Sportradar's NBA league reference game identifier is the candidate
canonical event key, subject to licensed sample validation.

These are audit selections only. No provider adapter, credential, HTTP behavior, SDK, scraping,
polling, persistence adapter, production ingestion, event matching, reconciliation, model
training, arbitrage, or live execution is authorized. Licensing, payload, timestamp, historical
coverage, identity, market-rules, retention, security, and separate implementation-approval gates
remain open.

Direct automated use of NBA.com, undocumented NBA website endpoints, and NBA.com scraping remains
blocked without explicit permission or a separately approved legal and licensing determination.

## Repository rules

- `NO_BET` is a successful, expected result.
- No model can raise stake or loss limits.
- No live adapter enters this repository without a separate threat model and approval record.
- Forecasts, decisions, orders, and settlements are append-only records.
- Never tune against the locked holdout or overwrite historical market data.
