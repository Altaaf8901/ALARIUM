# NBA V1 source-role audit

- **Status:** Conditional source-role selection
- **Date:** 2026-07-21
- **Source-role decision:** [ADR-0007](../adr/0007-select-v1-source-roles.md)
- **General preflight decision:**
  [ADR-0008](../adr/0008-provider-preflight-readiness.md)
- **Sportradar planning decision:**
  [ADR-0009](../adr/0009-sportradar-preflight-authorization-plan.md)
- **Sportradar normative plan:**
  [Sportradar NBA API v8 preflight plan](sportradar_nba_v8_preflight_plan.md)
- **Normative market specification:**
  [NBA Regular Season full-game moneyline](../markets/nba_regular_season_moneyline.md)
- **Normalized contract reference:** [Data contracts](../DATA_CONTRACTS.md)

## 1. Decision summary

Stage 5 conditionally assigns the following provider roles for later licensed preflight:

- **Price source A:** The Odds API.
- **Price source B:** SportsDataIO Betting Odds API and historical odds offering.
- **Authoritative event and outcome source:** Sportradar NBA API v8.

Sportradar's NBA league reference game identifier is the candidate canonical official NBA game
identifier. The Sportradar GUID is a provider identifier and is not the candidate canonical key.

Stage 6B defines the Sportradar NBA API v8 preflight authorization package in ADR-0009 and the
normative provider plan. It establishes planning controls only. Active provider preflight has not
begun, and no provider-specific evidence gate has passed.

Sportradar is planned before either price source because canonical official NBA game identity,
official team identity, NBA Regular Season eligibility, NBA Cup exclusion, schedule continuity,
authoritative status and finality, official scores and winner, and correction detection are
prerequisites for deterministic price-source matching and settlement. Official public
documentation makes Sportradar only the conditional candidate to be tested; it does not prove that
Sportradar supplies any of those requirements to ALARIUM.

Sportradar cannot satisfy either independent price-source role. The Odds API and SportsDataIO
remain the conditional independent price-source candidates. A price-provider status, score, or
result cannot automatically settle an event.

These are source-role selections only. No provider has passed implementation authorization.
Public documentation does not replace subscription review, licensed sample access, technical
validation, threat modeling, or separate implementation approval.

Direct automated use of NBA.com, undocumented NBA website endpoints, and NBA.com scraping is not
approved. The current published NBA.com terms impose material restrictions on NBA statistics and
gambling-related or commercial use. Direct integration remains blocked without explicit permission
or a separately approved legal and licensing determination.

## 2. Evidence classifications

The Stage 5 audit uses four broad review labels:

- **Verified:** Supported by reviewed official public provider documentation.
- **Sample validation required:** Must be established from authorized licensed responses or an
  approved provider sandbox.
- **Commercial confirmation required:** Must be confirmed in the applicable order form,
  subscription terms, data license, or written provider authorization.
- **Implementation blocker:** Missing, conflicting, or ambiguous evidence that prohibits adapter
  work.

A public schema name or marketing statement is not proof that a specific account, plan, endpoint,
season, sportsbook, timestamp, or historical interval is available.

Stage 6B applies the evidence classes from the general provider-preflight policy: official public
evidence, confidential commercial evidence, raw licensed technical evidence, sanitized evidence
summaries, credential and security material, and hand-authored synthetic fixtures. Official
public evidence may establish only a narrow public candidate capability. Account, subscription,
entitlement, permitted use, retention, and other licensed rights require current confidential
commercial evidence. Exact endpoint behavior, payloads, fields, identifiers, timestamps,
corrections, and historical coverage require separately authorized raw licensed technical
evidence. Adapter compatibility remains an implementation blocker until a separate implementation
authorization.

Stage 6B uses the planning dispositions `passed`, `failed`, `open`, `expired`, and
`not applicable`. The committed Stage 6A safe-summary schema permits only `passed`, `failed`,
`open`, and `not applicable`, with expiration or revalidation date as a separate field. Until the
general policy is separately changed, expired evidence fails closed and must be committed as
`open`, stating narrowly that the prior evidence expired. No provider-specific row in this audit
is `passed`.

## 3. Provider-role matrix

| Role | Conditional provider | Publicly documented basis | Current disposition |
| --- | --- | --- | --- |
| Price source A | The Odds API | NBA sport key, head-to-head market family, bookmaker prices, and paid historical snapshots | Selected for preflight; blocked from implementation |
| Price source B | SportsDataIO Betting Odds API and historical odds | Authenticated betting products, sportsbook and moneyline schema elements, and historical infrastructure | Selected for preflight; blocked from implementation |
| Authoritative event and outcome | Sportradar NBA API v8 | Public documentation identifies candidate schedules, game identifiers, league reference IDs, season metadata, tournament indicators, statuses, and scores | Stage 6B authorization package defined; active preflight not authorized; all provider gates open |
| Direct NBA.com use | None | Published use restrictions create unresolved legal and licensing risk | Not selected; direct automation and scraping blocked |

## 4. Contract-capability matrix

The Stage 4 models remain the accepted normalized boundary. Provider fields must be mapped into
those models outside the contracts, and only after all required evidence is available.

| Contract or protocol | The Odds API | SportsDataIO | Sportradar NBA API v8 |
| --- | --- | --- | --- |
| `SourceEvent` | Partial candidate capability: provider event ID, NBA key, teams, and commence time are documented. Canonical NBA identity, season type, NBA Cup status, and accepted status semantics are unresolved. | Partial candidate capability: betting-event or game identifiers, participants, start information, and related metadata are documented. Exact endpoint payload and canonical NBA identity mapping are unresolved. | Strong candidate event capability: schedule metadata, teams, season type, tournament indicator, status, and league reference ID are documented. Exact league-reference semantics and stability require sample validation. |
| `SourceMoneylineSnapshot` | Partial candidate capability: `h2h`, bookmaker observations, prices, and historical snapshot timestamps are documented. Full-game scope, overtime, rules evidence, exact observation semantics, and durable outcome identity remain unresolved. | Partial candidate capability: moneyline, full-game metadata, sportsbook identity, outcome prices, and created or updated fields appear in official dictionaries. Exact NBA payload, point-in-time semantics, historical granularity, and rules evidence remain unresolved. | Not selected for this contract. The authoritative provider must not substitute for a price source. |
| `SourceMoneylineObservation` | Blocked until event identity, two-sided snapshot completeness, schedule agreement, timestamp semantics, and contract rules are proven together. | Blocked until event identity, two-sided snapshot completeness, schedule agreement, timestamp semantics, and contract rules are proven together. | Not selected for this contract. |
| `OfficialGameOutcome` | Not accepted as authoritative. Any score or result information from a price provider cannot automatically settle an event. | Not accepted as authoritative. Any score or result information from a price provider cannot automatically settle an event. | Candidate capability: game status, participants, scores, season metadata, tournament indicator, and league reference ID are documented. Final-status normalization, correction detection, observation timestamps, and licensed usage remain blockers. |
| `MarketPriceSource` | Conditional candidate only. Endpoint, account, history, identity, rules, retention, and security gates remain open. | Conditional candidate only. Endpoint, account, history, identity, rules, retention, and security gates remain open. | Not selected and must not satisfy a price-source role. |
| `OfficialOutcomeSource` | Not selected. | Not selected. | Conditional candidate only. Canonical-key behavior, terminal status, corrections, timestamps, rights, and security gates remain open. |

