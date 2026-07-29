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

- [x] Define The Odds API v4 Price-Source A preflight authorization package.

Stage 6C defines The Odds API v4 Price Source A preflight authorization package. Its controlling
documents are [ADR-0010](adr/0010-the-odds-api-preflight-authorization-plan.md), the
[The Odds API v4 preflight plan](sources/the_odds_api_v4_preflight_plan.md), and the updated
[NBA V1 source audit](sources/nba_v1_source_audit.md).

The Odds API remains only the conditional Price Source A candidate. SportsDataIO remains the
conditional independent Price Source B candidate, and Sportradar remains the conditional
authoritative event and outcome candidate. A price-provider status, score, or result cannot
settle an event. The same underlying sportsbook carried by both price aggregators cannot be
counted twice as independent source evidence. The provider-neutral contracts and frozen NBA
Regular Season full-game moneyline semantics remain unchanged.

The package documents planning controls for the bounded Price Source A role; official-public
evidence and its limitations; commercial and licensed-rights prerequisites; and evidence
requirements for `SourceEvent`, `SourceMoneylineSnapshot`, `SourceMoneylineOutcome`, and
`SourceMoneylineObservation` coherence. It covers canonical event association; provider event,
market, bookmaker, source, and outcome identifiers; exactly-two-outcome and same-context
validation; full-game and all-required-overtime validation; and strict pre-event and
event-start-boundary validation.

It also defines timestamp and observation lineage; historical snapshots, replay, gaps, stale and
partial updates, and corrections; canonical sportsbook identity and cross-provider
duplicate-underlying-source handling; price-format and conversion evidence; quota, rate-limit,
retry, outage, and recovery controls; storage, retention, archival, backup, deletion, derived-data,
display, redistribution, and post-termination questions; provider-preflight entry, stop, and exit
boundaries; and the separate adapter-implementation boundary.

Official unauthenticated public documentation establishes candidate capabilities only, including
`basketball_nba`, `h2h`, current and historical event and odds endpoint classes,
sportsbook-specific prices, point-in-time historical snapshot navigation, provider identifier
candidates, quota headers and candidate formulas, and public rate-limit and error guidance. It
does not prove an ALARIUM account, subscription, entitlement, endpoint access, actual response
behavior, field presence, stable identifiers, historical completeness, canonical NBA identity,
Regular Season classification, NBA Cup exclusion, full-game scope, overtime inclusion,
exactly-two-outcome atomicity, an accepted `observed_at`, sportsbook-specific rules, storage or
persistence rights, derived-data rights, display or redistribution rights, or adapter
compatibility. No public timestamp is accepted as `observed_at`, and no provider-specific The
Odds API gate passed.

The exact future manifest contains 24 numbered candidate slots: three current slots, three
historical event-discovery slots, and eighteen historical odds-validation slots. It fixes sport to
`basketball_nba`, market to `h2h`, timestamps to ISO, and odds to decimal; requires an exact
HQ-approved allowlist of one to three bookmaker keys; and permits optional source identifiers only
after entitlement and separate approval. It prohibits a regions fallback, market expansion,
endpoint substitution, and exploratory requests. Concurrency is exactly one, provider retry
budget is zero, blocked or unused slots remain unused, and Slot 12 is an intentional replay
experiment rather than a retry. The manifest remains unauthorized for execution.

The conditional public-candidate maximum is 185 usage credits: zero for current event discovery,
two for two current odds requests, three for three historical event-discovery requests, 30 for
three historical sport-odds requests, and 150 for fifteen historical single-event odds requests.
The value is not entitlement evidence, an account allowance, a quota reservation, a charging
guarantee, authorization to spend credits, or execution authorization. Account-specific quota and
charging behavior remain open.

Every provider-specific The Odds API gate remains open, including account, plan, subscription,
entitlement, permitted use, credentials, endpoint access, parameters, payloads, field presence,
canonical and participant identity, season and Cup classification, event status, market identity,
sportsbook identity, outcome identity, optional source IDs, exactly-two-outcome atomicity,
full-game scope, overtime, rules, pre-event status, timestamps, historical coverage, replay, gaps,
stale or partial updates, corrections, sportsbook deduplication, price semantics, quota, rate
limits, retry rules, outage behavior, recovery, storage, retention, archival, backup, deletion,
derived data, model use, display, redistribution, post-termination handling, workspace and
credential security, fixture approval, dependency review, and adapter authorization.

