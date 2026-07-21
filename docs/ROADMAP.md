# Roadmap

## V0 — Forecast ledger and paper foundation

- [x] Canonical market, forecast, decision, and execution records.
- [x] Conservative expected-value strategy.
- [x] Fractional-Kelly and hard risk limits.
- [x] Paper execution and settlement primitives.
- [x] Test, CI, documentation, and database foundation.
- [x] Persist the Python repositories to PostgreSQL.
- [x] Produce calibration and coverage reports.

V0 is formally closed. See
[ADR-0004](adr/0004-v0-paper-foundation-closure.md) for the closure evidence and unchanged
paper-only boundary.

## V1 — One market family

- [x] Select one lawful, liquid, pre-event binary market family.

Selected family: official NBA Regular Season, pre-event, full-game, two-outcome moneyline with
all required overtime included. See
[ADR-0005](adr/0005-select-nba-regular-season-moneyline.md).

- [x] Freeze canonical market semantics and promotion gates.

See the
[NBA Regular Season moneyline specification](markets/nba_regular_season_moneyline.md) and
[ADR-0006](adr/0006-freeze-nba-moneyline-semantics.md).

- [x] Define provider-neutral market price and official outcome source contracts.

See `src/alarium/data/source_contracts.py` and the
[provider-neutral data contracts](DATA_CONTRACTS.md).

- [x] Audit and conditionally select the V1 source roles.

The conditional price-source roles are The Odds API and SportsDataIO. The conditional
authoritative event and outcome role is Sportradar NBA API v8, with its NBA league reference game
identifier as the candidate canonical event key. See
[ADR-0007](adr/0007-select-v1-source-roles.md) and the
[NBA V1 source audit](sources/nba_v1_source_audit.md).

This checkpoint does not authorize provider implementation. Licensing, sample-access, identity,
rules, timestamp, retention, security, and separate adapter-approval gates remain open.

- [x] Define provider-preflight security, confidential-evidence, raw-response, and synthetic-fixture policy.

Stage 6A closes general procedure-readiness controls only. See
[ADR-0008](adr/0008-provider-preflight-readiness.md), the
[provider-preflight policy](sources/provider_preflight_policy.md), and the
[NBA V1 source audit](sources/nba_v1_source_audit.md).

No provider account was activated; no trial, subscription, or product entitlement was obtained;
no credential or secret-store entry was created; no API request was made; no licensed sample or
raw response was acquired; and no fixture, SDK, HTTP client, provider module, parser, dependency,
adapter, persistence path, or runtime behavior was introduced.

The Odds API, SportsDataIO, and Sportradar remain conditional source-role selections only. No
provider has passed preflight. Provider-specific commercial, payload, identity, timestamp,
historical-coverage, market-rules, sportsbook, rate-limit, retention, redistribution, security,
dependency, and adapter-approval gates remain open. Adapter implementation still requires
separate HQ approval.

- [ ] Implement two independent price sources.
- [ ] Build canonical event matching and rules reconciliation.
- [ ] Establish the de-vigged market baseline.
- [ ] Train a residual model with walk-forward validation.
- [ ] Complete at least one uninterrupted paper season or equivalent sample.

## V2 — Price shopping and arbitrage

- [ ] Best-price router.
- [ ] Contract-equivalence graph.
- [ ] Fee, limit, currency, and tax normalization where applicable.
- [ ] Partial-fill and asymmetric-void simulation.
- [ ] Atomic multi-leg execution design review.

## V3 — Restricted deployment

- [ ] External legal and venue-policy review.
- [ ] Separate execution service and credential store.
- [ ] Manual approval for every proposal.
- [ ] Small isolated bankroll and independent kill switch.
- [ ] Daily settlement and reconciliation runbook.

## V4 — Additional domains

Each domain receives its own data lineage, model, calibrator, thresholds, risk allocation, and
locked validation report. No domain inherits a live status from another domain.

## V5 — Portfolio meta-controller

Allocate capital across validated strategies using expected edge, calibration quality,
uncertainty, liquidity, capacity, and correlation. Zero allocation must remain a normal output.
