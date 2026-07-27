# SportsDataIO NBA betting preflight plan

## 1. Status and authorization boundary

- **Status:** Proposed
- **Date:** 2026-07-25
- **Stage:** 6D — SportsDataIO Price-Source B Preflight Authorization Package
- **Controlling decision:**
  [ADR-0011](../adr/0011-sportsdataio-preflight-authorization-plan.md)
- **General policy:** [Provider-preflight policy](provider_preflight_policy.md)

This document is normative only for planning and authorization boundaries. It is subordinate to
ADR-0011 and the provider-preflight policy. It does not authorize provider contact, an account,
terms acceptance, a subscription, entitlement, a credential, authenticated documentation, an API
request, a download, payload acquisition, active preflight, or implementation.

SportsDataIO remains unauthorized. It has not entered or passed active preflight. No
provider-specific gate has passed. Every commercial, entitlement, licensed, technical, semantic,
security, fixture, dependency, provider-module, and adapter gate remains open. The future
24-slot manifest remains unauthorized.

## 2. Normative references

This plan inherits and must not weaken:

- [ADR-0007](../adr/0007-select-v1-source-roles.md), the conditional source-role decision.
- [ADR-0008](../adr/0008-provider-preflight-readiness.md), the general preflight decision.
- [ADR-0009](../adr/0009-sportradar-preflight-authorization-plan.md), the authoritative-source
  planning decision.
- [ADR-0010](../adr/0010-the-odds-api-preflight-authorization-plan.md), the Price-Source A
  planning decision.
- [ADR-0011](../adr/0011-sportsdataio-preflight-authorization-plan.md), the controlling
  SportsDataIO decision.
- [Provider-preflight policy](provider_preflight_policy.md).
- [Sportradar NBA API v8 plan](sportradar_nba_v8_preflight_plan.md).
- [The Odds API v4 plan](the_odds_api_v4_preflight_plan.md).
- [NBA V1 source-role audit](nba_v1_source_audit.md).
- [NBA Regular Season moneyline specification](../markets/nba_regular_season_moneyline.md).
- [Data contracts](../DATA_CONTRACTS.md).
- [`source_contracts.py`](../../src/alarium/data/source_contracts.py).

The terms **must**, **must not**, **required**, **prohibited**, and **may only** are binding.
Missing, ambiguous, conflicting, stale, expired, or insufficiently authorized evidence fails
closed.

## 3. Inherited source-role and semantic decisions

The inherited decisions remain:

- SportsDataIO is the conditional independent Price Source B candidate only.
- The Odds API remains conditional Price Source A.
- Sportradar remains the conditional authoritative event and outcome source.
- Provider identifiers are aliases. Canonical NBA identity requires separately authorized
  authoritative Sportradar evidence.
- NBA V1 covers NBA Regular Season events only and excludes NBA Cup-related events.
- The eligible market is a two-team, full-game, team-to-win moneyline including all required
  overtime.
- Exactly two unique participating-team outcomes must share one compatible atomic context.
- Accepted observations must be strictly earlier than the authoritative scheduled start known at
  observation time.
- Exactly-at-start and post-start observations are rejected.
- Schedule, identity, observation, replay, and correction evidence remains append-only.
- Provider-neutral source contracts and frozen NBA semantics remain unchanged.
- Execution remains paper-only and `ALARIUM_LIVE_ENABLED=false`.

## 4. Price Source B responsibilities

The bounded Price Source B role is one independently contracted price-aggregation pipeline and a
possible source of sportsbook-specific, pre-event NBA full-game moneyline observations.
SportsDataIO is a candidate evidence source for:

- `SourceEvent`.
- `SourceMoneylineSnapshot`.
- `SourceMoneylineOutcome`.
- `SourceMoneylineObservation`.

Each future retained observation must preserve the SportsDataIO pipeline, account/product
operation context through opaque references, provider event and market aliases, sportsbook
identity, outcome identity, authoritative canonical association, rules reference, timestamps,
manifest slot, receipt lineage, and evidence disposition.

## 5. Prohibited substitutions and prohibited authority

SportsDataIO is not:

- The authoritative event source.
- The authoritative outcome or settlement source.
- A substitute for Sportradar.
- Price Source A.
- A consensus or de-vigging source.
- A canonical sportsbook registry.
- An automatic second underlying sportsbook when The Odds API carries the same sportsbook.

SportsDataIO cannot occupy both price-source roles. A SportsDataIO score, status, result, market
result, or grading cannot settle an event. A public or licensed SportsDataIO field cannot replace
the separately authorized authoritative identity, classification, schedule, status, score,
winner, or correction evidence required from Sportradar.

## 6. Provider-pipeline independence

Pipeline independence requires separately contracted, authenticated, operated, observed, and
retained provider paths. A SportsDataIO observation must retain its own:

- Provider role and normalized `source_id`.
- Account, product, environment, operation, and manifest-slot lineage through opaque references.
- Provider event, market, outcome, team, and sportsbook identifiers.
- Source timestamps, local receipt time, raw-evidence reference, and correction linkage.

The SportsDataIO pipeline must not copy, reconstruct, or derive its source observation from The
Odds API. Pipeline disagreement and duplicate observations must remain append-only evidence and
must be reviewed rather than overwritten.

## 7. Underlying-sportsbook independence

Pipeline independence does not establish underlying-sportsbook independence. A provider-neutral
canonical sportsbook registry must identify the actual underlying sportsbook behind each
aggregator alias.

When SportsDataIO and The Odds API carry the same underlying sportsbook:

- Both provider observations may be preserved.
- Both must retain independent pipeline provenance.
- Any disagreement must remain visible.
- The underlying sportsbook counts once for source independence.
- The pair must not be represented as two independent underlying markets.

No automatic numerical provider-disagreement threshold exists.

## 8. Evidence classes and fail-closed dispositions

The Stage 6A evidence classes apply:

1. Official public evidence.
2. Confidential commercial evidence.
3. Raw licensed technical evidence.
4. Sanitized committed evidence summary.
5. Credential and security material.
6. Hand-authored synthetic fixture.

This planning document uses these dispositions:

- **Accepted:** future evidence fully satisfies one narrowly named gate after authorized review.
- **Open:** required evidence is missing, ambiguous, incomplete, or unresolved.
- **Failed:** reviewed evidence contradicts the requirement.
- **Expired:** evidence is no longer current enough to support the gate and fails closed.
- **Not applicable:** the question genuinely does not apply, such as a local receipt timestamp
  not supplied by a provider schema.

Official-public evidence may establish a **public candidate** only. It must not be labeled
accepted for a provider-specific runtime, commercial, entitlement, licensed-rights, or semantic
gate.

The committed safe-summary schema permits `passed`, `failed`, `open`, and `not applicable`, plus
an expiration or revalidation date. A future accepted gate maps only to the narrowly equivalent
`passed` safe-summary disposition. Expired evidence must be recorded as `open` with the narrow
fact that prior evidence expired. No provider-specific gate is accepted or passed in this plan.

## 9. Official-public evidence methodology

The approved Stage 6D review used only individual, official, unauthenticated SportsDataIO pages.
It made no provider request, used no credential or interactive console, copied no payload or
sample value, downloaded no historical data, conducted no automated crawl, and bypassed no access
control.

For each item, the ledger records the official title and URL, access date, category, surface,
narrow public candidate, limitations, and verification status. Public marketing does not prove
entitlement, licensed use, authenticated operation access, runtime fields, schema compatibility,
identifier continuity, quota behavior, storage rights, or production behavior.

Every public item requires revalidation before future active preflight. Every authenticated,
runtime, commercial, entitlement-dependent, contract-dependent, or licensed claim remains
**UNVERIFIED**.

## 10. Official-public evidence ledger

The access date for every item is `2026-07-25`.

### SDIO-PUB-001 — NBA API Documentation

- **Exact page title:** NBA API Documentation
- **Official URL:** <https://sportsdata.io/developers/api-documentation/nba>
- **Category:** Public API documentation
- **Surface classification:** Current APIs and historical API infrastructure
- **Supported public candidate:** Public operation names exist for schedules, games, teams,
  sportsbooks, betting events, betting markets, and line movement. Public documentation
  distinguishes current betting operations from older historical betting infrastructure.
- **Limitations:** Operations require authenticated access. Public operation names do not prove
  ALARIUM entitlement, actual payloads, field presence, parameter support, pagination behavior,
  quotas, or NBA betting availability.
- **Verification status:** Public candidate established; authenticated access, entitlement, and
  runtime behavior remain **UNVERIFIED**.

### SDIO-PUB-002 — NBA Data Dictionary

- **Exact page title:** NBA Data Dictionary
- **Official URL:** <https://sportsdata.io/developers/data-dictionary/nba>
- **Category:** Public dictionary and schema documentation
- **Surface classification:** Dictionaries and candidate schemas
- **Supported public candidate:** Public field names exist for game IDs, global game IDs, seasons,
  statuses, start times, teams, team roles, betting events, markets, periods, sportsbooks,
  outcomes, prices, availability, in-play status, created times, updated times, and unlisting
  times.
- **Limitations:** Public names do not prove runtime presence, types, nullability, precision,
  stability, atomicity, semantic suitability, current-versus-historical compatibility, or
  persistence and redistribution rights.
- **Verification status:** Public schema candidates established; actual licensed schema and
  runtime behavior remain **UNVERIFIED**.

### SDIO-PUB-003 — NBA Data Workflow Guide

- **Exact page title:** NBA Data Workflow Guide
- **Official URL:** <https://sportsdata.io/developers/workflow-guide/nba>
- **Category:** Public workflow documentation
- **Surface classification:** Current APIs and operational concepts
- **Supported public candidate:** Public descriptions exist for schedules, game IDs, season types,
  tournament indicators, postponed-game replacement behavior, team updates, venue context,
  pregame lines, line movement, and transition to in-play coverage.
