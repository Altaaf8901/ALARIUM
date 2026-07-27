# ADR-0011: Define the SportsDataIO preflight authorization plan

## 1. Title, status, date, and normative links

- **Status:** Proposed
- **Date:** 2026-07-25
- **Stage:** 6D — SportsDataIO Price-Source B Preflight Authorization Package
- **Source-role decision:** [ADR-0007](0007-select-v1-source-roles.md)
- **General preflight decision:** [ADR-0008](0008-provider-preflight-readiness.md)
- **Authoritative-source planning decision:**
  [ADR-0009](0009-sportradar-preflight-authorization-plan.md)
- **Price-Source A planning decision:**
  [ADR-0010](0010-the-odds-api-preflight-authorization-plan.md)
- **General operating policy:**
  [Provider-preflight policy](../sources/provider_preflight_policy.md)
- **Normative provider plan:**
  [SportsDataIO NBA betting preflight plan](../sources/sportsdataio_nba_betting_preflight_plan.md)
- **Current source audit:** [NBA V1 source-role audit](../sources/nba_v1_source_audit.md)
- **Frozen market semantics:**
  [NBA Regular Season full-game moneyline specification](../markets/nba_regular_season_moneyline.md)
- **Provider-neutral contract documentation:** [Data contracts](../DATA_CONTRACTS.md)
- **Provider-neutral contract implementation:**
  [`source_contracts.py`](../../src/alarium/data/source_contracts.py)

This ADR approves a provider-specific planning and authorization boundary only. It does not
authorize provider contact, active provider preflight, provider access, manifest execution,
payload acquisition, or implementation.

## 2. Context and dependency on ADR-0007 through ADR-0010

ADR-0007 conditionally assigned The Odds API to Price Source A, SportsDataIO to the independent
Price Source B role, and Sportradar to the authoritative event and outcome role. Those assignments
are candidates for later licensed preflight. They are not findings that any provider is licensed,
semantically compatible, operationally reliable, or ready to implement.

ADR-0008 and the provider-preflight policy established the fail-closed procedure for credentials,
commercial documents, confidential evidence, raw responses, safe summaries, retention, deletion,
incidents, fixtures, and the boundary before adapter implementation. Stage 6A established that
procedure only. It did not activate a provider or close a provider-specific gate.

ADR-0009 defined the Sportradar NBA API v8 preflight authorization package because authoritative
NBA identity, participants, event eligibility, schedule continuity, outcomes, finality, and
corrections must be established before price-provider aliases can be matched or a game can be
settled. Sportradar remains unauthorized and its 24-slot manifest remains unexecuted.

ADR-0010 defined the bounded Price Source A planning package. The Odds API remains unauthorized,
has not entered or passed active preflight, and its 24-slot manifest remains unexecuted.

Stage 6D applies the inherited decisions to SportsDataIO's conditional independent Price Source B
role. It defines the questions, evidence boundaries, bounded future request design, and
fail-closed controls that HQ could separately authorize later. It does not begin active
SportsDataIO preflight.

## 3. Bounded conditional Price Source B role

SportsDataIO remains conditionally assigned only to **Price Source B**. That role is:

- One independently contracted price-aggregation pipeline.
- A possible source of sportsbook-specific NBA pre-event full-game moneyline observations.
- A candidate source of evidence toward `SourceEvent`, `SourceMoneylineSnapshot`,
  `SourceMoneylineOutcome`, and `SourceMoneylineObservation`.

SportsDataIO is not:

- The authoritative NBA event source.
- The authoritative outcome or settlement source.
- A substitute for Sportradar.
- Price Source A.
- A consensus source.
- A de-vigging source.
- A canonical sportsbook registry.
- An independent second underlying sportsbook merely because the same sportsbook also appears
  through The Odds API or another aggregator.

The Odds API remains conditional Price Source A. Sportradar remains the conditional authoritative
event and outcome source. SportsDataIO cannot satisfy both Price Source A and Price Source B. A
SportsDataIO status, score, market result, grading, or other price-provider result cannot settle an
event.

Each future accepted observation must retain the SportsDataIO pipeline identity and the canonical
underlying sportsbook identity. Both SportsDataIO and The Odds API observations may retain their
independent pipeline provenance when they carry the same sportsbook, but the underlying
sportsbook counts once for source independence.

Provider, sportsbook, event, market, outcome, price, timestamp, schedule, and rules disagreements
must remain append-only evidence. They must not be overwritten, collapsed into a consensus, or
resolved by an automatic numerical disagreement threshold.

## 4. Decision

Define a provider-specific authorization plan for a possible later, separately approved
SportsDataIO preflight. The later normative provider plan will expand this decision into an
official-public evidence ledger, field-level matrices, an exact numbered 24-slot manifest,
evidence-capture requirements, and entry, stop, and exit checklists.

Stage 6D establishes planning controls only. It does not establish:

- An account, trial, evaluation, quote, plan, subscription, or entitlement.
- Current API, historical API, Replay, Vault, archive, or download access.
- Authenticated operation availability, parameters, pagination, or payload behavior.
- Runtime field presence, schema compatibility, or identifier continuity.
- Historical cadence, completeness, correction behavior, or backfill behavior.
- Market semantics, sportsbook rules, timestamp semantics, or `observed_at`.
- Quota, rate-limit, retry, outage, service, or recovery behavior.
- Licensed storage, caching, persistence, retention, derived-use, display, redistribution,
  fixture, or post-termination rights.
- Security, dependency, provider-module, or adapter readiness.

All missing, ambiguous, conflicting, stale, or expired provider evidence fails closed. Technical
feasibility does not authorize provider access or implementation. Commercial access would not by
itself prove semantic or contract compatibility.

