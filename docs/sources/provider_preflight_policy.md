# Provider-preflight policy

- **Status:** Accepted
- **Date:** 2026-07-20
- **Decision record:**
  [ADR-0008](../adr/0008-provider-preflight-readiness.md)
- **Provider gate record:**
  [NBA V1 source-role audit](nba_v1_source_audit.md)

## 1. Purpose and scope

This policy defines the mandatory operating procedure for a future, separately authorized review
of confidential commercial evidence and licensed technical evidence for ALARIUM's conditionally
selected provider roles.

It establishes procedure readiness only. It does not authorize or establish an account,
subscription, entitlement, credential, provider request, sample, provider compatibility, fixture,
dependency, adapter, ingestion path, or live behavior. Each provider-specific fact remains open
until authorized evidence is reviewed and safely recorded against the NBA V1 source audit.

## 2. Normative language

The terms **must**, **must not**, **required**, **prohibited**, and **may only** are binding.

Every gate fails closed. Missing, ambiguous, conflicting, expired, incompletely redacted, or
insufficiently authorized evidence must be recorded as open or failed and must block the affected
operation. An assumption, marketing statement, undocumented behavior, technical possibility, or
commercial relationship must not be promoted into evidence.

Encrypted does not mean licensed. Commercial access does not prove semantic compatibility.
Technical feasibility does not authorize implementation.

## 3. Evidence classifications

Every item considered during provider preflight must be assigned exactly one primary
classification before it is handled:

1. **Official public evidence** is official provider information intentionally available to the
   public and permitted for the proposed citation or summary. It may support only the narrow public
   fact it actually states. It cannot establish account entitlement or licensed payload behavior.
2. **Confidential commercial evidence** includes non-public contracts, order forms, pricing,
   entitlements, retention terms, support correspondence, and written permissions. It must remain
   outside Git and under need-to-know access.
3. **Raw licensed technical evidence** includes authorized responses, payloads, licensed schemas,
   headers, quota information, and exact provider-specific sample values. It must remain outside
   Git and follow the full raw-response lifecycle in this policy.
4. **Sanitized evidence summaries** are narrowly stated, redaction-reviewed records containing
   only the fields allowed by section 19. They are the only provider-preflight findings that may be
   proposed for Git.
5. **Credential and security material** includes credentials, tokens, signing material,
   authorization headers, signed URLs, secret-store metadata, security procedures whose disclosure
   would weaken a control, and incident details. It must not enter Git or an evidence summary.
6. **Hand-authored synthetic fixtures** are fictional records created independently of licensed
   evidence under section 20. They are not raw or transformed evidence and require separate later
   approval before creation or commit.

Misclassification must be treated as a potential disclosure incident until reviewed.

## 4. Protected assets

Protected assets include:

- Credentials, tokens, signing material, authorization headers, and signed URLs.
- Account identity, account identifiers, subscription and entitlement data.
- Commercial documents, contract numbers, pricing, retention terms, and termination terms.
- Personal contacts and provider support correspondence.
- Licensed schemas, field dictionaries not approved for disclosure, and raw responses.
- Exact licensed sample values, provider-specific identifiers, quotas, and usage information.
- Local evidence maps, confidential-evidence references, retention decisions, and deletion records.
- Security-control details whose disclosure would materially weaken protection.
- Future provider-specific fixtures and their review provenance.

Protection applies to complete assets and to fragments, metadata, filenames, screenshots,
derivatives, or combinations that could reconstruct or identify them.

## 5. Trust boundaries

Provider preflight recognizes these distinct trust boundaries:

- **Git and repository boundary:** treated as durable and potentially broadly visible. Confidential
  evidence and credentials must never cross into it, including history.
- **Managed secret-store boundary:** the sole source of truth for future credentials. Access must
  be limited, auditable, and separately authorized.
- **Authorized workstation boundary:** the approved local machine and encrypted storage used by an
  authorized person. The repository checkout alone does not make storage confidential.
- **Confidential-evidence workspace boundary:** the future `run/provider_preflight/` workspace,
  after its permissions, encryption, synchronization, backup, retention, and deletion controls
  have been approved.
