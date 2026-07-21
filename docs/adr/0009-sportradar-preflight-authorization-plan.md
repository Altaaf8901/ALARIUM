# ADR-0009: Define the Sportradar NBA API v8 preflight authorization plan

- **Status:** Proposed
- **Date:** 2026-07-21
- **Source-role decision:** [ADR-0007](0007-select-v1-source-roles.md)
- **General preflight decision:** [ADR-0008](0008-provider-preflight-readiness.md)
- **Normative provider plan:**
  [Sportradar NBA API v8 preflight plan](../sources/sportradar_nba_v8_preflight_plan.md)

## 2. Context and Stage 6A dependency

ADR-0007 conditionally selected Sportradar NBA API v8 as the authoritative NBA event and outcome
source for V1. It selected the NBA league reference game identifier as the candidate canonical
event key and retained the Sportradar GUID as a provider alias. That decision did not establish
licensed access, payload behavior, canonical identity semantics, event eligibility, outcome
semantics, timestamps, correction behavior, retention rights, or adapter authorization.

ADR-0008 and the general provider-preflight policy established the fail-closed procedure for
future credentials, confidential commercial evidence, raw licensed evidence, safe summaries,
deletion, and synthetic fixtures. Stage 6B depends on those controls and does not weaken or
replace them.

This decision defines the provider-specific evidence questions and bounded future request plan
that HQ could authorize later. It does not activate provider-specific preflight.

## 3. Why Sportradar is planned before either price source

Sportradar is planned first because canonical NBA identity, event eligibility, schedule
continuity, and authoritative outcome semantics are prerequisites for deterministic price-source
matching and settlement. Price-provider aliases cannot be accepted until they can be associated
deterministically with an authoritative official NBA event.

Sportradar cannot satisfy either independent price-source role. The Odds API and SportsDataIO
remain the two conditional price-source candidates, and they must remain independently contracted
pipelines. A price-provider status, score, or result cannot automatically settle a game.

Planning the authoritative role first neither approves event matching nor advances price-provider
work. It identifies evidence that later price-source planning must consume.

## 4. Decision

Approve a provider-specific authorization plan for a possible future Sportradar NBA API v8
preflight. The normative plan defines:

- The official-public evidence baseline and its limitations.
- Commercial, entitlement, credential, workstation, and confidential-workspace prerequisites.
- Three minimum candidate endpoint classes.
- Candidate mappings to the frozen `SourceEvent` and `OfficialGameOutcome` contracts.
- Canonical game and team identity tests.
- Regular Season and NBA Cup classification tests.
- Status, finality, score, winner, overtime, timestamp, replay, and correction tests.
- Rights, rate-limit, retry, quota, and outage questions.
- Exactly 24 possible future request slots, with concurrency one and retry budget zero.
- Fail-closed entry, execution-stop, exit, evidence-summary, and adapter boundaries.

This decision approves the plan only. It does not authorize execution of the future request
manifest. Sportradar remains unauthorized and has not entered or passed active preflight.

## 5. Public-evidence baseline and limitations

Official unauthenticated public documentation identifies candidate NBA API v8 capabilities,
including schedules, game summaries, change logs, game and team identifiers, league reference
identifiers, season metadata, an in-season-tournament indicator, game statuses, scores, and public
update guidance.

Public documentation establishes candidate capabilities only. It does not establish endpoint
availability to an ALARIUM account, account entitlement, product availability, response-field
presence, exact licensed payload behavior, historical completeness, quota, service level,
canonical identity validity, semantic compatibility, or licensed rights. Public terms identify
restrictions and questions but do not grant ALARIUM authorization.

Official-public facts must be revalidated before any later active preflight. Changed, missing,
ambiguous, or expired public evidence fails closed.

## 6. Sportradar NBA API v8 candidate product boundary

The candidate boundary is the commercially licensed Sportradar NBA API v8 statistics product for
the authoritative event and outcome role. The planned language is `en`; the planned format is
`json`; the access level remains unresolved until entitlement evidence exists.

No concrete product tier, account, subscription, trial, access level, credential, service level,
or environment is selected. NBA API v8 cannot be assumed to include the three candidate endpoints
for a future account merely because the public reference pages exist.

The boundary excludes odds products, price-source substitution, push feeds, interactive consoles,
SDKs, undocumented endpoints, scraping, and any product not separately approved.

## 7. Minimum candidate endpoint set

Only these public path templates are candidates for a later separately authorized manifest:

1. **Season Schedule v8**
   `/nba/{access_level}/v8/{language_code}/games/{season_year}/{season_type}/schedule.{format}`
2. **Game Summary v8**
   `/nba/{access_level}/v8/{language_code}/games/{game_id}/summary.{format}`
3. **Daily Change Log v8**
   `/nba/{access_level}/v8/{language_code}/league/{year}/{month}/{day}/changes.{format}`

Their availability, authentication behavior, response behavior, field presence, and licensed
rights remain unverified. This decision contains no executable request, secret, credential
location, authentication value, or concrete access level.

## 8. Protected assets and provider-specific threats

Protected assets include credentials, account and entitlement data, commercial documents,
pricing and quota terms, support correspondence, licensed schemas, request and response headers,
raw payloads, exact provider identifiers and values, correction evidence, retention decisions,
safe summaries, and deletion records.

Provider-specific threats include accidental requests before authorization; credential exposure;
requests outside the product, endpoint, season, or manifest scope; undisclosed retries; quota
consumption; provider data in Git, logs, terminal captures, tests, chat, screenshots, CI, caches,
or artifacts; unencrypted or over-retained evidence; uncontrolled backup; derived-data leakage;
identity collisions; Cup misclassification; premature finality; missed corrections; silent
outage substitution; and continued access or retention after revocation or termination.

The controls in ADR-0008 remain mandatory: least privilege, managed secret storage, an approved
encrypted workspace, need-to-know access, no default raw-data backup, provider-specific retention
approval, verified deletion, redacted summaries, secret scanning, and immediate containment and
revocation after suspected exposure.

## 9. Exact commercial and entitlement evidence prerequisites

Before any active preflight, written current evidence must establish:

- The exact NBA API v8 product, account, subscription, entitlement, access level, endpoints,
  historical seasons, environments, and permitted request volume.
- Internal research, betting-related analytical, and paper-only decision-support use.
- Raw-response storage and normalized-record persistence.
- Persistent use of canonical and provider identifiers.
- Point-in-time schedule, outcome, timestamp, replay, and correction-history storage.
- Retention duration, archival, backup, deletion, cryptographic-erasure, and destruction
  certification requirements.
- Derived-data, model-input, model-output, display, attribution, redistribution, support
  disclosure, schema, and fixture rights.
- Development, CI, and paper-environment permissions.
- Post-termination access, retention, deletion, and certification obligations.

The evidence must be reviewed as confidential commercial evidence under the general policy.
Silence, marketing text, public terms, technical feasibility, or a commercial relationship cannot
satisfy a gate. Every commercial and licensed gate is currently open.

## 10. Candidate field-to-contract evidence requirements

The normative plan records every field of `SourceEvent` and `OfficialGameOutcome`. For each field
it identifies the candidate public evidence, exact future proof, current disposition, and
applicable rejection or manual-review behavior.

All provider-specific fields and semantics remain `open`. ALARIUM-defined values such as
`source_id` and local `received_at` may be `not applicable` to the raw provider schema, while their
later implementation remains open. No provider field is designated as `observed_at` by this
decision.

Missing or conflicting evidence must produce the existing rejection or review distinctions,
including unverified identity, ineligible season, NBA Cup exclusion, ambiguous matching, abnormal
official status, material correction, and manual review. The contracts themselves are unchanged.

## 11. Canonical league-reference game-ID validation gate

The candidate canonical event identifier is the NBA league reference game identifier. A future
authorized review must test non-empty game GUIDs and league references; GUID-to-reference and
reference-to-GUID consistency; uniqueness across all six schedules; consistency across Schedule
and Game Summary; consistency across duplicate REG and IST appearances; semantics across seasons;
and behavior under postponement, reschedule, relocation, replacement ID, and correction.

Participants and scheduled time must corroborate identity. Written rights must permit retention
of the league reference as ALARIUM's canonical identifier. Collisions, missing identifiers,
unstable mappings, unexplained replacements, or ambiguous many-to-one relationships fail closed.

The Sportradar GUID remains a provider alias and must not replace the candidate canonical league
reference. Fuzzy or approximate mapping may not be accepted automatically.

## 12. Team-identity validation gate

Future evidence must distinguish provider team GUIDs from candidate official league reference team
identifiers. Home and away references must be non-empty, distinct, stable across the selected
schedules, and identical between Schedule and Game Summary for each selected game.

Names, abbreviations, cities, market labels, or approximate schedules are corroborating display
data only. They cannot automatically establish team identity. Participant changes or disagreement
require identity revalidation and manual review.

## 13. Regular Season and NBA Cup classification gate