## 5. The Odds API capability audit

### 5.1 Verified from official public documentation

- NBA is represented by the `basketball_nba` sport key.
- The `h2h` market is the documented head-to-head or moneyline market family.
- Odds responses document provider event IDs, commence times, home and away teams, bookmakers,
  outcomes, and prices.
- Historical odds are point-in-time snapshots associated with a requested timestamp.
- Historical access is paid-plan functionality.
- Historical responses document a snapshot timestamp and adjacent snapshot navigation.
- The provider aggregates sportsbook data and warns that data can contain errors or delays.
- Published terms restrict resale, repackaging, and redistribution of standalone raw data.
- API credentials are private and must not be exposed.

### 5.2 Missing or ambiguous contract evidence

Public documentation does not establish all fields required by `SourceEvent`:

- No documented authoritative official NBA game identifier is established.
- Provider event IDs are aliases, not accepted canonical NBA game identifiers.
- Team names and commence times alone cannot create an accepted canonical mapping.
- Official NBA Regular Season classification is not proven.
- NBA Cup exclusion is not proven.
- Exact schedule-change and event-continuity behavior is not proven.
- Exact provider event status normalization into the scheduled-only contract is unresolved.

Public documentation does not establish all fields required by `SourceMoneylineSnapshot`:

- The `h2h` label alone does not prove the frozen full-game contract.
- Explicit inclusion of all required overtime is not proven for every represented sportsbook.
- Applicable void, postponement, abandonment, and exceptional-status rules are not supplied as
  normalized rules evidence.
- A durable provider market identifier suitable for `provider_market_id` is not yet proven.
- Durable provider outcome identifiers and their plan-dependent availability are unresolved.
- The correct source for `observed_at` is unresolved where snapshot, bookmaker, market, and
  ingestion timestamps differ.
- The documented response shape does not by itself prove that every accepted NBA observation
  contains exactly two compatible team outcomes.
- Pregame versus live or suspended-state evidence must be validated for the selected endpoints and
  account.
- Historical corrections, replay behavior, and snapshot precision require validation.

### 5.3 Licensed sample-access validation required

Before coding, authorized samples must demonstrate:

- The exact NBA endpoints, parameters, markets, regions, bookmakers, and response schemas.
- The subscribed plan's historical availability for the required research interval.
- Actual snapshot cadence and timestamp precision across that interval.
- Which timestamp can truthfully populate `observed_at`.
- Which local timestamp populates `received_at`.
- Stable provider event, market, bookmaker, and outcome aliases.
- Complete two-sided pre-event NBA moneyline observations.
- Behavior around reschedules, postponements, market suspension, and event start.
- Whether provider source IDs survive historical replay and later correction.
- Data-quality behavior for duplicate, missing, stale, or contradictory observations.

### 5.4 Commercial confirmation required

The applicable subscription and written terms must explicitly resolve:

- Internal analytical use.
- Point-in-time persistence.
- Retention duration.
- Archival and backup copies.
- Derived-data creation.
- Raw-response storage.
- Access by development, CI, and production-like paper environments.
- Redistribution and display restrictions.
- Use in betting analytics and research.
- Post-termination deletion or retention obligations.

Raw provider data must not be redistributed or committed to Git.

### 5.5 Implementation blockers

Any unresolved item above blocks a The Odds API adapter. In particular, no adapter may begin
without canonical identity evidence, explicit full-game and overtime rules evidence, approved
timestamps, historical access, bookmaker mapping, persistence rights, credentials design, and
separate implementation approval.

## 6. SportsDataIO capability audit

### 6.1 Verified from official public documentation

- Access is authenticated using an API key and is subscription-dependent.
- SportsDataIO offers betting data products and historical odds infrastructure.
- Official documentation states that older odds are handled through historical infrastructure.
- Official NBA data dictionaries expose betting-related concepts including betting events,
  markets, outcomes, sportsbook identity, moneyline values, game identifiers, teams, start
  information, and created or updated fields.
- Data dictionaries include full-game and moneyline terminology.
- Published website terms prohibit unauthorized robot, spider, scraper, or similar automated
  access.
- Any candidate integration must use an authorized API and applicable license, not generic website
  scraping.

### 6.2 Missing or ambiguous contract evidence

Public documentation and marketing material alone do not establish:

- The exact subscribed NBA betting endpoints available to ALARIUM.
- The exact current and historical payloads returned by those endpoints.
- A source timestamp with semantics sufficient for `observed_at`.
- The granularity and continuity of historical NBA snapshots.
- Whether a historical record represents an atomic two-sided point-in-time snapshot.
- Stable sportsbook identifiers across current and historical products.
- Stable market and outcome identifiers across replay and correction.
- Full-game and all-required-overtime rules for each accepted sportsbook market.
- Void, postponement, abandonment, correction, and exceptional-status rules.
- An authoritative official NBA game identifier.
- A deterministic mapping from SportsDataIO identifiers to the candidate canonical Sportradar
  league reference identifier.
- NBA Regular Season and NBA Cup classification sufficient for the frozen V1 scope.
- Retention, persistence, backup, and betting-analytics rights.
- Sufficient sportsbook, date, and market coverage.

No coverage claim may be accepted from marketing text alone.

### 6.3 Licensed sample-access validation required

Authorized samples must demonstrate:

- Exact endpoints, versions, query parameters, and authentication behavior.
- Exact NBA event, market, outcome, sportsbook, and price fields.
- Pregame versus live classification.
- Source timestamp meaning, timezone, precision, and correction behavior.
- Historical snapshot cadence, availability, and replay behavior.
- Complete home and away moneyline observations from one compatible context.
- Stable provider IDs for events, markets, outcomes, teams, and sportsbooks.
- Behavior around reschedules, postponements, suspensions, and event start.
- Rules lineage that can support `rules_ref`.
- Deterministic association with the authoritative canonical event.
- Missing, duplicate, stale, one-sided, and contradictory record behavior.

### 6.4 Commercial confirmation required

The applicable order form and license must explicitly resolve:

- Authorized API products and environments.
- Historical access and backfill rights.
- Internal analytical use.
- Point-in-time persistence and retention.
- Raw-response storage and archival.
- Derived-data rights.
- Redistribution and display limits.
- Betting-analytics use.
- Access after subscription termination.
- Synthetic fixture and schema-documentation permissions.

### 6.5 Implementation blockers

Any unresolved item above blocks a SportsDataIO adapter. Generic website scraping is prohibited
for this project. Only an authorized API integration may be considered after exact payload,
timestamp, rules, coverage, identity, licensing, security, and separate approval gates pass.

## 7. Sportradar NBA API v8 capability audit

### 7.1 Official-public candidate capabilities

The official-public Sportradar review was revalidated on 2026-07-21. The reviewed categories were
the NBA API v8 overview, NBA API basics, Schedule reference, Game Summary reference, Daily Change
Log reference, NBA FAQ, Schedules guide, tournament or playoffs guide, historical-data guide,
ID-handling guide, and public master terms.

Those sources identify only candidate capabilities:

- The NBA API v8 public material describes authenticated access and candidate schedules, game
  summaries, change logs, game and team identifiers, league reference identifiers, scheduled
  times, season metadata, tournament indicators, statuses, scores, and timestamps.
- The public game material distinguishes the Sportradar GUID from a candidate league reference.
- The public schedule material describes a candidate `inseason_tournament` field and REG and IST
  season concepts.
- The public status guidance distinguishes `complete` from the candidate `closed` state whose
  statistics have been validated.
- The public Daily Change Log material describes candidate changed-resource identifiers,
  `last_modified`, cache guidance, and a 05:00:00–04:59:59 UTC log day.
- Public terms identify restrictions and questions about credentials, confidentiality,
  betting-related use, termination, and deletion.

Public evidence does not prove account availability, product or endpoint entitlement, exact
payload behavior, field presence in an entitled response, historical completeness, canonical-ID
suitability, betting-related use rights, storage or retention rights, quota, correction
completeness, or adapter compatibility. Those facts require confidential commercial evidence,
authorized licensed-response validation, or later implementation review as applicable.

### 7.2 Candidate canonical identity

The candidate canonical ALARIUM event key is the Sportradar NBA league reference game identifier,
not the Sportradar GUID.

This is conditional because public schema documentation alone does not establish:

- That the league reference value is always the official NBA game identifier required by the
  frozen specification.
- Its uniqueness across all relevant seasons and competitions.
- Its stability across corrections, reschedules, venue changes, or provider migrations.
- Whether it is always present for every eligible game.
- Whether historical and current endpoints use identical semantics.
- Whether the license permits its persisted use as ALARIUM's canonical key.

The Sportradar GUID remains a provider alias required to call provider endpoints where applicable.
A future identity map may preserve both values, but Stage 5 implements no map.

### 7.3 `SourceEvent` mapping preflight

Public documentation provides candidate inputs for:

- `provider_event_id` from the Sportradar game GUID.
- `canonical_event_id` from the league reference game identifier, conditionally.
- Home and away team identities.
- Scheduled start.
- Season type.
- NBA Cup or in-season-tournament evidence.
- Provider game status.

Sample validation must still prove:

- Exact endpoint and field availability under the licensed account.
- Accepted mapping to `regular_season`.
- Reliable exclusion of every NBA Cup-labelled event in V1.
- Status normalization to the scheduled-only `SourceEvent` contract.
- Timestamp and correction semantics.
- Schedule continuity through postponement or reschedule.
- Stable canonical and team identity across all selected seasons.

### 7.4 `OfficialGameOutcome` mapping preflight

Automatic resolution must require all of the following:

- The accepted canonical league reference game identifier.
- An accepted final or closed provider status.
- Official home and away team identities.
- Official final scores.
- A unique winner consistent with those scores.
- No material correction.
- Continued NBA Regular Season and non-NBA-Cup eligibility.
- Sufficient source observation and receipt timestamps.

A `complete` status must not automatically be treated as equivalent to the accepted closed or final
state merely because play has ended. Exact status normalization requires sample evidence and an
approved policy.

The following remain unresolved:

- Exact terminal-status mapping into `OfficialGameStatus.FINAL`.
- How material official corrections are detected and timestamped.
- Whether change-log or push products are required to detect corrections safely.
- Which provider field can populate `observed_at`.
- How delayed validation, score corrections, forfeits, suspensions, and no-contest cases appear.
- The permitted persistence and archival treatment of outcome records.

### 7.5 Commercial confirmation required

The applicable Sportradar agreement must explicitly authorize:

- NBA API v8 access and required endpoints.
- Internal research and betting-analytics use.
- Persistent canonical identifiers.
- Point-in-time event and outcome storage.
- Retention, archival, and backup.
- Correction history.
- Derived records and audit evidence.
- Development, CI, and paper environments.
- Display and redistribution limits.
- Post-termination handling.

### 7.6 Implementation blockers

Any unresolved item above blocks a Sportradar adapter. Authentication, canonical-reference
semantics, final-status normalization, correction handling, timestamps, persistence rights,
betting-analytics rights, credential design, threat review, and separate implementation approval
must all pass before coding.

### 7.7 Stage 6B planning boundary and candidate endpoints

ADR-0009 and the normative Sportradar plan define an authorization package only. Planning controls
may be recorded as defined, but active provider preflight has not begun. No account, subscription,
trial, terms acceptance, entitlement, credential, request, response, confidential evidence, or
provider-specific validation exists.

The minimum candidate NBA API v8 endpoint scope is exactly:

1. **Season Schedule**
   `/nba/{access_level}/v8/{language_code}/games/{season_year}/{season_type}/schedule.{format}`
2. **Game Summary**
   `/nba/{access_level}/v8/{language_code}/games/{game_id}/summary.{format}`
3. **Daily Change Log**
   `/nba/{access_level}/v8/{language_code}/league/{year}/{month}/{day}/changes.{format}`