The provider-neutral contracts, frozen NBA Regular Season moneyline semantics, append-only source
history, persistence behavior, database behavior, paper-only execution, and live-disabled boundary
remain unchanged.

## 5. Official-public evidence baseline

The Stage 6D public review used only individual unauthenticated official SportsDataIO pages. The
review covered:

- Public NBA product and coverage pages.
- Public NBA API documentation.
- The public NBA data dictionary.
- The public NBA workflow guide.
- Public betting-odds product descriptions.
- Public historical-data, Replay, Vault, archive, and download-product descriptions.
- Public developer and API-testing guidance.
- Public frequently asked questions and the referenced service-status surface.
- Public terms.

No account, trial, quote, sales request, login, credential, authenticated documentation, API
operation, interactive console, historical download, automated crawl, access-control bypass, or
provider contact was used. Public examples and sample values were not copied. Provider-hosted
documents marked proprietary or confidential were excluded.

Those pages identify public candidates including:

- NBA current schedules, events, teams, seasons, and sportsbooks.
- Betting events, betting markets, game lines, and line-movement operation classes.
- Game, team, betting-event, market, sportsbook, and outcome identifier fields.
- Participant roles, scheduled starts, game statuses, market periods, availability, in-play
  indicators, price fields, and created, updated, and unlisted timestamp layers.
- Historical APIs or prior-season operations, Replay, Vault, archive, object-storage, custom, and
  download delivery descriptions.
- Public descriptions of postponed-game replacement behavior, neutral-site roles, season types,
  Eastern-time conventions, service status, and possible service errors.

These are candidate documentation facts only. Each must be revalidated before active preflight.

## 6. Limitations of public documentation

Public documentation does not establish:

- ALARIUM account access, trial eligibility, evaluation rights, plan selection, subscription, or
  entitlement.
- The exact current or historical NBA betting product available to ALARIUM.
- Authenticated operation availability, parameters, pagination, request volume, or response
  behavior.
- Actual field presence, types, nullability, precision, atomicity, or schema compatibility.
- Current-versus-historical game, team, market, outcome, or sportsbook identifier continuity.
- Historical coverage, cadence, gaps, replay stability, correction completeness, stale or partial
  behavior, or backfill rights.
- Canonical NBA identity, authoritative participant identity, Regular Season classification, or
  NBA Cup exclusion.
- Full-game scope, all-required-overtime inclusion, exactly-two-outcome atomicity, or
  sportsbook-specific rules.
- A source timestamp with the semantics required for `observed_at`.
- Quotas, rate limits, costs, retry permission, service commitments, outage signaling, or
  recovery behavior for an ALARIUM account.
- Raw or normalized storage, caching, persistence, retention, archival, backup, deletion,
  derived-data, model-use, display, redistribution, fixture, or post-termination rights.
- Dependency, provider-module, or adapter compatibility or authorization.

Marketing language, public operation names, and public field names do not constitute entitlement
or runtime evidence. Every authenticated, licensed, commercial, entitlement-dependent, or runtime
behavior remains **UNVERIFIED**.

No public SportsDataIO field has been accepted as `observed_at`.

## 7. Current API, historical API, dictionary, Replay, Vault, archive, and download distinctions

Stage 6D keeps the following evidence surfaces separate:

1. **Current API candidates:** current schedules, events, teams, sportsbooks, betting events,
   markets, game lines, and line movement.
2. **Historical API or prior-season candidates:** operations that may expose prior events,
   markets, prices, or line history through production-style or separate historical
   infrastructure.
3. **Dictionary and schema documentation:** public descriptions of fields, types, relationships,
   and operation families.
4. **Replay:** a publicly described session-based historical replay product whose NBA betting
   availability and licensed use remain open.
5. **Vault and archive infrastructure:** publicly described historical products or separate data
   warehouses whose exact NBA betting content and entitlement remain open.
6. **Download, object-storage, and custom delivery:** product classes that may involve files or
   data objects and therefore require separate acquisition, storage, integrity, retention, and
   reuse authorization.

Evidence from one surface cannot silently establish another surface. A public dictionary cannot
prove an authenticated runtime payload. A current response cannot prove historical compatibility.
A historical download cannot prove current API behavior. Replay cannot prove production cadence.
Marketing descriptions cannot prove licensed use.

The exact product, delivery surface, API version, schema version, identifier rules, rights, and
technical controls must be approved before any active preflight operation.

## 8. Candidate product, account, plan, entitlement, and environment boundary

The candidate technical scope is a SportsDataIO NBA betting product capable of
sportsbook-specific pre-event full-game moneyline observations and bounded historical evidence.
The exact product and delivery mechanism remain unselected.

No account, trial, evaluation, quote, product, plan, subscription, entitlement, quota, credential,
sportsbook allowlist, operation, parameter set, or environment has been selected or authorized.

Before active preflight, current written evidence must identify:

- The authorized legal customer and contracting entity.
- The exact SportsDataIO product and API or delivery version.
- The exact account, plan, subscription, and entitlement.
- Current and historical NBA betting access.
- Replay, Vault, archive, and download availability when applicable.
- The exact permitted environments, workstations, people, time window, and reviewer.
- The exact operations, parameters, pagination behavior, request allowance, and quota.
- The exact one-to-three-sportsbook allowlist.
- The intended research, analytical, paper, storage, derived-use, and display purposes.

Development, CI, research, and paper environments require express evidence. Production, live, and
real-money use remain excluded. Checked-in execution remains paper-only and
`ALARIUM_LIVE_ENABLED=false`.