- **Limitations:** The page does not prove canonical NBA identity, strict pre-event
  classification, full-game moneyline scope, overtime inclusion, actual cadence, or complete
  correction behavior.
- **Verification status:** Public workflow candidates established; semantic and runtime behavior
  remain **UNVERIFIED**.

### SDIO-PUB-004 — NBA Data Feed API

- **Exact page title:** NBA Data Feed API
- **Official URL:** <https://sportsdata.io/nba-api>
- **Category:** Public NBA product and coverage page
- **Surface classification:** Current APIs and historical product marketing
- **Supported public candidate:** The page publicly identifies NBA schedules, game information,
  pregame odds, line movement, in-play odds, and historical offerings.
- **Limitations:** Marketing statements are not endpoint, entitlement, SLA, completeness, field,
  or licensed-use evidence. References to odds grading or resulting cannot authorize
  SportsDataIO as ALARIUM's settlement source.
- **Verification status:** Public product candidate established; all substantive provider gates
  remain **UNVERIFIED**.

### SDIO-PUB-005 — Betting Odds API

- **Exact page title:** Betting Odds API
- **Official URL:** <https://sportsdata.io/live-odds-api>
- **Category:** Public betting product page
- **Surface classification:** Current betting APIs and historical odds marketing
- **Supported public candidate:** Public descriptions identify sportsbook aggregation,
  pre-match odds, in-play odds, opening and closing prices, line movement, and historical odds.
- **Limitations:** NBA availability, exact sportsbooks, market semantics, update atomicity,
  historical completeness, rules, entitlement, and licensing are not established.
- **Verification status:** Public betting-product candidate established; entitlement and runtime
  behavior remain **UNVERIFIED**.

### SDIO-PUB-006 — Historical Sports Data

- **Exact page title:** Historical Sports Data
- **Official URL:** <https://sportsdata.io/historical-sports-data>
- **Category:** Public historical product page
- **Surface classification:** Historical APIs, historical infrastructure, and download products
- **Supported public candidate:** Historical databases and API/download delivery are publicly
  described. The page makes a public marketing claim that historical data may resemble
  current-season structures.
- **Limitations:** Exact NBA betting seasons, schemas, cadence, gaps, corrections, delivery
  method, entitlement, download rights, reuse, and retention are not proven.
- **Verification status:** Public historical-product candidate established; access, licensed use,
  and runtime behavior remain **UNVERIFIED**.

### SDIO-PUB-007 — SportsDataIO Vault

- **Exact page title:** SportsDataIO Vault
- **Official URL:** <https://sportsdata.io/vault>
- **Category:** Public archive and historical-product page
- **Surface classification:** Historical API, archive, object-storage, and custom delivery
- **Supported public candidate:** Historical sports and odds data may be offered through API,
  object-storage, or custom delivery mechanisms.
- **Limitations:** No exact ALARIUM product, season, sportsbook set, object, file, schema, cost,
  entitlement, storage right, or reuse right is established.
- **Verification status:** Public archive candidate established; availability and all rights
  remain **UNVERIFIED**.

### SDIO-PUB-008 — Getting Started with Sports Data APIs

- **Exact page title:** Getting Started with Sports Data APIs
- **Official URL:** <https://sportsdata.io/developers>
- **Category:** Public developer and access-method guidance
- **Surface classification:** Current API access, trial/dev access, Replay, and Vault
- **Supported public candidate:** Public descriptions distinguish scrambled evaluation access,
  Replay, commercial League APIs, and Vault. Historical data may use prior-season parameters on
  production-style operations or separate archive infrastructure, depending on the feed.
- **Limitations:** No access method was selected or used. Trial, Replay, Dev Key, League API, and
  Vault descriptions are not authorization. Public descriptions differ in scope across pages;
  evaluation and NBA betting eligibility remain unresolved.
- **Verification status:** Public access-method taxonomy established; account, trial, plan,
  subscription, and entitlement remain **UNVERIFIED**.

### SDIO-PUB-009 — API Resources — Introduction & Testing

- **Exact page title:** API Resources — Introduction & Testing
- **Official URL:** <https://sportsdata.io/developers/apis>
- **Category:** Public testing and integration guidance
- **Surface classification:** Current APIs and public documentation
- **Supported public candidate:** SportsDataIO publicly describes using coverage pages and API
  documentation to identify candidate feeds and operations.
- **Limitations:** No test or interactive console was executed. The page does not prove ALARIUM
  access, production behavior, technical compatibility, or permitted evaluation use.
- **Verification status:** Public methodology candidate established; technical and commercial
  access remain **UNVERIFIED**.

### SDIO-PUB-010 — Frequently Asked Questions

- **Exact page title:** Frequently Asked Questions
- **Official URL:** <https://sportsdata.io/help/faq>
- **Category:** Public operational guidance
- **Surface classification:** Dictionaries, status, schedules, identifiers, and general behavior
- **Supported public candidate:** Public statements describe Eastern-time conventions; scheduled,
  in-progress, final, suspended, postponed, delayed, and canceled game statuses; replacement game
  IDs when NBA games move dates; designated home/away roles at neutral sites; a public
  service-status surface; and a sportsbook-directory operation.
- **Limitations:** Per-field timezone, precision, authoritative identity, incident completeness,
  quota limits, retry permission, and sportsbook continuity are not proven. The linked status
  surface did not produce independently validated incident content during the approved review.
- **Verification status:** Narrow public behavior candidates established; operational guarantees
  remain **UNVERIFIED**.

### SDIO-PUB-011 — Terms of Service

- **Exact page title:** Terms of Service
- **Official URL:** <https://sportsdata.io/terms-of-service>
- **Category:** Public legal and commercial terms
- **Surface classification:** Commercial and licensing terms
- **Supported public candidate:** Public terms prohibit unauthorized scraping and circumvention
  of access controls; describe purchased access as limited, non-exclusive, non-transferable, and
  non-sublicensable; state intellectual-property restrictions; and state that service may be
  unavailable, delayed, interrupted, or erroneous.
- **Limitations:** Public terms do not establish ALARIUM-specific betting analysis, storage,
  caching, persistence, derived-data, display, redistribution, fixture, audit, attribution, or
  post-termination rights.
- **Verification status:** Public restrictions identified; every ALARIUM commercial and
  licensed-rights question remains **UNVERIFIED**.

## 11. Public-evidence limitations

The ledger does not establish:

- An account, trial, subscription, plan, entitlement, credential, or permitted environment.
- Exact authenticated operations, parameters, pagination, request volume, or response behavior.
- Runtime field presence, types, nullability, precision, atomicity, or schema compatibility.
- Identifier stability or current-versus-historical continuity.
- Canonical NBA identity, Regular Season classification, NBA Cup exclusion, market scope,
  overtime, rules, or exactly-two-outcome atomicity.
- A truthful provider source timestamp accepted as `observed_at`.
- Historical completeness, cadence, gaps, replay, correction, stale, partial, or backfill
  behavior.
- Quota, rate-limit, retry, outage, SLA, incident, or recovery behavior for ALARIUM.
- Licensed acquisition, storage, caching, persistence, retention, derived use, display,
  redistribution, fixture, or post-termination rights.

No public field is accepted as runtime evidence. No public SportsDataIO field has been accepted as
`observed_at`.

## 12. Current API product boundary

Current API candidates are limited to NBA competition, season, team, sportsbook, schedule,
betting-event, moneyline-market, game-line, rules-metadata, and repeat-observation classes needed
by the manifest.

No exact current product, API version, operation, parameter set, response envelope, sportsbook
coverage, quota, or entitlement is selected. A current API candidate cannot establish historical
behavior, authoritative identity, settlement authority, or licensed persistence.

## 13. Historical API and archive-infrastructure boundary

Older or historical API infrastructure remains separate from current APIs. Future evidence must
identify the exact product, version, seasons, operations, parameters, time-selection behavior,
pagination, schema, identifier namespaces, cadence, correction model, cost, entitlement, storage
rights, and reuse rights.

No claim of production-style or similar historical structures proves compatibility. Historical
API, archive, object-storage, Replay, Vault, and download evidence must not be mixed without an
authorized deterministic comparison.

## 14. Dictionary and schema-documentation boundary

Public dictionaries identify candidate terms and relationships only. They do not prove:

- Runtime presence, type, nullability, precision, or atomic scope.
- Actual response envelopes or pagination.
- Identifier uniqueness, stability, or persistence rights.
- Current-versus-historical compatibility.
- Market, timestamp, or rules semantics.

Licensed schema documentation remains confidential unless disclosure rights explicitly permit a
sanitized summary. A public field name must not be copied into normalization without runtime and
semantic proof.

## 15. Replay, Vault, archive, and download-product boundary

Replay, Vault, archive, object-storage, downloadable historical products, and custom delivery are
distinct candidate surfaces. Evidence from one surface must not establish another.

Before any such surface may be accessed, written evidence must resolve product entitlement,
authentication, session or object behavior, operation limits, file or object integrity,
encryption, storage, caching, retention, backup, deletion, derived use, redistribution, audit,
termination, and post-termination handling. No Replay session, Vault access, archive object,
download, or custom delivery is authorized.

## 16. Candidate account, plan, subscription, entitlement, and environment boundary

No account, trial, evaluation, quote, product, plan, subscription, entitlement, credential,
environment, operation, parameter ledger, pagination plan, sportsbook allowlist, quota, or
delivery surface is selected.

Future evidence must name the legal customer and contracting entity; exact account, product,
version, plan, subscription, and entitlement; exact current and historical access; exact
authorized people, workstation, environment, and time window; and exact permitted analytical,
paper, storage, display, and post-termination uses.

Production, live, and real-money use remain excluded. Development, CI, research, and paper use
each require express rights.

## 17. Preconditions for future active preflight

Before any active preflight, HQ must separately approve:

- The exact account, legal entity, product, version, plan, subscription, and entitlement.
- The authorized person, workstation, reviewer, and time window.
- Commercial, licensed-use, storage, retention, deletion, and post-termination evidence.
- The credential design and managed secret-store entry.
- The confidential workspace and encryption controls.
- The exact 24-slot manifest, operation/parameter ledger, anchors, and sportsbook allowlist.
- Quota, rate-limit, retry, incident, logging, redaction, disclosure, and recovery controls.

Any missing, ambiguous, conflicting, stale, or expired prerequisite blocks entry. Merging this
plan does not begin active preflight.

## 18. Protected assets

Protected assets include:

- Credentials, tokens, secret-store references, account identifiers, and authentication material.
- Commercial documents, plan details, pricing, quota, support, and entitlement evidence.
- Licensed schemas, responses, downloads, archive objects, and exact sample values.
- Provider event, team, market, outcome, sportsbook, and optional global identifiers.
- Raw and normalized prices, timestamps, line movement, replay, backfills, and corrections.
- Canonical event and sportsbook mappings, rules, evidence summaries, and deletion records.
- Incident, outage, recovery, retention, and post-termination evidence.

## 19. Confidential-workspace controls

Any later raw licensed evidence must remain under `run/provider_preflight/` only after that
workspace is separately authorized and verified. It must be ignored by Git, encrypted at rest,
need-to-know, non-synchronized, and protected from CI, caches, artifacts, indexing, editor
recovery, screenshots, clipboard synchronization, telemetry, and unapproved backups.

The workspace must have a pre-approved retention duration, deletion method, backup prohibition or
authorization, access list, reviewer, incident response, and post-termination procedure. Its
absence today is required and does not block this documentation-only plan.

## 20. Provider-specific threat model

Threats include:

- Credential or account exposure through source, commands, logs, history, tracebacks, screenshots,
  process arguments, CI, caches, chat, or pull requests.
- Accidental account creation, trial activation, terms acceptance, sales contact, subscription,
  or product activation.
- Unauthorized operation, hidden retry, pagination, redirect, substitute call, exploratory call,
  or quota overrun.
- Licensed response, archive, download, schema, or commercial evidence escaping its workspace.
- Mixing current/historical surfaces, events, books, markets, periods, outcomes, rules, or
  timestamps into a record that never existed.
- Alias collisions, identifier replacement, sportsbook double-counting, stale or partial pairs,
  post-start acceptance, and correction overwrite.
- Retention, backup, derived use, display, redistribution, fixture creation, or access beyond
  written rights.

Controls must be least privilege, serial execution, retry zero, exact slot accounting,
append-only evidence, fail-closed rejection, redacted summaries, repository/history secret scans,
verified deletion, and immediate containment on suspected exposure.

## 21. Minimum current operation candidates

The bounded non-executable current candidates are:

1. Competition or league dictionary.
2. Season and season-type dictionary.
3. Team dictionary.
4. Sportsbook dictionary.
5. Schedule or event discovery.
6. Betting-event association.
7. Full-game moneyline-market discovery.
8. Complete sportsbook-specific snapshot.
9. Market, bet-type, period, status, update, and rules metadata.
10. One planned repeat current observation.

Exact operation names and availability remain open. No host, query, credential, request body, or
response example is recorded.

## 22. Minimum historical operation or product candidates

The bounded non-executable historical candidates are:

1. Historical product or operation catalog.
2. Historical event discovery.
3. Historical moneyline-market discovery.
4. Historical point-in-time complete snapshot.
5. Historical line-movement or snapshot series.
6. Historical pre-start and negative-scope boundary evidence.
7. Historical cadence, gap, replay, duplicate, correction, stale, partial, and backfill evidence.
8. One alternate historical access surface for compatibility comparison.
9. Historical NBA Cup negative-scope evidence.
10. Written or opportunistic outage and recovery evidence.

Exact product, operation, season, delivery format, entitlement, cost, and retention rights remain
open.

## 23. Parameter, pagination, and data-volume minimization

Every future slot must fix the smallest authorized scope:

- NBA only.
- One deterministic event anchor where applicable.
- One full-game moneyline market family.
- An exact HQ-approved allowlist of one to three sportsbooks.
- One fixed time point or bounded interval.
- Only fields and metadata required by the named evidence gate.
- No live-market expansion, alternate market, derivative, prop, total, spread, future, or parlay.
- No optional product or identifier expansion without separate approval.
- No pagination unless each page is represented by its own preassigned numbered slot.
- No operation, product, parameter, date, book, market, or access-surface substitution.

Any result that cannot fit the fixed bound stops the slot. It does not authorize another request.

## 24. `SourceEvent` field-evidence matrix

| Field | Required licensed evidence | Accepted meaning | Rejected substitutes | Related slots | Fail-closed result and current disposition |
|---|---|---|---|---|---|
| `source_id` | Authorized account, product, environment, operation, and ALARIUM source registry | One local SportsDataIO Price Source B pipeline identity | Provider name alone or Price Source A identity | 05–24 | Reject mismatched lineage; **OPEN — UNVERIFIED** |
| `provider_event_id` | Runtime game/betting-event ID scope, uniqueness, replacements, reschedules, history, and persistence rights | Durable SportsDataIO event alias within the proven scope | Team labels, approximate time, or unscoped ID | 05–23 | Reject missing, changed without lineage, or ambiguous alias; **OPEN — UNVERIFIED** |
| `canonical_event_id` | Separately authorized Sportradar identity, participants, schedule, eligibility, and deterministic mapping | Authoritative canonical NBA event association | SportsDataIO ID, fuzzy match, or label match | 05–23 | Reject unresolved, many-to-one, or conflicting mapping; **OPEN — UNVERIFIED** |
| `league` | Licensed competition identity and mapping evidence | NBA only | Generic basketball or marketing label | 01, 05, 14, 23 | Reject non-NBA or ambiguous competition; **OPEN — UNVERIFIED** |
| `season_type` | Licensed season field plus authoritative classification | NBA Regular Season only | Calendar date, product label, or tournament inference | 02, 05, 14, 23 | Reject non-Regular Season or ambiguity; **OPEN — UNVERIFIED** |
| `is_nba_cup` | Licensed tournament indicator plus authoritative Cup classification | False for every eligible V1 event | Missing flag, season label, or schedule inference | 02, 05, 14, 23 | Reject Cup-related or unresolved event; **OPEN — UNVERIFIED** |
| `event_status` | Runtime state meaning, transition, and timing evidence | Scheduled and strictly pre-event | Final, score, market availability, or timestamp alone | 05, 08–12, 14–18 | Reject live, in-progress, suspended, closed, canceled, or unknown; **OPEN — UNVERIFIED** |
| `home_team_id` | Licensed home participant ID plus authoritative mapping and neutral-site behavior | Exact authoritative home participant | Name, city, abbreviation, or positional guess | 03, 05–12, 14–23 | Reject unknown, duplicate, or conflicting mapping; **OPEN — UNVERIFIED** |
| `away_team_id` | Licensed away participant ID plus authoritative mapping and neutral-site behavior | Exact authoritative away participant | Name, city, abbreviation, or positional guess | 03, 05–12, 14–23 | Reject unknown, duplicate, or conflicting mapping; **OPEN — UNVERIFIED** |
| `scheduled_start_at` | Source meaning, timezone, precision, updates, and authoritative schedule lineage | Aware scheduled start equal to the authoritative version known then | Local display time, receipt time, or later corrected time | 05, 08–12, 14–23 | Reject mismatch, low precision, or rewritten history; **OPEN — UNVERIFIED** |
| `observed_at` | Licensed source timestamp proving atomic event observation, timezone, precision, ordering, cache, replay, and correction semantics | Truthful provider source-observation time | Creation, update, wrapper, HTTP, requested, returned, or receipt time without proof | 08–12, 16–24 | Reject absent or ambiguous source time; **OPEN — UNVERIFIED** |
| `received_at` | ALARIUM local UTC first-receipt control and immutable slot lineage | Local aware time not earlier than `observed_at` | Any provider field | 01–24 | Reject clock/lineage failure; not applicable to raw schema, implementation **OPEN** |

No public SportsDataIO field has been accepted as `observed_at`.

## 25. `SourceMoneylineSnapshot` field-evidence matrix

