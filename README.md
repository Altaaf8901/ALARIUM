# ALARIUM

**Abstention-led probabilistic market intelligence and risk management.**

ALARIUM is a typed, auditable Python platform for ingesting market prices, producing calibrated forecasts, evaluating conservative expected value, enforcing portfolio limits, and paper-executing approved decisions.

> **Current status:** v0.1.0 foundation. Paper trading only. No live wagering connector is included or enabled.

## Product doctrine

ALARIUM is not a “guaranteed winner” bot. Its primary action is `NO_BET`. A position is considered only when the lower-bound expected value remains positive after commission, quote freshness, uncertainty, liquidity, and portfolio exposure are accounted for.

The system is organized around five non-negotiable principles:

1. **Market prices are the baseline.** Models estimate residual mispricing rather than ignoring market information.
2. **Calibration beats bravado.** Forecast probabilities must be reliable out of sample.
3. **Abstention is a first-class output.** Weak, stale, ambiguous, or correlated opportunities are rejected.
4. **Risk has veto power.** The risk engine can block every proposed position.
5. **Every decision is reconstructable.** Inputs, model versions, rules, reasons, and execution outcomes are recorded.

## Quick start

Requirements: Python 3.12+. Begin with [`START_HERE.md`](START_HERE.md).

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"

pytest
alarium demo
```

Run the local API:

```bash
alarium api --reload
```

Then inspect `http://127.0.0.1:8000/docs`.

## Repository map

```text
ALARIUM/
├── src/alarium/              # Production package
│   ├── core/                 # Canonical domain objects and identifiers
│   ├── data/                 # Validation, normalization, repositories
│   ├── markets/              # Implied probability, de-vigging, rules
│   ├── forecasting/          # Forecast contracts, calibration, registry, uncertainty
│   ├── domains/              # Specialized domain/market-family implementations
│   ├── strategies/           # Value, arbitrage, abstention
│   ├── portfolio/            # Kelly sizing, exposure, risk vetoes
│   ├── execution/            # Firewall and paper executor
│   ├── settlement/           # Reconciliation and performance metrics
│   ├── services/             # Application orchestration
│   └── api/                  # FastAPI boundary
├── tests/                    # Unit and integration tests
├── configs/                  # Versioned defaults and risk policies
├── docs/                     # Architecture, contracts, roadmap, operations
├── infra/postgres/init/      # Initial append-oriented database schema
├── scripts/                  # Repository and demo utilities
├── data/                     # Local data zones; payloads are git-ignored
└── .github/                  # CI and contribution templates
```

## Decision flow

```text
Market snapshot
      │
      ▼
Schema + freshness validation
      │
      ▼
Domain forecaster → calibrated probability interval
      │
      ▼
Conservative net-EV assessment
      │
      ▼
Abstention checks
      │
      ▼
Portfolio risk engine
      │
      ├── reject → NO_BET + reason codes
      │
      └── approve → signed decision proposal
                         │
                         ▼
                 execution firewall
                         │
                         ▼
                    paper executor
```

## Safe default configuration

The checked-in paper profile starts with deliberately conservative limits:

- 0.10 fractional Kelly.
- 0.25% maximum bankroll allocation per position.
- 1.00% maximum exposure per event.
- 2.00% daily loss kill switch.
- 1.00% minimum lower-bound net edge.
- 30-second maximum quote age and 5-minute maximum forecast age.
- Live execution disabled.

These are engineering defaults, not a claim that any strategy is profitable.

## Commands

```bash
alarium version             # Print package version
alarium config-check        # Validate the selected YAML profile
alarium demo                # Run a deterministic paper-decision example
alarium api --reload        # Start the local API
alarium report calibration  # Render persisted calibration metrics as text
alarium report calibration --format json  # Render deterministic JSON

make test                   # Run test suite
make lint                   # Ruff checks
make format                 # Ruff formatter
make typecheck              # Mypy
make verify                 # Lint, typecheck, tests, repository checks
make build                  # Verified wheel and source distribution
```

## Configuration

Configuration is loaded from `configs/base.yaml` and an optional overlay, such as `configs/paper.yaml`.

```bash
export ALARIUM_CONFIG=configs/paper.yaml
alarium config-check
```