- **Provider boundary:** the authorized provider service and only the request scope approved for a
  specific preflight.
- **Communication boundary:** issues, pull requests, chat, email, screen sharing, terminals,
  ticketing, and documentation are prohibited disclosure surfaces unless specifically approved for
  a sanitized summary.
- **CI and automation boundary:** CI runners, caches, artifacts, bots, and automated analysis must
  not receive credentials, commercial documents, or raw licensed responses during preflight.

Material must not cross a boundary merely because a tool makes the transfer convenient.

## 6. Authorized workstation and authorized-person boundary

Provider-specific preflight may occur only on an HQ-approved workstation operated by an explicitly
authorized person. Authorization must identify the provider role, objective, reviewer, and time
window. Workstation approval does not grant provider entitlement, and provider entitlement does
not approve the workstation.

Before confidential evidence is handled, the authorized person must confirm:

- Full-disk or approved container encryption is active.
- The operating-system account is individual and protected against unauthorized local access.
- Permissions enforce need-to-know access.
- Automatic cloud synchronization is disabled for the workspace.
- Unauthorized backup and removable-media copying are prevented.
- Screen sharing, recording, clipboard synchronization, editor recovery, and shell-history risks
  are controlled.
- The workstation is supported, patched, and not suspected of compromise.

If the person, workstation, purpose, or authorization window does not match, preflight must not
begin.

## 7. Credential storage outside Git

Every future provider credential must be stored in an HQ-approved managed secret store outside Git
and outside raw evidence files. The secret store is the credential source of truth.

Credentials must be least privilege and scoped to the approved provider, product, environment,
operations, and authorization period. Shared, production, live-execution, broadly privileged, or
unrelated credentials are prohibited.

Credentials must not appear in:

- Source or configuration files.
- `.env` or any other local plaintext environment file.
- Command-line arguments or process listings.
- Shell history.
- Evidence records or deletion records.
- Commercial-document notes.
- Screenshots, screen sharing, logs, tests, tracebacks, or terminal captures.
- Issues, pull requests, documentation, chat, CI, caches, or artifacts.

Stage 6A creates or tests no credential and creates no secret-store entry.

## 8. Credential injection and ephemeral use

Credential injection may occur only after separate provider-specific authorization and only for
the approved operation. The credential must be retrieved from the managed secret store through an
approved mechanism that does not disclose it in command history, process arguments, logs, screen
output, or files.

Injection must be ephemeral. The credential must be removed from the process and workstation
context when the authorized operation ends. It must not be copied into
`run/provider_preflight/`, retained in an environment file, embedded in a request record, or reused
for a different product, environment, or purpose.

Before injection, the authorized person must confirm logging and error handling redact credentials,
authorization headers, signed URLs, and other secret-bearing material. If redaction cannot be
confirmed, the request must not be made.

## 9. Rotation, revocation, redaction, and incident response

Each future credential must have a named owner responsible for issuance, scope review, rotation,
revocation, and incident response. Rotation and revocation procedures must be documented and
tested through an approved non-disclosing process before reliance on the credential.

Redaction must cover normal logs, debug logs, errors, tracebacks, HTTP diagnostics, request
metadata, support bundles, terminal output, and screenshots. Redaction must be verified before a
provider request, not assumed afterward.

A suspected exposure requires immediate containment and credential revocation. Investigation,
uncertainty, inconvenience, or lack of confirmed misuse must not delay revocation. The incident
owner must then assess affected systems and disclosure surfaces, notify HQ through an approved
private channel, and record only non-confidential incident metadata where authorized.

## 10. `run/provider_preflight/` confidential workspace

The repository's existing `run/` ignore rule covers `run/provider_preflight/`. The path is
designated as a local confidential workspace for a future separately authorized preflight; Stage
6A does not populate it.

The following limitations are mandatory:

- Ignored does not mean encrypted.
- Ignored does not mean access controlled.
- Ignored does not establish licensed storage, retention, archival, or backup rights.
- Encrypted does not mean licensed.
- The path is not a permanent credential store and must not be the credential source of truth.
- Automatic cloud synchronization is prohibited.
- Unauthorized backup, archival, removable-media copying, and shared indexing are prohibited.