| Field | Required licensed evidence | Accepted meaning | Rejected substitutes | Related slots | Fail-closed result and current disposition |
|---|---|---|---|---|---|
| `source_id` | Same authorized pipeline evidence as associated event | Exact equality with event `source_id` | Provider name or mixed account/product | 07–24 | Reject source mismatch; **OPEN — UNVERIFIED** |
| `provider_event_id` | Same event alias in one compatible response context | Exact equality with event alias | Related betting-event label or fuzzy association | 06–24 | Reject mismatch; **OPEN — UNVERIFIED** |
| `provider_market_id` | Market ID scope across event, book, period, history, replay, and corrections | Durable exact market alias | Bet-type label, period label, or synthetic ID | 07–23 | Reject missing, reused, or unstable ID; **OPEN — UNVERIFIED** |
| `canonical_event_id` | Authoritative association inherited from the event | Exact equality with event canonical ID | SportsDataIO ID or approximate match | 07–23 | Reject mismatch; **OPEN — UNVERIFIED** |
| `market_type` | Runtime market and rules evidence | Two-team moneyline/team-to-win | Price field, generic game line, or label alone | 07–23 | Reject other or ambiguous market; **OPEN — UNVERIFIED** |
| `market_scope` | Period, bet-type, market, and written rules evidence | Full game only | Regulation, quarter, half, alternate, derivative, future, or multi-leg | 07–23 | Reject non-full-game or ambiguity; **OPEN — UNVERIFIED** |
| `market_status` | Market availability/in-play fields with proven transitions and timing | Strict pre-event | Event status, timestamp, or availability alone | 07–12, 15–23 | Reject live, in-play, suspended, closed, partial, or unknown; **OPEN — UNVERIFIED** |
| `includes_overtime` | Versioned sportsbook rules applicable to the exact market and observation | All required overtime included | Market label, provider marketing, or league convention | 10, 15–23 | Reject false, missing, or ambiguous overtime; **OPEN — UNVERIFIED** |
| `scheduled_start_at` | Same authoritative schedule version as the associated event | Exact timestamp equality with event | Later reschedule or provider-only time | 08–12, 16–23 | Reject mismatch or rewritten lineage; **OPEN — UNVERIFIED** |
| `observed_at` | One proven atomic source time for both outcomes and market context | Truthful source snapshot observation time | Market update, outcome update, wrapper, HTTP, or receipt time without proof | 08–12, 16–24 | Reject ambiguous/mixed time; **OPEN — UNVERIFIED** |
| `received_at` | Local UTC first receipt tied to the assigned slot | Local aware receipt time | Provider timestamp | 08–24 | Reject clock or slot-lineage failure; not applicable to raw schema, implementation **OPEN** |
| `rules_ref` | Licensed, versioned sportsbook rules and effective interval | Exact rules version for the snapshot | Generic provider terms or unversioned web label | 10, 15–23 | Reject missing, stale, or wrong-book rules; **OPEN — UNVERIFIED** |
| `provenance` | Immutable provider, account/product, operation, event, book, market, period, timestamp, slot, and evidence lineage | Complete opaque and redacted lineage | Raw credential, payload, filename, or incomplete label | 07–24 | Reject incomplete/disclosing provenance; **OPEN — UNVERIFIED** |
| `outcomes` | One atomic context containing exactly two compatible participant outcomes | Exactly the home/away set | One side, draw, extra side, mixed response, inferred side, or consensus | 08–12, 16–23 | Reject complete snapshot; **OPEN — UNVERIFIED** |

No timestamp is silently substituted for `observed_at`.

## 26. `SourceMoneylineOutcome` field-evidence matrix

| Field | Required licensed evidence | Accepted meaning | Rejected substitutes | Related slots | Fail-closed result and current disposition |
|---|---|---|---|---|---|
| `provider_outcome_id` | Selection ID scope, uniqueness, current/history/replay/correction behavior, and persistence rights | Durable outcome alias in the exact event/book/market/period context | Team name, side label, array position, or synthetic ID | 07–23 | Reject missing, duplicate, or unstable ID; **OPEN — UNVERIFIED** |
| `team_id` | Exact provider participant association plus authoritative team mapping | One of the event's two authoritative teams | Name, abbreviation, home/away position, or fuzzy match | 03, 08–12, 16–23 | Reject nonparticipant, duplicate, or ambiguous mapping; **OPEN — UNVERIFIED** |
| `decimal_odds` | Native representation, numeric type, precision, rounding, conversion, suspension, correction, and rights evidence | Finite positive deterministic decimal odds | Malformed, zero, negative, non-finite, lossy, inferred, or consensus price | 08–12, 16–23 | Reject invalid or ambiguous conversion; **OPEN — UNVERIFIED** |

## 27. `SourceMoneylineObservation` coherence-evidence matrix

| Invariant | Required licensed evidence | Accepted meaning | Rejected substitutes | Related slots | Fail-closed result and current disposition |
|---|---|---|---|---|---|
| Snapshot and event source IDs match | One authorized pipeline context | Exact string equality | Same provider brand across different account/product/operation | 08–24 | Reject complete observation; **OPEN — UNVERIFIED** |
| Provider event IDs match | Event and snapshot aliases from one compatible context | Exact string equality | Related game/betting-event guess or fuzzy match | 08–23 | Reject complete observation; **OPEN — UNVERIFIED** |
| Canonical event IDs match | One accepted authoritative association | Exact string equality | Separate approximate mappings | 08–23 | Reject complete observation; **OPEN — UNVERIFIED** |
| Scheduled-start timestamps match | One authoritative schedule version known at observation time | Exact timestamp equality | Later correction or tolerance window | 08–23 | Reject complete observation; **OPEN — UNVERIFIED** |
| Snapshot outcome teams equal the event home/away set | Exactly two authoritative team mappings in one atomic snapshot | Exact set equality | Labels, inferred opponent, partial side, extra side, or cross-response pair | 08–12, 16–23 | Reject complete observation; **OPEN — UNVERIFIED** |

All five invariants must pass together. Any failed invariant rejects the complete observation.

## 28. Provider event and future authoritative Sportradar identity association

SportsDataIO game and betting-event IDs remain aliases. Future association requires separately
authorized Sportradar evidence for exact canonical identity, participants and roles, scheduled
start lineage, Regular Season eligibility, NBA Cup exclusion, and absence of unresolved conflict.

Validation must cover missing IDs, replacement IDs, reschedules, many-to-one and one-to-many
matches, conflicting participants, conflicting schedules, disappearance, correction, and
persistence rights. Fuzzy matching may assist manual review only; it cannot automatically accept
a mapping. Association evidence remains append-only.

## 29. Stable game identifier validation

Future licensed tests must establish game and betting-event identifier presence, type, namespace,
scope, uniqueness, relationship, current/history behavior, repeat behavior, replacement,
reschedule, disappearance, correction, backfill, and persistence rights.

An unexplained change or namespace collision fails closed. A replacement must link to the prior
alias and authoritative event without rewriting earlier evidence.

## 30. Stable team identifier and participant-role validation

Future evidence must establish team and optional global-team ID stability across dictionaries,
events, betting events, current/historical products, neutral sites, relocations, aliases, replay,
corrections, and backfills.

Home/away roles must agree with authoritative evidence. Names, abbreviations, cities, logos, and
array positions are rejected substitutes. Ambiguous participant or role mappings require manual
review and block the observation.

## 31. Stable market and period identifier validation

Future evidence must establish market ID scope and stability across event, sportsbook, bet type,
period, current/historical products, planned repeats, line movement, corrections, unlisting,
reappearance, and backfill.

Market IDs must not be assumed globally unique. Bet-type and period labels cannot replace durable
market identity. Reused, missing, or unstable IDs fail closed.

## 32. Stable outcome and selection identifier validation

Future evidence must establish selection ID scope, uniqueness, team association, status,
current/history continuity, replay, correction, removal, reappearance, and persistence rights.

Outcome names, home/away positions, and array order are not durable IDs. Duplicate, missing,
reassigned, or nonparticipant outcomes reject the snapshot.

## 33. Stable sportsbook identifier validation

Future evidence must establish sportsbook ID/name scope, uniqueness, active/delisted behavior,
current/history continuity, aliases, rebrands, acquisitions, skins, exchanges, regional variants,
shared prices, reappearance, corrections, and persistence rights.

A provider sportsbook directory is candidate evidence only. A SportsDataIO identifier is not the
provider-neutral canonical sportsbook ID.

## 34. Exactly-two-outcome validation

An eligible snapshot must have exactly two unique outcomes, each mapped to one participating team.
Reject:

- One-sided or missing-side markets.
- Extra sides or draws.
- Duplicate teams or duplicate outcome IDs.
- Nonparticipant outcomes.
- Partial updates.
- Inferred or reconstructed opposing prices.

No result is accepted until the two outcomes are proven complete and atomic.

## 35. Same-context validation

Both outcomes must share the same event, SportsDataIO pipeline, account/product/operation,
sportsbook, canonical sportsbook mapping, market, bet type, period, rules version, scheduled
start, market status, source timestamp, and atomic observation.

Cross-response, cross-book, cross-market, cross-period, cross-rules, current/historical,
stale-side, wrapper-time, outcome-update-time, or incompatible receipt-context assembly is
prohibited. No interpolation, reconstruction, consensus construction, or inferred opposing side
is allowed.

## 36. Full-game scope validation

API labels alone are insufficient. Future licensed evidence must prove the exact market is the
official full-game, two-team, team-to-win contract.

Regulation-only, quarter, half, period, alternate, derivative, multi-leg, futures, props, spreads,
totals, and incompatible exchange contracts fail closed. Full-game evidence must apply to the
exact sportsbook, market, period, rules version, and observation time.

## 37. All-required-overtime validation

Future written sportsbook-level rules must prove that all overtime required to determine the
official game winner is included. A moneyline, game-line, or full-game label is not enough.

Missing, unversioned, ambiguous, regulation-only, or wrong-sportsbook rules reject the market.
Rules changes require append-only version and effective-time evidence.

## 38. Sportsbook rules and exceptional-state validation

Versioned written rules must cover:

- Overtime.
- Voids and no-action treatment.
- Postponement and reschedule.
- Suspension and abandonment.
- Cancellation and no contest.
- Forfeit when applicable.
- Market unlisting and closure.
- Corrections and rules-version changes.

Price-provider grading cannot settle the event. Any unresolved exceptional state requires manual
review and blocks automatic use.

## 39. Strict pre-event classification

The provider event and market must both be proven scheduled and pre-event. Live, in-play,
started, suspended, closed, unavailable, or unknown classifications are rejected.

A timestamp before scheduled start does not override a live/in-play state. A pregame label does
not override a timestamp at or after start. Missing or conflicting state evidence fails closed.

## 40. Scheduled-start-boundary validation

Accepted `observed_at` must be strictly earlier than the authoritative scheduled start known at
that time. Exactly-at-start and post-start observations are rejected. Delayed actual tipoff does
not extend eligibility.

Later reschedules or corrections do not rewrite earlier eligibility. Schedule versions,
observation times, decisions, and corrections remain append-only. Negative-scope Slots 12 and 18
test rejection only under separate authorization and can never enter V1.

## 41. Timestamp meaning, timezone, precision, and ordering

Future evidence must keep separate:

- Scheduled start time.
- Event creation time and event update time.
- Betting-event creation time and betting-event update time.
- Market creation time and market update time.
- Outcome creation time where present and outcome update time.
- Sportsbook creation or directory time where present and sportsbook update time.
- Provider wrapper time and response-generation time.
- HTTP `Date`.
- Cache creation, age, validation, and expiry metadata, including `ETag`, `Last-Modified`,
  cache-control, and related cache signals.
- Historical requested point-in-time.
- Historical returned wrapper time.
- Historical record or snapshot effective time.
- Archive object or file time.
- Export-generation time.
- Correction-record creation time and correction effective time.
- Unlisting or removal time.
- Replay-session and backfill times.
- ALARIUM local UTC `received_at`.
- Any future accepted `observed_at`.

Each timestamp requires separately proven semantic meaning, scope, timezone, daylight-saving
behavior, precision, rounding, atomicity, ordering, provenance, cache behavior, replay behavior,
current-versus-historical compatibility, and correction behavior.

## 42. `observed_at`, source timestamp, and ingestion timestamp

No public SportsDataIO field has been accepted as `observed_at`. Future licensed evidence must
identify one truthful source-observation timestamp for the complete atomic snapshot and prove its
relationship to event, sportsbook, market, outcomes, scheduled start, cache, replay, correction,
and local receipt.

No timestamp may be accepted as `observed_at` merely because it is present, named `updated`, or
appears temporally close to retrieval. Acceptance requires separately proven semantic meaning,
scope, timezone, precision, atomicity, ordering, provenance, current-versus-historical
compatibility, correction behavior, and relationship to scheduled start.

`received_at` is the ALARIUM local UTC first-receipt time. It cannot substitute for
`observed_at`. Scheduled start; event creation or update; betting-event creation or update; market
creation or update; outcome creation or update; sportsbook creation, directory, or update; provider
wrapper or response-generation; HTTP or cache; historical requested point, returned wrapper, or
record/snapshot effective; archive object or file; export-generation; correction-record creation
or effective; unlisting or removal; replay, backfill, ingestion, and local receipt timestamps
cannot be substituted silently. Ambiguity rejects the observation.

## 43. Current-versus-historical schema compatibility

Future licensed comparison must cover envelope/object structure, field names, types, nullability,
precision, enumerations, event/team/market/outcome/sportsbook representation, timestamp rules, and
native price representation. Price comparison must explicitly cover numeric type; American,
decimal, or other format; precision; scale; rounding; sign conventions; unavailable-price,
suspended-price, and closed-market representation; corrected-price behavior; deterministic
conversion rules; lossiness or losslessness; and minimum and maximum behavior. Comparison must
also cover pagination, ordering, filtering, partial/stale/corrected data, delivery format, and
schema versioning.

No current parser or schema is presumed compatible with historical API, Replay, Vault, archive,
object, download, or custom delivery. No schema, identifier, or price compatibility or continuity
is claimed. Any missing, conflicting, lossy, ambiguous, or undocumented price representation fails
closed. Any undocumented or incompatible difference remains open and blocking.

## 44. Current-versus-historical identifier continuity

Future evidence must compare game, betting-event, team, optional global, market, outcome, and
sportsbook IDs across current operations, historical operations, Replay, Vault, archive, object,
download, corrections, and backfills.

Equality cannot be assumed. Different namespaces require a documented deterministic mapping and
persistence rights. Fuzzy association is prohibited. Missing, conflicting, or unexplained
continuity fails closed.

## 45. Historical cadence and gaps

Future validation must establish documented and actual cadence by product, season, sportsbook,
market, and delivery surface; requested-versus-returned time; ordering; missing intervals;
duplicate timestamps; boundary behavior; availability windows; and gaps larger than the expected
cadence.

No marketing cadence or historical availability claim establishes completeness. Gaps remain
visible and block any use that requires missing evidence.

## 46. Historical replay and duplicates

Planned repeat evidence must compare byte identity when permitted, semantic identity, timestamps,
IDs, prices, ordering, quota metadata, and correction state. A planned repeat is an experiment,
not a retry.

Duplicates must retain their provider, operation, requested time, returned time, source time,
receipt time, slot, and opaque evidence references. Deduplication must not erase disagreement or
correction lineage.

## 47. Historical corrections

Future evidence must test schedule, identifier, participant, label, status, sportsbook, market,
outcome, price, rules, and historical-record corrections. It must establish correction ordering,
effective time, detection, replacement behavior, and retention rights.

Corrections create append-only linked evidence. They must not overwrite the original observation
or rewrite its eligibility.

## 48. Historical stale and partial observations

Future evidence must identify stale event, sportsbook, market, outcome, price, or timestamp
layers; partially updated books; one-sided outcomes; unavailable markets; and disappearing or
reappearing books and markets.

Any stale, partial, incompatible, or uncertain atomic context rejects the snapshot. A fresh side
must not be paired with a stale side.

## 49. Historical backfills

Future evidence must establish whether backfills exist, what triggers them, availability delay,
schema and ID behavior, correction semantics, completeness, cost, storage/reuse rights, and
relationship to prior observations.

Backfills remain new append-only evidence. Missing backfill rights or ambiguous provenance blocks
acquisition and use.

## 50. Canonical sportsbook mapping

A provider-neutral canonical sportsbook registry is required. Each observation must retain:

- SportsDataIO pipeline identity.
- Provider sportsbook ID and name.
- Canonical underlying sportsbook identity.
- Mapping version, evidence, observation time, and effective interval.

The registry must be separately authorized and must not be derived solely from one aggregator.
Missing or ambiguous mappings fail closed.

## 51. Sportsbook aliases, rebrands, skins, exchanges, and regional variants

Registry evidence must resolve aliases, rebrands, acquisitions, skins, exchanges, state/regional
variants, shared odds, duplicate IDs, active/delisted states, revived IDs, current/history
changes, and persistence rights.

An alias or brand name is not enough to establish underlying independence. Ambiguous or
time-dependent mappings require manual review and block independence counting.

## 52. Cross-provider duplicate-underlying-sportsbook handling

When SportsDataIO and The Odds API carry the same underlying sportsbook, both observations may
remain as separate provider-pipeline evidence, but the sportsbook counts once as an underlying
source.

The system must preserve pipeline identity, mapping evidence, timestamps, prices, and
disagreement. It must not merge prices, invent a consensus, or apply an automatic numerical
disagreement threshold.

## 53. Price representation, precision, rounding, and deterministic conversion

Future evidence must establish provider-native American, decimal, or other representation;
numeric type; precision; scale; rounding; finite and positive constraints; min/max behavior;
suspension/unavailability; correction/backfill behavior; and whether the provider or sportsbook
converted the price.

Any ALARIUM conversion must be deterministic, documented, tested, and characterized for loss.
Invalid, zero, negative, non-finite, malformed, lossy, or ambiguous prices fail closed. Raw and
normalized storage rights remain open.

## 54. Quota-cost and response-header evidence

Future written or opportunistic evidence must establish exact account quota, reset window,
operation/page/record/object/market/book cost, current and historical cost, Replay/Vault/archive/
download cost, empty and failed result cost, unauthorized/redirect/429/timeout/5xx cost, quota
headers, update timing, overage behavior, and exhausted-quota behavior.

No public claim establishes ALARIUM allowance or charging. Quota metadata may only be observed
within an authorized numbered slot; no extra request is allowed for quota discovery.

## 55. Rate limits, 429, timeout, retry, and backoff

Open evidence includes account-wide and operation-specific limits, requests per second, bursts,
shared-product limits, `429` meaning, timeout and connection behavior, redirects, maintenance,
allowed/prohibited retries, backoff, jitter, idempotency, and hidden SDK/client behavior.

The manifest overrides generic guidance: concurrency exactly one and provider retry budget zero.
There is no automatic retry, backoff request, hidden retry, redirect retry, substitute request, or
exploratory recovery request. No operation may deliberately provoke a `429`, timeout, error, or
failure.

## 56. Service status, maintenance, outage, incident, and recovery

Future evidence must establish official status signals, status-page completeness, maintenance
behavior, account-specific incidents, partial coverage, stale/partial responses, service
commitments and exclusions, recovery, backfill rights, missed-snapshot and missed-correction
recovery, and incident-evidence retention.

Outage evidence must be captured opportunistically or through authorized written material. Slot
24 may run only after a separately qualifying incident and authorization; it is not a retry. If
no qualifying incident occurs, Slot 24 remains unused.

## 57. Commercial and product-entitlement questions

Written evidence must resolve legal customer and contracting entity; account; trial/evaluation
restrictions; exact product/version; plan; subscription; current NBA betting entitlement;
historical entitlement; Replay; Vault; archive; download/custom delivery; permitted environments;
operations; parameters; pagination; sportsbooks; volume; quota; production use; betting analysis;
paper decision support; audit; attribution; support; and sportsbook-specific restrictions.

Every question remains open. Public product descriptions are not authorization.

## 58. Persistence, caching, retention, archival, backup, and deletion questions

Written rights must resolve raw acquisition, encrypted temporary storage, caching and duration,
normalized persistence, provider-ID persistence, point-in-time/history/correction storage,
retention duration, archival, local/cloud/removable backup, deletion propagation, cryptographic
erasure, verification, destruction certification, and post-termination deletion.

No raw evidence may be acquired until all controls pass. Default or indefinite retention and
default backup are prohibited.

## 59. Derived-data, de-vigging, model-use, and analytical-use questions

Written rights must resolve derived-data creation/retention, de-vigging, model input/output
treatment, research, backtesting, betting-related analysis, paper decision support, internal
analytics, and post-termination treatment.

Technical ability to calculate a derivative does not grant the right to do so. Every gate remains
open.

## 60. Display, attribution, and redistribution questions

Written rights must resolve internal display, external display, attribution, redistribution,
repackaging, sublicensing, publication, support disclosure, audit disclosure, and derived-output
display.

No display or redistribution right is inferred from account access or public marketing.

## 61. Fixture, development, CI, and schema-documentation rights