Secrets belong in the environment or a managed secret store. They must never be committed.

## Calibration reporting

`alarium report calibration` reads persisted decisions, forecasts, market snapshots, and
optional forecast resolutions from PostgreSQL. It renders a human-readable report by default;
use `--format json` for deterministic, machine-readable JSON. The JSON output preserves stable
field and tuple ordering and adds no generated timestamp, runtime duration, or database metadata.

The command requires a PostgreSQL database URL supplied through `ALARIUM_DATABASE_URL` or an
application configuration file. It does not silently fall back to an empty in-memory ledger. For
local development with the repository's Docker database:

```bash
export ALARIUM_DATABASE_URL='postgresql+psycopg://alarium:alarium@127.0.0.1:5432/alarium'

alarium report calibration
alarium report calibration --format json
```

These are local example credentials, not production credentials.

The reporting command supports these options:

- `--created-at-from`: inclusive lower boundary on `Decision.created_at`.
- `--created-at-before`: exclusive upper boundary on `Decision.created_at`.
- `--model-version`: select one persisted forecast model version.
- `--domain`: select an existing domain enum value, such as `sports`.
- `--market-type`: select an existing market type, such as `binary`.
- `--action`: select an existing decision action, such as `BET` or `NO_BET`.
- `--config`: load an optional YAML configuration overlay.
- `--format`: choose `text` or `json`; `text` is the default.

Datetime filters must be timezone-aware ISO 8601 values. Supplied filters combine with logical
AND. For example:

```bash
alarium report calibration \
  --created-at-from '2026-07-01T00:00:00Z' \
  --created-at-before '2026-08-01T00:00:00Z' \
  --model-version 'model@1' \
  --domain sports \
  --market-type binary \
  --action BET \
  --format json
```

The report includes total rows, total distinct decisions, BET and NO_BET counts, decision
coverage, settled and unresolved counts, correct and incorrect counts, accuracy, Brier score,
binary log loss, mean forecast probability, observed positive-outcome rate, ten calibration
buckets, expected calibration error, rejection-reason frequencies, and an
accuracy-versus-coverage curve with an explicit point for every retained sample count.

Decision coverage is `BET / (BET + NO_BET)`; other action types do not enter its denominator.
Unresolved forecasts remain visible in population and rejection-reason counts but are excluded
from correctness, proper scoring, probability/outcome aggregates, calibration buckets, expected
calibration error, and the accuracy-versus-coverage curve. Original probabilities are passed to
the scoring utilities; clipping occurs only inside binary log-loss calculation.

All ten fixed buckets are always shown: `[0, 0.1)` through `[0.9, 1]`. Internal boundaries enter
the bucket beginning at that boundary, `0.0` enters the first bucket, and `1.0` enters the final
bucket. The accuracy-versus-coverage curve ranks settled forecasts from most to least confident
by distance from `0.5`, using deterministic tie-breaking and output ordering.

These metrics are evidence for calibration, proper scoring, coverage, and reproducibility; they
do not prove profitability or guarantee outcomes, and accuracy is not sufficient on its own.
Reporting is strictly read-only: it does not ingest outcomes, modify the ledger, create orders or
execution records, enable a live connector, or perform real-money wagering. Execution remains
paper-only, and reporting is compatible with the safe default `ALARIUM_LIVE_ENABLED=false`.

## Live deployment gates

A live adapter must not be added until all of the following exist:

- Point-in-time data audit.
- Walk-forward validation and a locked holdout.
- Calibration and accuracy-versus-coverage reports.
- Realistic fee, latency, partial-fill, and cancellation simulation.
- Venue, jurisdiction, and automation-policy review.
- Credential isolation and an independently tested kill switch.
- Manual approval and very small capital limits for the first release.

See [`docs/ROADMAP.md`](docs/ROADMAP.md), [`docs/RISK_POLICY.md`](docs/RISK_POLICY.md), and [`docs/OPERATIONS.md`](docs/OPERATIONS.md).

## License and responsibility

This repository is distributed under the terms in [`LICENSE`](LICENSE). ALARIUM is research and decision-support software. It does not guarantee outcomes and is not financial, legal, or gambling advice. Operators remain responsible for applicable law, venue rules, taxes, account controls, and personal loss limits.
