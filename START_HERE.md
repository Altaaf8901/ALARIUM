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

- Typed Python package and HTTP/CLI boundaries.
- Conservative value and arbitrage calculations.
- Market-price baseline, calibration utilities, and forecaster registry.
- Fractional-Kelly sizing, exposure caps, daily-loss limit, and kill switch.
- Freshness, source-quality, jurisdiction, venue, and live-mode firewall checks.
- Deterministic paper executor and settlement/scoring primitives.
- PostgreSQL foundation, Docker configuration, CI, and more than 40 automated tests.
- No live venue adapter and no committed credentials.

## Correct next milestone

Complete V0 persistence and reporting, then select exactly one lawful, liquid, pre-event binary
market family for V1. Do not add “everything” at once. Each domain must earn promotion through
its own point-in-time data audit, model card, calibration report, and paper sample.

## Repository rules

- `NO_BET` is a successful, expected result.
- No model can raise stake or loss limits.
- No live adapter enters this repository without a separate threat model and approval record.
- Forecasts, decisions, orders, and settlements are append-only records.
- Never tune against the locked holdout or overwrite historical market data.
