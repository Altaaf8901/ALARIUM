# Architecture

## Style

ALARIUM core starts as a modular monolith. Its domain boundaries remain explicit, while a simple
core deployment remains preferred until scale or another justified core concern requires a
change.

The future Kalshi observer and future Kalshi executor are permanent external trust boundaries,
not modules that may be collapsed into the core for convenience. This separation applies even
though their repositories, deployment platforms, process layouts, persistence technologies, and
transport contracts have not been selected. Stage 6E documents ownership and authority only; it
creates no observer, executor, service, repository, credential, network path, or runtime
behavior. See [ADR-0012](adr/0012-kalshi-observer-boundary-plan.md) and the
[Kalshi read-only observer plan](venues/kalshi_read_only_observer_plan.md).

All 24 future authorization gates in ADR-0012 remain **OPEN**. Sportradar, The Odds API, and
SportsDataIO remain unauthorized, and all three exact 24-slot provider manifests remain
unexecuted. Execution remains paper-only, and tracked policy keeps
`ALARIUM_LIVE_ENABLED=false`.

## Trust boundaries

```text
ALLOWED CURRENT AND FUTURE FLOWS
================================

Kalshi public read surfaces ------------------+
                                               |
Kalshi authenticated read/stream surfaces (*) +----> Future Kalshi observer (*)
                                                        |
                                                        | normalized, append-only observations
                                                        v
                                               Immutable observation ledger (*)
                                                        |
                                                        | validated observation records
                                                        v
      +------------------------ ALARIUM core -------------------------+
      | ingress validation -> forecasting/evaluation/replay/grading  |
      |                                                              |
      | paper-only analysis and economic intent                      |
      |                         |                                    |
      |                         v                                    |
      |              Existing execution firewall                     |
      |                    /                 \                        |
      |                   v                   v                       |
      |       Current PaperExecutor       Future economic             |
      |         paper receipts only       proposal boundary (*)       |
      +-------------------|-----------------------|-------------------+
                          |                       |
                          |                       v
                          |              External manual approval (*)
                          |                       |
                          |                       v
                          |              Future Kalshi executor (*)
                          |              independent risk veto
                          |              and kill switch
                          |                  /             \
                          |                 v               v
                          |       Kalshi mutating      Immutable execution
                          |         surfaces (*)         ledger (*)
                          |                                 |
                          +---------------------------------+
                                      |
                                      | sanitized receipts/rejections only
                                      v
                                 ALARIUM core

(*) Future boundary only; not implemented or authorized by Stage 6E.

PROHIBITED CREDENTIAL AND AUTHORITY FLOWS
=========================================

Kalshi credentials/signing material  -X-> ALARIUM core
Executor credentials                 -X-> Future observer
Observer credentials                 -X-> Future executor
Observer data                        -X-> Direct Kalshi mutation
ALARIUM output                       -X-> Raw venue request
Manual approval                      -X-> Risk/compliance/kill-switch bypass
ALARIUM core or observer             -X-> API-key, transfer, deposit, or withdrawal administration
Future executor                      -X-> Forecasting, calibration, strategy, or recommendations
```

The current execution firewall and `PaperExecutor` remain inside ALARIUM core. The future Kalshi
executor is not the current `alarium.execution` package and cannot inherit its deployment
identity. Stage 6E introduces no live path. The [security policy](../SECURITY.md), [risk
policy](RISK_POLICY.md), and [venue and compliance gate](COMPLIANCE_GATE.md) remain controlling.

## Permanent service ownership

“Future, separately authorized” is an ownership assignment, not a claim that a capability or
service exists.

