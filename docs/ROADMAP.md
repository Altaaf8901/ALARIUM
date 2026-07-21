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

- [x] Define the Sportradar NBA API v8 preflight authorization package.

Stage 6B defines the provider-specific Sportradar NBA API v8 authorization package and documents
why authoritative identity and outcome evidence must precede either price-source implementation.
See [ADR-0009](adr/0009-sportradar-preflight-authorization-plan.md), the
[Sportradar NBA API v8 preflight plan](sources/sportradar_nba_v8_preflight_plan.md), and the
[NBA V1 source audit](sources/nba_v1_source_audit.md).

The package defines the official-public evidence ledger; the three minimum candidate endpoints,
Season Schedule, Game Summary, and Daily Change Log; and field-to-contract evidence requirements
for `SourceEvent` and `OfficialGameOutcome`. It defines future validation requirements for the
candidate league-reference game identity, team identity, NBA Regular Season eligibility, NBA Cup
exclusion, schedule continuity, status and finality, exceptional states, scores, winner, overtime,
timestamps, correction detection, replay and historical consistency, quota, retry, outage,
recovery behavior, and commercial and licensed rights.

The exact finite future request manifest contains exactly 24 numbered slots and caps any later
separately authorized run at 24 requests: six Schedule requests, at most twelve Game Summary
requests, and at most six Daily Change Log requests. Its planning controls require concurrency
one, retry budget zero, no substitute or exploratory requests, and fail-closed provider-specific
entry, stop, and exit handling.

Completing this roadmap item means only that the authorization package and future evidence
protocol are documented. Public documentation establishes candidate capabilities only. No
endpoint availability or response behavior has been validated for ALARIUM.

Stage 6B does not create, perform, establish, obtain, validate, implement, or authorize provider
contact; an account; a trial; terms acceptance; a subscription; an entitlement; a credential; a
secret-store entry; authentication; a provider request; interactive-console use; licensed
documentation access; confidential commercial evidence; a sample; a raw response; proprietary
schema content; a fixture; an SDK; an HTTP client; a parser; a dependency; a provider module; a
source-contract change; a market-semantic change; a persistence or database change; event
matching; reconciliation; an adapter; price-provider work; runtime behavior; paper-execution
expansion; real-money behavior; or live behavior.

No provider-specific commercial or licensed evidence gate passed. All provider-specific gates
remain open, blocking, and unexercised. Sportradar remains a conditional authoritative event and
outcome source candidate and cannot satisfy either independent price-source role. Sportradar
remains unauthorized and has not entered or passed active preflight. The 24-slot request manifest
is not authorized for execution. Separate HQ approval remains required before active provider
preflight, and a later separate adapter authorization remains required before implementation.
Execution remains paper-only, and `ALARIUM_LIVE_ENABLED=false`.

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