## 9. Minimum current and historical operation or product candidates

The minimum public candidates are recorded only as non-executable operation or product classes.
No host, credential, authorization value, query string, request body, file object, or selected
account tier is recorded.

Minimum current candidates are:

1. Competition or league dictionary.
2. Season and season-type dictionary.
3. Team dictionary.
4. Sportsbook dictionary.
5. Schedule or event discovery.
6. Betting-event association.
7. Moneyline-market discovery.
8. Complete sportsbook-specific game-line or market snapshot.
9. Market type, period, availability, and update metadata.
10. Bounded line-movement or repeat-observation evidence.

Minimum historical candidates are:

1. Exact historical product or operation discovery.
2. Historical event discovery.
3. Historical market discovery.
4. Historical complete snapshot evidence.
5. Historical boundary evidence.
6. Historical cadence and gap evidence.
7. Replay, duplicate, correction, stale, partial, and backfill evidence.
8. Current-versus-historical schema and identifier comparison.
9. An alternate historical access-surface comparison if separately entitled.
10. NBA Cup negative-scope evidence.

Candidate availability does not establish entitlement. Optional identifiers, pagination, archive
objects, downloads, or scope expansion remain prohibited unless assigned an approved numbered slot
and separately authorized.

## 10. Protected assets and provider-specific threats

Protected assets include:

- Credentials, tokens, secret-store references, account identifiers, and authentication material.
- Account, plan, subscription, entitlement, usage, quota, pricing, and commercial documents.
- Licensed schemas, raw responses, downloads, archive objects, and historical files.
- Provider game, team, market, outcome, sportsbook, and optional global identifiers.
- Raw and normalized price observations, timestamps, line movement, and corrections.
- Canonical-event and canonical-sportsbook mappings.
- Sportsbook rules, evidence summaries, retention decisions, and deletion records.
- Confidential support, service, incident, and recovery correspondence.

Provider-specific threats include:

- Credential or account-data exposure through source, `.env`, command arguments, shell history,
  logs, tracebacks, tests, terminal captures, screenshots, clipboard history, editor recovery
  files, CI, caches, artifacts, chats, issues, or pull requests.
- Raw licensed evidence escaping the approved confidential workspace through Git, symlinks,
  archives, copies, synchronization, removable media, backups, or local multi-user access.
- Accidental account creation, terms acceptance, trial activation, subscription selection, sales
  contact, or product activation.
- Requests before authorization, hidden retries, pagination, redirects, endpoint substitution,
  exploratory recovery, unapproved parameter expansion, or quota overrun.
- Replay, Vault, archive, or download acquisition without product, storage, retention, integrity,
  deletion, or reuse rights.
- Game, team, market, outcome, or sportsbook alias collisions and silent remapping.
- Mixing responses, periods, sportsbooks, markets, timestamps, or access surfaces into an
  observation that never existed at the source.
- Treating stale, partial, live, post-start, corrected, regulation-only, or Cup-related data as an
  eligible V1 observation.
- Counting the same underlying sportsbook twice across price aggregators.
- Overwriting earlier evidence with later schedules, identifiers, prices, or corrections.
- Retention, backup, derived use, display, redistribution, or access beyond written rights or
  after termination.

Controls must include fail-closed handling, least privilege, an approved external secret store,
encrypted need-to-know storage, redacted summaries, no default raw-data backup, append-only
evidence, deletion verification, repository and history secret scans, immediate containment and
revocation on suspected exposure, and a later separate adapter threat model.

## 11. Commercial, entitlement, and licensed-rights prerequisites

Before any active preflight, current written evidence must establish:

- The legal customer and contracting entity.
- Account, trial or evaluation restrictions, exact product, API or delivery version, plan,
  subscription, and entitlement.
- Production, current NBA betting, historical API, Replay, Vault, archive, and download access.
- Permitted operations, parameters, pagination, workstations, environments, request volume,
  quotas, rate limits, and service commitments.
- Internal research, betting-related analysis, paper decision support, sportsbook-specific
  analysis, model training, and other analytical use.
- Raw-response, archive-object, and historical-download acquisition.
- Encrypted temporary raw storage, caching, and normalized persistence.
- Persistence of provider game, team, market, outcome, sportsbook, and optional global
  identifiers.
- Historical point-in-time storage, line movement, replay, and correction-history retention.
- Retention duration, archival, local and cloud backup, deletion propagation, cryptographic
  erasure, and destruction certification.
- Creation and retention of derived and de-vigged data and treatment of model inputs and outputs.
- Internal display, external display, attribution, redistribution, and support disclosure.
- Schema-documentation, fixture, development, CI, and paper-environment rights.
- Sportsbook-level restrictions.
- Termination and post-termination access, retention, deletion, and certification.

Public terms and product descriptions identify restrictions and questions only. They do not grant
ALARIUM authorization. Every commercial, entitlement, permitted-use, storage, retention, and
licensed-rights gate remains open.

## 12. `SourceEvent` evidence requirements

The later licensed preflight must address every committed `SourceEvent` field without changing the
contract:

- **`source_id`:** one ALARIUM SportsDataIO Price Source B identity tied to the authorized account,
  product, environment, and operation. This is a local normalized value; implementation remains
  open.
- **`provider_event_id`:** the selected SportsDataIO game or betting-event alias, with proven
  scope, uniqueness, current-versus-historical behavior, replay behavior, correction behavior,
  reschedule behavior, replacement lineage, and persistence rights.
- **`canonical_event_id`:** exact association with separately authorized authoritative Sportradar
  identity. No SportsDataIO field is sufficient by itself.