Written rights must resolve hand-authored synthetic fixture creation, prohibited licensed fixture
content, schema-documentation use, development, local tests, CI, code review, and disclosure of
provider-specific field names or behavior.

No fixture, SDK, client, parser, dependency, provider module, or test artifact is authorized.
Fixtures require separate later HQ approval under the provider-preflight policy.

## 62. Termination and post-termination handling

Written evidence must resolve access cessation; credential revocation; retention and deletion of
raw, normalized, derived, model, audit, archive, backup, and fixture records; deletion
propagation; cryptographic erasure; certification; permitted surviving summaries; and unresolved
legal holds.

No continued access or retention is presumed. Uncertainty fails closed.

## 63. Exact 24-slot future request manifest

Global controls:

- Exactly 24 slots: `01` through `24`.
- Concurrency exactly one.
- Provider retry budget zero.
- No automatic retry.
- No hidden request.
- No substitute request.
- No exploratory request.
- No uncounted redirect.
- No pagination unless separately assigned a numbered slot.
- Every attempt consumes its assigned slot.
- Blocked, unavailable, failed, or unused slots are not replaced.
- No slot executes without a later separate HQ authorization.
- Commercial authorization is distinct from technical authorization.
- Merging this plan does not begin active preflight.
- Every entitlement, licensing, storage, workspace, and reviewer gate remains open.
- The exact one-to-three-sportsbook allowlist requires later HQ approval.
- The exact operation and parameter ledger requires later HQ approval.

Future anchors must be selected deterministically from separately authorized authoritative
Sportradar evidence:

- **C1:** earliest eligible future non-Cup NBA Regular Season event satisfying the approved
  preflight window and sufficient lead time.
- **H1:** deterministic eligible non-Cup event from the approved completed Regular Season.
- **H3:** deterministic NBA Cup-related event from the approved historical scope; it is a
  negative-scope case and can never enter V1.

Team labels and approximate times cannot select an anchor. If an anchor or prerequisite is
missing, its dependent slots remain unused.

### Slot 01

- **Purpose:** Establish the candidate NBA competition or league dictionary context.
- **Candidate operation or product class:** Competition or league dictionary.
- **Fixed parameters or bounds:** One authorized NBA dictionary operation; one response page or
  bounded non-paginated result; no other competition.
- **Admission prerequisites:** Exact current entitlement, operation/parameter ledger, workspace,
  credential, quota, and reviewer approval.
- **Evidence sought:** Competition identifiers, NBA scope, schema/version, timestamps, quota and
  service metadata.
- **Dependent behavior:** Failure blocks Slots 02, 03, 05–12, and 24; no replacement operation or
  page is allowed.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 02

- **Purpose:** Establish candidate season and season-type classification.
- **Candidate operation or product class:** Season and season-type dictionary.
- **Fixed parameters or bounds:** NBA only; one HQ-fixed season covering C1 or the next eligible
  season; one bounded result.
- **Admission prerequisites:** Slot 01 evidence plus exact season parameter and authoritative
  classification plan.
- **Evidence sought:** Season IDs, Regular Season values, tournament/Cup indicators, timezone,
  schema, and identifier stability candidates.
- **Dependent behavior:** Failure, ambiguity, or unresolved season classification blocks Slot 03,
  current event anchor discovery, Slots 05–12, and every dependent eligibility determination; no
  alternate season request is allowed.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 03

- **Purpose:** Establish candidate NBA team identifiers and participant mapping.
- **Candidate operation or product class:** Team dictionary.
- **Fixed parameters or bounds:** NBA only; one bounded current team dictionary result; no
  historical or other-league expansion.
- **Admission prerequisites:** Slots 01–02, authoritative team registry plan, and approved
  persistence rights.
- **Evidence sought:** Team/global IDs, names as aliases, active state, role-related metadata,
  schema, and quota metadata.
- **Dependent behavior:** Failure blocks participant association in Slots 05–12 and continuity
  comparison in Slot 22.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 04

- **Purpose:** Establish candidate sportsbook identifiers for the exact allowlist.
- **Candidate operation or product class:** Sportsbook dictionary.
- **Fixed parameters or bounds:** Exact HQ-approved one-to-three-sportsbook allowlist; one bounded
  result; no regions or additional books.
- **Admission prerequisites:** Written sportsbook coverage/rights and approved provider-neutral
  sportsbook-registry procedure.
- **Evidence sought:** IDs, names, active/delisted state, aliases, update metadata, schema,
  persistence rights, and quota metadata.
- **Dependent behavior:** Failure or ambiguity blocks Slots 07–12 and 15–23; books cannot be
  substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 05

- **Purpose:** Discover the SportsDataIO provider alias for authoritative current anchor C1.
- **Candidate operation or product class:** Current schedule or event discovery.
- **Fixed parameters or bounds:** NBA, exact approved C1 time window, no other event retained, one
  bounded result.
- **Admission prerequisites:** Authoritative C1 identity/participants/schedule/classification,
  Slots 01–03, exact current entitlement, and approved mapping procedure.
- **Evidence sought:** Game ID, participants/roles, scheduled start, season/type/Cup/status fields,
  timestamps, replacement behavior candidates, and quota metadata.
- **Dependent behavior:** No exact deterministic C1 match leaves Slots 06–12 unused; fuzzy matching
  cannot admit them.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 06

- **Purpose:** Validate current betting-event association to C1.
- **Candidate operation or product class:** Current betting-event discovery or association.
- **Fixed parameters or bounds:** C1 provider alias only; exact approved sportsbooks where the
  operation permits; one bounded result.
- **Admission prerequisites:** Accepted Slot 05 alias, operation scope, event/betting-event
  relationship evidence, and persistence rights.
- **Evidence sought:** Betting-event ID, relationship to game ID, participants, start, status,
  source timestamps, schema, and quota metadata.
- **Dependent behavior:** Any identity or schedule mismatch blocks Slots 07–12; no related event is
  substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 07

- **Purpose:** Discover C1's current full-game moneyline market.
- **Candidate operation or product class:** Current moneyline-market discovery.
- **Fixed parameters or bounds:** C1 only; exact sportsbook allowlist; one team-to-win market,
  full-game period candidate; no other bet type.
- **Admission prerequisites:** Slots 04–06, exact market/period ledger, written rules acquisition
  rights, and no in-play expansion.
- **Evidence sought:** Market, period, bet-type, sportsbook, outcome, status, and timestamp
  identifiers plus atomic-context candidates.
- **Dependent behavior:** Missing or ambiguous full-game moneyline context blocks Slots 08–12; no
  alternate market is substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 08

- **Purpose:** Validate a complete current exactly-two-outcome snapshot at C1 start minus
  60 minutes.
- **Candidate operation or product class:** Current complete game-line or snapshot operation.
- **Fixed parameters or bounds:** C1; exact market from Slot 07; exact books; deterministic
  execution window targeting authoritative start minus 60 minutes; one bounded result.
- **Admission prerequisites:** Slots 04–07, accepted rules and timestamp plan, C1 still at least
  60 minutes from authoritative start, and complete storage rights.
- **Evidence sought:** Two atomic team outcomes, prices, IDs, book/market/period/rules/status,
  scheduled start, timestamps, cache and quota metadata, and receipt lineage.
- **Dependent behavior:** Partial, live, stale, mismatched, late, or extra-side evidence blocks the
  snapshot and Slots 09–12; no second attempt is allowed.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 09

- **Purpose:** Validate the strict current pre-start boundary at C1 start minus one second.
- **Candidate operation or product class:** Current complete game-line or snapshot operation.
- **Fixed parameters or bounds:** Same immutable operation, C1, market, and books as Slot 08;
  authorized execution target start minus one second; one attempt.
- **Admission prerequisites:** Slot 08 evidence, exact clock synchronization, authoritative
  schedule unchanged, and separate boundary authorization.
- **Evidence sought:** Source time, receipt time, status, complete pair, scheduled-start
  comparison, cache behavior, and strict eligibility result.
- **Dependent behavior:** If timing cannot be executed or proven, the slot remains failed/unused
  and is not replaced; Slot 12 cannot cure it.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 10

- **Purpose:** Validate full-game, period, overtime, and exceptional-state rules for C1.
- **Candidate operation or product class:** Authorized market/rules metadata operation or written
  licensed rules evidence.
- **Fixed parameters or bounds:** C1's exact sportsbook/market/period only; no additional
  sportsbook or market.
- **Admission prerequisites:** Slot 07 exact identities and written rights to access, retain, and
  summarize the applicable rules.
- **Evidence sought:** Full-game scope, overtime, void, postponement, suspension, abandonment,
  cancellation, reschedule, correction, no-action, version, and effective time.
- **Dependent behavior:** Missing, unversioned, or ambiguous rules reject Slots 08–12 for V1;
  another rules source is not substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 11

- **Purpose:** Perform one planned current repeat for IDs, duplicates, timestamps, and quota
  metadata.
- **Candidate operation or product class:** Exact planned repeat of Slot 08's current operation.
- **Fixed parameters or bounds:** Same C1, books, market, period, and parameter ledger as Slot 08;
  one preassigned repeat at a separately fixed pre-start time.
- **Admission prerequisites:** Successful Slot 08, C1 still strictly pre-start, repeat experiment
  approved in advance, and sufficient quota.
- **Evidence sought:** Identifier stability, duplicate/semantic identity, changed prices,
  timestamps, cache, source ordering, quota headers, and correction behavior.
- **Dependent behavior:** Slot 11 is an experiment, not a retry; Slot 08 failure blocks it, and its
  own failure is not retried.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 12

- **Purpose:** Validate current exactly-at-start or post-start rejection for C1.
- **Candidate operation or product class:** Current complete game-line or snapshot operation used
  only for negative-scope evidence.
- **Fixed parameters or bounds:** One HQ-selected point fixed before execution: exactly at
  authoritative start or one second after; same immutable C1/book/market scope; one attempt only.