Before future confidential evidence is placed there, restrictive permissions, approved encryption
at rest, need-to-know access, provider-specific storage and retention rights, backup disposition,
deletion method, and symlink/archive/copy escape protections must be verified. The authorized
person must also ensure editors, search indexes, previewers, crash reporters, and recovery tools do
not create uncontrolled copies.

If these conditions cannot be established, evidence must not be acquired or placed in the
workspace.

## 11. Confidential commercial-document handling

Confidential contracts, order forms, pricing, entitlement records, provider correspondence, and
written permissions must remain outside Git. They must be stored only in an approved location and
available only to authorized people with a need to know.

No committed record may contain:

- Confidential clauses or copied commercial terms.
- Confidential filenames or storage paths.
- Pricing or negotiated limits.
- Contract or order-form numbers.
- Personal contacts or support identities.
- Account identity or account identifiers.
- Screenshots or document fragments.

Only a narrowly stated fact necessary to evaluate a defined gate may enter a sanitized evidence
summary. The statement must be reviewed for confidentiality, inference risk, and redaction before
it is proposed for Git. A summary must not be drafted by copying and then deleting portions of a
confidential clause.

## 12. Raw-response authorization prerequisites

Before any raw licensed response is requested or acquired, all of these prerequisites must be
confirmed for the specific provider:

- Explicit HQ authorization for the preflight operation.
- An authorized account and the required product entitlement.
- A narrowly approved endpoint, parameter, market, time range, and request scope.
- An approved credential design and managed secret-store entry.
- Known disclosure and redistribution restrictions.
- Written authorization for the proposed internal analytical use.
- Written rights for raw-response storage.
- An approved retention duration.
- Explicit archival and backup rights or a documented prohibition.
- Defined deletion obligations and permitted deletion method.
- Confirmed derived-data rights.
- Defined post-termination handling.
- A ready confidential workspace satisfying section 10.
- Verified logging, redaction, rate-limit, and incident-response controls.

Every prerequisite requires evidence; listing it does not satisfy it. If one is missing or
ambiguous, no request may be made. Stage 6A acquires no raw response.

## 13. Raw-response access controls

Later authorized raw responses must be accessible only to the named authorized people with a need
to know. Access must use individual operating-system identities and restrictive file permissions;
shared accounts and world/group-readable defaults are prohibited.

Raw responses must not be ingested by CI or copied to CI runners, caches, artifacts, automated
review services, shared notebooks, shared search indexes, or unapproved analysis tools. Tools used
to view or analyze a response must be approved for confidential material and must not transmit
content or telemetry externally.

Access must end when the authorized purpose, person, entitlement, or retention period ends. Loss
of authorization requires immediate access removal even if deletion occurs later under an approved
schedule.

## 14. Encryption at rest

Raw licensed responses and confidential commercial evidence must be encrypted at rest using an
HQ-approved full-volume or encrypted-container control before acquisition. Merely residing under
an ignored path, user home directory, encrypted transport, or password-protected application is
insufficient.

Encryption keys must be protected separately from the evidence, limited to authorized people, and
revocable where the platform permits. Temporary files, swap, editor recovery, indexes, archives,
and deletion staging areas must receive equivalent protection or be disabled.

Encryption protects confidentiality; it does not create storage, retention, backup, derived-data,
or post-termination rights.

## 15. Retention

A provider-specific retention duration must be approved before acquisition. The approval must
identify what may be retained, the purpose, start and end conditions, correction or replay copies,
derived records, and the governing commercial evidence.

No default or indefinite retention is permitted. Uncertainty about the permitted duration means
the response must not be acquired. The shortest duration sufficient for the authorized review must
be used.

At expiration, termination, revocation, completion of purpose, or withdrawal of authorization,
access must cease and the material must be deleted unless current written evidence explicitly
authorizes continued retention.

## 16. Backup restrictions