The Odds API remains unauthorized and has not entered or passed active preflight. Its manifest
remains unauthorized; provider concurrency remains one and provider retry budget remains zero.
Sportradar remains unauthorized and its manifest remains unexecuted. SportsDataIO has not entered
active preflight. No adapter is authorized.

Stage 6C did not create, perform, obtain, validate, implement, or authorize provider contact;
account creation or trial access; terms acceptance; a subscription or entitlement; a credential
or secret-store entry; authentication; a provider request or interactive-console use; licensed or
confidential documentation; confidential commercial evidence; a sample, response, payload, or
proprietary schema; confidential workspace content; a fixture; an SDK, HTTP client, parser,
dependency, or provider module; a source-contract or market-semantic change; persistence or
database behavior; event matching or reconciliation; an adapter; price-source implementation;
Sportradar manifest execution; SportsDataIO implementation; paper-execution expansion; or
real-money or live behavior.

Execution remains paper-only, and `ALARIUM_LIVE_ENABLED=false`. Separate HQ approval is required
before active provider preflight, and another later separate approval is required before adapter
implementation.

- [x] Define the SportsDataIO conditional independent Price Source B preflight authorization package.

Stage 6D defines the SportsDataIO conditional independent Price Source B preflight authorization
package. Its controlling documents are
[ADR-0011](adr/0011-sportsdataio-preflight-authorization-plan.md), the
[SportsDataIO NBA betting preflight plan](sources/sportsdataio_nba_betting_preflight_plan.md), and
the updated [NBA V1 source audit](sources/nba_v1_source_audit.md). The corrective documentation
commit reconciles recovery controls, the timestamp taxonomy, current-versus-historical
price-representation compatibility questions, and manifest dependencies.

Completing this item records documentation and planning only. It does not mean that the branch is
pushed or merged, and merging the package cannot begin active preflight. SportsDataIO remains
unauthorized, has not entered or passed active preflight, and has no passed provider-specific gate.
The exact 24-slot manifest remains completely unexecuted.

SportsDataIO remains only the conditional independent Price Source B candidate. The Odds API
remains conditional Price Source A, and Sportradar remains the conditional authoritative event and
outcome source. SportsDataIO cannot replace Sportradar or occupy both price-source roles. A
price-provider score, status, result, or grading cannot settle an event. Provider event identifiers
remain aliases; canonical identity requires separately authorized authoritative Sportradar
evidence.

Provider-pipeline independence and underlying-sportsbook independence remain distinct. The same
underlying sportsbook carried through SportsDataIO and The Odds API counts once as underlying
market evidence, while each pipeline observation may retain separate provenance. Provider
disagreements remain preserved for review, and no automatic numerical disagreement threshold
exists.

Official unauthenticated public evidence establishes candidates only. Current APIs, older or
historical API infrastructure, dictionaries and schema documentation, Replay, Vault, archives,
downloads, and custom delivery remain distinct. No final account, product, plan, operation,
parameter, entitlement, or delivery surface is selected.

All evidence gates for `SourceEvent`, `SourceMoneylineSnapshot`, `SourceMoneylineOutcome`, and
`SourceMoneylineObservation` remain open. No public SportsDataIO timestamp is accepted as
`observed_at`. Current-versus-historical schema, identifier, timestamp, and price compatibility
remain unverified. Canonical sportsbook mapping and duplicate-underlying-source handling remain
unresolved. Historical cadence, gaps, replay, corrections, stale and partial observations, and
backfill behavior remain unverified. Quota, retry, outage, incident, and recovery behavior remains
unverified. Every commercial and licensed-rights gate remains open.

The corrected future manifest contains exactly 24 request slots numbered 01 through 24.
Concurrency is exactly one, and the provider retry budget is zero. It permits no automatic retry;
hidden, substitute, exploratory, unassigned, overflow, or replacement request; uncounted redirect;
or pagination outside an assigned numbered slot. Every attempt consumes its assigned slot, and a
failed, blocked, unavailable, or unused slot is not replaced. Slots 12, 18, and 23 are
negative-scope evidence only.