| Responsibility | ALARIUM core | Future observer | Future executor |
|---|---|---|---|
| Forecasting | Owns | Never | Never |
| Simulation | Owns | Never | Never |
| Calibration | Owns | Never | Never |
| Expected-value analysis | Owns | Never | Never |
| Portfolio construction | Owns | Never | Revalidates exposure only |
| Optimization | Owns | Never | Never |
| Recommendations | Owns | Never | Never |
| Replay and grading | Owns | Supplies observations | Supplies sanitized records |
| Public market acquisition | Never transports | Future, separately authorized | Never |
| Authenticated read acquisition | Never transports | Future, separately authorized | Execution-state reads only if separately authorized |
| Stream acquisition | Never transports | Future, separately authorized | Never by default |
| Observation normalization | Validates ingress | Future owner | Never |
| Contract/rules capture | Consumes digest | Future owner | Independently revalidates |
| Credential ownership | Never | Observer-only, if authorized | Executor-only, if authorized |
| Request signing | Never | Read signing only, if authorized | Mutation signing only, if authorized |
| Venue transport | Never | Read-only allowlist, if authorized | Exact mutation allowlist, if authorized |
| Order mutations | Never | Never | Future, separately authorized |
| Manual approval | Never self-approves | Never | Consumes external approval evidence |
| Risk and exposure veto | Existing paper controls | Never | Independent veto |
| Kill switch | Existing paper control | Stops observation only | Independent execution control |
| Observation ledger | Consumes sanitized records | Future owner | Consumes references only |
| Execution ledger | Consumes sanitized records | Never | Future owner |
| Settlement and receipt reconciliation | Owns paper grading/reconciliation | Supplies public metadata only | Supplies sanitized venue records |

The core never possesses a Kalshi credential. The observer never mutates venue state. The
executor never forecasts, calibrates, optimizes, or recommends. Observer and executor
credentials are never shared, and demo and production credentials are never shared. Every future
capability remains subject to its exact ADR-0012 authorization gate.

## Observer observation ingress

The initial observer boundary is one-way:

Kalshi approved read surface → observer transport validation → normalization → append-only
observation record → ALARIUM ingress validation → forecasting, evaluation, replay, grading, and
paper-only workflows.

Future observer-owned, versioned configuration—not ALARIUM model output—must control the exact
environment, hosts, endpoints, methods, parameters, channels, series/event/market scope,
cadence, pagination, historical tier, credential selection, rate budget, retry budget, reconnect
budget, and recovery budget. ALARIUM cannot dynamically expand that authority.

No credential, private key, signature, authorization header, or signing material crosses into
the core. Accepted observations retain truthful `observed_at` and local `received_at` values,
provenance, contract/rules digests, and sequence or pagination lineage where applicable.
Rejections and manual-review states remain explicit. Missing, stale, gapped, conflicting, or
unverified observations cannot become executable evidence, and an invalid order book emits no
executable quote or proposal.

Public technical accessibility does not prove account entitlement, legal or commercial
permission, storage or reuse rights, schema compatibility, or implementation authority. The
official-public authentication conflict for the single-market REST order book remains blocking
`UNVERIFIED`; neither public nor authenticated fallback is allowed. Detailed acquisition,
timestamp, sequence, order-book, retention, and fail-closed rules remain in the
[Kalshi read-only observer plan](venues/kalshi_read_only_observer_plan.md).

## Economic proposal and execution boundary

**Current state.** ALARIUM can produce internal paper decisions and internal `OrderRequest`
records. The existing in-core `PaperExecutor` deterministically simulates fills and returns paper
`ExecutionReceipt` records. These objects are not Kalshi requests, external transport objects,
cryptographically signed proposals, or future executor protocols. The execution firewall retains
unconditional veto power under the [risk policy](RISK_POLICY.md).

**Future state.** After separate authorization, ALARIUM may emit a bounded economic proposal,
never a raw venue request. Candidate intent includes proposal identity and digest, creation and
expiration times, environment, venue, market and canonical contract identity, the exact
contract/rules digest, economic side, contract-count and notional limits, price and slippage
bounds, permitted time-in-force classes, observation references, model and risk-policy versions,
portfolio-state digest, correlation group, external approval requirement, and an idempotency
seed.

A proposal contains no credential, private key, signature, authorization header, provider
account identifier, raw venue request, premature venue order ID, or bypass command. External
manual approval is independent of model authority and cannot override risk, compliance,
idempotency, ledger, or kill-switch controls.

Before any separately authorized mutation, the future executor independently revalidates:

- Proposal identity, integrity, authenticity, creation time, and expiry.
- External manual approval.
- Exact environment and venue allowlists.
- Market and canonical contract identity.
- The unchanged contract/rules digest.
- Eligible lifecycle state.
- Current executable price, displayed depth, freshness, and sequence integrity.
- Limit-price, slippage, time-in-force, position, event-exposure, daily-loss, and correlation
  bounds.
- Its independent kill switch.
- Idempotency and duplicate/conflict state.
- Availability of its immutable execution ledger.