Season type alone is insufficient. Candidate V1 eligibility requires all of these conditions:

- Membership in the corresponding REG schedule.
- `inseason_tournament=false`.
- Absence from the corresponding IST set.
- Complete and consistent game, participant, season, and scheduled-time evidence.

A game is Cup-related when `inseason_tournament=true` or it appears in the IST schedule. Cup games
remain excluded even when they count in NBA Regular Season standings. Conflicting or missing
classification fails closed. The Cup championship's special schedule treatment must be tested
explicitly. No classification gate currently passes.

## 14. Status, finality, and exceptional-state gate

`scheduled` is only a candidate for `SourceEventStatus.SCHEDULED`. `complete` must not
automatically map to a final outcome. `closed` is only a candidate for
`OfficialGameStatus.FINAL`, and only after all identity, participant, score, winner, overtime,
classification, timestamp, and correction evidence passes.

The normative plan covers `scheduled`, `created`, `inprogress`, `halftime`, `complete`, `closed`,
`postponed`, `cancelled`, `delayed`, `time-tbd`, `if-necessary`, `unnecessary`, `suspended`,
`forfeit`, `abandoned`, `no contest`, `corrected`, and unknown or future values. Unsupported or
ambiguous states fail closed. Exceptional states require explicit evidence and manual review where
the frozen semantics require it.

## 15. Full-game, score, winner, and overtime validation gate

A candidate final must preserve the accepted canonical event, official home and away teams,
official full-game scores after all required overtime, a unique winner consistent with those
scores, an accepted finality state, and continued V1 eligibility. A tie, partial score, participant
disagreement, period-only score, overtime ambiguity, classification conflict, or material
correction blocks automatic resolution.

Public field labels do not prove that the selected licensed response supplies the required
official full-game outcome. Exact payloads and authoritative scoring semantics remain open.

## 16. Timestamp, replay, and correction gate

A future authorized run must separately record and evaluate local UTC receipt time, HTTP `Date`,
`ETag`, `Last-Modified`, `x-generated-date` when present, cache-control and cache-age signals,
Daily Change Log `last_modified`, provider payload timestamps when present, the manifest slot, and
an opaque raw-evidence reference.

No public field is designated as `observed_at`. Evidence must establish timestamp meaning,
timezone, precision, cache interaction, update and correction ordering, replay behavior, ID
stability, whether Daily Change Log is sufficient for correction discovery, missed-interval
recovery, and a non-destructive definition of material correction.

The bounded manifest contains no duplicate replay experiment. Byte-identical or semantically
identical replay behavior therefore remains open unless HQ separately approves another manifest.
Historical evidence must remain append-only and must not be overwritten by a later correction.

## 17. Retention, use, and post-termination gates

Provider-specific written evidence must resolve raw and normalized storage, canonical-ID
persistence, point-in-time history, correction history, retention duration, archival, backup,
deletion, cryptographic erasure, derived-data creation and retention, model use, internal and
external display, attribution, redistribution, support disclosure, schema and fixture rights,
environment access, post-termination access, destruction, and certification.

No default retention or backup is permitted. Uncertainty blocks acquisition. The general policy's
shortest-authorized-retention and verified-deletion requirements apply to every later raw copy,
temporary file, cache, index, archive, and authorized backup.

## 18. Rate-limit, retry, quota, and outage evidence requirements

Future evidence must establish exact account quota, quota window, QPS, endpoint and shared-product
limits, burst behavior, response headers, overage behavior, `429` meaning, reset behavior,
permitted and prohibited retries, timeouts, backoff, jitter, outage signaling, service-status
reporting, service level and exclusions, recovery, backfill, and missed-correction recovery.

Public cache guidance is not quota evidence. Planning controls are concurrency exactly one, retry
budget zero, no substitute request, no interactive-console request, no SDK or hidden-client retry,
and dependent-slot termination after prerequisite failure. Every attempted request would consume
its assigned slot regardless of result.

## 19. Exact bounded future request-manifest decision

The normative plan defines exactly 24 numbered candidate slots:

- Six Season Schedule slots: 2023, 2024, and 2025, each for REG and IST.
- At most twelve deterministic Game Summary slots: per season, earliest and latest distinct
  qualifying non-Cup REG games and earliest and latest distinct Cup-related games.
- At most six Daily Change Log slots: per season, the documented log-day containing the scheduled
  instant of the earliest selected non-Cup and Cup-related game.