- **`league`:** exact NBA competition scope and exclusion of other basketball products.
- **`season_type`:** authoritative NBA Regular Season classification at observation time.
- **`is_nba_cup`:** authoritative non-Cup evidence at observation time.
- **`event_status`:** a source state proven to be scheduled and strictly pre-event, not live,
  in-progress, suspended, closed, canceled, or otherwise ineligible.
- **`home_team_id`:** exact mapping from the provider home participant to the authoritative home
  team identity, including neutral-site handling.
- **`away_team_id`:** exact mapping from the provider away participant to the authoritative away
  team identity, including neutral-site handling.
- **`scheduled_start_at`:** proven meaning, timezone, precision, authoritative equality, update
  behavior, and append-only reschedule lineage.
- **`observed_at`:** one source timestamp with proven observation meaning, atomic scope, timezone,
  precision, ordering, replay, cache, and correction semantics.
- **`received_at`:** ALARIUM's local UTC first-receipt time with deterministic ordering and
  immutable slot lineage. This is not a raw SportsDataIO field.

No public SportsDataIO field has been accepted as `observed_at`. Provider identifiers remain
aliases. Approximate team or time matching cannot promote a provider alias to canonical identity.

## 13. `SourceMoneylineSnapshot` evidence requirements

The later licensed preflight must address every committed `SourceMoneylineSnapshot` field:

- **`source_id`:** exact equality with the associated event source and retention of the authorized
  SportsDataIO pipeline identity.
- **`provider_event_id`:** exact equality with the associated `SourceEvent` in one compatible
  evidence context.
- **`provider_market_id`:** a durable event, sportsbook, market, and period-scoped identifier
  tested across current, historical, replay, correction, and alternate access surfaces.
- **`canonical_event_id`:** exact equality with the associated authoritative canonical event.
- **`market_type`:** proof that the represented selection is a two-team moneyline.
- **`market_scope`:** proof of full-game, non-period, non-derivative, non-alternate, non-multi-leg
  scope.
- **`market_status`:** proof of strict pre-event eligibility and absence of live, in-play,
  suspended, closed, unavailable, or partial state.
- **`includes_overtime`:** written sportsbook-level proof that all required overtime is included.
- **`scheduled_start_at`:** exact equality with the associated event and authoritative schedule
  version known at observation time.
- **`observed_at`:** one proven atomic source-observation time for the complete snapshot.
- **`received_at`:** ALARIUM's local UTC first-receipt time with deterministic request and
  evidence lineage.
- **`rules_ref`:** a versioned sportsbook rules reference covering overtime, voids, postponement,
  suspension, abandonment, cancellation, reschedule, correction, and no-action treatment.
- **`provenance`:** complete immutable provider, product, account, environment, operation, event,
  market, sportsbook, timestamp, slot, and opaque evidence lineage without exposing credentials
  or payloads.
- **`outcomes`:** exactly two unique participating-team outcomes from one event, pipeline,
  sportsbook, market, period, rules set, scheduled start, and atomic observation context.

Rights to retain prices, snapshots, identifiers, rules, timestamps, provenance, line movement,
and corrections must be established in writing.

## 14. `SourceMoneylineOutcome` evidence requirements

The later licensed preflight must address every committed `SourceMoneylineOutcome` field:

- **`provider_outcome_id`:** a durable selection identity scoped to the exact event, sportsbook,
  market, period, rules, and observation and tested across history, replay, correction, and
  alternate surfaces. Outcome names alone are insufficient.
- **`team_id`:** exact mapping to one authoritative participating team. Unknown, duplicate,
  ambiguous, or nonparticipant mappings fail closed.
- **`decimal_odds`:** finite positive decimal semantics, source representation, precision,
  rounding, suspension behavior, correction behavior, and deterministic conversion evidence.

Outcome and price persistence, historical retention, correction retention, conversion, derived
use, and display rights remain open.

## 15. `SourceMoneylineObservation` coherence requirements

A future observation must prove all existing coherence invariants together:

1. `snapshot.source_id` exactly equals `event.source_id`.
2. `snapshot.provider_event_id` exactly equals `event.provider_event_id`.
3. `snapshot.canonical_event_id` exactly equals `event.canonical_event_id`.
4. `snapshot.scheduled_start_at` exactly equals `event.scheduled_start_at`.
5. The two snapshot outcome team IDs exactly equal the event home and away team set.

The event and snapshot must come from one authorized SportsDataIO pipeline and one compatible
evidence context. No mixing is allowed across accounts, products, current and historical
surfaces, events, sportsbooks, markets, periods, rules, responses, requested times, returned
snapshots, update layers, or receipt contexts.

Any failed invariant rejects the observation. Missing or ambiguous coherence evidence cannot be
reconstructed from other requests.

## 16. Provider event and future authoritative Sportradar identity-association gate

Every SportsDataIO event or game ID remains a provider alias. It is not the canonical NBA event
identity by itself. Future evidence must test presence, type, scope, uniqueness, current and
historical consistency, operation-to-operation consistency, replay behavior, correction behavior,
disappearance, participant changes, schedule changes, reschedules, and replacement IDs.

Association to the canonical event requires separately authorized authoritative Sportradar
evidence for:

- Exact event identity.
- Exact participants and home/away roles.
- Scheduled-start lineage.
- NBA Regular Season eligibility.
- NBA Cup exclusion.
- Absence of unresolved conflicts.

Team names, abbreviations, SportsDataIO IDs, approximate start times, or fuzzy matching cannot
independently establish canonical identity. Fuzzy matching may assist manual investigation only.
Missing, ambiguous, many-to-one, one-to-many, replaced without lineage, or conflicting mappings
fail closed.