The candidate future language is `en`, the candidate format is `json`, and the access level is
unresolved. Endpoint availability, product inclusion, entitlement, authentication behavior,
response behavior, field presence, and historical coverage remain `open`. This audit selects no
account tier or access level and contains no API host, credential parameter, authorization value,
or executable request.

### 7.8 Stage 6B contract-evidence requirements

The provider-neutral contracts remain unchanged. The following table records candidate evidence
questions, not successful mappings.

| `SourceEvent` field | Candidate evidence question | Current disposition |
| --- | --- | --- |
| `source_id` | How a later adapter would preserve an ALARIUM-owned source label and provenance. | `not applicable` to the raw provider schema; implementation `open` |
| `provider_event_id` | Whether the candidate game GUID is non-empty, unique, and stable across Schedule, Summary, replay, reschedule, and correction. | `open` |
| `canonical_event_id` | Whether the candidate league reference is the official NBA game identifier, stable and unique, consistent across endpoints, and licensed for retention. | `open` |
| `league` | Whether every selected record represents the intended NBA competition. | `open` |
| `season_type` | Whether REG evidence can be normalized reliably to `regular_season`. | `open` |
| `is_nba_cup` | Whether `inseason_tournament` and IST membership completely and consistently exclude Cup-related games. | `open` |
| `event_status` | Whether `scheduled` can satisfy the scheduled-only `SourceEventStatus.SCHEDULED` requirement. | `open` |
| `home_team_id` | Whether the candidate official home-team identity is non-empty, stable, and consistent across endpoints. | `open` |
| `away_team_id` | Whether the candidate official away-team identity is non-empty, distinct, stable, and consistent across endpoints. | `open` |
| `scheduled_start_at` | Whether the candidate schedule time has proven meaning, timezone, precision, revision behavior, and cross-endpoint consistency. | `open` |
| `observed_at` | Which source timestamp, if any, describes the exact schedule observation with sufficient meaning, ordering, and precision. | `open`; no public field accepted |
| `received_at` | How a later client would capture local first receipt in UTC and preserve ordering. | `not applicable` to the raw provider schema; implementation `open` |

| `OfficialGameOutcome` field | Candidate evidence question | Current disposition |
| --- | --- | --- |
| `source_id` | How a later adapter would preserve an ALARIUM-owned authoritative-source label and provenance. | `not applicable` to the raw provider schema; implementation `open` |
| `canonical_event_id` | Whether the Summary league reference is the validated canonical game and agrees exactly with Schedule. | `open` |
| `status` | Whether `closed` can map to `OfficialGameStatus.FINAL` and how every terminal or exceptional state must be handled. | `open` |
| `home_team_id` | Whether official home-team identity and role agree with Schedule. | `open` |
| `away_team_id` | Whether official away-team identity, role, and distinctness agree with Schedule. | `open` |
| `home_score` | Whether the candidate home score is the non-negative official full-game score after all required overtime. | `open` |
| `away_score` | Whether the candidate away score is the non-negative official full-game score after all required overtime. | `open` |
| `winner_team_id` | Whether the unique higher-scoring participating team agrees with official outcome evidence. | `open` |
| `observed_at` | Which timestamp describes the exact authoritative outcome version and correction order. | `open`; no public field accepted |
| `received_at` | How a later client would capture local first receipt in UTC and preserve ordering. | `not applicable` to the raw provider schema; implementation `open` |
| `material_correction` | Whether append-only evidence can detect, link, timestamp, and classify a material correction. | `open` |

Missing or conflicting evidence must retain the existing rejection or manual-review distinctions,
including `UNVERIFIED_EVENT_ID`, `AMBIGUOUS_EVENT_MATCH`, `INELIGIBLE_SEASON_TYPE`,
`INELIGIBLE_NBA_CUP_EVENT`, `INVALID_OUTCOME_SET`, `ABNORMAL_OFFICIAL_STATUS`,
`MATERIAL_OFFICIAL_CORRECTION`, and `MANUAL_REVIEW_REQUIRED`. No provider field currently maps
successfully into either contract.

### 7.9 Canonical game and team identity requirements

Future authorized validation must test:

- A non-empty Sportradar game GUID and non-empty league reference for every selected game.
- GUID-to-reference consistency and reference-to-GUID consistency.
- League-reference uniqueness across all six planned schedules, except an exact REG and IST
  duplicate appearance of the same logical game.
- GUID, reference, participant, season, and scheduled-time consistency between Schedule and Game
  Summary.
- Identity consistency across duplicate REG and IST appearances and across 2023, 2024, and 2025.
- Home and away team identities that are present, distinct, stable, and consistent across
  endpoints.
- Behavior under postponement, reschedule, relocation, replacement ID, participant correction,
  and other schedule correction.
- Written rights to retain the league reference as ALARIUM's canonical identifier and the
  provider GUIDs as aliases.

The league reference is only the candidate canonical key. The Sportradar GUID remains a provider
alias. Names, abbreviations, cities, or approximate times cannot establish identity. Fuzzy or
approximate mapping may assist manual investigation but may never be accepted automatically.
Missing, conflicting, unstable, or many-to-one identity evidence blocks implementation.

### 7.10 Regular Season and NBA Cup requirements

Season type alone is insufficient. A future candidate V1 event must have all of:

- Membership in the corresponding REG schedule.
- `inseason_tournament=false`.
- Absence from the corresponding IST set.
- Valid official game identity.
- Valid home and away participant identity.
- A valid scheduled time consistent across the relevant evidence.

A game is Cup-related when `inseason_tournament=true` or it appears in the corresponding IST
schedule. Cup-related games remain excluded from V1 even when they count in NBA Regular Season
standings or also appear in REG. Group play, knockout overlap, and the Cup championship's special
schedule treatment require explicit validation. Missing or conflicting flag, schedule,
participant, identity, or timing evidence fails closed. No Regular Season or Cup-classification
gate has passed.

### 7.11 Status, finality, score, and exceptional-state requirements

Candidate status treatment remains fail-closed:

| Candidate state | Stage 6B planning treatment | Current disposition |
| --- | --- | --- |
| `scheduled` | Only a candidate for `SourceEventStatus.SCHEDULED`; exact timing and lifecycle semantics require evidence. | `open` |
| `created` | Not accepted for the scheduled-only event contract or outcome finality. | `open`; manual review |
| `inprogress` | Never a scheduled event observation or automatic final. | `open`; reject for current operations |
| `halftime` | Never an automatic final. | `open`; reject for current operations |
| `complete` | Must not automatically become final. | `open`; quarantine |
| `closed` | Only a candidate for `OfficialGameStatus.FINAL`. | `open` |
| `postponed` | Requires explicit continuity, replacement-ID, and schedule evidence. | `open`; manual review |
| `cancelled` | Requires exact terminal meaning and contract treatment. | `open`; manual review |
| `delayed` | Has no automatic mapping. | `open`; manual review |
| `time-tbd` | Cannot satisfy accepted schedule timing until later evidence resolves it. | `open`; reject or manual review |
| `if-necessary` | Is not accepted automatically. | `open`; reject or manual review |
| `unnecessary` | Is not an eligible played outcome. | `open`; manual review |
| suspended | Requires an exact provider representation and accepted result policy. | `open`; `ABNORMAL_OFFICIAL_STATUS` and manual review |
| forfeit | Requires official status, scores, winner, and settlement implications. | `open`; manual review |
| abandoned | Requires official terminal meaning and contract treatment. | `open`; manual review |
| no contest | Requires official terminal meaning and contract treatment. | `open`; manual review |
| corrected | Must preserve prior evidence and identify corrected fields, time, and materiality. | `open`; `MATERIAL_OFFICIAL_CORRECTION` and manual review |
| Future, unknown, missing, or unsupported status | Fails closed and must not be inferred as a known status. | `open`; `ABNORMAL_OFFICIAL_STATUS` and manual review |

`closed` alone is insufficient. Candidate finality additionally requires validated canonical
identity, official home and away teams, official full-game scores after all required overtime, a
unique winner consistent with those scores, V1 Regular Season and non-Cup classification, accepted
observation and receipt timestamps, and absence of a material correction. Period totals, partial
scores, a tie, participant conflict, overtime ambiguity, or later material correction blocks
automatic resolution.

### 7.12 Timestamp, correction, replay, and historical requirements

Future evidence must record and evaluate separately, when present:

- Local first-receipt time in UTC.
- HTTP `Date`.
- `ETag`.
- `Last-Modified`.
- `x-generated-date`.
- `Cache-Control`, `Age`, and equivalent cache-age signals.
- Daily Change Log `last_modified`.
- Provider payload timestamps.
- The assigned manifest slot.
- An opaque raw-evidence reference.

No public field has been accepted as `observed_at`. Daily Change Log `last_modified` does not by
itself establish what changed, whether a correction was material, whether all changes are present,
or whether the value describes the source observation required by ALARIUM.

Future evidence must resolve timestamp meaning, timezone, precision, generation point, cache
interaction, update ordering, correction ordering, replay behavior, duplicate behavior, whether
repeated content would be byte-identical or semantically identical, ID stability, historical
coverage, and missed-change recovery. Whether Daily Change Log is sufficient for correction
discovery remains open. Another licensed product may be required, but none is selected or
authorized. Prior observations and corrections must remain append-only and must not be overwritten
by later evidence. The 24-slot manifest contains no repeated request, so replay and idempotency
remain open after that manifest unless HQ separately approves another bounded plan.

### 7.13 Commercial, storage, and licensed-rights gates

Current written evidence remains required for:

- NBA API v8 product, account, subscription, access-level, historical-season, and exact endpoint
  entitlement.
- Internal research, betting-related analytical use, and paper-only decision-support use.
- Raw-response storage and normalized-record persistence.
- Canonical-ID and provider-alias persistence.
- Point-in-time event, outcome, timestamp, replay, and correction-history storage.
- Retention duration, archival, backup, deletion, cryptographic erasure, and destruction
  certification.
- Derived-data creation and retention, including model-input and model-output treatment.
- Internal and external display, attribution, redistribution, and support disclosure.
- Schema and future fixture rights.
- Development, CI, and paper-environment use.
- Post-termination access, retention, deletion, and certification obligations.

Public terms identify restrictions and questions only. They do not grant ALARIUM entitlement,
authorization, retention rights, betting-related rights, or any other licensed use. Every item in
this section remains `open` and blocks the affected acquisition, use, or implementation.

### 7.14 Quota, retry, outage, and recovery gates

Future confidential commercial and licensed technical evidence must establish the exact account
quota, quota window, QPS, endpoint-specific limits, shared-product or shared-account limits, burst
behavior, response-header meaning, overage behavior, `429` semantics, reset behavior, permitted
and prohibited retries, timeout requirements, backoff, jitter, outage signaling, service-status
reporting, service level and exclusions, recovery, backfill, and correction recovery after missed
intervals. No provider-specific quota or rate is currently known.

Stage 6B planning controls are:

- Concurrency exactly one.
- Retry budget zero.
- Every attempted request consumes its assigned manifest slot regardless of result.
- No substitute or exploratory request.
- No interactive-console request.
- No SDK retry and no hidden HTTP-client retry.
- A prerequisite, authentication, authorization, redirect, rate-limit, server, timeout,
  malformed-response, logging, workspace, quota, rights, or incident failure stops all dependent
  slots.

### 7.15 Exact finite future request manifest

The Stage 6B plan defines exactly 24 candidate slots. This manifest is not authorized for
execution during Stage 6B.

| Schedule slot | Assignment |
| --- | --- |
| `SCH-01` | 2023 `REG` |
| `SCH-02` | 2023 `IST` |
| `SCH-03` | 2024 `REG` |
| `SCH-04` | 2024 `IST` |
| `SCH-05` | 2025 `REG` |
| `SCH-06` | 2025 `IST` |

For each year, the deterministic **R pool** consists of distinct `closed` REG games with
`inseason_tournament=false`, absent from IST, and with required league reference, Sportradar GUID,
home team, away team, and scheduled-time fields present. The deterministic **C pool** consists of
distinct `closed` games where `inseason_tournament=true` or the game appears in IST, with the same
required identity, team, and scheduled-time fields present.

Each pool is sorted by scheduled UTC, then league reference, then Sportradar GUID. The earliest and
latest distinct members are selected. A pool with fewer than two qualifying games leaves its
unused assigned slots unused; there is no replacement, fuzzy, nearest, or exploratory selection.

| Game Summary slots | Deterministic assignments |
| --- | --- |
| `SUM-07` | 2023 R-earliest |
| `SUM-08` | 2023 R-latest |
| `SUM-09` | 2023 C-earliest |
| `SUM-10` | 2023 C-latest |
| `SUM-11` | 2024 R-earliest |
| `SUM-12` | 2024 R-latest |
| `SUM-13` | 2024 C-earliest |
| `SUM-14` | 2024 C-latest |
| `SUM-15` | 2025 R-earliest |
| `SUM-16` | 2025 R-latest |
| `SUM-17` | 2025 C-earliest |
| `SUM-18` | 2025 C-latest |