Slot 24 is the sole conditional recovery observation and is not a retry. It requires successful,
retained, and usable Slot 01 comparison evidence; a qualifying documented provider incident and
recovery; and separate future HQ authorization. No other recovery request is authorized. If its
prerequisites do not pass, Slot 24 remains unused.

The frozen market scope remains official NBA Regular Season only, with NBA Cup-related events
excluded. An eligible snapshot remains a two-team full-game team-to-win moneyline including all
required overtime and exactly two unique participating-team outcomes from the same event, provider
pipeline, sportsbook, market, period, rules, scheduled-start context, and atomic observation. The
observation must be strictly before the authoritative scheduled start known at that time.
Exactly-at-start and post-start observations are rejected; delayed actual tipoff does not extend
eligibility; and later schedule changes cannot rewrite prior eligibility. Schedule, observation,
replay, correction, and settlement evidence remains append-only.

Stage 6D does not create, perform, obtain, validate, implement, or authorize provider or sales
contact; an account, trial, demo, quote, plan, subscription, or entitlement; terms acceptance; a
credential or secret-store entry; authentication; authenticated documentation; an API request;
interactive-console access; scraping; Replay, Vault, archive, or download access; a response,
payload, fixture, SDK, HTTP client, parser, dependency, or provider module; a source-contract or NBA
semantic change; persistence or database changes; event matching or reconciliation; an adapter;
two-price-source implementation; provider reconciliation; market-baseline construction; model
training; paper-season validation; paper-execution expansion; live behavior; or real-money
behavior.

SportsDataIO remains unauthorized, its active preflight remains unentered and unpassed, and its
manifest remains unexecuted. Sportradar remains unauthorized and its manifest remains unexecuted.
The Odds API remains unauthorized and its manifest remains unexecuted. All fixture, dependency,
provider-module, adapter, implementation, paper-expansion, live, and real-money gates remain open.
Execution remains paper-only, and `ALARIUM_LIVE_ENABLED=false`.

- [x] Define the Kalshi observer and executor trust-boundary authorization plan.

Stage 6E completes documentation and architecture planning only. Its controlling documents are
[ADR-0012](adr/0012-kalshi-observer-boundary-plan.md), the
[Kalshi read-only observer plan](venues/kalshi_read_only_observer_plan.md), and the updated
[architecture](ARCHITECTURE.md). The package records a permanent separation among ALARIUM core, a
future separate Kalshi read-only observer, and a future separate Kalshi executor. Neither future
external service exists, and Stage 6E changes no runtime behavior.

ALARIUM core retains ownership of forecasting, simulation, calibration, expected-value analysis,
strategy, portfolio construction, optimization, recommendations, replay, grading, and paper-only
economic proposals. Some are current capabilities and others remain future core ownership
assignments; this checkpoint does not claim that all are implemented. The core has no Kalshi
credential, request-signing authority, venue HTTP or WebSocket transport, order authority, or live
authority.

The future observer is a separate service and process identity. Its candidate scope is limited to
exact later-authorized read classes: public series, event, and market discovery; public market
snapshots; exact contract wording and thresholds; lifecycle and public settlement metadata;
prices and order-book depth; optional later authenticated streams; and optional later minimized
account-sensitive reads. It has no mutation, order, recommendation, or execution-approval
authority; possesses no executor credential; and cannot expand hosts, methods, endpoints,
parameters, channels, credentials, pagination, rate, retry, reconnect, or recovery authority from
ALARIUM model output.

The future executor is a separate service and process identity with a separate credential and
secret store. Any mutation class requires separate later approval. The executor independently
enforces sizing and exposure; daily-loss and correlation limits; proposal expiry; price,
slippage, and time-in-force bounds; manual approval; idempotency; an independent kill switch; and
immutable execution records. It has no forecasting, simulation, calibration, strategy, or
recommendation authority. Observer and executor credentials are never shared, and demo and
production credentials are never shared.

The current `PaperExecutor` remains an in-core deterministic simulator, and existing internal
`OrderRequest` records remain paper-simulation records. Neither is a Kalshi request, transport
object, or future executor protocol. Stage 6E does not expand paper execution.

