# Sportradar NBA API v8 preflight authorization plan

- **Status:** Proposed
- **Date:** 2026-07-21
- **Source-role decision:** [ADR-0007](../adr/0007-select-v1-source-roles.md)
- **General preflight decision:** [ADR-0008](../adr/0008-provider-preflight-readiness.md)
- **Provider-specific decision:**
  [ADR-0009](../adr/0009-sportradar-preflight-authorization-plan.md)
- **General policy:** [Provider-preflight policy](provider_preflight_policy.md)
- **Gate record:** [NBA V1 source-role audit](nba_v1_source_audit.md)

## 1. Purpose and scope

This document defines the normative authorization package for a possible future, separately
approved Sportradar NBA API v8 preflight. It converts the conditional authoritative-source role
from ADR-0007 into a finite set of commercial, technical, semantic, security, and evidence
questions.

Stage 6B documents planning controls only. It does not authorize active preflight, provider
contact, an account, trial, terms acceptance, subscription, entitlement, credential, request,
response, licensed documentation, fixture, dependency, client, provider module, adapter, or
runtime behavior.

## 2. Normative language and fail-closed rule

The terms **must**, **must not**, **required**, **prohibited**, and **may only** are binding.

Every provider-specific gate fails closed. Missing, ambiguous, conflicting, expired,
insufficiently authorized, or incompletely redacted evidence must be `open` or `failed` and must
block the affected operation. Public documentation, marketing language, commercial availability,
technical feasibility, or one incomplete response must not be promoted into proof.

No request may be made merely because it appears in the future manifest. Only a later explicit HQ
authorization can make a manifest slot eligible for execution.

## 3. Relationship to existing decisions and policy

ADR-0007 conditionally assigns Sportradar NBA API v8 the authoritative event and outcome role. It
does not assign a price-source role. The candidate canonical key is the NBA league reference game
identifier; the Sportradar GUID remains a provider alias.

ADR-0008 and the general provider-preflight policy control credential storage, confidential
commercial evidence, raw licensed evidence, encryption, retention, backup, deletion, safe
summaries, incidents, and adapter separation. This plan adds provider-specific questions and
cannot relax those controls.

The frozen NBA moneyline specification and provider-neutral contracts remain authoritative. This
plan maps evidence questions to those contracts but does not modify them.

## 4. Why authoritative-source planning precedes price-source planning

Sportradar is planned before either price source because canonical NBA identity, authoritative
participants, event eligibility, schedule continuity, and official outcome semantics are required
before price-source aliases can be matched deterministically or a game can be settled.

Sportradar cannot satisfy either independent price-source role. Price-provider scores cannot
automatically settle games. Planning this role first does not authorize event matching,
price-provider work, source reconciliation, or settlement implementation.

## 5. Authorization, person, workstation, and time-window boundaries

Future active preflight may occur only when a separate HQ authorization names:

- The provider role and narrow objective.
- The authorized person and independent evidence reviewer.
- The approved AX16 workstation and operating-system identity.
- The exact start and end of the authorization window.
- The approved product, entitlement, endpoint classes, seasons, manifest slots, and request cap.
- The confidential workspace, retention period, deletion method, and incident owner.

Workstation approval does not grant provider entitlement. Entitlement does not approve the
workstation, request manifest, evidence handling, or adapter. A mismatch in person, workstation,
purpose, scope, or time window blocks entry.

## 6. Evidence classifications

Evidence must use the classifications in the general policy:

1. **Official public evidence** supports only the narrow public fact stated.
2. **Confidential commercial evidence** covers non-public account, entitlement, contract, rights,
   pricing, quota, service-level, and support facts.
3. **Raw licensed technical evidence** covers authorized responses, headers, licensed schemas,
   exact provider values, and request-specific quota information.
4. **Sanitized evidence summaries** are the only provider findings that may be proposed for Git.
5. **Credential and security material** must remain outside Git and evidence summaries.
6. **Hand-authored synthetic fixtures** are outside Stage 6B and require later separate approval.

Misclassification is a potential disclosure incident. Raw licensed evidence must never be copied
into this plan, an ADR, an issue, a pull request, a test, a terminal capture, or a fixture.

## 7. Official-public source ledger

The following official unauthenticated pages were reviewed on 2026-07-21. They establish only the
listed public claims; they do not establish entitlement or licensed behavior.