Raw responses and confidential commercial evidence must not be backed up by default. Automatic
cloud synchronization, workstation backup, repository backup, snapshots, archival services,
removable media, and replicated caches are prohibited unless the provider-specific rights and HQ
authorization explicitly cover that exact copy and its controls.

An authorized backup must have protection, access, retention, deletion, revocation, and
post-termination controls at least equivalent to the primary copy. If selective and timely
deletion cannot be verified, the backup must not be created.

## 17. Deletion and cryptographic erasure

Deletion requirements and the approved method must be defined before acquisition. At the required
time, all authorized primary copies, temporary files, archives, indexes, editor recovery files,
and approved backups must be deleted and the deletion verified.

Cryptographic erasure must be used where required or where physical deletion cannot be reliably
verified, provided key destruction is sufficient for the approved storage design. Deletion must
not be claimed merely because a pathname disappeared or an application hid the file.

A safe deletion record may contain an opaque evidence ID, deletion date, authorized reviewer,
approved deletion method category, scope, verification status, and any non-confidential open
exception. It must not contain confidential filenames, paths, payload content, credentials,
provider sample values, or copied commercial terms.

## 18. Prohibited disclosure surfaces

Credentials, confidential commercial evidence, and raw licensed technical evidence must not be
disclosed through:

- Git working files, staging, commits, branches, tags, reflogs, or history.
- Issues, pull requests, code-review comments, or repository-hosting attachments.
- Documentation, ADRs, roadmaps, wikis, or release notes except approved sanitized summaries.
- Chat, email, ticketing, or support systems not specifically approved for the material.
- Application logs, debug logs, tests, snapshots, fixtures, tracebacks, or failure output.
- Terminal captures, command transcripts, shell history, process arguments, or scrollback shared
  outside the authorized boundary.
- Screenshots, screen recordings, screen sharing, presentation material, or copied images.
- Clipboards, clipboard synchronization, editor recovery files, swap, indexes, previews, or crash
  reports.
- CI runners, caches, artifacts, bots, telemetry, or external analysis services.
- Automatic cloud synchronization, unauthorized backups, removable media, symlinks, archives, or
  copied working directories.

Before sharing any result, the authorized person must create a separate sanitized summary and
complete redaction review.

## 19. Safe evidence-summary format

A committed sanitized evidence record may contain only these fields:

- **Opaque evidence ID**
- **Provider role**
- **Non-confidential product/version**
- **Evidence category**
- **Review date**
- **Reviewer**
- **Gate evaluated**
- **Narrowly stated fact confirmed**
- **Narrowly stated fact not confirmed**
- **Disposition:** `passed`, `failed`, `open`, or `not applicable`
- **Expiration or revalidation date**
- **Opaque local confidential-evidence reference**
- **Redaction-review status**

The record must not contain:

- Credentials, tokens, signing material, or authorization headers.
- Signed URLs or secret-bearing request information.
- Account identifiers or account identity.
- Contract or order-form numbers.
- Confidential pricing or negotiated limits.
- Personal contacts or provider support identities.
- Confidential filenames, paths, or document titles.
- Copied or closely paraphrased commercial terms.
- Raw payload fragments or exact licensed sample values.
- Screenshots or screen captures.
- Proprietary schemas without confirmed disclosure rights.

Facts must be atomic and no broader than the reviewed evidence. A `passed` disposition applies
only to the named gate and does not imply provider, preflight, or adapter approval. Stage 6A
defines this format but creates no populated provider evidence record.

## 20. Hand-authored synthetic-fixture policy

Any future fixture must be:

- Separately approved before creation.
- Hand-authored rather than mechanically generated from evidence.
- Minimal for the approved test purpose.
- Clearly marked synthetic.
- Provider-neutral by default.
- Based on the frozen provider-neutral contracts and NBA semantics.
- Based only on disclosure-permitted public information.
- Populated exclusively with fictional identifiers and values.
- Reviewed for accidental resemblance to licensed evidence.

A fixture must not be copied, sampled, anonymized, transformed, truncated, hashed, mechanically
generated, or otherwise derived from a licensed response or licensed evidence. Raw licensed
responses may not be mechanically transformed into committed fixtures.