- **Admission prerequisites:** Separate explicit negative-scope authorization, authoritative clock
  and start evidence, rights, quota, and confirmed isolation from V1 ingestion.
- **Evidence sought:** Provider status/timestamps and proof that exactly-at/post-start evidence is
  rejected regardless of delayed actual tipoff.
- **Dependent behavior:** Slot 12 can never enter the eligible NBA V1 family, is not a retry, and
  cannot authorize live or paper-execution behavior.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 13

- **Purpose:** Identify one exact licensed historical product or operation surface.
- **Candidate operation or product class:** Historical product/operation catalog or authorized
  written product evidence.
- **Fixed parameters or bounds:** NBA betting only; one candidate historical surface; no access to
  a second surface in this slot.
- **Admission prerequisites:** Exact historical entitlement, product/version, rights, delivery,
  cost, storage, retention, deletion, and reviewer approval.
- **Evidence sought:** Product taxonomy, operation/delivery class, seasons, schema/version,
  pagination, cost, rights, and relationship to current APIs.
- **Dependent behavior:** Ambiguous or unavailable historical entitlement leaves Slots 14–23
  unused; no product is substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 14

- **Purpose:** Discover SportsDataIO's historical event alias for authoritative H1.
- **Candidate operation or product class:** Historical event discovery.
- **Fixed parameters or bounds:** H1 only; one fixed historical time/window; one bounded result;
  no approximate event retained.
- **Admission prerequisites:** Slot 13, separately authorized authoritative H1 identity,
  participants, schedule, Regular Season/non-Cup classification, and historical rights.
- **Evidence sought:** Historical game/betting-event IDs, participants/roles, scheduled start,
  status, requested/returned times, schema, and quota/cost metadata.
- **Dependent behavior:** No exact H1 mapping leaves Slots 15–22 unused; fuzzy matching and
  alternate anchors are prohibited.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 15

- **Purpose:** Discover H1's historical full-game moneyline market.
- **Candidate operation or product class:** Historical moneyline-market discovery.
- **Fixed parameters or bounds:** H1 only; exact sportsbook allowlist; one full-game team-to-win
  market/period candidate; one historical time fixed in advance.
- **Admission prerequisites:** Slots 04, 13, and 14; historical market entitlement; exact
  sportsbook/market/period ledger; and rules rights.
- **Evidence sought:** Historical market, period, sportsbook, outcome identifiers, availability,
  update times, rules linkage, requested/returned times, and cost.
- **Dependent behavior:** Missing or ambiguous market context blocks Slots 16–22; no alternate
  market or book is substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 16

- **Purpose:** Validate a historical complete snapshot at H1 start minus 60 minutes.
- **Candidate operation or product class:** Historical point-in-time complete snapshot.
- **Fixed parameters or bounds:** H1, exact market/books, requested point start minus 60 minutes,
  one bounded result or one assigned page.
- **Admission prerequisites:** Slots 13–15, point-selection semantics, complete-pair and timestamp
  plan, cost, storage, and retention rights.
- **Evidence sought:** Requested/returned time, complete two-outcome context, prices, IDs,
  sportsbook/market/period/rules/status, source/cache metadata, and correction lineage.
- **Dependent behavior:** Missing, partial, stale, mismatched, or non-atomic evidence blocks Slots
  17–22 where dependent; no replacement snapshot is requested.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 17

- **Purpose:** Validate the historical strict pre-start boundary at H1 start minus one second.
- **Candidate operation or product class:** Historical point-in-time complete snapshot.
- **Fixed parameters or bounds:** Same H1/book/market scope as Slot 16; requested point start minus
  one second; one bounded result.
- **Admission prerequisites:** Slot 16, proven point-selection semantics, authoritative schedule,
  quota/cost, and boundary authorization.
- **Evidence sought:** Requested-versus-returned time, source time, complete pair, status, start
  comparison, cache behavior, and strict eligibility.
- **Dependent behavior:** Inability to prove the boundary leaves the gate open; no neighboring
  timestamp or request substitutes.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 18

- **Purpose:** Validate historical post-start rejection for H1.
- **Candidate operation or product class:** Historical point-in-time snapshot used only for
  negative-scope evidence.
- **Fixed parameters or bounds:** H1 start plus one second; same immutable book/market scope; one
  bounded result and no live expansion.
- **Admission prerequisites:** Separate explicit negative-scope authorization, proven historical
  point-selection semantics, authoritative schedule, rights, and cost.
- **Evidence sought:** Requested/returned/source times, status, and proof that post-start evidence
  is rejected.
- **Dependent behavior:** Slot 18 can never enter the eligible NBA V1 family, is not a retry, and
  cannot authorize live or paper-execution behavior.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 19

- **Purpose:** Validate historical cadence and gap behavior around H1.
- **Candidate operation or product class:** Historical line-movement or snapshot-series operation.
- **Fixed parameters or bounds:** One pre-approved bounded interval around H1; exact book/market;
  one response page or assigned bounded series; no implicit pagination.
- **Admission prerequisites:** Slots 13–16, documented candidate cadence, exact interval/record
  cap, pagination decision, cost, and retention rights.
- **Evidence sought:** Actual cadence, missing intervals, duplicate timestamps, ordering,
  requested/returned bounds, stale layers, gaps, and cost.
- **Dependent behavior:** Truncation or pagination beyond the assigned bound stops the slot;
  unreturned pages are not requested.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 20

- **Purpose:** Validate historical replay, duplicate, and correction behavior.
- **Candidate operation or product class:** Exact planned repeat of Slot 16 or an authorized
  historical replay operation fixed before execution.
- **Fixed parameters or bounds:** Same H1, requested time, books, market, and operation as the
  selected baseline; one attempt.
- **Admission prerequisites:** Successful baseline, repeat/replay entitlement, cost, retention,
  correction, and comparison approval.
- **Evidence sought:** Byte identity when permitted, semantic identity, IDs, timestamps, prices,
  duplicate behavior, corrected values, ordering, and quota metadata.
- **Dependent behavior:** Slot 20 is an experiment, not a retry; baseline failure blocks it and no
  alternate repeat is substituted.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 21

- **Purpose:** Validate historical stale, partial, disappearance, correction, and backfill
  behavior.
- **Candidate operation or product class:** One authorized historical comparison or backfill
  surface.
- **Fixed parameters or bounds:** H1 and exact books/market; one preselected later correction or
  backfill point/window; one bounded result.
- **Admission prerequisites:** Written evidence that the selected behavior/surface exists,
  entitlement, exact timing, cost, storage, correction, and backfill rights.
- **Evidence sought:** Stale/partial layers, one-sided records, disappearing books/markets,
  replacement IDs, corrections, backfill provenance, and append-only linkage.
- **Dependent behavior:** If no deterministic qualifying case exists, Slot 21 remains unused; it
  is not replaced by exploratory searching.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 22

- **Purpose:** Compare current-versus-historical schema and identifier continuity using one
  alternate surface.
- **Candidate operation or product class:** One separately entitled alternate historical
  API/Replay/Vault/archive/download surface.
- **Fixed parameters or bounds:** One exact previously observed authoritative event or mapping
  target; one surface; one bounded object/result; no fuzzy matching.
- **Admission prerequisites:** Current baseline, Slots 13–16, alternate-surface entitlement,
  format/integrity/storage/deletion rights, and deterministic comparison plan.
- **Evidence sought:** Schema structure; event, team, market, outcome, and sportsbook identifiers;
  timestamp semantics; and native price representation, numeric type, American or decimal format,
  precision, scale, rounding, sign conventions, unavailable-price, suspended-price, and
  closed-market representation, corrected-price behavior, deterministic conversion rules,
  lossiness or losslessness, and minimum and maximum behavior across the exact entitled current
  baseline and exact entitled historical or alternate historical surface; plus delivery integrity,
  versioning, and deterministic namespace mappings.
- **Dependent behavior:** Incompatible or missing continuity remains open and blocks
  implementation; no second surface or fuzzy match is allowed.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 23

- **Purpose:** Validate historical NBA Cup negative scope using authoritative H3.
- **Candidate operation or product class:** Historical event and bounded market/snapshot evidence
  for a preselected Cup-related case.
- **Fixed parameters or bounds:** H3 only; one exact historical surface, sportsbook/market scope,
  and requested point fixed before execution.
- **Admission prerequisites:** Separately authorized authoritative H3 identity and Cup
  classification, historical entitlement, rules, timing, cost, and isolation from V1.
- **Evidence sought:** Provider alias/classification, schedule, market/status/timestamps, and proof
  that Cup-related evidence is rejected.
- **Dependent behavior:** Slot 23 can never enter the eligible NBA V1 family; if H3 cannot be
  deterministically matched, it remains unused and is not replaced.
- **Current disposition:** BLOCKED — UNAUTHORIZED

### Slot 24

- **Purpose:** Observe recovery after a separately qualifying outage using Slot 01's immutable
  operation.
- **Candidate operation or product class:** One post-outage repetition of the exact competition or
  league dictionary operation assigned to Slot 01.
- **Fixed parameters or bounds:** Identical operation and parameters to Slot 01; one attempt after
  documented recovery; no other status or data request.
- **Admission prerequisites:** Successful Slot 01; retained and usable Slot 01 comparison evidence;
  unchanged Slot 01 operation and parameter definition; accepted rights to retain the comparison
  evidence; a naturally occurring qualifying incident; written incident/status evidence; separate
  HQ authorization; and confirmed recovery window, quota, and reviewer approval.
- **Evidence sought:** Recovery status, response/service/cache/quota metadata, timing, incident
  linkage, and comparison with Slot 01.