ALARIUM cannot force acceptance. An executor rejection is an auditable successful safety
outcome, not permission to retry or widen authority. The economic-proposal schema and transport,
approval mechanism, future executor, executor credential, mutation allowlist, and execution
ledger do not exist.

## Module responsibilities

- `core`: stable domain vocabulary and append-only record shapes.
- `data`: external-input validation and repository protocols.
- `markets`: price conversion, margin removal, contract/rules identity.
- `forecasting`: domain-model contracts, market anchoring, calibration, uncertainty, and
  registry.
- `domains`: specialized models and features; no universal outcome predictor.
- `strategies`: economic assessment, not venue execution.
- `portfolio`: stake sizing, aggregate exposure, drawdown, and in-core kill-switch controls.
- `execution`: the current in-core execution firewall and paper execution only.
- `settlement`: outcome reconciliation, paper settlement, and proper-scoring metrics.
- `services`: orchestration without absorbing domain logic.
- `api`: ALARIUM application transport only; no Kalshi transport or venue business rules.

A future Kalshi observer is not an `alarium.data` adapter merely because it supplies data. A
future Kalshi executor is not an extension of the current `execution` module merely because it
executes orders. Their contracts, repositories or services, credentials, transports,
deployments, and persistence require separate authorization and cannot inherit ALARIUM core's
process identity or authority. Stage 6E adds no source-code module for either boundary.

## Invariants

The first eight invariants preserve the current architecture. Invariants 9–20 constrain any
future authorized boundary and do not claim that an observer, proposal transport, executor, or
external ledger is implemented.

1. Datetimes are timezone-aware UTC values.
2. Monetary and probability arithmetic uses `Decimal` at boundaries.
3. Every external observation has `observed_at` and `received_at`.
4. A lower probability bound cannot exceed its mean or upper bound.
5. Live execution is impossible when `live_enabled` is false; tracked policy keeps
   `ALARIUM_LIVE_ENABLED=false`.
6. A stale or post-start quote is never executable.
7. Rejections are data, not exceptions hidden from the audit trail.
8. Settlement rules are content-hashed and compared before contract matching.
9. ALARIUM core never possesses Kalshi credentials or request-signing authority.
10. Observer and executor process identities and credentials are distinct.
11. Demo and production credentials are distinct.
12. The observer never invokes a mutating endpoint.
13. An ALARIUM economic proposal is not a venue request.
14. Manual approval cannot override a risk, compliance, or kill-switch veto.
15. The future executor independently revalidates execution-critical state.
16. Sequence gaps, missing snapshots, schema conflicts, or malformed order-book state invalidate
    derived liquidity.
17. Material contract or settlement-rule changes invalidate dependent forecasts and proposals
    for execution.
18. `UNVERIFIED` authentication or scope behavior is blocking.
19. An unavailable immutable observation or execution ledger blocks the corresponding
    acquisition or mutation.
20. No future service inherits authorization from Stage 6E documentation.

## Data persistence

The current append-oriented PostgreSQL persistence belongs to ALARIUM core. Current record types
include canonical metadata, forecasts, paper decisions, internal paper orders, paper receipts,
settlements, and audit records. Raw-payload acquisition and storage remain source-specific,
separately controlled questions; no Kalshi payload or observation has been acquired or stored.
Immutable object storage for authorized raw data and a columnar store for justified large tick
history remain future options, not current Kalshi infrastructure. See [Data
contracts](DATA_CONTRACTS.md) and the [validation protocol](VALIDATION_PROTOCOL.md).

A future observer's accepted observations and acquisition rejections belong to an immutable
observation ledger owned by that observer boundary. Future execution proposals, approvals,
rejections, attempts, venue acknowledgements, fills, cancellations, amendments, errors,
receipts, and reconciliation records belong to an immutable execution ledger owned by the
executor boundary. ALARIUM may consume only sanitized normalized observations and sanitized
execution records; it must never become the Kalshi credential, signing, or venue-transport source
of truth.

Neither future ledger exists. Its persistence technology, schema, access control, retention,
backup, deletion, incident handling, and availability guarantees remain separate authorization
questions. Stage 6E creates no database table, object store, queue, topic, repository, raw
payload, observation record, execution record, or persistence path. The [roadmap](ROADMAP.md)
remains paper-first, and all future restricted-deployment work remains incomplete.
