# Architecture

## Style

ALARIUM starts as a modular monolith. Domain boundaries are explicit, but deployment remains
simple until data volume or security isolation justifies separate services.

## Trust boundaries

```text
Untrusted external data
        │
        ▼
Ingestion + schema validation
        │
        ▼
Immutable raw ledger ───────► audit trail
        │
        ▼
Canonical market graph
        │
        ▼
Forecasting + calibration
        │
        ▼
Strategy assessment
        │
        ▼
Portfolio risk veto
        │
        ▼
Signed decision proposal
        │
        ▼
Execution firewall ─────────► paper executor
```

Forecasting code never receives live credentials. A future live executor must be separately
deployed, narrowly permissioned, allowlisted, and capable of rejecting stale proposals.

## Module responsibilities

- `core`: stable domain vocabulary and append-only record shapes.
- `data`: external-input validation and repository protocols.
- `markets`: price conversion, margin removal, contract/rules identity.
- `forecasting`: domain-model contracts, market anchoring, calibration, uncertainty, registry.
- `domains`: specialized models and features; no universal outcome predictor.
- `strategies`: economic assessment, not capital sizing.
- `portfolio`: stake sizing, aggregate exposure, drawdown, and kill-switch controls.
- `execution`: final authorization and order lifecycle.
- `settlement`: outcome reconciliation and proper-scoring metrics.
- `services`: orchestrates modules without absorbing domain logic.
- `api`: transport only; no business rules.

## Invariants

1. Datetimes are timezone-aware UTC values.
2. Monetary and probability arithmetic uses `Decimal` at boundaries.
3. Every external observation has `observed_at` and `received_at`.
4. A lower probability bound cannot exceed its mean or upper bound.
5. Live execution is impossible when `live_enabled` is false.
6. A stale or post-start quote is never executable.
7. Rejections are data, not exceptions hidden from the audit trail.
8. Settlement rules are content-hashed and compared before contract matching.

## Data persistence

The initial PostgreSQL schema is append-oriented. Raw payloads belong in immutable object
storage; PostgreSQL stores canonical metadata, forecasts, decisions, orders, settlements, and
audit records. Large tick history can move to a columnar store when justified.