- **Dependent behavior:** Slot 24 is not a retry and cannot replace a failed, blocked, unavailable,
  or unused slot. It cannot execute while another request or retry remains outstanding. If Slot 01
  failed, was blocked, was unavailable, produced unusable evidence, or its evidence expired, Slot
  24 remains unused. If no qualifying documented provider incident and recovery occurs, Slot 24
  remains unused; no failure or substitute request may create an incident.
- **Current disposition:** BLOCKED — UNAUTHORIZED

Slots 12, 18, and 23 are rejection or negative-scope evidence only. They can never enter the
eligible NBA V1 observation family.

## 64. Concurrency-one and provider-retry-zero controls

Execution controls remain:

- Exactly 24 preassigned slots.
- Concurrency exactly one.
- Provider retry budget zero.
- No automatic retry, backoff request, hidden request, hidden retry, or redirected retry.
- No substitute, exploratory, overflow, replacement, or unassigned request.
- No automatic, hidden, exploratory, substitute, unassigned, overflow, or replacement recovery
  request.
- No recovery request outside an explicitly numbered and separately HQ-authorized slot.
- No pagination outside a separately assigned numbered slot.
- Every attempted operation consumes its assigned slot.
- Failed, blocked, unavailable, and unused slots remain so and are not replaced.
- Dependent slots stop when a prerequisite fails.
- Slots 11 and 20 are planned repeat experiments, not retries.
- Slot 24 is the sole conditional recovery observation described by this manifest. It requires
  later separate HQ authorization, uses Slot 01's immutable approved operation and parameter
  definition, is not a retry, and cannot replace a failed, blocked, unavailable, or unused slot.
- Slot 24 cannot execute while another request or retry remains outstanding. If no qualifying
  documented provider incident and recovery occurs, it remains unused. No other recovery request
  is authorized.

No merged plan, commercial evidence, technical feasibility, or public candidate authorizes
execution.

## 65. Evidence capture and opaque references

Each later executed slot must capture:

- Slot number.
- Approved operation or product and fixed parameters.
- UTC start and finish.
- Local UTC `received_at`.
- Response status and public-safe result category.
- Redirect, HTTP, and cache metadata.
- Quota and rate-limit metadata.
- Opaque credential reference.
- Opaque raw-evidence reference.
- Retention and deletion decision.
- Incident reference when applicable.
- Reviewer.
- Evidence disposition.
- Expiration or review date.

Credentials, account identifiers, raw payloads, licensed values, confidential filenames, and
commercial terms must not enter Git.

## 66. Redaction and safe-summary requirements

A committed safe summary may contain only the provider-policy fields: opaque evidence ID,
provider role, non-confidential product/version, evidence category, review date, reviewer, gate,
narrow fact confirmed, narrow fact not confirmed, `passed`/`failed`/`open`/`not applicable`
disposition, expiration/revalidation date, opaque local reference, and redaction status.

Summaries must be atomic, narrow, redaction reviewed, explicit about open or failed gates, and free
of credentials, account identity, contract/order numbers, confidential pricing, contacts,
filenames, payload fragments, licensed sample values, screenshots, and proprietary schemas.

## 67. Retention and deletion records

Before acquisition, each evidence class requires a retention duration, storage location,
encryption, access list, backup decision, deletion trigger, deletion method, post-termination
treatment, and reviewer.

A safe deletion record may contain only an opaque evidence reference, deletion method category,
verification status, reviewer, UTC time, remaining approved copies, and non-confidential unresolved
exception. It must not contain confidential paths, filenames, content, credentials, provider
values, or copied terms.

## 68. Active-preflight entry prerequisites

Active preflight requires all of:

- Later explicit HQ authorization.
- Exact authorized person and AX16 or another specifically approved workstation.
- Exact authorized time window and reviewer.
- Exact account, legal entity, product, version, plan, subscription, and entitlement.
- Accepted commercial rights and licensed use.
- Accepted storage, retention, deletion, and post-termination rights.
- Approved credential and external managed secret store.
- Approved confidential workspace and encryption.
- Exact operation/parameter/pagination ledger and sportsbook allowlist.
- Exact 24-slot manifest and authoritative anchors.
- Accepted quota, rate-limit, retry, incident, and recovery evidence.
- Logging, redaction, disclosure, retention, deletion, and incident controls.

A merged document is not active-preflight authorization.

## 69. Fail-fast stop conditions

Stop the affected slot and every dependent slot on:

- Checkpoint mismatch or missing/expired approval.
- Authorization, entitlement, credential, legal, or commercial ambiguity.
- Unapproved product, operation, parameter, sportsbook, market, date, redirect, page, or
  pagination.
- An unexpected, hidden, substitute, exploratory, retry, or concurrency-above-one request.
- Quota, rate-limit, cost, timeout, or service uncertainty.
- Unapproved sensitive material, credential exposure, or disclosure risk.
- Storage, encryption, retention, backup, deletion, logging, or workspace failure.
- Schema, identifier, participant, schedule, season, Cup, market, period, rules, timestamp, price,
  or canonical-mapping conflict.
- Incomplete two-outcome context, stale/partial evidence, ineligible market, or ineligible timing.
- Provider incident or evidence expiration.
- Any operation beyond its assigned slot.

Failure is evidence, not permission to retry or explore.

## 70. Active-preflight exit requirements

Exit requires exact reconciliation of all 24 slots; every slot classified; complete redaction
review; explicit accepted, failed, open, expired, and not-applicable findings consistent with the
safe-summary schema; revalidation dates; compliant retention or verified deletion; credential
removal/rotation/revocation; incident containment; and reviewer sign-off.

Active preflight cannot pass unless every required provider-specific gate has accepted evidence.
Unresolved behavior fails closed. Even a passed active preflight would not authorize fixtures,
dependencies, provider modules, adapters, persistence, event matching, paper-execution expansion,
live behavior, or real-money behavior.

## 71. Remaining fixture and dependency gates

Open gates include fixture rights, synthetic-data design, licensed-content exclusion,
schema-documentation rights, development and CI rights, dependency need, provenance, licenses,
transitive dependencies, vulnerabilities, maintenance, reproducibility, and supply-chain review.

No fixture, SDK, HTTP client, parser, package, or dependency is authorized.

## 72. Remaining provider-module and adapter gates

Open gates include authentication design, network allowlisting, operation client, schema parsing,
normalization, validation, rejection/manual review, timestamp derivation, canonical event mapping,
canonical sportsbook mapping, persistence, logging/redaction, metrics, incident handling,
fixtures, tests, validation, and deployment boundaries.

No provider module or adapter is authorized. A separate HQ decision must define an exact starting
checkpoint, branch, changed-path allowlist, threat model, dependency review, implementation
design, tests, validation, and commit sequence.

## 73. Complete open-gate inventory

Every one of these gates is open and blocking:

- Legal customer, contracting entity, account, trial/evaluation, product/version, plan,
  subscription, entitlement, credential, and permitted environments/use.
- Current/historical API, operation, parameter, pagination, Replay, Vault, archive, object,
  download, and custom-delivery access.
- Payload/envelope, fields, types, nullability, precision, atomicity, schema compatibility, and
  identifier continuity.
- Canonical event and team association, participant roles, schedule lineage, Regular Season,
  NBA Cup exclusion, and event status.
- Market, period, outcome, sportsbook, exactly-two-outcome, same-context, full-game, overtime,
  rules, pre-event, boundary, timestamp, and `observed_at`.
- Historical coverage, cadence, gaps, replay, duplicates, corrections, stale/partial evidence,
  disappearance, replacements, and backfills.
- Canonical sportsbook mapping and cross-provider deduplication.
- Price representation, precision, rounding, conversion, correction, and storage rights.
- Quota, costs, headers, rate limits, retries, outages, SLA, incidents, recovery, and backfill.
- Acquisition, workspace, encryption, caching, persistence, retention, archival, backup,
  deletion, erasure, certification, and post-termination treatment.
- Derived data, de-vigging, model/analytical use, display, attribution, redistribution, support,
  audit, schema documentation, and sportsbook restrictions.
- Fixture, dependency, provider-module, adapter, paper-execution, live, and real-money
  authorization.

No provider-specific gate has passed.

## 74. Explicit exclusions

This plan does not create, obtain, perform, validate, implement, or authorize:

- Provider or sales contact; account, trial, demo, evaluation, quote, plan, subscription,
  entitlement, product activation, or terms acceptance.
- Credential creation/retrieval, secret-store entry, authentication, authenticated documentation,
  an API request, interactive-console execution, scraping, or public-example execution.
- Replay or Vault access, archive/object retrieval, historical download, or custom delivery.
- A response, payload, licensed sample, proprietary schema, confidential commercial evidence,
  screenshot, or confidential workspace content.
- A fixture, SDK, HTTP client, parser, dependency, provider module, poller, scheduler, or adapter.
- A source-contract, NBA-semantic, persistence, database, event-matching, reconciliation, model,
  strategy, or runtime change.
- Execution of the Sportradar or The Odds API manifests.
- Price-source implementation, paper-execution expansion, paper-order generation, live behavior,
  or real-money behavior.

No provider host, credential-bearing request, executable request example, or selected account tier
appears in this plan.

## 75. Current conclusion

SportsDataIO remains conditional independent Price Source B only. The Odds API remains conditional
Price Source A. Sportradar remains the conditional authoritative event and outcome source.

SportsDataIO remains unauthorized. It has not entered active preflight and has not passed active
preflight. No provider-specific gate has passed. The exact 24-slot manifest remains unauthorized;
concurrency remains exactly one and the provider retry budget remains zero.

Sportradar remains unauthorized and its 24-slot manifest remains unexecuted. The Odds API remains
unauthorized and its 24-slot manifest remains unexecuted. No fixture, dependency, provider module,
or adapter is authorized.

No provider interaction or implementation occurred. Execution remains paper-only and
`ALARIUM_LIVE_ENABLED=false`. Separate HQ authorization is required before active SportsDataIO
preflight. Another later, separate HQ authorization is required before fixture, dependency,
provider-module, or adapter work.