Pools are sorted by scheduled UTC, league reference, and Sportradar GUID. Missing candidates and
duplicate log paths leave slots unused. They cannot be replaced. Maximum request count is 24,
concurrency is one, and retry budget is zero.

This phase does not authorize execution of the future request manifest. The manifest is a bound on
a possible later authorization, not permission to create an account, credential, client, or
request.

## 20. Evidence dispositions and expired-evidence compatibility

The plan defines `passed`, `failed`, `open`, `expired`, and `not applicable`. `Expired` evidence
fails closed.

The Stage 6A committed safe-summary schema currently permits `passed`, `failed`, `open`, and
`not applicable` and separately records an expiration or revalidation date. It does not directly
permit `expired`. Until the general policy is separately changed, expired evidence must be
represented in a committed safe summary as `open`, with only the narrow fact that the prior
evidence expired. This decision does not change the general policy.

## 21. Provider-preflight entry and exit boundaries

Active Sportradar preflight may not begin until HQ separately authorizes the provider, operation,
person, workstation, time window, account, product, entitlement, exact manifest, secret-store
entry, least-privilege credential, commercial rights, confidential workspace, logging controls,
retention and deletion rules, incident response, quota, and reviewer.

Any unchecked, ambiguous, conflicting, or expired prerequisite blocks entry. During a later run,
scope drift, secret exposure, unexpected requests, unapproved redirects, retry, quota ambiguity,
workspace failure, payload disclosure risk, or prerequisite failure stops affected and dependent
slots.

Exit requires redaction-reviewed atomic summaries, explicit open and failed gates, revalidation
dates, compliant retention or verified deletion, credential removal and rotation or revocation
where required, resolution or safe recording of incidents, and an explicit statement that the
findings do not authorize implementation.

## 22. Remaining provider and adapter gates

Every provider-specific factual, commercial, entitlement, licensed, payload, identity,
classification, status, finality, score, overtime, timestamp, replay, correction, quota, outage,
retention, archival, backup, deletion, derived-data, display, redistribution, security, and
adapter gate remains open.

Adapter implementation requires a later, separate HQ authorization with an approved changed-path
allowlist, provider-specific threat and dependency review, normalization design, fixture decision,
validation plan, and commit sequence. A successful preflight gate would not by itself make the
provider adapter-ready.

## 23. Consequences

Stage 6B can establish a reviewable provider-specific plan without contacting the provider or
acquiring licensed evidence. A later HQ decision can evaluate a finite request scope and explicit
commercial, semantic, security, and deletion prerequisites rather than an open-ended exploration.

The cost is that public documentation cannot close the substantive provider gates. The plan may
conclude that Sportradar is incompatible, insufficiently licensed, or unavailable. Such a failed
or open result is a valid fail-closed outcome.

The source-role selections, provider-neutral contracts, frozen NBA moneyline semantics,
persistence, database behavior, paper execution, and live-execution boundary remain unchanged.

## 24. Explicit exclusions

This decision does not create, access, perform, validate, implement, or authorize:

- A provider account, trial, terms acceptance, subscription, entitlement, access level,
  credential, or secret-store entry.
- Provider authentication, an API request, interactive console, licensed documentation, sample,
  raw response, schema download, or confidential evidence.
- Population of `run/provider_preflight/`.
- Endpoint availability, field presence, payload validity, canonical identity, team mapping,
  Regular Season classification, NBA Cup exclusion, finality, score, overtime, timestamp,
  correction, replay, rate-limit, quota, outage, retention, or licensed-rights validity.
- A fixture, SDK, HTTP client, parser, dependency, provider module, adapter, poller, scheduler, or
  ingestion path.
- A source-contract, protocol, market-semantic, persistence, database, event-matching,
  reconciliation, model, strategy, paper-order, price-provider, runtime, real-money, or live
  behavior change.
- Execution of any slot in the 24-slot future manifest.

## 25. Current conclusion

Planning controls may be documented as established by Stage 6B. No provider-specific factual,
commercial, entitlement, licensed, semantic, payload, rights, quota, correction, identity,
classification, timestamp, or adapter gate passes.

Sportradar remains a conditional source-role candidate. Sportradar remains unauthorized.
Sportradar has not entered or passed active preflight. Every commercial and licensed gate remains
open. Adapter implementation requires later, separate HQ authorization.

No account, subscription, trial, terms acceptance, entitlement, credential, request, response,
fixture, confidential evidence, SDK, client, parser, dependency, provider module, source-contract
change, semantic change, persistence change, database change, event matching, adapter,
price-provider work, or live behavior exists as a result of this decision.
