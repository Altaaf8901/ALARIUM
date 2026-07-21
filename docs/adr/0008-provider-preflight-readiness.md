# ADR-0008: Establish provider-preflight readiness

- **Status:** Accepted
- **Date:** 2026-07-20

## 1. Context

ADR-0007 conditionally selected provider roles for a later licensed preflight, but it left every
provider-specific commercial, credential, payload, semantic, retention, security, and
implementation gate open. Before any authorized person evaluates confidential commercial
evidence or licensed technical evidence, ALARIUM needs one fail-closed operating procedure for
protecting those materials and recording only safe conclusions in Git.

The repository already prohibits committed secrets, requires least-privilege credentials in a
managed secret store, scans Git history for secrets, audits dependencies, distrusts external
data, and keeps checked-in execution defaults paper-only. Those controls do not by themselves
authorize a provider account, credential, request, response, retention period, backup, fixture,
dependency, or adapter.

This decision accepts only the general procedure defined by the
[provider-preflight policy](../sources/provider_preflight_policy.md). It does not mean that any
provider has entered or passed preflight. Ambiguous, missing, expired, or conflicting evidence
remains a blocker.

## 2. Decision

Adopt a provider-preflight operating procedure with these boundaries:

- Credentials must be stored in an approved managed secret store outside Git and scoped by least
  privilege to the required provider, product, operation, and environment.
- Credential injection may be ephemeral only after separate provider-specific authorization.
- Credential ownership, rotation, revocation, redaction, and incident response must be defined
  before use.
- `run/provider_preflight/` is the ignored local workspace designated for future confidential
  evidence, subject to the controls in this decision and the provider-preflight policy.
- Confidential commercial documents must remain outside Git and be available only to authorized
  people with a need to know.
- Raw licensed-response acquisition requires separate authorization and confirmed rights covering
  the request, internal use, storage, retention, backup, deletion, derived data, disclosure, and
  post-termination handling.
- Authorized raw responses must receive approved access, encryption, retention, backup, deletion,
  and disclosure controls before acquisition.
- Only narrowly stated, redaction-reviewed evidence summaries may be committed.
- Provider-specific fixtures may be considered only after licensing confirmation and separate
  adapter approval. They must be hand-authored under the synthetic-fixture policy.
- Provider-specific preflight may evaluate evidence, but it does not authorize adapter
  implementation.

All preflight gates fail closed. Silence, marketing language, technical possibility, commercial
access, or an incomplete sample cannot substitute for the evidence required by the NBA V1 source
audit.

## 3. Provider-preflight threat-model summary

Protected assets include credentials and tokens, account and entitlement information,
confidential commercial documents, pricing and retention terms, licensed schemas, raw responses,
provider-specific identifiers, quota and usage information, provider correspondence, evidence
maps, and deletion records.

Material threats include accidental Git or Git-history disclosure; disclosure through issues,
pull requests, documents, chat, logs, tests, tracebacks, terminal captures, screenshots, screen
sharing, shell history, clipboards, or editor recovery files; local multi-user access; malware or
dependency exfiltration; unencrypted storage or removable media; automatic cloud synchronization;
unauthorized backups; CI caches and artifacts; stale or overprivileged credentials; lost or
compromised workstations; symlink, archive, and copy escape; unauthorized requests; over-retention;
continued access after revocation or termination; and fixture leakage.

Required controls include fail-closed decisions, least privilege, managed secret storage, an
approved encrypted workspace, need-to-know access, provider-specific retention approval before
acquisition, no default raw-data backup, deletion verification, redacted summaries, repository and
history secret scanning, and immediate containment and revocation upon suspected exposure. A
separate adapter threat model remains mandatory before implementation.

## 4. Credential boundary

The managed secret store is the credential source of truth. Credentials must not be stored in
source files, `.env`, command-line arguments, shell history, evidence records, screenshots, logs,
tests, terminal captures, raw-response files, or committed documentation.

Each future credential must have an authorized owner, the minimum provider/product/environment
scope, a rotation procedure, a revocation procedure, and a response plan for suspected exposure.
Injection must be temporary and must not persist beyond the authorized operation. Suspected
exposure requires immediate containment and revocation; investigation does not justify leaving a
possibly compromised credential active.

Stage 6A creates, stores, injects, or tests no credential and creates no secret-store entry.

## 5. Confidential-evidence workspace

The existing `.gitignore` rule for `run/` ignores
`run/provider_preflight/`. That path is designated as a possible local confidential-evidence
workspace for a later separately authorized preflight.

Ignored does not mean encrypted. Ignored does not mean access controlled. Ignored does not
establish licensed retention or backup rights. Encrypted does not mean licensed. The workspace is
not the credential source of truth and must never become a permanent secret store.

Before future evidence is placed there, the authorized person must confirm restrictive
permissions, encryption at rest, need-to-know access, cloud-synchronization exclusion, backup
policy, retention duration, deletion method, symlink/archive/copy escape controls, and the
provider-specific right to store the material. If any control or right is absent, acquisition must
not occur.

## 6. Confidential commercial-document handling

Order forms, licenses, contracts, confidential terms, pricing, entitlement records, support
correspondence, and similar commercial documents must remain outside Git. Access must be limited
to authorized people with a need to know.

Committed records must not reproduce confidential clauses or disclose confidential filenames,
pricing, contract numbers, personal contacts, account identity, copied terms, or other restricted
commercial information. Only a narrowly stated fact needed to evaluate a gate may enter a safe
evidence summary after redaction review.

## 7. Raw licensed-response lifecycle

No raw response may be requested or acquired until a separate authorization confirms the account
and product, request scope, credential design, disclosure limits, internal analytical rights, raw
storage rights, retention duration, archival and backup rights, deletion obligations, derived-data
rights, post-termination handling, and secure-workspace readiness.