Provider-specific fixtures require confirmed schema-disclosure and fixture rights, a documented
need that a provider-neutral fixture cannot satisfy, redaction review, and separate adapter
approval. Stage 6A creates no fixture.

## 21. Provider-preflight threat model

### Protected assets

- Credentials and tokens.
- Account and entitlement data.
- Commercial documents, pricing, and retention terms.
- Licensed schemas and raw responses.
- Provider-specific identifiers, quotas, and usage information.
- Provider support correspondence.
- Evidence maps and deletion records.
- Future provider-specific fixtures and review provenance.

### Threats

- Accidental Git staging or commit and permanent Git-history contamination.
- Disclosure through issues, pull requests, documentation, chat, email, or tickets.
- Leakage through logs, tests, tracebacks, terminal captures, screenshots, or screen sharing.
- Persistence in shell history, clipboards, editor recovery files, swap, indexes, or crash reports.
- Unauthorized local multi-user access.
- Malware, compromised tools, telemetry, or dependency exfiltration.
- Unencrypted disks and removable media.
- Automatic cloud synchronization and unauthorized backup.
- CI caches, artifacts, bots, and hosted runners.
- Stale, shared, or overprivileged credentials.
- A lost or compromised workstation.
- Symlink, archive, copied-directory, or temporary-file escape.
- Unauthorized, excessive, or out-of-scope provider requests.
- Retention beyond the licensed duration.
- Access after credential revocation, entitlement loss, personnel change, or contract termination.
- Licensed-response leakage through fixtures or test output.

### Required controls

- Fail closed when authorization, rights, semantics, or controls are missing or ambiguous.
- Use least-privilege, provider/product/environment-specific credentials.
- Keep credentials in an approved managed secret store.
- Use an approved encrypted workspace with restrictive permissions.
- Limit evidence to authorized people with a need to know.
- Approve provider-specific retention before acquisition.
- Create no raw-data backup by default.
- Verify deletion and use cryptographic erasure where applicable.
- Commit only redaction-reviewed sanitized summaries.
- Run repository and full-history secret scanning.
- Immediately contain suspected leakage and revoke affected credentials.
- Perform a separate provider-specific adapter threat and dependency review before implementation.

## 22. Leakage and compromise response

On suspected credential, commercial-document, raw-response, or fixture leakage, the authorized
person must:

1. Stop provider requests and evidence handling.
2. Isolate the affected workstation, process, account, workspace, and disclosure surface as
   appropriate.
3. Revoke exposed or potentially exposed credentials immediately.
4. Notify the designated HQ incident owner through an approved private channel.
5. Preserve only the minimum safe metadata required for investigation; do not replicate the
   confidential content as incident evidence without separate authorization.
6. Identify Git, history, issue, PR, chat, log, CI, backup, clipboard, editor, screenshot, symlink,
   archive, and copied-directory exposure paths.
7. Remove access, verify deletion or containment, and address backups and derived copies.
8. Revalidate authorization, workstation integrity, controls, and credentials before any resumed
   preflight.

Possible exposure must be treated as exposure until the incident owner concludes otherwise.

## 23. Provider-specific preflight entry checklist

Provider-specific preflight must not begin until all entries are evidenced and approved:

- [ ] Explicit HQ authorization identifies the provider role, objective, and allowed operations.
- [ ] The account and required product entitlement are approved.
- [ ] Endpoint, parameters, market, time range, and request scope are approved.
- [ ] The managed secret store is ready and contains only an authorized least-privilege credential.
- [ ] A credential owner and rotation/revocation process are assigned.
- [ ] The authorized workstation and authorized person are confirmed.
- [ ] The confidential workspace satisfies permissions, encryption, synchronization, backup,
      deletion, and need-to-know requirements.
- [ ] Storage, retention, archival, backup, derived-data, disclosure, deletion, and post-termination
      rights are confirmed.
- [ ] Request quotas, rate limits, retry boundaries, and prohibited request behavior are known.
- [ ] An authorized evidence reviewer is assigned.
- [ ] Logging, terminal, screenshot, and summary redaction plans are approved.
- [ ] An incident-response owner and private notification path are assigned.