Official, public, unauthenticated Kalshi documentation establishes candidate capability
descriptions only. It does not establish account access, credential availability, entitlement,
intended-use permission, storage or retention rights, schema stability, runtime behavior,
credential-scope enforcement, legal or commercial permission, or implementation authorization.
The public-document review records these distinctions:

- Several public REST market-data classes are described as unauthenticated.
- WebSocket sessions require authentication, including for documented public market-data
  channels.
- Positions, orders, fills, and member settlements are authenticated account-sensitive reads.
- Create, cancel, amend, decrease, and batch-order surfaces are authenticated mutations.
- Demo and production use distinct hosts and credentials.
- API behavior, endpoint classes, fields, timestamps, lifecycle states, and schemas are actively
  versioned.

The official order-book guide describes the single-market REST order book as unauthenticated,
while the generated endpoint reference displays signing headers as required. That capability
therefore remains `UNVERIFIED`, and `UNVERIFIED` is blocking. Stage 6E authorizes no request,
implementation, or public-to-authenticated credential fallback to resolve the conflict.

Public read/write API-key scope documentation does not prove that an adequately restricted
observer credential is available, covers every endpoint and channel, is sufficiently enforced,
or authorizes observer use. Authenticated observer capabilities remain blocked pending
provider- and account-specific evidence, legal and security review, and separate HQ
authorization.

All 24 future ADR-0012 authorization gates remain **OPEN**. They include public observer
implementation; observer service or repository creation; network, hostname, endpoint, method,
parameter, and channel allowlists; REST order-book authentication resolution; authenticated REST
and WebSocket observation; stream sequence and reconnect policy; restricted credential
enforcement evidence; account-sensitive reads; normalization; raw-response acquisition and
retention; observer deployment; the executor threat model and credentials; demo and production
executor implementation; exact mutation allowlists; idempotency; an immutable execution ledger;
manual approval; legal and compliance review; restricted production authorization; and live or
real-money authorization. Closing or documenting one gate cannot close another.

Stage 6E preserves the completed planning boundaries of Stages 6A through 6D: general
provider-preflight procedure planning, Sportradar planning, The Odds API planning, and
SportsDataIO planning remain complete. Stage 6E does not authorize, replace, execute, or modify
any provider plan. SportsDataIO, The Odds API, and Sportradar remain unauthorized, and all three
exact 24-slot manifests remain completely unexecuted.

This planning checkpoint does not complete or begin implementation of two independent price
sources, canonical event matching, rules reconciliation, a de-vigged market baseline, residual
model training, walk-forward validation, or uninterrupted paper-season validation. Those V1
milestones remain unchecked.

Stage 6E is an architecture prerequisite only for any later V3 restricted-deployment work. It
completes no V3 item. External legal and venue-policy review; a separate execution service and
credential store; manual approval for every proposal; an isolated bankroll and independent kill
switch; and a settlement and reconciliation runbook all remain unchecked. Stage 6E also does not
begin simulation-engine, observer, executor, proposal-transport, or execution-ledger
implementation.

Stage 6E did not create, obtain, perform, validate, implement, enable, or authorize:

- Kalshi contact, an account, terms acceptance, an API key, a credential, a secret-store entry,
  authentication, a REST request, a WebSocket connection, or any provider interaction.
- An account, position, order, fill, or member-settlement read; a response, payload, fixture,
  generated OpenAPI or AsyncAPI client, SDK, HTTP or WebSocket dependency, or retained schema
  artifact.
- An observer service, sibling repository, executor service, proposal transport, observation
  ledger, execution ledger, module, adapter, parser, normalization code, persistence path, or
  order-book reconstruction.
- A retry, reconnect, recovery, order creation, cancellation, amendment, decrease, batch
  mutation, source-contract change, database change, or simulation implementation.
- Provider-preflight execution, paper-execution expansion, live behavior, or real-money behavior.

No Kalshi interaction occurred, and no provider interaction occurred. All 24 future gates remain
**OPEN**. SportsDataIO remains unauthorized. The Odds API remains unauthorized. Sportradar
remains unauthorized. All three provider manifests remain unexecuted. Execution remains
paper-only, and `ALARIUM_LIVE_ENABLED=false`. Separate HQ authorization is required for every
later observer or executor phase.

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