If later authorized, raw responses must be encrypted at rest, restricted to people with a need to
know, protected by restrictive permissions, excluded from Git and CI, and kept out of issues,
pull requests, documentation, tests, logs, chat, terminal captures, and screenshots. Raw responses
must have an approved retention duration before acquisition, no default backup, and verified
deletion or cryptographic erasure where applicable. Deletion records must be safe summaries that
contain no confidential content.

Stage 6A acquires no raw response and decides no provider-specific storage or retention right.

## 8. Safe evidence summaries

A future committed evidence summary may contain only the fields defined by the provider-preflight
policy: an opaque evidence ID and confidential-evidence reference, provider role,
non-confidential product/version, evidence category, review metadata, the gate evaluated, narrow
facts confirmed and not confirmed, disposition, revalidation date, and redaction-review status.

It must exclude credentials, authorization headers, signed URLs, account identifiers, contract
numbers, confidential pricing, personal contacts, confidential filenames, copied commercial
terms, raw payload fragments, exact licensed sample values, screenshots, and proprietary schemas
without confirmed disclosure rights.

Stage 6A defines the format but creates no populated provider evidence record.

## 9. Synthetic fixtures

Future fixtures require separate approval. They must be hand-authored, minimal, clearly marked
synthetic, provider-neutral by default, based on the frozen provider-neutral contracts and NBA
semantics, based only on disclosure-permitted public information, populated exclusively with
fictional identifiers and values, and reviewed for accidental resemblance to licensed evidence.

A fixture must not be copied, sampled, anonymized, transformed, truncated, hashed, mechanically
generated, or otherwise derived from a licensed response. Raw licensed responses may not be
mechanically transformed into committed fixtures. Provider-specific fixtures require later
licensing confirmation and separate adapter approval.

Stage 6A creates no fixture.

## 10. Provider-preflight versus adapter-implementation boundary

Provider-specific preflight may later inspect authorized commercial and technical evidence to
evaluate the existing gates. It may record safe findings without changing the provider-neutral
contracts or frozen market semantics.

Preflight does not authorize an SDK, HTTP client, provider module, dependency, fixture, contract
change, persistence, adapter, poller, scheduler, production ingestion, model training, or live
execution. Technical feasibility does not authorize implementation. Commercial access does not
prove semantic compatibility. Adapter work requires a separate approved scope, threat and
dependency review, changed-path allowlist, and implementation checkpoint.

## 11. Procedure-readiness controls closed

This decision closes only the general design of:

- Managed credential storage, least-privilege scoping, ephemeral injection, rotation, revocation,
  redaction, and incident response.
- Confidential local evidence handling and commercial-document separation from Git.
- Raw-response authorization, access, encryption, retention-decision, backup, deletion, and
  disclosure procedures.
- Safe committed evidence summaries.
- Hand-authored synthetic-fixture construction and review.
- The provider-preflight threat model and its boundary from adapter implementation.

Closing a procedure-readiness control records that a rule exists. It does not record that the rule
has been exercised for a provider or that its provider-specific prerequisites have passed.

## 12. Provider-specific controls remaining open

For The Odds API, SportsDataIO, and Sportradar, every provider-specific gate remains open,
including:

- Account activation, subscription, trial access, product entitlement, and credential issuance.
- Exact endpoint, parameter, authentication, request, payload, and schema evidence.
- Source timestamp, receipt timestamp, precision, timezone, and correction semantics.
- Historical coverage, cadence, gaps, replay, and idempotency.
- Canonical NBA identity, team identity, and deterministic provider-alias mapping.
- NBA Regular Season classification and NBA Cup exclusion.
- Full-game, overtime, outcome-set, exceptional-status, and settlement-rule compatibility.
- Sportsbook identity, cross-provider aliases, and duplicate-underlying-source handling.
- Rate limits, quota behavior, retries, backoff, and outage handling.
- Internal-use, storage, retention, archival, backup, derived-data, deletion, display,
  redistribution, and post-termination rights.
- Provider-specific raw-response handling, fixture rights, authentication, network, parsing,
  logging, dependency, supply-chain, and adapter threat review.
- Separate adapter implementation authorization.

No selected provider has passed preflight or become adapter-ready.

## 13. Consequences

Future provider preflight has a consistent, auditable, fail-closed procedure. Confidential evidence
remains outside Git, while safe summaries can record narrow decisions without disclosing the
underlying material. The procedure adds review and deletion obligations before evidence may be
acquired.

The provider-neutral contracts, NBA moneyline semantics, source-role selections, event
eligibility, contract equivalence, timestamps, settlement behavior, rejection categories,
persistence, paper runtime, and live-execution boundary remain unchanged.

## 14. Explicit exclusions

This decision does not add, perform, establish, validate, or authorize:

- Account activation, subscription, trial, entitlement, or credential creation.
- Provider access, authentication, API requests, scraping, or sample acquisition.
- Licensed compatibility, endpoint availability, payload validity, or schema validity.
- Canonical identity, team mapping, sportsbook mapping, or timestamp validity.
- NBA Regular Season classification, NBA Cup exclusion, full-game scope, or overtime compatibility.
- Storage, retention, archival, backup, derived-data, redistribution, display, deletion, or
  post-termination rights for any provider.
- A populated provider evidence record or confidential-evidence workspace content.
- A provider-specific or provider-neutral fixture.
- An SDK, HTTP client, provider module, dependency, adapter, poller, or ingestion path.
- A source-contract, semantic, persistence, database, test-infrastructure, or runtime change.
- Adapter readiness, production readiness, real-money behavior, or live readiness.