An unchecked or ambiguous item blocks entry.

## 24. Provider-specific preflight exit checklist

Before a provider-specific preflight may be closed:

- [ ] Findings are expressed only as atomic sanitized evidence summaries.
- [ ] Every proposed summary has completed redaction review.
- [ ] Each evaluated gate has a disposition and narrow supporting fact.
- [ ] Facts not confirmed and all open blockers are explicit.
- [ ] Each evidence record has an expiration or revalidation date.
- [ ] Raw evidence retention or verified deletion has been completed under the approved policy.
- [ ] Approved backups and derived copies have been addressed.
- [ ] Credentials have been removed from the workstation context and rotated or revoked when
      required.
- [ ] Any incident or exception has been safely resolved or remains an explicit blocker.
- [ ] The conclusion states that technical findings do not authorize implementation.
- [ ] Separate adapter approval remains required.

Exit from preflight does not mean that every gate passed. A failed or open result is a valid and
often required fail-closed outcome.

## 25. Adapter implementation boundary

Provider-specific preflight may evaluate authorized evidence against existing gates. It does not
authorize:

- SDKs or HTTP clients.
- Provider modules or dependencies.
- Provider-specific or provider-neutral fixtures.
- Contract or protocol changes.
- Persistence, database, archival, or replay implementation.
- Adapters, pollers, schedulers, or reconciliation logic.
- Production or production-like ingestion.
- Model training or strategy promotion.
- Paper-order expansion, real-money behavior, or live execution.

Adapter implementation requires a separate HQ-approved scope, provider-specific threat and
dependency review, changed-path allowlist, validation plan, and commit authorization. A provider
must not be called adapter-ready merely because one or more preflight gates passed.

## 26. Records permitted in Git

Only these provider-preflight records may be proposed for Git:

- This general policy and its ADR.
- Official public citations and narrowly stated public facts whose disclosure is permitted.
- Sanitized evidence summaries containing only the fields allowed by section 19 and approved by
  redaction review.
- General gate status changes that reveal no confidential content.
- Hand-authored synthetic fixtures only in a later separately approved phase after all section 20
  requirements pass.

Permission to propose a record does not bypass the repository changed-path allowlist, review,
validation, staging, or commit approvals.

## 27. Records prohibited from Git

The following must never be committed:

- Credentials, secret-store exports, tokens, signing material, authorization headers, or signed
  URLs.
- Account identifiers, entitlement records, contract numbers, confidential pricing, or personal
  contacts.
- Confidential commercial documents, filenames, clauses, copied terms, or screenshots.
- Raw licensed responses, fragments, exact sample values, or proprietary schemas without confirmed
  disclosure rights.
- Request captures, debug logs, tracebacks, terminal captures, quota records, or provider support
  correspondence containing protected content.
- Raw-evidence indexes, revealing local paths, or confidential evidence maps.
- Fixtures copied, sampled, anonymized, transformed, truncated, hashed, mechanically generated,
  or otherwise derived from licensed evidence.
- Archives, backups, encrypted blobs, or deletion staging copies of prohibited material.

Encryption, encoding, hashing, truncation, anonymization, or deletion of obvious labels does not
make a prohibited record safe to commit.

## 28. Explicit Stage 6A exclusions

Stage 6A does not create, access, request, acquire, test, validate, implement, or authorize:

- A provider account, subscription, trial, product entitlement, credential, or secret-store entry.
- Provider authentication, API calls, scraping, polling, or licensed samples.
- Confidential commercial evidence, raw licensed responses, or populated evidence records.
- Provider compatibility, endpoint availability, payload/schema validity, canonical identity,
  timestamp semantics, historical coverage, full-game rules, overtime rules, or retention rights.
- A fixture of any kind.
- An SDK, HTTP client, provider module, dependency, contract change, adapter, or persistence path.
- Production ingestion, model training, strategy promotion, real-money behavior, or live execution.

The Odds API, SportsDataIO, and Sportradar remain conditional source-role selections. None has
passed preflight, and all provider-specific commercial, technical, semantic, retention, security,
and implementation gates remain open.