| Daily Change Log slots | Deterministic assignments |
| --- | --- |
| `DCL-19` | 2023 log day containing R-earliest |
| `DCL-20` | 2023 log day containing C-earliest |
| `DCL-21` | 2024 log day containing R-earliest |
| `DCL-22` | 2024 log day containing C-earliest |
| `DCL-23` | 2025 log day containing R-earliest |
| `DCL-24` | 2025 log day containing C-earliest |

The log-day selection uses the documented 05:00:00–04:59:59 UTC boundary. A missing source
selection or duplicate derived log path leaves the assigned slot unused; the later duplicate slot
is unused and no substitute date is allowed. The hard maximum is six Schedule requests, at most
twelve Game Summary requests, at most six Daily Change Log requests, and at most 24 requests total,
with concurrency one and retry budget zero.

### 7.16 Stage 6B planning controls versus provider evidence

Stage 6B may record the official-public source ledger, candidate endpoint scope, exact finite
manifest, deterministic sample-selection rules, concurrency-one control, zero-retry control,
entry, stop, and exit rules, and provider-specific evidence questions as **planning defined** or
**authorization-package defined**. Those labels describe documents, not provider facts.

Account, subscription, trial, entitlement, permitted use, credential, endpoint availability,
payload, canonical identity, team identity, REG classification, Cup classification, finality,
exceptional states, scores, overtime, corrections, timestamps, historical coverage, quota, rate
limits, retry behavior, outage behavior, storage and retention rights, backup, archival, deletion,
derived data, display, redistribution, post-termination handling, threat and dependency review,
fixture approval, and adapter authorization are all `open`, blocking, and unexercised.

### 7.17 Explicit Stage 6B exclusions

This audit update does not create, perform, access, obtain, test, validate, implement, or
authorize:

- Provider contact; an account or trial; terms acceptance; a subscription purchase; an
  entitlement; a credential; a secret-store entry; or authentication.
- An API request, interactive-console request, licensed document, confidential commercial
  evidence, sample, raw response, proprietary schema, or fixture.
- Population of `run/provider_preflight/` or any other confidential-evidence workspace.
- An SDK, HTTP client, parser, dependency, provider module, poller, scheduler, or ingestion path.
- A source-contract, protocol, semantic, persistence, database, event-matching, reconciliation,
  adapter, or price-provider change.
- A runtime change, paper-execution expansion, model or strategy work, real-money behavior, or live
  execution.
- Execution of any candidate endpoint or any slot in the 24-slot future manifest.

### 7.18 Current Stage 6B conclusion

- Sportradar remains a conditional source-role candidate.
- Sportradar remains unauthorized.
- Sportradar has not entered or passed active preflight.
- Every provider-specific commercial and licensed gate remains open.
- No provider interaction occurred.

## 8. Source-independence policy

Source independence means all of the following:

- The two price roles use separately contracted provider pipelines.
- A single provider cannot satisfy both price roles.
- Separate vendor pipelines do not imply independent underlying markets.
- A sportsbook quote represented through both aggregators is the same underlying market source.
- The same sportsbook quote must not be counted twice.
- Future reconciliation must maintain canonical sportsbook identities across providers.
- Cross-provider observations from the same sportsbook must be deduplicated or treated as
  corroborating transport observations, not independent prices.
- Provider-specific sportsbook names or IDs are aliases until mapped to a canonical sportsbook.
- The authoritative outcome provider cannot substitute for a price source.
- A price provider's event status, score, or result feed cannot automatically settle an event.
- Source disagreement must be preserved as evidence rather than overwritten.
- Missing source B does not transform source A into consensus.
- A fallback pipeline using the same provider does not satisfy independence.

Stage 5 defines no arbitrary numerical disagreement or outlier threshold. Threshold design belongs
to the later reconciliation and data-quality stage and requires empirical evidence.

## 9. Licensing and redistribution constraints

### 9.1 The Odds API

- Raw data must not be resold, repackaged, or redistributed as a standalone product.
- Raw provider data must not be committed to Git.
- Exact internal persistence, historical retention, archival, derived-data, and analytical-use
  permissions require confirmation against the purchased subscription and applicable terms.
- API credentials must remain private.

### 9.2 SportsDataIO

- Access must use an authorized API product and subscription.
- Unauthorized website scraping or generic automated extraction is not an approved integration
  path.
- Exact persistence, retention, historical use, derived-data, display, redistribution, and
  betting-analytics rights require written license confirmation.
- Marketing material cannot establish licensed coverage.

### 9.3 Sportradar

- Access is authenticated and commercially licensed.
- Exact persistence, archival, correction-history, derived-data, canonical-ID, display,
  redistribution, and betting-analytics rights require confirmation in the applicable agreement.
- Official-provider status does not itself grant ALARIUM a right to ingest or retain data.

### 9.4 NBA.com

- Direct automated use, undocumented endpoint use, and scraping are not approved.
- Published restrictions on NBA statistics, gambling-related activity, commercial use, and
  database use create a material unresolved licensing issue.
- No direct adapter may be considered without explicit permission or a separately approved legal
  and licensing determination.

## 10. Canonical-identity strategy

The candidate canonical event key is the Sportradar NBA league reference game identifier.

A future implementation may accept a provider-to-canonical mapping only when all required evidence
agrees:

- Candidate official league reference game identifier.
- Official home-team identity.
- Official away-team identity.
- Official season type.
- NBA Cup exclusion.
- Official scheduled start.
- Event continuity and status sufficient for the requested operation.

The Odds API and SportsDataIO event IDs remain provider aliases. Team names, abbreviations, cities,
and commence times alone are insufficient to create an accepted canonical match.

If a price provider does not expose the authoritative identifier directly, a later matching design
must obtain deterministic corroboration through licensed evidence or send the case to manual
review. Fuzzy matching may assist investigation but cannot automatically accept a mapping.

No event-matching implementation is included in Stage 5.

## 11. Fail-closed conflict and outage behavior