Written rights to persist SportsDataIO aliases and their canonical associations are required.

## 17. Stable game, team, market, outcome, and sportsbook identifier gate

Future licensed evidence must establish the presence, type, scope, meaning, uniqueness, and
stability of:

- SportsDataIO game and betting-event IDs.
- Team and optional global-team IDs.
- Betting-market IDs.
- Outcome or selection IDs.
- Sportsbook IDs and names.
- Season, competition, period, and market-type identifiers used in association.

Validation must cover:

- Current-versus-historical behavior.
- Schedule/event-versus-betting-event behavior.
- Market-discovery-versus-snapshot behavior.
- Alternate historical access surfaces.
- Exact planned repeats.
- Correction and backfill.
- Reschedule and replacement.
- Disappearance and reappearance.
- Alias, rebrand, merger, skin, exchange, and regional behavior.
- Persistence rights.

Names or labels alone are not durable identifiers. Missing identifiers, alias collisions,
unexplained changes, conflicting identifiers, or non-deterministic mappings fail closed.

## 18. Exactly-two-outcome and same-context gate

An eligible snapshot must contain exactly two unique outcomes and both must map exactly to the
participating home and away teams. It must contain no draw, duplicate team, missing side, extra
side, nonparticipant, or one-sided price.

Both outcomes must describe the same:

- Event and provider pipeline.
- Sportsbook and canonical underlying sportsbook.
- Market and period.
- Rules set.
- Scheduled start and market status.
- Atomic source observation or demonstrably atomic update context.

No mixing is allowed across event responses, betting-event responses, market responses, line
movement, current and historical surfaces, requested times, returned snapshots, provider update
times, or incompatible local receipt contexts.

Uncertain atomicity, partial updates, stale sides, or ambiguous outcome identity rejects the
snapshot. Reconstruction, interpolation, inferred opposing prices, consensus construction, and
cross-response pairing are prohibited.

## 19. Full-game and all-required-overtime gate

Public moneyline, game-line, market, or period labels are insufficient. Future licensed evidence
must establish that each accepted sportsbook observation is the official full-game
team-to-win market and includes all overtime required to determine the official winner under the
frozen V1 semantics.

Regulation-only, quarter, half, period, derivative, alternate, multi-leg, futures, incompatible
exchange, or other non-full-game contracts fail closed.

Sportsbook-specific rules for overtime, voids, postponement, suspension, abandonment,
cancellation, reschedule, correction, and no-action treatment must be versioned, applicable at
observation time, retained through `rules_ref`, and covered by written rights.

No market may enter research or paper evaluation without this proof.

## 20. Strict pre-event and scheduled-start-boundary gate

An accepted observation time must be strictly earlier than the authoritative scheduled start
known at that time. An observation exactly at scheduled start or after scheduled start is
rejected. A delayed actual tipoff does not extend eligibility.

Live, in-play, suspended, closed, unavailable, or otherwise non-pre-event provider classification
is rejected even if another timestamp appears earlier than scheduled start. The provider status,
authoritative schedule observation, price observation, and local receipt must all be preserved.

Later schedule corrections must not retroactively turn an ineligible observation into an eligible
observation or rewrite the schedule known at observation time. Schedule changes and eligibility
decisions remain append-only.

Future negative-scope post-start evidence requires separate explicit HQ authorization. It can
validate rejection behavior only. It cannot enter the V1 observation family or authorize live,
paper-execution, or real-money behavior.

## 21. Timestamp and `observed_at` gate

Future evidence must record and evaluate separately:

- Provider event or game timestamps.
- Betting-event timestamps.
- Market created, updated, available, or unlisted timestamps.
- Outcome created, updated, available, or unlisted timestamps.
- Requested historical point or interval.
- Historical response, snapshot, file, object, or archive timestamps.
- Replay-session timestamps when applicable.
- HTTP `Date`, `ETag`, `Last-Modified`, cache-control, cache-age, and related cache signals.
- Local UTC `received_at`.
- Manifest slot and opaque raw-evidence reference.

No public SportsDataIO field has been accepted as `observed_at`. Future proof must establish:

- Timestamp meaning and source.
- Timezone and daylight-saving behavior.
- Precision and rounding.
- Observation scope and atomicity.
- Ordering and monotonicity.
- Cache interaction.
- Relationship to local receipt.
- Relationship to the authoritative scheduled start.
- Current-versus-historical compatibility.
- Replay, duplicate, correction, stale, partial, and backfill ordering.

Timestamp disagreement or inability to identify one truthful source-observation time rejects the
record.

## 22. Current-versus-historical schema-compatibility gate

Public claims of similar or production-style historical structures are insufficient. Future
licensed evidence must compare the exact current and historical products or delivery surfaces for:

- Object and envelope structure.
- Field names, types, nullability, precision, and enumerations.
- Event, team, market, outcome, sportsbook, period, status, and price representation.
- Timestamp fields and timezone rules.
- Pagination, ordering, filtering, and response bounds.
- Partial, stale, corrected, and missing data representation.
- Operation, file, object, and schema versioning.

No current schema may be assumed to parse or normalize a historical response, archive object, or
download. Missing, incompatible, undocumented, or version-dependent differences remain blockers.

## 23. Current-versus-historical identifier-continuity gate

Future licensed evidence must test whether the same authoritative event, participants, market,
outcomes, and sportsbook retain consistent SportsDataIO identifiers across:

- Current schedule and event operations.
- Current betting-event and market operations.
- Prior-season or historical API operations.
- Replay when applicable.
- Vault, archive, object-storage, or download products when applicable.
- Corrected and backfilled evidence.