| Official public source | Narrow public fact used | Fact not established |
| --- | --- | --- |
| [NBA API v8 overview](https://developer.sportradar.com/basketball/reference/nba-overview) | NBA API v8 publicly describes schedules, game summaries, change logs, identifiers, scores, and authenticated access. | ALARIUM account, product, endpoint, payload, or usage authorization. |
| [NBA API basics](https://developer.sportradar.com/basketball/docs/nba-ig-api-basics) | REST feeds and Daily Change Log are publicly described as candidate retrieval and change-discovery mechanisms. | Licensed replay, correction sufficiency, or historical availability. |
| [Schedule reference](https://developer.sportradar.com/basketball/reference/nba-schedule) | The public schedule reference describes candidate game GUID, league reference, status, scheduled time, teams, season metadata, and tournament indicator fields. | Field presence and semantics in an entitled response. |
| [Game Summary reference](https://developer.sportradar.com/basketball/reference/nba-game-summary) | The public summary reference describes candidate identity, team, scoring, period, status, and season fields. | Full-game, overtime, finality, and correction compatibility. |
| [Daily Change Log reference](https://developer.sportradar.com/basketball/reference/nba-daily-change-log) | The public change-log reference describes changed-resource IDs, `last_modified`, cache guidance, and a 05:00:00–04:59:59 UTC day. | Correction completeness, account availability, missed-window recovery, or authoritative `observed_at`. |
| [NBA FAQ](https://developer.sportradar.com/basketball/reference/nba-faq) | Public status guidance distinguishes `complete` from validated `closed` and describes postponement replacement behavior. | Exhaustive exceptional-state mapping or licensed status behavior. |
| [Schedules guide](https://developer.sportradar.com/basketball/docs/nba-ig-schedules) | Public guidance describes season schedule and season-type concepts. | Exact 2023–2025 licensed coverage and continuity. |
| [Playoffs and tournaments guide](https://developer.sportradar.com/basketball/docs/nba-ig-playoffs) | Public guidance says Cup games may also appear in REG with the tournament indicator and identifies special championship treatment. | Complete historical classification consistency. |
| [Historical-data guide](https://developer.sportradar.com/basketball/docs/nba-ig-historical-data) | Historical-season concepts are publicly documented. | Historical entitlement, completeness, cadence, or retention rights. |
| [ID-handling guide](https://developer.sportradar.com/basketball/docs/nba-ig-id-handling) | Provider and league-reference identifier concepts are publicly described. | That the league reference satisfies ALARIUM's canonical-ID requirement. |
| [Public master terms](https://developer.sportradar.com/sportradar-updates/page/terms-and-conditions) | Public terms identify credential responsibility, use restrictions, betting-related approval concerns, confidentiality, and possible termination/deletion obligations. | Any ALARIUM entitlement, permission, retention right, or legal conclusion. |

No interactive control, login, trial, schema download, API host, or licensed document was used to
compile this ledger.

## 8. Evidence freshness, expiration, and revalidation

Each evidence item must have a review date and expiration or revalidation date. Official-public
pages must be revalidated immediately before any future active preflight and whenever the product
version, page date, endpoint reference, or public terms change.

Confidential commercial evidence must be current for the contemplated account, product,
environment, seasons, operation, and authorization window. Entitlement loss, contract amendment,
subscription termination, credential revocation, or an elapsed revalidation date invalidates
dependent evidence.

Expired evidence fails closed. Section 39 defines how to preserve compatibility with the Stage 6A
summary schema.

## 9. Commercial-document requirements

Contracts, order forms, entitlement records, pricing, quota terms, service-level terms, support
correspondence, and written permissions must remain outside Git in an HQ-approved confidential
commercial-document system. Only authorized people with a need to know may access them.

The reviewer must record only atomic, non-confidential facts needed by a named gate. Committed
records must not contain copied or closely paraphrased commercial terms, filenames, account
identity, contract numbers, pricing, negotiated limits, personal contacts, screenshots, or
confidential paths.

## 10. Product, account, entitlement, and permitted-use requirements

Before active preflight, written current evidence must identify and authorize:

- The exact NBA API v8 product, account, subscription, entitlement, access level, environment,
  endpoint classes, 2023–2025 historical seasons, REG and IST season types, and request allowance.
- Internal research use.
- Betting-related analytical use.
- Paper-only decision-support use.
- Raw-response storage and normalized-record persistence.
- Canonical-ID and provider-alias persistence.
- Point-in-time schedule and outcome storage.
- Correction-history storage.
- Development, CI, and paper-environment treatment.
- Schema and future fixture rights.

Public terms identify restrictions and questions but do not grant ALARIUM authorization. Every
item in this section is currently `open`.

## 11. Credential and managed secret-store prerequisites

Before any future request, a separately approved least-privilege credential must exist in an
HQ-approved managed secret store outside Git and outside raw evidence. Its scope must be limited to
the approved provider, NBA API v8 product, environment, operations, manifest, and time window.

The credential owner, issuance evidence, rotation, revocation, ephemeral injection, redaction, and
incident-response procedures must be approved and tested without disclosure. No credential may
appear in a source file, `.env`, command argument, process listing, shell history, request ledger,
raw-response file, log, traceback, terminal capture, screenshot, issue, pull request, chat, CI,
cache, or artifact.

No credential or secret-store entry exists or is authorized by Stage 6B.

## 12. Confidential-workspace prerequisites

`run/provider_preflight/` is the designated ignored local workspace for a later authorized
preflight. Ignored does not mean encrypted, access controlled, licensed, retained, or backed up.
It must not be the credential source of truth.

Before evidence is acquired, the authorized person must verify restrictive permissions, approved
encryption at rest, need-to-know access, disabled cloud synchronization, backup disposition,
retention duration, deletion method, cryptographic-erasure capability where applicable, and
controls for temporary files, swap, editors, indexes, recovery files, symlinks, archives, copies,
screen capture, clipboard synchronization, and telemetry.

Stage 6B does not populate the workspace or establish its readiness for Sportradar evidence.

## 13. Candidate NBA API v8 endpoint inventory

Only these endpoint path templates are candidates:

| Candidate | Public path template | Planned purpose | Current disposition |
| --- | --- | --- | --- |
| Season Schedule v8 | `/nba/{access_level}/v8/{language_code}/games/{season_year}/{season_type}/schedule.{format}` | Schedule, identity, participant, season, Cup, status, and historical evidence. | `open` |
| Game Summary v8 | `/nba/{access_level}/v8/{language_code}/games/{game_id}/summary.{format}` | Cross-endpoint identity, finality, score, winner, overtime, and status evidence. | `open` |
| Daily Change Log v8 | `/nba/{access_level}/v8/{language_code}/league/{year}/{month}/{day}/changes.{format}` | Change timestamp, correction-discovery, and historical availability evidence. | `open` |

Availability, behavior, fields, product inclusion, authentication, and licensed rights are
unverified for all three candidates.

## 14. Endpoint parameters and prohibited invocation methods

Future candidate parameters are:

- Language: `en`.
- Format: `json`.
- Access level: unresolved until entitlement evidence exists.
- Schedule years and types: only the six assignments in section 35.
- Summary IDs and change-log dates: derived only by the deterministic rules in section 35.

This plan must not contain a credential, secret query parameter, authorization value, concrete
account tier, concrete access level, executable request command, SDK call, or interactive-console
instruction. Future use of login, trial, "Try It", Postman, an SDK, hidden retries, undocumented
parameters, redirects outside the approved provider boundary, or any endpoint not assigned to a
manifest slot is prohibited.

## 15. Field-to-`SourceEvent` evidence matrix

All provider-specific fields and semantics are currently `open`.

| Contract field | Candidate public evidence | Exact future proof required | Current disposition | Rejection or review condition |
| --- | --- | --- | --- | --- |
| `source_id` | No raw provider field; ALARIUM-owned source label. | Later adapter naming and provenance decision. | `not applicable` to raw schema; implementation `open` | Reject untraceable provenance. |
| `provider_event_id` | Schedule `game.id` candidate GUID. | Non-empty value; uniqueness and stability across Schedule, Summary, replay, reschedule, and correction. | `open` | `UNVERIFIED_EVENT_ID` if missing or unstable. |
| `canonical_event_id` | Schedule and Summary `game.reference` candidate league reference. | Official NBA meaning, non-empty value, uniqueness, stability, cross-endpoint consistency, and retention right. | `open` | `UNVERIFIED_EVENT_ID` or `AMBIGUOUS_EVENT_MATCH`. |
| `league` | Candidate NBA league metadata. | Entitled response is the intended NBA competition for every selected record. | `open` | `INELIGIBLE_SEASON_TYPE` or manual review on mismatch. |
| `season_type` | Candidate season type and REG membership. | Reliable mapping to official NBA Regular Season across 2023–2025. | `open` | `INELIGIBLE_SEASON_TYPE`. |
| `is_nba_cup` | Candidate `inseason_tournament` plus IST membership. | Complete, consistent classification including championship treatment. | `open` | `INELIGIBLE_NBA_CUP_EVENT` or manual review on missing/conflict. |
| `event_status` | Candidate game `status`. | Exact `scheduled` meaning and timing for the scheduled-only contract. | `open` | `MANUAL_REVIEW_REQUIRED` for missing, unsupported, or non-scheduled state. |
| `home_team_id` | Candidate home team league reference; provider GUID retained as alias. | Official meaning, non-empty value, stability, and Schedule/Summary agreement. | `open` | `AMBIGUOUS_EVENT_MATCH` on missing or conflict. |
| `away_team_id` | Candidate away team league reference; provider GUID retained as alias. | Same proof as home; distinct from home. | `open` | `AMBIGUOUS_EVENT_MATCH` on missing, equality, or conflict. |
| `scheduled_start_at` | Candidate Schedule `scheduled`. | Meaning, timezone, precision, revision behavior, and cross-endpoint consistency. | `open` | `MANUAL_REVIEW_REQUIRED` on missing, low precision, or conflict. |
| `observed_at` | Public fields and headers are candidates only; none is designated. | A source observation timestamp earlier than scheduled start with proven meaning, timezone, precision, and correction behavior. | `open` | `MANUAL_REVIEW_REQUIRED`; no optimistic timestamp substitution. |
| `received_at` | No raw provider field; local UTC receipt time. | Later client must capture first receipt without preceding accepted `observed_at`. | `not applicable` to raw schema; implementation `open` | Reject or review impossible ordering. |

## 16. Field-to-`OfficialGameOutcome` evidence matrix

All provider-specific fields and semantics are currently `open`.

| Contract field | Candidate public evidence | Exact future proof required | Current disposition | Rejection or review condition |
| --- | --- | --- | --- | --- |
| `source_id` | No raw provider field; ALARIUM-owned source label. | Later adapter naming and provenance decision. | `not applicable` to raw schema; implementation `open` | Reject untraceable provenance. |
| `canonical_event_id` | Summary `game.reference` candidate league reference. | Validated canonical meaning and exact agreement with the selected Schedule record. | `open` | `UNVERIFIED_EVENT_ID` or `AMBIGUOUS_EVENT_MATCH`. |
| `status` | Public statuses; `closed` is a candidate for `FINAL`. | Exact terminal and exceptional mapping; validated `closed` behavior; correction behavior. | `open` | `ABNORMAL_OFFICIAL_STATUS` for non-accepted or unknown state. |
| `home_team_id` | Candidate home-associated team league reference. | Identity, role, and Schedule/Summary agreement. | `open` | `AMBIGUOUS_EVENT_MATCH`. |
| `away_team_id` | Candidate away-associated team league reference. | Identity, role, distinctness, and Schedule/Summary agreement. | `open` | `AMBIGUOUS_EVENT_MATCH`. |
| `home_score` | Candidate home-associated full-game points. | Official final score after all required overtime; integer, non-negative, and final. | `open` | `INVALID_OUTCOME_SET` or manual review if missing, partial, or inconsistent. |
| `away_score` | Candidate away-associated full-game points. | Same proof as home score. | `open` | `INVALID_OUTCOME_SET` or manual review if missing, partial, or inconsistent. |
| `winner_team_id` | Candidate derivation from validated unequal scores. | Higher-scoring participating team after all overtime; agreement with any official winner evidence. | `open` | `INVALID_OUTCOME_SET` on tie or mismatch. |
| `observed_at` | Public headers, payload times, and Change Log `last_modified` are candidates only. | Timestamp for the exact authoritative outcome version with proven meaning and correction order. | `open` | `MANUAL_REVIEW_REQUIRED`; retrieval time cannot substitute. |
| `received_at` | No raw provider field; local UTC receipt time. | Later client must capture first receipt and preserve ordering. | `not applicable` to raw schema; implementation `open` | Reject or review impossible ordering. |
| `material_correction` | No direct public field proven; candidate inference from append-only version comparison. | Discovery completeness, version linkage, corrected fields, timestamp, and ALARIUM materiality rule. | `open` | `MATERIAL_OFFICIAL_CORRECTION` and manual review. |

## 17. Candidate canonical league-reference game-ID protocol

Future authorized evidence must test:

1. Every selected game has a non-empty Sportradar game GUID.
2. Every selected game has a non-empty league reference.
3. Each GUID maps consistently to exactly one reference within the evidence set.
4. Each reference maps consistently to exactly one logical game, with documented review of any
   replacement IDs.
5. References are unique across all six schedules except an exact REG/IST duplicate appearance of
   the same logical game.
6. Schedule and Game Summary preserve GUID, reference, participants, season, and scheduled time.
7. REG and IST duplicate appearances preserve the same identity and participants.
8. Reference semantics and non-reuse remain consistent across 2023, 2024, and 2025.
9. Postponement, reschedule, relocation, replacement ID, and correction behavior is explained by
   written evidence and observed samples.
10. The agreement permits retaining the league reference as ALARIUM's canonical identifier.

The Sportradar GUID remains a provider alias and must not replace the candidate canonical league
reference. Names, abbreviations, cities, or approximate times cannot establish identity. Fuzzy or
approximate matching may support manual investigation only and must never be accepted
automatically.

## 18. Team-identity validation protocol

For each selected game, future evidence must preserve provider team GUIDs as aliases and evaluate
candidate league reference team identifiers for canonical use. Home and away identifiers must be
present, distinct, stable across schedules, and identical between Schedule and Game Summary.

The reviewer must test reference collisions, alias changes, relocation or naming changes,
participant correction, swapped home/away designation, neutral-site metadata, and disagreement
between endpoint classes. Public team names and abbreviations are corroborating display values,
not automatic identity evidence.

Missing, conflicting, many-to-one, or unexplained team evidence fails closed with ambiguous-event
or manual-review treatment.

## 19. Regular Season validation protocol

Season type alone is insufficient. A future candidate V1 event must satisfy all of these tests:

- It appears in the corresponding REG schedule.
- It does not appear in the corresponding IST set.
- Its tournament indicator is explicitly false.
- League, season year, participants, identity, and scheduled time are complete and consistent.
- It is not preseason, Summer League, Play-In, postseason, All-Star, exhibition, or another
  excluded competition.
- Schedule corrections have not invalidated the original classification or identity.

Missing or conflicting evidence produces `INELIGIBLE_SEASON_TYPE`,
`INELIGIBLE_NBA_CUP_EVENT`, or manual review. No Regular Season classification gate currently
passes.

## 20. NBA Cup exclusion protocol

A game is Cup-related when either condition is true:

- `inseason_tournament=true`; or
- The game appears in the corresponding IST schedule.

Cup-related games remain excluded from V1 even when they count in NBA Regular Season standings or
also appear in REG. REG and IST records must be joined by candidate canonical reference and
provider GUID and checked for identity, participant, and scheduled-time consistency.

The future evidence set must explicitly test group play, knockout-stage REG overlap, and the Cup
championship's special schedule treatment. A false flag with IST membership, a true flag without
coherent identity, a missing flag, or inconsistent endpoint behavior fails closed. No Cup
classification gate currently passes.

## 21. Schedule correction, postponement, and reschedule protocol

Future evidence must determine how initial scheduling, scheduled-time changes, relocation,
postponement, makeup creation, replacement IDs, cancellation, and corrections are represented.

Every schedule observation must remain append-only with its provider and local timestamps.
Identity continuity must be revalidated after any change. A replacement game must not inherit the
old canonical mapping without deterministic league-reference, participant, status, and written
provider evidence. Price observations must never be retroactively made eligible under a later
schedule.

Unexplained GUID or reference replacement, participant change, status conflict, or schedule
discontinuity requires manual review and blocks automatic settlement.

## 22. Status and finality validation protocol

| Candidate status | Planned treatment | Required future evidence | Current disposition |
| --- | --- | --- | --- |
| `scheduled` | Only candidate for `SourceEventStatus.SCHEDULED`. | Exact meaning, timestamp relation, and pre-event behavior. | `open` |
| `created` | Not accepted for the scheduled-only event contract or outcome finality. | Lifecycle meaning and transition behavior. | `open`; manual review |
| `inprogress` | Never a scheduled event observation or automatic final. | Lifecycle and correction behavior. | `open`; reject for current operations |
| `halftime` | Never an automatic final. | Lifecycle behavior. | `open`; reject for current operations |
| `complete` | Must not automatically map to final. | Proof that validation is incomplete and transition to accepted finality. | `open`; quarantine |
| `closed` | Only candidate for `OfficialGameStatus.FINAL`. | Validated identity, scores, winner, overtime, classification, timestamps, and no material correction. | `open` |
| `postponed` | Candidate exceptional state only. | Replacement-ID, schedule, and continuity behavior. | `open`; manual review |
| `cancelled` | Candidate exceptional state only. | Exact terminal meaning and contract effect. | `open`; manual review |
| `delayed` | No automatic mapping. | Start-versus-in-progress delay behavior. | `open`; manual review |
| `time-tbd` | Ineligible for accepted schedule timing. | Later scheduling and identity behavior. | `open`; reject or manual review |
| `if-necessary` | Not accepted automatically. | Applicability to NBA V1 and transition behavior. | `open`; reject or manual review |
| `unnecessary` | Not an eligible played outcome. | Terminal and identity behavior. | `open`; manual review |

Finality is not established by a status label alone. All associated fields and semantic gates must
pass together.

## 23. Exceptional-state validation protocol

The frozen contracts distinguish `SUSPENDED`, `FORFEIT`, `ABANDONED`, `NO_CONTEST`, `CORRECTED`,
and `UNKNOWN`. The reviewed public game-status list does not establish exact Sportradar values or
payload behavior for all of them.

| Exceptional concept | Planned treatment | Current disposition |
| --- | --- | --- |
| Suspended | No automatic mapping or settlement without explicit evidence. | `open`; `ABNORMAL_OFFICIAL_STATUS` and manual review |
| Forfeit | Require official status, score, winner, and settlement implications. | `open`; manual review |
| Abandoned | Require official terminal meaning and contract treatment. | `open`; manual review |
| No contest | Require official terminal meaning and contract treatment. | `open`; manual review |
| Corrected | Preserve prior evidence; require correction identity, timestamp, fields, and materiality. | `open`; `MATERIAL_OFFICIAL_CORRECTION` and manual review |
| Unknown or future status | Fail closed; never infer a known status. | `open`; `ABNORMAL_OFFICIAL_STATUS` and manual review |

Unsupported spelling, casing, new values, missing status, or contradictory endpoint statuses fail
closed. No exceptional state may be converted automatically into a win, loss, void, cancellation,
or final settlement.

## 24. Score, winner, full-game, and overtime validation

A candidate normal final requires:

- The validated canonical game and official participants.
- A validated `closed` finality state.
- Home and away full-game scores from the same authoritative response context.
- Explicit evidence that final scores include every required overtime period.
- Non-negative integer scores and a unique higher-scoring team.
- A derived winner that is one of the two participants and agrees with official evidence.
- Continued Regular Season and non-Cup eligibility.
- Valid observation and receipt timestamps.
- No material correction.

Period totals, partial scores, `complete` records, ties, missing teams, swapped roles, contradictory
scores, overtime ambiguity, or later material correction block automatic resolution. Public score
field names do not satisfy these tests.

## 25. Daily Change Log and correction-detection protocol

Future evidence must test whether Daily Change Log supplies the required game identifier,
`last_modified`, update coverage, and historical availability for the assigned dates. A returned
change must be linked deterministically to an already selected Schedule and Summary game.

The six assigned log-day slots only test bounded availability, shape, identity association, and
timestamp evidence. They cannot prove exhaustive correction discovery. No additional Summary may
be requested for an unassigned changed game.

The review must determine whether Daily Change Log detects schedule, status, score, winner, and
participant corrections; whether changes can be missed; whether missed intervals can be
recovered; whether another licensed product is required; and how an append-only correction record
would identify material changes without overwriting earlier evidence.

## 26. Timestamp protocol

For every future attempted slot, confidential raw evidence must separately preserve, when present:

- Local first-receipt time in UTC.
- HTTP `Date`.
- `ETag`.
- `Last-Modified`.
- `x-generated-date`.
- `Cache-Control`, `Age`, and equivalent cache-age signals.
- Daily Change Log `last_modified`.
- Provider payload timestamps.
- Manifest slot and opaque raw-evidence reference.

No public field is designated as `observed_at`. Future evidence must establish the meaning,
timezone, precision, generation point, cache relationship, update order, correction order, and
scope of every candidate timestamp. Local receipt time cannot substitute for provider observation
time. An HTTP transport timestamp cannot be assumed to describe the payload's underlying event
observation.

Exact header and payload values are raw licensed evidence and must remain outside Git.

## 27. Replay, duplicate, ordering, and idempotency protocol

Future evidence must evaluate whether repeated retrieval would be byte-identical, semantically
identical, cached, corrected, or regenerated; whether identifiers remain stable; how duplicate
records are identified; and whether responses can arrive out of order.

The 24-slot manifest contains no repeated endpoint request for replay testing. Therefore byte and
semantic replay guarantees, repeat timing, and idempotency remain `open` after this manifest unless
HQ separately approves another bounded request plan.

The planned run must not retry, substitute, or repeat a slot. Duplicate content returned by
different assigned endpoints must be preserved and reconciled as evidence, not overwritten.

## 28. Historical coverage and consistency protocol

The six schedule slots must test the claimed availability of 2023, 2024, and 2025 REG and IST
records under the later approved entitlement. The review must record completeness, gaps, season
boundaries, status distribution, tournament coverage, identifier fields, participant fields,
scheduled-time precision, and cross-season semantic consistency.

Public historical documentation does not prove account access, complete seasons, identical field
semantics, corrections, or continuity. Missing seasons, partial results, unexplained gaps, field
drift, identifier reuse, or classification drift remain open or failed. No extrapolation to
unrequested seasons is permitted.

## 29. Retention and archival questions

Written evidence must answer:

- Which raw responses, headers, normalized records, identifiers, schedules, outcomes, and
  correction versions may be retained?
- For what purpose and duration?
- When does the retention clock begin and end?
- May point-in-time and correction history persist?
- Is archival permitted, and in what system and format?
- Are raw and derived records governed differently?
- What happens on purpose completion, revocation, entitlement loss, or contract termination?

No default or indefinite retention is permitted. Ambiguity blocks acquisition.

## 30. Backup and deletion questions

Written evidence and an approved storage design must determine whether any workstation backup,
snapshot, archive, encrypted copy, removable-media copy, or replicated cache is permitted. The
default is no backup.

Deletion rules must cover primary evidence, temporary files, editor recovery, indexes, swap,
caches, authorized archives, approved backups, and derived copies. The method, deadline,
verification, cryptographic-erasure requirements, exception handling, and safe deletion record
must be approved before acquisition.

Disappearance of a pathname is not proof of deletion. If timely selective deletion cannot be
verified for a backup, that backup must not be created.

## 31. Derived-data, display, and redistribution questions

Written evidence must distinguish rights for raw responses, normalized records, canonical and
provider identifiers, aggregate conclusions, model inputs, model outputs, correction history,
safe summaries, internal displays, external displays, attribution, support disclosure,
redistribution, schemas, and future fixtures.

Permission for internal access does not imply permission for persistence, model use, display,
support sharing, or redistribution. Derived does not automatically mean unlicensed. No raw or
mechanically transformed licensed material may enter Git, tests, documentation, or fixtures.

## 32. Post-termination questions

Written evidence must determine the effect of subscription expiry, product removal, credential
revocation, account closure, contract termination, and provider-requested deletion on:

- Raw responses and headers.
- Normalized events and outcomes.
- Canonical and provider identifiers.
- Correction and audit history.
- Derived data, model inputs, and model outputs.
- Backups and archives.
- Internal displays and safe summaries.
- Destruction certification and its deadline.

Access must stop immediately when authorization ends. Continued retention is prohibited unless
current written evidence explicitly permits it.

## 33. Quota and rate-limit evidence requirements

Future confidential commercial and technical evidence must establish:

- Exact account quota and quota window.
- Exact QPS and endpoint-specific limits.
- Shared-product or shared-account limits.
- Burst behavior.
- Relevant response-header meaning and confidentiality.
- Overage behavior and billing implications.
- Meaning of `429` and reset behavior.
- Any limit differences across Schedule, Summary, Change Log, seasons, or environments.

Public cache TTL guidance is not quota evidence. The 24-slot cap is a safety bound, not proof that
the account permits 24 requests.

## 34. Retry, outage, degradation, and recovery controls

Future evidence must resolve permitted and prohibited retries, timeout behavior, backoff, jitter,
outage signaling, service-status reporting, service level and exclusions, degraded or stale data,
recovery, historical backfill, and missed-correction recovery.

Planning controls are mandatory:

- Concurrency exactly one.
- Retry budget zero.
- No substitute or exploratory request.
- No interactive-console request.
- No SDK retry and no hidden HTTP-client retry.
- Every attempted request consumes its assigned slot regardless of response class.
- Authentication, authorization, redirect, rate-limit, server, malformed-response, workspace, or
  prerequisite failure stops every dependent slot.
- Outage or missing data is preserved as evidence and must not be silently filled by a price
  provider or another source role.

## 35. Exact finite 24-slot future request manifest

This section defines exactly 24 candidate slots. It is not authorized for execution during
Stage 6B.

### 35.1 Schedule slots

| Slot | Season year | Season type |
| --- | ---: | --- |
| `SCH-01` | 2023 | `REG` |
| `SCH-02` | 2023 | `IST` |
| `SCH-03` | 2024 | `REG` |
| `SCH-04` | 2024 | `IST` |
| `SCH-05` | 2025 | `REG` |
| `SCH-06` | 2025 | `IST` |

Each slot refers only to the Season Schedule candidate path, with `en`, `json`, and an unresolved
access level that may be supplied only after entitlement approval.

### 35.2 Deterministic pools

For each year, construct two pools only from that year's authorized Schedule evidence:

- **R pool:** distinct `closed` games in REG; `inseason_tournament=false`; absent from IST; all
  required game reference, provider GUID, home team, away team, and scheduled-time fields present.
- **C pool:** distinct `closed` games where `inseason_tournament=true` or the game appears in IST;
  all required game reference, provider GUID, home team, away team, and scheduled-time fields
  present.

Sort each pool by:

1. Scheduled UTC.
2. League reference.
3. Sportradar GUID.

Select the earliest and latest distinct game from each pool. If a pool has fewer than two
qualifying distinct games, its unused assigned slots remain unused. No replacement, nearest match,
fuzzy match, exploratory selection, or additional request is allowed.

### 35.3 Game Summary slots

| Slot | Deterministic selection |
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

Each used slot refers only to the Game Summary candidate path for the provider GUID selected by
the deterministic rule.

### 35.4 Daily Change Log slots

For each year, one assigned log-day path contains the scheduled instant of R-earliest and one
contains the scheduled instant of C-earliest. The log-day calculation must use the publicly
documented 05:00:00–04:59:59 UTC boundary.

| Slot | Deterministic selection |
| --- | --- |
| `DCL-19` | 2023 log day containing R-earliest scheduled instant |
| `DCL-20` | 2023 log day containing C-earliest scheduled instant |
| `DCL-21` | 2024 log day containing R-earliest scheduled instant |
| `DCL-22` | 2024 log day containing C-earliest scheduled instant |
| `DCL-23` | 2025 log day containing R-earliest scheduled instant |
| `DCL-24` | 2025 log day containing C-earliest scheduled instant |

Missing source selections or duplicate derived paths leave the assigned slot unused. No substitute
date is allowed.

### 35.5 Hard manifest bounds

- Six Schedule requests.
- At most twelve Game Summary requests.
- At most six Daily Change Log requests.
- Maximum total: 24 requests.
- Concurrency: one.
- Retry budget: zero.
- Unused or failed slots cannot be replaced.

This manifest is not authorized for execution during Stage 6B. It must not be used to create or
test a credential, account, client, SDK, console request, or provider call.

## 36. Serial execution ledger and stop conditions

A later authorized run must prepare a confidential serial ledger before the first request. For
each slot it must record the slot identifier, prerequisite slots, approved endpoint class,
non-secret parameter fingerprint, authorization decision, start and completion time, response
class, raw-evidence reference, redaction status, and whether dependent slots may proceed.

Credentials, secret-bearing request information, exact licensed values, confidential quota
values, raw headers, payload fragments, account identifiers, and confidential paths must not enter
a committed ledger or terminal capture.

Execution stops on scope mismatch, missing prerequisite, unexpected request, redirect outside the
approved boundary, authentication or authorization failure, `429`, server error, timeout,
malformed evidence, unapproved retry, secret disclosure, logging failure, workspace-control
failure, quota ambiguity, retention ambiguity, or incident. A failed request consumes its slot.

## 37. Raw-response handling and deletion requirements

No raw response may be requested until written rights and workspace controls satisfy the general
policy. Later authorized raw responses and headers must be encrypted at rest, need-to-know,
restrictively permissioned, excluded from Git and CI, and retained only for the approved minimum
duration.

Raw evidence must not appear in documentation, issues, pull requests, tests, fixtures, logs,
tracebacks, terminal captures, chat, screenshots, screen sharing, caches, artifacts, indexes,
cloud synchronization, unauthorized backups, symlinks, archives, or copies.

At the required time, primary, temporary, cached, indexed, archived, and authorized backup copies
must receive verified deletion or approved cryptographic erasure. Only a sanitized deletion record
may be proposed for Git.

## 38. Safe evidence-summary requirements

Any future committed Sportradar finding must use the Stage 6A safe-summary fields only: opaque
evidence ID, provider role, non-confidential product and version, evidence category, review date,
reviewer, gate evaluated, narrow fact confirmed, narrow fact not confirmed, disposition,
expiration or revalidation date, opaque local confidential-evidence reference, and
redaction-review status.

A summary must exclude credentials, authorization values, signed URLs, accounts, contract
numbers, pricing, personal contacts, confidential filenames or paths, copied commercial terms,
raw payload fragments, exact licensed values, screenshots, quota values, and proprietary schemas
without confirmed disclosure rights.

A safe summary is not a substitute for required confidential local evidence. Each fact must be
atomic and no broader than its evidence.

## 39. Dispositions and expired-evidence compatibility

- **`passed`:** current authorized evidence completely satisfies only the named gate.
- **`failed`:** evidence contradicts or cannot satisfy the named gate.
- **`open`:** evidence is missing, ambiguous, incomplete, unauthorized, or otherwise unresolved.
- **`expired`:** formerly sufficient evidence exceeded its revalidation date or lost currency and
  therefore fails closed.
- **`not applicable`:** the gate is demonstrably irrelevant, with a recorded narrow rationale.

The Stage 6A committed safe-summary schema directly permits `passed`, `failed`, `open`, and
`not applicable`. It separately records an expiration or revalidation date and does not directly
permit `expired`.

Until the general policy is separately changed, expired evidence must fail closed and be
represented in a committed summary as `open`, with the narrow fact that the prior evidence
expired. This plan does not edit or reinterpret the allowed general-policy schema.

## 40. Entry checklist

Active preflight must not begin until every item is evidenced and separately approved:

- [ ] HQ authorization names Sportradar, the authoritative role, the objective, and allowed acts.
- [ ] The authorized person, reviewer, AX16 workstation, and time window are current.
- [ ] The exact account, NBA API v8 product, subscription, entitlement, access level, environment,
      and three endpoint classes are approved.
- [ ] All permitted-use, storage, retention, backup, deletion, derived-data, display,
      redistribution, schema, environment, and post-termination rights are evidenced in writing.
- [ ] The exact 24-slot manifest and maximum request count are approved.
- [ ] The managed secret store contains only the approved least-privilege credential.
- [ ] Credential ownership, rotation, revocation, injection, redaction, and incident response are
      ready.
- [ ] The confidential workspace satisfies encryption, permissions, synchronization, backup,
      retention, deletion, telemetry, and escape controls.
- [ ] Exact quota, rate-limit, retry, timeout, outage, and recovery evidence is reviewed.
- [ ] The serial ledger, raw-evidence handling, summary redaction, deletion, and incident plans are
      approved.
- [ ] No dependency, SDK, client, module, fixture, adapter, or runtime change is required to run
      the separately authorized diagnostic mechanism.

An unchecked, ambiguous, conflicting, or expired item blocks entry. Stage 6B satisfies none of
these provider-specific entry items merely by listing them.

## 41. Exit checklist

Before a future active preflight can close:

- [ ] Every attempted and unused manifest slot is accounted for.
- [ ] No unassigned, substitute, repeated, retried, console, SDK, or hidden-client request occurred.
- [ ] Each evaluated gate has an atomic disposition and narrow facts confirmed and not confirmed.
- [ ] All proposed summaries passed confidentiality and redaction review.
- [ ] Every evidence item has an expiration or revalidation date.
- [ ] Identity, classification, status, finality, score, overtime, timestamp, correction, quota,
      rights, and security failures remain explicit.
- [ ] Raw evidence received approved retention or verified deletion.
- [ ] Temporary, cached, indexed, archived, derived, and backup copies are addressed.
- [ ] The credential is absent from the workstation context and rotated or revoked when required.
- [ ] Incidents and exceptions are safely resolved or remain blocking.
- [ ] The conclusion states that preflight evidence does not authorize implementation.
- [ ] Separate adapter authorization remains required.

A failed or open preflight is a valid fail-closed exit. Exit does not imply that Sportradar passed.

## 42. Gate matrix

| Gate | Evidence required | Current status |
| --- | --- | --- |
| Stage 6B planning structure | Approved ADR and normative provider plan | May be established by Stage 6B documentation; not a provider fact |
| Account and product entitlement | Current confidential commercial evidence | `open`; blocks active preflight |
| Permitted ALARIUM use | Written internal, betting-related, and paper-use permission | `open`; blocks active preflight |
| Credential and secret store | Issued least-privilege credential and exercised controls | `open`; no credential exists |
| Confidential workspace | Verified encryption, permissions, retention, backup, and deletion controls | `open`; not exercised |
| Endpoint availability and payload | Authorized responses for assigned slots | `open`; no response exists |
| Canonical game identity | Written meaning and passing deterministic identity tests | `open`; blocks adapter |
| Team identity | Stable official team references and cross-endpoint consistency | `open`; blocks adapter |
| Regular Season classification | Passing REG/non-IST/false-indicator evidence | `open`; blocks adapter |
| NBA Cup exclusion | Passing tournament indicator, IST, and championship evidence | `open`; blocks adapter |
| Status and finality | Exact lifecycle and accepted `closed` mapping | `open`; blocks adapter |
| Score, winner, and overtime | Official full-game outcome after all required overtime | `open`; blocks adapter |
| Exceptional states | Exact provider representation and manual-review policy | `open`; blocks adapter |
| Timestamps | Proven source observation and correction timestamps | `open`; no `observed_at` selected |
| Correction discovery | Proven Change Log or other authorized mechanism | `open`; blocks adapter |
| Replay and idempotency | Approved repeated-request evidence | `open`; not covered by manifest |
| Historical coverage | Complete and consistent 2023–2025 REG/IST evidence | `open`; blocks adapter |
| Quota and rate limits | Account-specific limits and response behavior | `open`; blocks execution |
| Retry and outage | Contracted and observed failure/recovery behavior | `open`; planning remains zero retry |
| Retention, archival, backup, and deletion | Written rights and approved lifecycle | `open`; blocks acquisition |
| Derived data, display, and redistribution | Written rights and restrictions | `open`; blocks acquisition and use |
| Post-termination handling | Written access, retention, deletion, and certification duties | `open`; blocks acquisition |
| Provider-specific threat and dependency review | Approved adapter-phase review | `open`; no dependency introduced |
| Adapter implementation | Separate HQ scope and changed-path authorization | `open`; implementation prohibited |

No provider-specific gate in this matrix passes during Stage 6B.

## 43. Adapter-implementation boundary

Provider preflight may evaluate separately authorized evidence against these gates. It does not
authorize an SDK, HTTP client, parser, dependency, provider module, fixture, contract change,
persistence, database change, event matching, reconciliation, poller, scheduler, ingestion,
strategy, model training, paper-order expansion, production behavior, real-money behavior, or live
execution.

Adapter implementation requires later, separate HQ authorization, an explicit changed-path
allowlist, provider-specific threat and dependency review, normalization and rejection design,
fixture and disclosure decision, validation plan, and commit sequence. Technical feasibility or a
passed individual gate cannot make the provider adapter-ready.

## 44. Explicit exclusions

Stage 6B does not create, access, perform, validate, implement, or authorize:

- Provider contact, account activation, trial, terms acceptance, subscription, entitlement,
  access level, credential, or secret-store entry.
- Authentication, an API request, interactive console, licensed documentation, schema download,
  sample, raw response, confidential commercial evidence, or populated confidential workspace.
- Endpoint availability, payload validity, field presence, canonical identity, team identity,
  Regular Season or NBA Cup classification, status, finality, score, winner, overtime, timestamp,
  correction, replay, quota, outage, or rights compatibility.
- A fixture, SDK, HTTP client, parser, dependency, provider module, adapter, poller, scheduler,
  persistence path, database object, or runtime path.
- Event matching, price-source planning or implementation, sportsbook reconciliation,
  de-vigging, modeling, strategy work, paper-order generation, real-money behavior, or live
  execution.
- Any request assigned to sections 13 or 35.

## 45. Current non-authorization conclusion

Planning controls may be documented as established by Stage 6B. No provider-specific factual,
commercial, entitlement, licensed, semantic, payload, rights, quota, correction, identity,
classification, timestamp, or adapter gate passes.

Sportradar remains a conditional source-role candidate. Sportradar remains unauthorized.
Sportradar has not entered or passed active preflight. Every commercial and licensed gate remains
open. The 24-slot future manifest is not authorized for execution. Adapter implementation requires
later, separate HQ authorization.

No account, subscription, trial, terms acceptance, entitlement, credential, request, response,
fixture, confidential evidence, SDK, client, parser, dependency, provider module, source-contract
change, semantic change, persistence change, database change, event matching, adapter,
price-provider work, or live behavior exists as a result of Stage 6B planning.