| Condition | Required behavior |
| --- | --- |
| Missing authoritative game identity | Reject |
| Ambiguous provider-to-canonical match | Reject or require manual review |
| Conflicting home and away participants | Reject |
| Conflicting scheduled start information | Revalidate event identity and quote eligibility |
| Missing season type | Reject |
| Missing NBA Cup evidence | Reject |
| Missing full-game rules evidence | Reject |
| Missing overtime evidence | Reject |
| One-sided or mixed-context snapshot | Reject |
| Duplicate underlying sportsbook quote across aggregators | Do not double-count |
| Material cross-source disagreement | Quarantine for later reconciliation |
| Abnormal official status | Require manual review |
| Material official correction | Require manual review |
| Missing licensing authorization | Do not implement an adapter |
| Provider outage | Preserve the outage; do not silently substitute another role |
| Missing second price source | Do not claim consensus |
| Price-provider score conflicts with authority | Preserve the conflict; do not settle from the price feed |
| Authoritative source unavailable | Do not automatically settle |

No source value is overwritten merely to force agreement. Original provider observations and
conflicts must remain available as append-only evidence.

Stage 5 deliberately establishes no numerical definition of “material” disagreement.

## 12. Credential and raw-payload policy

Stage 6A defines provider-preflight readiness procedures only. The general procedure policy in
[ADR-0008](../adr/0008-provider-preflight-readiness.md) and the
[provider-preflight policy](provider_preflight_policy.md) is approved, but provider-specific
evidence remains open and adapter implementation remains blocked. No selected provider has passed
provider preflight.

Stage 6A activated no provider account; obtained no trial, subscription, or product entitlement;
created no credential or provider secret-store entry; made no provider request; acquired no
licensed response; created no fixture; and introduced no SDK, HTTP client, provider module,
parser, network dependency, other implementation dependency, or adapter.

The approved general policy establishes:

- Managed credential storage outside Git, least-privilege scoping, ephemeral injection, rotation,
  revocation, redaction, and incident response. No credential exists, and no provider secret-store
  entry was created or tested. Provider-specific credential issuance, product and environment
  scope, injection, rotation exercise, and revocation exercise remain open.
- Hand-authored, minimal, clearly synthetic fixtures that are provider-neutral by default, with
  review that prohibits fixtures derived from licensed responses. No fixture was created.
  Provider-specific schema-disclosure and fixture rights remain unconfirmed, and any
  provider-specific fixture requires separate adapter-phase approval.
- Raw-response authorization, access, encryption, retention-decision, backup, deletion,
  cryptographic-erasure, and disclosure controls. No raw response was requested or acquired.
  Provider-specific storage, retention, archival, backup, derived-data, redistribution, deletion,
  and post-termination rights remain open, and secure-workspace readiness has not been exercised
  with provider evidence.
- A general provider-preflight readiness threat model. No implementation dependency was
  introduced. Provider-specific authentication, network, rate-limit, retry, SDK or HTTP
  dependency, parser, logging, supply-chain, failure-boundary, and adapter threat review remains
  open.

Each policy area remains a fail-closed adapter blocker until its provider-specific evidence and
separate adapter approval are complete.

## 13. Adapter authorization checklist

Listing a gate does not satisfy it. A procedure-policy approval does not satisfy provider-specific
evidence. Every applicable provider gate remains fail-closed, and adapter implementation remains
blocked until the required evidence and separate approval are recorded.

| Gate | Required evidence | Current status |
| --- | --- | --- |
| Stage 6B official-public source ledger | Dated official-public categories and narrow limitations | Planning defined; not provider evidence |
| Stage 6B candidate endpoint scope | Three path templates with unresolved access level | Authorization-package defined; availability and entitlement `open` |
| Stage 6B finite request manifest | Exact `SCH-01`–`DCL-24` slots and deterministic selection | Authorization-package defined; execution prohibited |
| Stage 6B execution boundaries | Concurrency one, zero retries, no substitutes, and dependent-slot stops | Planning defined; provider behavior `open` |
| Stage 6B entry and exit rules | Provider-specific authorization, evidence, handling, stop, summary, and deletion requirements | Planning defined; every provider prerequisite `open` |
| Approved subscription or trial access | Account and product entitlement for each selected role | Open; blocks implementation |
| Credential-storage design outside Git | Managed outside-Git storage, least privilege, ephemeral injection, rotation, revocation, redaction, and incident-response design | Policy approved; provider-specific credential evidence open; blocks implementation |
| Exact endpoint and payload evidence | Licensed request and response schemas for required operations | Open; blocks implementation |
| Point-in-time timestamp semantics | Proven source observation time, receipt time, precision, and correction behavior | Open; blocks implementation |
| Historical coverage and granularity | Required NBA dates, cadence, gaps, and replay behavior | Open; blocks implementation |
| Canonical NBA game-ID mapping | Proven Sportradar league-reference semantics and deterministic price-source aliases | Open; blocks implementation |
| Official team identity | Stable league references, provider aliases, home/away roles, and cross-endpoint agreement | Open; blocks implementation |
| NBA Regular Season classification | Reliable season-type normalization | Open; blocks implementation |
| NBA Cup classification | Reliable exclusion evidence for every accepted event | Open; blocks implementation |
| Status and finality | Exact lifecycle evidence and accepted `closed` normalization | Open; blocks implementation |
| Exceptional states | Exact representations and approved fail-closed or manual-review treatment | Open; blocks implementation |
| Official scores, winner, and overtime | Full-game scores after all required overtime and a unique consistent winner | Open; blocks implementation |
| Correction discovery | Proven complete discovery, ordering, materiality, and missed-interval recovery | Open; blocks implementation |
| Full-game contract evidence | Provider and sportsbook rules establishing full-game scope | Open; blocks implementation |
| Overtime contract evidence | Provider and sportsbook rules establishing all required overtime | Open; blocks implementation |
| Bookmaker identity mapping | Canonical sportsbook registry and cross-provider alias evidence | Open; blocks implementation |
| Quota and rate limits | Account quota, window, QPS, shared limits, headers, burst, overage, and reset evidence | Open; blocks active preflight |
| Retry and outage behavior | Contracted retry, timeout, backoff, jitter, outage, recovery, replay, and idempotency evidence | Open; Stage 6B plan remains zero retry |
| Retention and persistence rights | Written internal storage, retention, archival, backup, deletion, and cryptographic-erasure permissions | Open; blocks acquisition and implementation |
| Derived data, display, and redistribution | Written limits for derived data, models, display, attribution, logs, tests, support, and redistribution | Open; blocks acquisition and use |
| Post-termination handling | Written access cessation, retention, deletion, and destruction-certification duties | Open; blocks acquisition |
| Synthetic fixture policy | Hand-authored, minimal, clearly synthetic, provider-neutral-by-default construction and review policy; licensed-response derivation prohibited | Policy approved; provider-specific schema-disclosure and fixture-rights evidence open; blocks implementation |
| Raw-response handling policy | Authorization, access, encryption, retention-decision, backup, deletion, cryptographic-erasure, and disclosure policy | Policy approved; provider-specific rights and evidence open; not exercised; blocks implementation |
| Threat-model and dependency review | General provider-preflight threat model and provider-specific implementation review requirements | Policy approved; provider-specific dependency and threat review open; blocks implementation |
| Separate adapter approval | Explicitly approved implementation scope and changed paths | Open; blocks implementation |