The test must cover game IDs, betting-event IDs, team IDs, optional global IDs, market IDs, outcome
IDs, sportsbook IDs, and any identifiers used in canonical mappings.

Identifier equality cannot be assumed. If surfaces intentionally use different namespaces, future
evidence must establish an authorized deterministic mapping and persistence rights. Fuzzy
association is prohibited. Missing or conflicting continuity fails closed.

## 24. Historical cadence, gap, replay, duplicate, correction, stale, partial, and backfill gate

Future licensed evidence must establish:

- Historical availability by season, product, sportsbook, market, and operation.
- Documented and actual cadence.
- Requested-versus-returned time behavior.
- Ordering, monotonicity, and duplicate timestamps.
- Exact planned-repeat byte and semantic identity.
- Missing intervals and gaps.
- Stale event, sportsbook, market, outcome, or price layers.
- Partial markets and one-sided outcomes.
- Event, market, outcome, or sportsbook disappearance.
- Schedule, identifier, label, price, status, and rules corrections.
- Corrected historical data and append-only correction linkage.
- Backfill availability, timing, rights, and completeness.
- Differences between API, Replay, archive, Vault, and download surfaces.

An exact planned repeat is an experiment, not a retry. Later evidence must not overwrite earlier
observations. Material changes require linked append-only evidence with their own source and
receipt lineage.

Public historical marketing does not prove completeness, continuity, correction completeness,
backfill rights, or licensed retention.

## 25. Canonical sportsbook and cross-provider duplicate-underlying-sportsbook gate

A future canonical sportsbook registry must be provider-neutral and independent of SportsDataIO,
The Odds API, or any other aggregator. Each accepted observation must retain:

- Provider pipeline.
- SportsDataIO sportsbook ID and name.
- Canonical underlying sportsbook identity.
- Mapping version and evidence.
- Observation time and effective interval where required.

The registry must address aliases, rebrands, skins, exchanges, state and regional variants,
duplicate IDs, shared odds, acquired brands, delisted brands, revived IDs, ambiguous mappings,
and differences between current and historical products.

Ambiguous mappings fail closed. When SportsDataIO and The Odds API carry the same underlying
sportsbook, both provider observations may be preserved with independent pipeline provenance, but
the underlying sportsbook counts once for source independence.

Provider and price disagreement must remain visible. This ADR introduces no automatic numerical
conflict threshold.

## 26. Price format, precision, and deterministic-conversion gate

Future licensed evidence must establish:

- Provider-native American, decimal, or other price representation.
- Numeric type, precision, scale, and rounding.
- Finite, positive, minimum, and maximum behavior.
- Suspended, unavailable, missing, or unlisted prices.
- Current, historical, replay, correction, and backfill consistency.
- Whether SportsDataIO or a sportsbook performed a conversion.
- Deterministic conversion rules and loss characterization if normalization is required.
- Rights to retain raw and normalized prices.

A public decimal or American field name does not prove lossless source representation. Invalid,
non-finite, zero, negative, malformed, lossy, or ambiguous prices fail closed.

## 27. Quota, rate-limit, retry, outage, service, and recovery gate

Future written and licensed evidence must establish:

- Exact account quota and reset window.
- Current, historical, Replay, Vault, archive, and download costs.
- Operation, page, record, object, market, sportsbook, and source-ID cost behavior.
- Empty, failed, unauthorized, redirected, rate-limited, timed-out, and server-error costs.
- Quota and rate-limit headers and their update behavior.
- Account-wide and operation-specific limits.
- Requests per second and burst behavior.
- `429`, timeout, connection, redirect, and `5xx` behavior.
- Maintenance windows and service-status signaling.
- Service commitments, exclusions, and account-specific incident behavior.
- Permitted and prohibited retries, backoff, jitter, and idempotency.
- Hidden SDK or HTTP-client retry behavior.
- Partial coverage, stale responses, recovery, backfill, and missed-snapshot or
  missed-correction recovery.
- Incident-evidence retention.

Stage 6D controls override generic guidance: concurrency is exactly one and the provider retry
budget is zero. There is no automatic retry, backoff request, hidden request, redirect retry,
substitute request, exploratory recovery request, pagination outside an assigned slot, or
operation expansion.

No future request may deliberately provoke a `429`, timeout, failure, or outage. Quota, limit,
service, and recovery evidence must be captured opportunistically from authorized numbered
operations or obtained through authorized written evidence. A failure or outage is evidence, not
permission to retry.

## 28. Storage, caching, persistence, retention, archival, backup, and deletion gate

Before any evidence acquisition, written rights and obligations must resolve:

- Raw-response, Replay, archive-object, and historical-download acquisition.
- Encrypted temporary raw storage.
- Caching and cache duration.
- Normalized record persistence.
- Provider game, team, market, outcome, sportsbook, and optional identifier persistence.
- Point-in-time event, market, price, timestamp, line-movement, replay, and correction storage.
- Retention duration and correction-history retention.
- Archival.
- Local, cloud, and removable backup rights, locations, encryption, and restrictions.
- Deletion and deletion propagation.
- Cryptographic erasure.
- Deletion verification and destruction certification.
- Post-termination storage and deletion.

No raw or licensed evidence may be acquired before storage, caching, retention, backup, deletion,
workspace, authorized-person, and reviewer controls pass.

## 29. Derived-data, model-use, display, redistribution, fixture, and post-termination gate

Before active preflight, written rights and obligations must resolve:

- Derived-data creation and retention.
- De-vigged-data creation and retention.
- Model-input and model-output treatment.
- Backtesting, research, and other analytical use.
- Internal display.
- External display.
- Attribution.
- Redistribution and repackaging.
- Support disclosure.
- Schema-documentation use.
- Hand-authored synthetic fixture rights.
- Development, test, and CI use.
- Paper-environment use.
- Sportsbook-level restrictions.
- Audit and evidence-production requirements.
- Termination and post-termination access, retention, deletion, and certification.

No licensed payload may become a committed fixture. Fixture creation requires a later separate HQ
authorization and compliance with the provider-preflight policy. Public marketing about research,
modeling, testing, or analytics does not grant ALARIUM those rights.

## 30. Exact bounded future 24-slot manifest decision

Stage 6D approves only the design of a possible future manifest. It does not authorize execution.
The later normative provider plan must define exactly 24 numbered slots, `01` through `24`.

The manifest must cover, within those 24 slots:

- Current competition or league, season and season-type, team, and sportsbook dictionaries.
- Current event discovery and betting-event association.
- Current moneyline-market discovery.
- A current complete exactly-two-outcome snapshot.
- Strict scheduled-start-boundary evidence.
- Full-game and all-required-overtime evidence.
- Current identifier, duplicate, timestamp, and repeat-observation evidence.
- Historical product or operation discovery.
- Historical event, market, and complete snapshot evidence.
- Historical boundary, cadence, gap, replay, duplicate, correction, stale, partial, and backfill
  evidence.
- Current-versus-historical schema and identifier continuity.
- An alternate historical access-surface comparison without fuzzy matching.
- NBA Cup negative-scope evidence.
- Outage and recovery evidence without deliberately provoking failure.

Negative-scope post-start evidence remains separately authorization-gated. It can demonstrate
rejection behavior only. It cannot enter V1, authorize active preflight outside its assigned slot,
or authorize paper-execution, live, or real-money behavior.

The exact product, operations, parameters, time windows, anchors, sportsbook allowlist, expected
cost, evidence capture, stop conditions, and dependent-slot behavior must be fixed before any
later execution authorization.

## 31. Concurrency-one and provider-retry-zero controls

Immutable manifest controls are:

- Exactly 24 numbered slots: `01` through `24`.
- Concurrency exactly one.
- Provider retry budget zero.
- No automatic retry.
- No hidden request.
- No substitute request.
- No exploratory request.
- No uncounted redirect.
- No pagination unless separately represented by an assigned numbered slot.
- Every attempt consumes its assigned slot.
- Blocked, unavailable, failed, or unused slots are not replaced.
- No operation, parameter, sportsbook, market, product, or access-surface substitution.
- No execution without later separate HQ authorization.
- Commercial authorization is distinct from technical authorization.
- Active preflight does not begin merely because this ADR or the Stage 6D package is merged.

All entitlement, licensing, storage, workspace, credential, quota, and reviewer gates remain
open. No exact operation cost or account allowance has been established.

## 32. Evidence dispositions and expired-evidence handling

The provider-specific planning ledger may distinguish `public candidate established`, `open`,
`failed`, `expired`, and `not applicable`:

- `public candidate established` means only that an official unauthenticated page describes a
  candidate capability. It is not a provider-gate pass.
- `open` means the required fact or right has not been proven.
- `failed` means reviewed evidence contradicts the requirement.
- `expired` means prior evidence is no longer current enough to support a decision.
- `not applicable` is limited to a genuinely inapplicable provider question, such as a local
  receipt time not supplied by the provider schema.

The committed safe-summary schema in the provider-preflight policy remains unchanged and permits
`passed`, `failed`, `open`, and `not applicable`, with a separate expiration or revalidation date.
It does not directly permit `public candidate established` or `expired`.

Until that policy is separately changed, expired evidence fails closed and must be represented in
a committed safe summary as `open`, with the narrow fact that earlier evidence expired. A public
candidate cannot be promoted to a passed provider-specific gate.

No SportsDataIO provider-specific gate has passed.

## 33. Active-preflight entry prerequisites

Active SportsDataIO preflight requires a later separate HQ authorization of:

- Provider, product, operation, and purpose.
- Authorized legal customer and contracting entity.
- Authorized person, workstation, time window, and reviewer.
- Exact account, plan, subscription, entitlement, and environment.
- Exact 24-slot manifest.
- Exact operations, parameters, bounds, and pagination decisions.
- Exact authoritative event anchors and identity evidence.
- Exact one-to-three-sportsbook allowlist.
- Managed secret-store entry and least-privilege credential.
- Commercial and licensed-use rights.
- Confidential workspace and encryption.
- Storage, caching, retention, archival, backup, deletion, and post-termination controls.
- Quota, rate limits, costs, retry rules, service evidence, and incident response.
- Logging, redaction, disclosure, and safe-summary controls.

Any missing, ambiguous, conflicting, stale, or expired prerequisite blocks entry. No credential
may be created, retrieved, injected, printed, or tested before the complete entry gate passes.

## 34. Fail-fast stop conditions

Any future active preflight must stop the affected slot and all dependent slots on:

- Missing, ambiguous, conflicting, or expired prerequisite evidence.
- Entitlement or licensed-use ambiguity.
- Unexpected operation, parameter, page, object, file, response, or payload.
- Unapproved market, period, sportsbook, event, season, or product scope.
- Redirect, retry, hidden request, pagination outside a slot, or substitute operation.
- Unexpected quota cost, missing quota evidence, or limit ambiguity.
- Credential, account, contract, payload, or confidential-data exposure.
- Secret-store, workspace, encryption, logging, redaction, or deletion failure.
- Identity, participant, schedule, season, Cup, market, sportsbook, outcome, timestamp, or rules
  conflict.