The policy-approved and planning-defined rows record procedures or document scope only. They do
not record a provider fact or provider authorization. All provider-specific gates remain open,
blocking, and unexercised, including:

- Account activation, trial, subscription, and product entitlement.
- Endpoint, payload, and authentication evidence.
- Timestamp semantics; historical coverage, cadence, gaps, replay, and corrections.
- Canonical NBA identity and provider aliases; NBA Regular Season classification; and NBA Cup
  exclusion.
- Full-game, overtime, and exceptional-status rules.
- Sportsbook identity, cross-provider aliases, and duplicate-underlying-source handling.
- Rate limits, retries, backoff, outages, replay, and idempotency.
- Provider-specific persistence, retention, archival, backup, derived-data, redistribution,
  display, deletion, and post-termination rights.
- Provider-specific raw-response handling evidence and provider-specific dependency and threat
  review.
- The account, subscription, trial, entitlement, permitted use, credential, endpoint availability,
  payload, official game and team identity, classification, finality, exceptional state, score,
  overtime, correction, timestamp, historical coverage, quota, rate-limit, retry, outage, storage,
  backup, archival, deletion, derived-data, display, redistribution, and post-termination gates.
- Separate adapter approval.

Unknowns must remain blockers. Commercial access does not prove semantic compatibility. Technical
feasibility does not authorize implementation.

## 14. Explicit unresolved questions

### 14.1 The Odds API

- Which paid plan and endpoints provide the required current and historical NBA coverage?
- What historical periods and actual snapshot intervals are available to the licensed account?
- Which provider timestamp truthfully represents source observation time?
- Are durable market and outcome identifiers available for the selected plan and endpoints?
- How are pre-event, live, suspended, closed, corrected, and rescheduled records represented?
- What official rules prove full-game scope and all-required-overtime inclusion per sportsbook?
- What retention, backup, derived-data, and internal betting-analytics uses are licensed?
- How are sportsbook identities maintained across regions and historical records?

### 14.2 SportsDataIO

- Which exact NBA betting and historical endpoints are licensed?
- What exact payloads are returned for current and historical pregame moneylines?
- Which timestamp represents the sportsbook observation rather than provider processing time?
- What is the historical snapshot cadence and gap behavior?
- Are sportsbook, market, outcome, team, and event IDs stable across products and corrections?
- What rules evidence proves full-game scope, overtime inclusion, and exceptional-status treatment?
- How can SportsDataIO events be deterministically associated with the candidate canonical event?
- What persistence, retention, derived-data, fixture, and betting-analytics rights are granted?

### 14.3 Sportradar

- Is the NBA league reference game identifier the official NBA game ID required by the frozen
  specification?
- Is that reference unique, stable, always present, and historically consistent?
- What status or combination of fields is sufficient for accepted final or closed normalization?
- How are official score corrections, winner corrections, forfeits, suspensions, and no contests
  communicated?
- Which timestamp represents the authoritative observation or correction time?
- Are change-log or push products required for reliable correction detection?
- What canonical-ID, persistence, archival, derived-data, and betting-analytics uses are licensed?

### 14.4 Cross-provider design

- What canonical team registry and alias evidence will be used?
- What canonical sportsbook registry and alias evidence will be used?
- What deterministic evidence can connect price-source aliases to the authoritative game?
- How will reschedules and provider ID replacement preserve event continuity?
- How will duplicate sportsbook observations be identified across aggregators?
- How will disagreements be quarantined without inventing thresholds?
- How will outages, retries, replay, and partial historical gaps remain visible?

## 15. Explicit Stage 5 and Stage 6B exclusions

Stage 5 did not, and Stage 6B does not, add or authorize:

- Provider Python modules.
- Provider adapters.
- HTTP clients.
- SDKs.
- Dependencies.
- Environment variables.
- API keys or credentials.
- Raw provider payloads.
- Provider fixtures.
- Pollers or schedulers.
- Database tables or migrations.
- Persistence code.
- Event-matching code.
- Reconciliation code.
- Numerical disagreement thresholds.
- De-vig calculations.
- Model training.
- Strategy logic.
- Paper orders.
- Live execution.
- Multi-market scope.
- Multi-league scope.
- NBA.com automation or scraping.

The Stage 4 contracts and frozen NBA moneyline semantics remain unchanged.

## 16. Official evidence reviewed

The price-provider and NBA.com public documentation below was reviewed on 2026-07-14. The
Sportradar official-public categories were revalidated for Stage 6B on 2026-07-21. These references
establish only the limited public candidate claims identified above; they do not establish
commercial authorization or licensed response behavior.

### The Odds API

- <https://the-odds-api.com/liveapi/guides/v4/>
- <https://the-odds-api.com/historical-odds-data/>
- <https://the-odds-api.com/terms-and-conditions.html>

### SportsDataIO

- <https://sportsdata.io/developers/api-documentation/nba>
- <https://sportsdata.io/developers/data-dictionary/nba>
- <https://sportsdata.io/live-odds-api>
- <https://sportsdata.io/vault>
- <https://sportsdata.io/terms-of-service>

### Sportradar

- <https://developer.sportradar.com/basketball/reference/nba-overview>
- <https://developer.sportradar.com/basketball/docs/nba-ig-api-basics>
- <https://developer.sportradar.com/basketball/reference/nba-schedule>
- <https://developer.sportradar.com/basketball/reference/nba-game-summary>
- <https://developer.sportradar.com/basketball/reference/nba-daily-change-log>
- <https://developer.sportradar.com/basketball/reference/nba-faq>
- <https://developer.sportradar.com/basketball/docs/nba-ig-schedules>
- <https://developer.sportradar.com/basketball/docs/nba-ig-playoffs>
- <https://developer.sportradar.com/basketball/docs/nba-ig-historical-data>
- <https://developer.sportradar.com/basketball/docs/nba-ig-id-handling>
- <https://developer.sportradar.com/sportradar-updates/page/terms-and-conditions>

### NBA.com

- <https://www.nba.com/termsofuse>