- Partial, stale, post-start, live, in-play, or otherwise ineligible data.
- Provider incident, service uncertainty, disclosure risk, rights conflict, or retention conflict.

No failed or blocked slot may be replaced. No error, outage, or incomplete result authorizes a
retry or exploratory request.

## 35. Active-preflight exit requirements

Future active-preflight exit requires:

- Exact reconciliation of all 24 slots.
- Every slot classified as completed, blocked, failed, or unused.
- Redaction-reviewed safe summaries.
- Explicit confirmed, failed, open, expired, and not-applicable findings subject to the committed
  schema-compatibility rule.
- Opaque evidence references and revalidation dates.
- Compliant retention or verified deletion of every acquired evidence item.
- Credential removal, rotation, or revocation as required.
- Deletion records without confidential data.
- Incident containment and safe incident recording.
- Reviewer sign-off.
- Explicit confirmation that findings do not authorize fixtures, dependencies, provider modules,
  adapters, paper-execution expansion, live behavior, or real-money behavior.

No technical or commercial finding alone authorizes implementation.

## 36. Remaining fixture, dependency, provider-module, and adapter gates

No provider-specific factual gate passes through this ADR. Open gates include account, trial,
evaluation, plan, subscription, entitlement, permitted use, credential, operations, parameters,
pagination, payload, fields, schema compatibility, identifier continuity, canonical identity,
participants, season and Cup classification, status, market identity, period, sportsbook identity,
outcome identity, exactly-two-outcome atomicity, full-game scope, overtime, rules, pre-event
status, timestamps, history, replay, duplicates, gaps, corrections, stale or partial behavior,
backfills, quota, rate limits, retries, outages, service, recovery, storage, caching, retention,
archival, backup, deletion, derived data, model use, display, redistribution, fixtures,
post-termination handling, security, dependency review, provider-module authorization, and adapter
authorization.

No SDK, HTTP client, parser, dependency, provider module, fixture, source-contract change,
persistence path, event matcher, reconciliation component, scheduler, poller, runtime ingestion,
model integration, paper-order generation, or adapter is authorized.

A provider-specific gate passing would not make SportsDataIO adapter-ready. Adapter implementation
requires a later separate HQ decision with an exact starting checkpoint, separate branch,
separate changed-path allowlist, threat model, dependency and supply-chain review, authentication
design, network controls, parsing and validation design, logging and redaction controls,
persistence decision, fixture decision, normalization mapping, rejection and manual-review
behavior, tests, validation, and commit sequence.

## 37. Consequences

Stage 6D provides a bounded, auditable, fail-closed authorization package for future
consideration. It makes the candidate role, evidence surfaces, field requirements, identity
requirements, semantic requirements, timestamp lineage, historical tests, sportsbook
deduplication, commercial questions, operational controls, manifest ceiling, and implementation
boundary explicit.

The cost is deliberate conservatism. Public candidate capabilities cannot be used until written
commercial rights and authorized licensed evidence resolve every applicable gate. Missing
evidence blocks progress rather than being inferred from marketing, public field names, apparent
schema shape, or technical feasibility.

The source-role selections, provider-neutral contracts, frozen NBA semantics, append-only
behavior, persistence, database behavior, runtime, paper execution, and live-execution boundary
do not change.

## 38. Explicit exclusions

Stage 6D does not create, obtain, perform, validate, implement, or authorize:

- Provider contact, sales contact, account creation, trial access, evaluation, quote, terms
  acceptance, subscription, plan selection, entitlement, or product activation.
- Credential creation, retrieval, injection, printing, testing, or secret-store entry.
- Provider authentication, an API request, interactive-console use, or execution of a public
  example.
- Access to licensed, authenticated, confidential, proprietary, or customer-only documentation.
- Replay activation, Vault access, archive access, historical download, object retrieval, or
  custom delivery.
- Acquisition, copying, saving, or reproduction of a sample, response, payload, proprietary
  schema, confidential commercial evidence, screenshot, or provider-specific fixture.
- Population of `run/provider_preflight/` or another confidential-evidence workspace.
- An SDK, HTTP client, parser, dependency, provider module, fixture, adapter, poller, scheduler,
  or runtime integration.
- A provider-neutral source-contract change, NBA semantic change, persistence or database change,
  event matching, reconciliation, model or strategy work, or price-source implementation.
- The Odds API manifest execution or adapter implementation.
- Sportradar manifest execution or adapter implementation.
- Paper-execution expansion, paper-order generation, real-money behavior, or live behavior.

## 39. Current conclusion

SportsDataIO remains the conditional independent Price Source B candidate only. It remains
unauthorized and has not entered or passed active preflight. No SportsDataIO provider-specific
gate has passed. Every commercial, entitlement, licensed-rights, payload, identity,
classification, semantic, timestamp, historical, quota, retention, security, fixture, dependency,
provider-module, and adapter gate remains open.

The exact 24-slot future manifest is not authorized for execution. Its concurrency remains exactly
one and its provider retry budget remains zero. No account, trial, evaluation, plan, subscription,
entitlement, credential, request, response, payload, download, fixture, dependency, provider
module, or adapter exists.

Sportradar remains the conditional authoritative event and outcome candidate, remains
unauthorized, and its 24-slot manifest remains unexecuted. The Odds API remains conditional Price
Source A, remains unauthorized, and its 24-slot manifest remains unexecuted.

No fixture, dependency, provider module, or adapter is authorized. Execution remains paper-only.
`ALARIUM_LIVE_ENABLED=false`.

A separate HQ authorization is required before active SportsDataIO preflight. Another later,
separate HQ authorization is required before any fixture, dependency, provider-module, or adapter
implementation.
