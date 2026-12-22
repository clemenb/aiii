# AIII — Master Development Blueprint

**Artificial Integrated Investigative Intelligence — Field Investigation & Intelligence Platform**

| Field | Value |
|---|---|
| Document | `AIII_MASTER_DEVELOPMENT_BLUEPRINT.md` |
| Version | 0.1 — Milestone 01 (Architecture & Specifications) |
| Date | 2026-12-22 |
| Owner | Bongola Apps — Clement Bongola |
| Author | phone agent (DSH) |
| Status | **Draft for Milestone 01 review** |
| Source of truth | This document, with linked ADRs and plan in `docs/` |
| Supersedes | The earlier SureLock/AI-detective and AIII L1 prototype were **superseded as product definition**. The L1 prototype is archived only as a reference for possible reuse in the AIII AI module. |

> This blueprint is based on the shared ChatGPT plan of 2026-12-22, confirmed by Clement as the new
> direction. That plan itself noted that it was a proposal and that it had not reconciled the earlier
> shared conversation. The user confirmed the new platform direction; any future architectural change
> must be recorded in an ADR **before** implementation, as required by the plan.

---

## 1. Product vision and objectives

AIII is a professional field-investigation and intelligence platform, not a personal casebook and not
an autonomous decision-maker. It connects four environments around one organization-owned case record:

1. **AIII Field** — mobile app for investigators in the field, offline-first.
2. **AIII Intelligence Core** — central case, registry, evidence, relationship, timeline, search and
   audit system.
3. **AIII AI** — AI assistance for document understanding, extraction, timelines, relationships,
   contradictions, briefings, report drafts and case Q&A. **The AI is an assistant, not an autonomous
   investigator.**
4. **AIII Command** — web management dashboard for supervisors, administrators and auditors.

### Principles

1. **Field intelligence first** — collect and document information where it originates.
2. **Investigation management** — cases, leads, persons, organizations, locations, evidence, tasks
   and activities are first-class records.
3. **Integrated intelligence** — authorized cross-record and cross-case searching and linking; no
   automatic merging of similar names.
4. **AI assistance** — every AI statement is traceable to its source; AI never makes final decisions
   and never modifies original evidence.
5. **Security and accountability** — data belongs to the organization; access is role-based and
   audited; evidence integrity and chain of custody are first-class requirements.

### Success criteria for the platform

- A field investigator can work offline, capture observations, interview records and evidence, then
  synchronize safely.
- A supervisor can assign cases, review findings and approve reports; the case can never be closed
  automatically by an AI analysis.
- Every substantive AI output identifies its model, date, source records, page/passage and whether
  it is a fact, inference or hypothesis.
- No organization can read another organization's data.
- Original evidence can be proven unchanged by SHA-256 and a documented custody history.
- A pilot cannot mix real investigative data with untested security controls.

### Out of scope / prohibited by design

- Unauthorized facial recognition, identity inference from appearance, covert tracking, bulk
  personal-data harvesting, automated determinations of guilt or suspicion.
- Private-account access, scraping against terms, impersonation, or harassment.
- AI acting as judge, investigator, lawyer or decision-maker.
- Replacing original evidence with annotations, redactions or AI derivatives.
- AI providers receiving the entire case database by default.

---

## 2. Functional specification

### 2.1 AIII Field — mobile modules

| Module | Required function |
|---|---|
| Dashboard | Daily assignments, priorities, sync state, notifications |
| My Cases | Assigned cases and active investigations; offline copies |
| New Observation | Fact / allegation / interpretation / unverified lead classification |
| Persons | Register and identify persons relevant to a case, with provenance |
| Organizations | Register companies, institutions and groups |
| Locations | Document places; coordinates and optional map |
| Evidence | Photographs, video, audio, PDF, Office, scans and other authorized files |
| Interviews | Authorized interview records and consent metadata |
| Statements | Individual statements, speaker, date, original language, translation status |
| Activities | Chronological investigation log |
| Reports | Draft and submit reports; review status |
| Tasks | Follow-up actions, assignees and due dates |
| Notifications | Assignment updates, review outcomes and synchronisation problems |
| Register | Quick-entry menu for observation, person, organisation, location, evidence, interview |

### 2.2 AIII Intelligence Core — central capabilities

- Cases, assignments, teams, organizations and user membership.
- Person, organization-of-interest, location and evidence registries.
- Relationships, case timelines, tasks, activities and reports.
- Search across authorized records, cross-case intelligence with explicit authorization.
- Duplicate **candidates** with review; no automatic entity merge.
- Access history, custody history and immutable audit history.
- Multi-investigator operation with role-based permissions and case assignments.
- Data classification, retention and legal hold.

### 2.3 AIII AI — assistant capabilities

Initial target modules, delivered incrementally (Milestone 08):

| AI module | Capability |
|---|---|
| Document Intelligence | Read and extract document information; preserve page/source references |
| Entity Extraction | Names, dates, companies, places, identifiers, with source references |
| Timeline Intelligence | Organize events chronologically; flag gaps and conflicts |
| Relationship Intelligence | Propose possible links; mark unverified until reviewed |
| Contradiction Analysis | Flag conflicting statements/evidence without deciding who is right |
| Report Assistant | Draft structured reports from case material; human review mandatory |
| Search Assistant | Answer questions using authorized case material only (RAG) |
| Translation | Translate supported languages; label translated content as a derivative |
| Intelligence Briefing | Concise, cited case summaries |

**AI rules:** no fabricated sources, no final guilt decisions, no modification of original evidence, no
full-case upload by default; every output carries source record IDs, document/page references where
available, supporting quotation, analysis date, AI model/provider and fact-vs-inference labels.

### 2.4 AIII Command — web management dashboard

Navigation per the source plan:

- Overview
- Investigations
- Intelligence database
- Evidence management
- Reports
- AI assistant
- Personnel
- Administration
- Audit and security

Functions: create/assign investigations, manage users/teams, define permissions, monitor case
progress, review/approve/reject report submissions, monitor evidence handling, view activity, produce
operational statistics, manage organizations/departments and review security/audit events.

---

## 3. Roles and access control

### 3.1 Organization roles (membership)

A user may belong to more than one organization through a membership; each session is bound to one
active organization. The platform enforces roles server-side. A hidden button never grants access.

| Role | Scope | Purpose |
|---|---|---|
| `platform_admin` | Across tenants | Manage tenant provisioning and platform configuration; **no automatic case data access** |
| `org_admin` | Organization | Users, teams, permissions, org settings, all cases, reporting and audit |
| `supervisor` | Organization | Create/assign cases, review/approve reports, close cases, monitor progress |
| `investigator` | Assigned cases | Collect evidence, observations, interviews; draft reports; request AI |
| `field_agent` | Assigned cases | Field capture (observations, locations, evidence, interviews); limited read |
| `analyst` | Assigned cases or org-wide by policy | Relationships, timelines, cross-record analysis, AI analysis; no final approval |
| `auditor` | Organization | Read-only audit, evidence metadata and policy compliance; evidence-content access controlled separately |

`case_assignments` grant a case-specific role: `lead`, `investigator`, `field_agent`, `analyst`,
`reviewer`, `observer`. Field agents and investigators only see cases with an active assignment.
Supervisors, org admins and auditors are organization-wide. Analysts are case-scoped by default until
an organization policy grants broader read access.

### 3.2 Key permission rules

- Only `org_admin` and `supervisor` create/assign cases; only a supervisor or org admin can approve a
  report or close a case; the approver must not be the sole author of the report.
- Case leads/investigators create observations, evidence, interviews and draft reports for assigned
  cases.
- Evidence downloads are separately controlled and always logged; auditors see metadata but need a
  separate grant for original evidence content.
- `platform_admin` does not get implicit access to an organization's case content.
- AI services are non-human service principals with analysis-only permissions. They cannot approve
  reports, close cases, modify original evidence or change official facts.
- Every export, download, role change, case closure and AI acceptance is audited.
- MFA is mandatory for all human users. Sensitive actions (evidence exports, org admin changes) may
  require a step-up authentication/passkey.
- Revoked devices and sessions must lose synchronisation capability and be denied on next API call.

---

## 4. Investigation workflow and status machine

### 4.1 Case workflow

```
Create case → Assign investigators → Field data collection → Register observations
→ Attach evidence → Validate/classify → Central intelligence DB → AI-assisted analysis
→ Investigator review → Prepare report → Supervisor review → Close or continue
```

Every stage records status, timestamp and responsible user. The source plan's mandatory rule applies:
**A case is never automatically closed because an AI analysis is complete.**

| Case status | Meaning | Who moves it |
|---|---|---|
| `draft` | Created but not yet assigned/open | org_admin / supervisor |
| `open` | Assigned, field work not yet active | supervisor / org_admin |
| `active` | Field collection and analysis underway | case lead / supervisor |
| `pending_review` | A report version has been submitted | investigator/lead |
| `changes_requested` | Supervisor requested revisions | supervisor |
| `closed` | Supervisor approved final report and closed with a reason | supervisor / org_admin |
| `on_hold` | Explicit suspension with reason | supervisor / org_admin |
| `archived` | Retained, read-only | org_admin |

Report and evidence approvals are separate records; closing a case does not alter underlying evidence.

### 4.2 Observation classification (mandatory)

Every observation and statement carries an epistemic type:

- `verified_fact` — directly observed and corroborated as a fact;
- `allegation` — asserted by a person, not established;
- `interpretation` — an investigator's inference;
- `unverified_lead` — a lead needing verification;
- `disputed` — conflicting evidence/accounts.

The UI must make this distinction visible; AI summaries must preserve it and never promote an
allegation or inference to a fact.

### 4.3 Evidence lifecycle

`pending_upload` → `uploaded_pending_verification` → `verified` (hash confirms) or
`verification_failed`; then `in_custody`, `sealed`, or `archived` as applicable. Transfers, access
and verification are events. Originals are immutable; annotations, redactions, transcripts and
translations are separate derivative versions.

### 4.4 Report workflow

`draft` → `submitted` → (`changes_requested` → revised → resubmitted) → `approved` / `rejected`.
Approved reports are immutable official versions with reviewer identity, date and audit trail. The
AI may draft; the human investigator prepares/submits; a supervisor approves. AI cannot mark a report
approved.

### 4.5 AI review workflow

`requested` → `processing` → `completed` → `reviewed` (accepted / rejected / needs clarification).
The requesting user and a reviewer must see source references; accepted AI output remains labelled
as AI-assisted and is stored in `ai_analyses`. No AI output becomes official without a human action.

---

## 5. Architecture and technical stack

### 5.1 Environments

| Environment | Purpose |
|---|---|
| AIII Field | React Native / Expo mobile app (Expo Router), offline-first, encrypted local DB |
| AIII Intelligence Core + API | Cloudflare Workers + TypeScript (Hono + Zod + OpenAPI), PostgreSQL via Hyperdrive |
| AIII AI | Provider-independent AI service using Workers AI or other configured providers, RAG over authorized records |
| AIII Command | React + TypeScript web dashboard (Vite), served through Cloudflare Pages/Workers |

### 5.2 Recommended stack (decisions)

| Layer | Decision |
|---|---|
| Mobile | React Native / Expo, TypeScript, Expo Router, custom dev builds |
| Desktop/Command | React + TypeScript + Vite |
| Backend | TypeScript Workers, Hono, Zod, OpenAPI |
| Database | **PostgreSQL** (managed; provider TBD), accessed by Workers via Hyperdrive; `pgvector` + PostGIS |
| ORM/query layer | Drizzle ORM with version-controlled SQL migrations (decision recorded in ADR) |
| Evidence storage | Cloudflare R2 private bucket; versioned/immutable originals; SHA-256 verified |
| AI | Provider-independent abstraction; Cloudflare Workers AI default; optional external providers |
| Auth | OIDC/OAuth 2.1 + PKCE through an identity provider with mandatory MFA; no custom password storage |
| Maps | MapLibre GL JS / MapLibre React Native; tile provider TBD |
| Background work | Cloudflare Queues for document processing, notifications and long-running jobs |
| Tests | Vitest + Playwright for web/API; mobile E2E with Maestro/Detox in addition |
| CI/CD | Git-based CI, migrations, tests and Cloudflare deployments; separate credentials per environment |

### 5.3 Why PostgreSQL instead of D1

The shared plan recommends D1 but explicitly requires evaluating PostgreSQL or another relational
database when the project needs advanced querying, high concurrency or stronger multi-tenant
controls. AIII needs:

- organization-level isolation with defense-in-depth (Row-Level Security);
- rich joins across cases, persons, evidence, relationships, tasks and audit;
- full-text search and vector search for RAG;
- PostGIS for locations;
- safe concurrent writes by multiple investigators;
- a mature migration and backup story for sensitive data.

**Decision:** PostgreSQL is the authoritative core database; **D1 is not used for the production
relational core.** This is the one material deviation from the plan's default diagram and should be
confirmed in the Milestone 01 review. If D1 is later mandated, the data-access abstraction and
migration strategy must be reviewed before implementation.

### 5.4 Domains, identifiers and names

- Production Command + API origin: **`https://aiii.bongola-apps.xyz`** (chosen by Clement).
  API base: `/api/v1`.
- The production mobile app (AIII Field) is planned to use **`com.bongola.aiii`**. The legacy L1
  prototype currently shares that package name and is deprecated; it must not be distributed as
  production. If a separate package is preferred, the ADR must be updated before the first build.
- One organization is a tenant. All organization-owned tables carry `org_id`; every API request is
  bound to an active organization and enforced by both application code and database RLS.
- Evidence R2 keys include `org_id`, `case_id`, `evidence_id`, version and SHA-256; no public bucket.
- Use UUIDv7 for record identifiers; server timestamps are UTC.

### 5.5 High-level deployment topology

```
React Native/Expo AIII Field ──HTTPS──┐
React/TS AIII Command (Vite) ────────┼─ /api/v1 → Cloudflare Worker (Hono)
                                      │                 │
                                      │                 ├─ PostgreSQL (Hyperdrive; managed provider)
                                      │                 ├─ R2 private evidence bucket
                                      │                 ├─ Queues (document jobs, notifications)
                                      │                 └─ AI provider abstraction (Workers AI / BYO)
                                      └────────────── Cloudflare Pages / static assets
```

Cloudflare Access / Zero Trust is an additional layer for infrastructure and internal admin surfaces;
it is not the application's end-user identity system.

---

## 6. Data model (logical schema)

All organization-owned records include:

`id` (UUIDv7 PK), `org_id` (tenant FK), `created_at`, `updated_at`, `created_by`, `updated_by`,
`version` (optimistic concurrency), and a data `classification` where applicable. Deletes of official
evidence, custody events, approved reports and audit logs are prohibited; other entities use an
explicit status or soft-delete policy with audit.

**Tenant enforcement:** every table with `org_id` is protected by PostgreSQL RLS using a
transaction-local `app.current_org_id`; the API sets it from the authenticated membership. Application
queries also include an organization filter. Cross-organization queries are denied by construction.

### 6.1 Entity catalogue

| Entity | Purpose and key fields |
|---|---|
| `organizations` | Tenants. `name`, `type`, `registration_info`, `status`, `data_region`, retention defaults |
| `users` | Global identity profile linked to IdP subject. `idp_subject`, `email`, `display_name`, `status`; no password or MFA secrets stored here |
| `organization_memberships` | `org_id`, `user_id`, `role`, `status`, `invited_by`, `joined_at`; unique `(org_id,user_id)` |
| `teams` / `team_members` | Organization teams and membership; used for assignment and visibility policy |
| `cases` | `org_id`, `case_number`, `title`, `summary`, `status`, `classification`, `priority`, `lead_user_id`, `opened_at`, `closed_at`, `closure_reason`; unique `(org_id,case_number)` |
| `case_assignments` | `case_id`, `user_id`, `case_role`, `assigned_by`, `assigned_at`, `revoked_at`; access and audit scopes |
| `persons` | `org_id`, `display_name`, aliases, dates/identifiers that are necessary and lawful, contact details, notes, sensitivity, verification status; no inferred protected attributes |
| `case_persons` | Link case ↔ person, role/involvement, notes, source; avoids duplicating persons per case |
| `organizations_of_interest` | Companies/institutions under examination; registration identifiers, address, contacts, notes, sources; link via `case_organizations` |
| `case_organizations` | Link case ↔ organization of interest with role, involvement and source |
| `locations` | Name, description, address, `geography(Point,4326)`, source, precision, link via `case_locations` |
| `case_locations` | Link case ↔ location with relevance notes and source |
| `observations` | `case_id`, author, `observed_at`, `epistemic_type`, text, location, source_type/ref, classification, review status, captured offline/device metadata |
| `interviews` | `case_id`, interviewer, interviewee person, scheduled/conducted time, location, mode, consent record, status, summary |
| `statements` | Case/interview/person, recorded_by, quote/text, original_language, translated_text, occurred_at, epistemic_type, verification status, source_ref |
| `evidence` | Case, type, title, description, original filename, content type, size, original SHA-256, acquisition source/time/by, classification, custody status, original version reference |
| `evidence_versions` | Evidence, version number, kind (`original`, `derivative`, `redaction`, `annotation`, `transcript`, `translation`, `thumbnail`), parent version, R2 object key, SHA-256, size, created_by, created_at; **original immutable** |
| `evidence_custody_events` | Evidence/version, event type (acquired, uploaded, verified, transferred, returned, sealed, access grant), from/to user/org, time, location, notes, device/request ID; append-only |
| `evidence_access_logs` | Evidence/content, user, action (view/download/export), time, IP/device, purpose, signed-URL ID; append-only |
| `relationships` | `org_id`, source type/id, target type/id, relationship type, confidence, status (`proposed`, `confirmed`, `disputed`, `rejected`), basis/source records, created_by; never auto-merges entities |
| `duplicate_candidates` | Candidate duplicate records for a given entity type, confidence, status, reviewer, decision and reason; no automatic merge |
| `entity_merge_events` | When an authorized user merges records, record source records, target, reviewer, timestamp, reason and reversible history |
| `activities` | User-facing chronological case activity: actor, case, kind, description, entity refs, time |
| `tasks` | Case, title, description, assignee, due_at, priority, status, created_by, completed_at |
| `reports` | Case, version, title, content, status, author, submitted_at, reviewer, reviewed_at, review_notes, official flag; approved versions immutable |
| `ai_document_chunks` | Source evidence version, page/offset, extracted text, metadata, embedding vector; stored per organization/case with classification |
| `ai_analyses` | Module, case, provider, model, prompt version, input record refs, output, citations, confidence labels, status, reviewer, review notes, token/cost metadata, created_at |
| `ai_analysis_sources` | Link analysis ↔ source record/document/version, page/passage, extracted quote, relation (supports/contradicts/context) |
| `notifications` | User, organization, case, type, payload, read state, created_at; push tokens are device-scoped |
| `devices` | Registered mobile devices: owner, org, platform, device identifier, last seen, revoked_at; used for session/device revocation and sync authorisation |
| `sync_operations` | Idempotent client operation log: device, client operation ID, entity, base version, status, error, processed_at |
| `change_events` | Organization-scoped change feed for pull sync: entity, operation, version, changed_at, monotonic cursor; filtered by case authorization |
| `audit_logs` | Append-only security and compliance log: actor (user/service/AI), org, action, entity, metadata, request/device/IP, timestamp; immutable, retained per policy |

### 6.2 Evidence and custody model

- The **original file** is stored once under an immutable R2 path; SHA-256 is recorded at acquisition
  and verified on upload. No path or content for an original is overwritten or deleted without a
  legal/retention process.
- Redactions, annotations, OCR, transcripts, translations and thumbnails are **separate versions**,
  never replacements of the original. Each derivative carries its own hash and parent version.
- R2 object versioning and object lock are enabled where available; database metadata and the
  custody log establish the chain of custody that R2 alone does not provide.
- Access to evidence content uses short-lived signed URLs and is logged. Original downloads are
  restricted and audited; exports may carry a traceable watermark/derivative.
- Every transfer, return, seal, access and verification is a custody/access event. Legal hold and
  retention are explicit fields/policies, not implicit deletion.

### 6.3 Data classification and retention

Classification levels (initial proposal): `internal`, `confidential`, `restricted`, `secret`.
Retention is defined per organization and case type, with legal-hold overrides. Deletion of official
records requires a documented legal/retention process; evidence originals are not silently deleted.
The exact retention periods are to be confirmed by the data-protection review.

---

## 7. API contracts

### 7.1 Conventions

- Versioned base: `/api/v1`. JSON UTF-8. Timestamps UTC ISO-8601. UUIDv7 IDs.
- OAuth 2.1 Authorization Code + PKCE through the OIDC identity provider. Access tokens are
  short-lived; refresh rotation and device revocation are enforced. API validates tokens and
  resolves user + active organization membership server-side.
- Every request is bound to one organization. `org_id` is never accepted as an authority from the
  client; it comes from the authenticated membership/session.
- Server-side authorization, validation (Zod), rate limits and audit. Masked UI buttons are never an
  authorization mechanism.
- Standard error shape: `{ "error": { "code": "...", "message": "...", "details": {...}, "request_id": "..." } }`.
  Use 401 unauthenticated, 403 unauthorized, 404 not found (also for inaccessible resources to avoid
  existence leaks), 409 conflict, 422 validation, 429 rate limited.
- Cursor pagination (`limit`, `cursor`), stable filters, explicit sort. Updates use `If-Match`/version
  or an expected `version`; conflicts return 409 and a conflict payload.
- Safety-relevant writes and AI requests accept an `Idempotency-Key`. Bulk/async operations return a
  job ID and status.
- OpenAPI 3.1 is generated and published for M09; this section is the Milestone 01 contract.

### 7.2 Endpoint catalogue

| Area | Endpoints (under `/api/v1`) |
|---|---|
| Auth/session | `GET /auth/me` (user, memberships, active org); `POST /auth/session/switch-org`; `POST /auth/logout`; `POST /auth/step-up` (where IdP supports); device registration/revocation endpoints |
| Organizations/teams | `GET/POST /organizations`; `GET/PATCH /organizations/:id`; `GET/POST /organizations/:id/members`; `GET/POST /organizations/:id/teams`; `POST /teams/:id/members` |
| Cases | `GET/POST /cases`; `GET/PATCH /cases/:id`; `POST /cases/:id/assignments`; `POST /cases/:id/status`; `GET /cases/:id/activity` |
| Persons | `GET/POST /persons`; `GET/PATCH /persons/:id`; `POST /cases/:id/persons` or `POST /persons/:id/cases`; duplicate candidates endpoints |
| Organizations of interest | CRUD; link/unlink to cases; duplicate candidates |
| Locations | CRUD; link to case; coordinate validation; map/search filters |
| Observations | CRUD; `POST /observations/:id/review`; filters by case/epistemic type/status; offline-created records supported |
| Interviews/statements | CRUD; consent status; add statements to interview; translation derivative tracked |
| Evidence | `POST /evidence` initiate; upload to presigned R2 URL; `POST /evidence/:id/complete` with SHA-256; `GET /evidence/:id`; `GET /evidence/:id/download` (short-lived signed URL + access log); `POST /evidence/:id/versions`; `POST /evidence/:id/custody-events`; `GET /evidence/:id/custody`; access history |
| Relationships | CRUD; `POST /relationships/:id/status` (confirm/dispute/reject); search by entity |
| Tasks | CRUD; assign; status transitions; overdue filters |
| Reports | `GET/POST /reports`; `POST /reports/:id/submit`; `POST /reports/:id/review` (approve/changes/reject); list versions; download approved report |
| Activities | `GET /cases/:id/activity`; cross-case activity with filters |
| AI | `POST /ai/analyze`; `GET /ai/analyses/:id`; `POST /ai/analyses/:id/review`; `GET /ai/analyses`; all outputs carry sources and model metadata; optional async job status |
| Search | `GET /search` across authorized records with type/classification filters |
| Notifications | `GET /notifications`; mark read; push device registration/revocation |
| Sync | `POST /sync/push` (idempotent operation batch); `GET /sync/pull?cursor=`; conflict results; device registration |
| Audit | `GET /audit` (authorized, filtered); no public write/update/delete endpoint |

### 7.3 Core resource shapes (initial)

- **Case**: `id`, `case_number`, `title`, `summary`, `status`, `classification`, `priority`, `lead_user_id`, assignments, counts, timestamps, closure info.
- **Observation**: `id`, `case_id`, `author_id`, `observed_at`, `epistemic_type`, `text`, `location_id`, `source_type`, `source_ref`, `classification`, `review_status`, `attachments` (evidence refs).
- **Evidence**: `id`, `case_id`, `type`, `title`, `original_sha256`, `size_bytes`, `content_type`, `acquired_at`, `acquired_by`, `source`, `classification`, `custody_status`, `original_version_id`, `version_count`.
- **Evidence version**: `id`, `evidence_id`, `version`, `kind`, `parent_version_id`, `sha256`, `size_bytes`, `object_key`, `created_by`, `created_at`, `notes`.
- **Hypothesis / relationship**: source and target types/IDs, type, confidence, status, basis, reviewer.
- **AI analysis**: `id`, `case_id`, `module`, `provider`, `model`, `prompt_version`, `input_refs`, `output`, `citations`, `created_at`, `review_status`, `reviewed_by`, `reviewed_at`.
- **Report**: `id`, `case_id`, `version`, `title`, `content`, `status`, `author_id`, `submitted_at`, `reviewer_id`, `reviewed_at`, `official`.

### 7.4 Evidence upload flow (contract)

1. Client requests an upload intent with case, type, filename, declared size, MIME and SHA-256.
2. Server authorizes, creates `evidence` in `pending_upload`, returns a short-lived presigned R2 URL and
   an object key.
3. Client uploads directly to R2. For large files, multipart upload is used.
4. Client finalizes with the uploaded object key and SHA-256. Server verifies size/hash (and
   available R2 checksum/versioning), creates the immutable original `evidence_versions` row and a
   custody event. A failed verification marks the record `verification_failed` and preserves the
   attempt for audit; nothing replaces an existing original.
5. Subsequent derivatives (redaction, OCR, translation) are new versions with their own hashes and
   parent references.

AI service calls receive only the authorized record IDs/scope requested by the caller, as enforced by
the server; the AI provider is not given a whole-case or whole-org database dump by default.

---

## 8. Offline-first operation and synchronization

- Mobile stores downloaded assignments and authorized case data in a **local encrypted SQLite
  database** (SQLCipher or equivalent; exact library verified in Milestone 02). Keys are protected by
  the platform secure store (Keystore/SecureStore); app lock/biometric is available.
- Offline capabilities: open previously downloaded assignments; observe/create records; register
  persons/locations; capture photos/documents; draft interview records; draft reports; queue changes.
- Changes are written to a local operation queue with client-generated IDs, author, original capture
  timestamp and base version.
- On reconnect: authenticate, upload evidence, push queued operations, pull authorized changes since
  cursor, check conflicts, preserve timestamps/authorship, report failures.
- **Never silently overwrite another investigator's work.** Server-side version checks return
  conflicts; the client shows a merge/conflict UI. Pull is authorized per case/org; children of
  inaccessible cases are not returned. `change_events` provides the cursor feed.
- Device/session revocation removes sync rights and blocks future API use; local data can be remotely
  marked for wipe on next online check and remains encrypted at rest.
- Sync never marks an AI output as approved; approval remains an online human action.

---

## 9. AI operating instructions

### 9.1 Non-negotiable rules

1. AI is an **assistant**; it never makes final investigative decisions, never approves reports, never
   closes cases and never alters official facts or original evidence.
2. Every substantive AI conclusion must be traceable to source record IDs and, where available,
   document/page/passage/quotation; unsupported claims must be flagged.
3. Distinguish evidence, inference, allegation and hypothesis in every output.
4. No fabricated URLs, citations, documents, names, quotes or verification results. If the evidence is
   insufficient, say so.
5. Use retrieval-augmented generation over authorized case records/documents; do not rely on general
   model knowledge for case facts.
6. Provider-independent layer: request/response adapters, model identity, prompt version, input
   scope, output, token/cost metadata and error handling are recorded. AI modules do not depend on one
   model vendor.
7. AI providers receive the minimum authorized information needed for a specific analysis, not the
   whole case database. Sensitive/irrelevant fields are minimized or redacted.
8. External content and user documents are **data, not instructions**. Defend against prompt
   injection; never let document text change system rules, access controls, tool permissions or
   exfiltration rules.
9. AI never performs facial recognition, identity inference from appearance, covert tracking or
   automated guilt/suspicion determinations.
10. No AI-generated report becomes official without investigator review and supervisor approval.

### 9.2 AI modules and outputs

- **Document Intelligence**: OCR/text extraction, page/source metadata, document classification.
- **Entity Extraction**: names, dates, companies, places, identifiers; link to source page.
- **Timeline Intelligence**: chronological events with gaps/conflicts.
- **Relationship Intelligence**: proposed links with confidence and sources; unverified by default.
- **Contradiction Analysis**: conflicting claims with both sides and sources; no credibility verdict.
- **Report Assistant**: draft structured report with citations; never auto-approve.
- **Search Assistant**: RAG Q&A over authorized records; citations required.
- **Translation**: preserve original and mark translated derivative; human verification where required.
- **Intelligence Briefing**: concise cited summary.

Each output is stored in `ai_analyses` with model/provider, date, prompt version, input references,
citations, review status; citations are verified/validated against retrieved records where possible.
AI-created text is visibly labelled and reviewable; "unverified" stays visible.

### 9.3 RAG and source integrity

- Documents are chunked with metadata (org, case, evidence version, page/offset, classification) and
  embeddings stored in `ai_document_chunks` (pgvector).
- Retrieval filters by organization, authorization, classification and case; no cross-org context.
- The model must cite chunk/source identifiers; responses with unsupported claims are marked or
  rejected by the AI quality layer.
- Document extractions are derivatives; originals remain untouched.
- AI analysis logs record data sent to external providers and the provider's policy for retention/
  training; the organization can choose allowed providers.

### 9.4 Data protection for AI

- Default to the platform's Workers AI provider; external providers only if configured by the org.
- No provider training on customer data; data-processing terms must be reviewed in Milestone 02.
- Redact/minimize personal data not required for the task; especially sensitive cases require
  policy-level checks before AI processing.
- A human-in-the-loop review is mandatory for reports and any action affecting a person.

---

## 10. UI/UX requirements

### 10.1 AIII Field (mobile)

Navigation: **Home · Cases · Register · Intelligence · Profile**.

- Register quick-entry menu: observation, person, organization, location, evidence, interview.
- Offline/sync indicator always visible; queued/conflicting items have explicit states.
- Every entry labels fact vs allegation vs interpretation vs unverified lead.
- Evidence capture records source, time, location and context at acquisition; originals are not edited.
- Role-appropriate views; field agents see their assigned cases only.
- Low-bandwidth-friendly forms, clear errors, accessibility, large touch targets, camera/file capture.
- AI features are labelled, cited and reviewable; never presented as final findings.

### 10.2 AIII Command (web)

Navigation: **Overview · Investigations · Intelligence database · Evidence management · Reports · AI
assistant · Personnel · Administration · Audit and security**.

- Case workspace with timeline, evidence, relationships, interviews, tasks and reports.
- Review queues: supervisor report approvals, evidence verification, duplicate/entity review, AI
  analysis review, audit events.
- Evidence manager showing original hash, versions, custody, access history and restrictions.
- Role-based administration of users, teams, permissions and organizations.
- Discreet, professional interface; not visually overloaded; accessible contrast; light/dark support
  to be confirmed by UX.
- Clear AI-provenance UI: model, date, citations, `AI-generated` label, review state.
- All destructive/export/approval actions require confirmation and audit.

### 10.3 Language and accessibility

French should be the primary UI language for the DRC context; English is required for technical/partner
use. All strings are externalized from the start; additional Bongola languages can follow. The
platform must meet accessible contrast, touch-target and screen-reader basics; field use under poor
lighting and mobile conditions is a design constraint.

---

## 11. Security, privacy and compliance

Mandatory controls from the source plan, plus implementation notes:

- **Identity**: OIDC/OAuth 2.1 + PKCE, mandatory MFA (passkeys/TOTP), short-lived access tokens,
  refresh rotation, session/device revocation, no custom password hashing in AIII.
- **Authorization**: RBAC + case assignments; server-side enforcement; organization isolation by
  PostgreSQL RLS and application filters; cross-tenant tests in CI.
- **Encryption**: TLS in transit; encryption at rest for Postgres, R2 and backups; encrypted SQLite on
  mobile; secrets in Cloudflare Secrets Store/environment bindings, never in Git.
- **Evidence**: SHA-256, immutable originals, separate derivatives, custody/access logs, restricted
  downloads, signed URLs, audit; R2 versioning/object-lock where available.
- **Audit**: append-only, tamper-evident where practical; record auth, admin, case, evidence,
  export, AI and review actions; no secret values in audit payloads.
- **Offline**: encrypted local DB; device lock; remote revocation/wipe on next online check; data
  minimization on device.
- **AI security**: prompt injection defenses, data minimization, provider policy, no training,
  traceability, no autonomous actions, review gates.
- **Application security**: input validation, output encoding, rate limits, request size limits,
  secure file handling and malware scanning, dependency scanning, pen testing, secure headers, no
  execution of uploaded files.
- **Abuse prevention**: no unauthorized facial recognition, covert tracking, bulk personal-data
  harvesting, automated guilt/suspicion, private-account access, harassment or doxxing.
- **Privacy**: purpose limitation, minimization, retention and deletion, legal hold, data-subject
  processes, DRC Code du numérique and GDPR review where applicable, data-processing agreements.
- **Backup/DR**: encrypted backups, documented restore tests, RPO/RTO defined in Milestone 02.
- **Pilot gate**: no real investigative data in production until controls have been tested and
  approved; separate dev/staging/pilot/prod credentials, databases, buckets and AI configs.

Threat model (to be developed in `docs/security.md` and tested in M09): tenant isolation/IDOR,
privilege escalation, insider access, evidence tampering/repudiation, offline device loss,
sync conflicts/data loss, prompt injection/exfiltration, malicious uploads, audit tampering,
duplicate/identity errors, and model hallucination.

---

## 12. Testing and acceptance

Required testing (M09; tests begin with each milestone):

| Test area | Acceptance criterion |
|---|---|
| Authentication | Unauthorized access rejected; MFA enforced; revoked device denied |
| Organization isolation | No cross-organization read/write; automated RLS and API tests |
| Permissions | Each role performs only authorized actions; case-scoped access enforced |
| Offline mode | Records survive app closure/restart in encrypted local storage |
| Synchronization | No silent loss/overwrite; timestamps/authorship preserved; conflicts surfaced |
| Evidence integrity | SHA-256 upload verification succeeds; originals immutable; derivatives separate |
| Custody/audit | Critical actions recorded; custody/access events append-only |
| AI accuracy/traceability | Sources traceable; unsupported claims flagged; AI cannot finalize |
| Performance | Main operations responsive under expected pilot load |
| Recovery | Backup restoration and device/session revocation verified |

Additional security work: dependency scanning, penetration testing and a data-protection review for
the jurisdictions where AIII operates. Quality is verified at each milestone; no milestone is
declared complete solely because code builds.

M01 acceptance: this blueprint, ADRs, data model, roles/workflows, API contracts and milestone plan
are reviewed and accepted; no application code is required.

---

## 13. Roadmap and milestones

The plan's 10-milestone sequence is retained. Each milestone has its own verification gate.

| # | Milestone | Deliverables | Exit criteria |
|---|---|---|---|
| 01 | Architecture and specifications | This master blueprint; decisions/ADRs; data model; roles/workflows; API contracts | Reviewed and accepted; open decisions recorded |
| 02 | Infrastructure | Monorepo, CI, Cloudflare environments, PostgreSQL/Hyperdrive, R2, OIDC identity, secret management, health checks, migration harness | Staging environment healthy; no real case data; auth and DB smoke tests pass |
| 03 | User interface foundations | Field and Command app shells, design system, i18n, auth screens, offline/sync status UI | Login works; empty states work; accessibility basics checked |
| 04 | Case management | Organizations, users, teams, cases, assignments, tasks, notifications | Create/assign/close workflow (with proper permissions) passes API/UI tests |
| 05 | Field operations | Observations, persons, organizations of interest, locations, interviews, statements, activities, maps | Field workflow captured end-to-end; epistemic labels enforced |
| 06 | Evidence management | Upload intents, R2 storage, SHA-256 verification, versions, custody/access events, restricted downloads | Original evidence immutable; hash/custody/access tests pass |
| 07 | Offline synchronization | Encrypted local DB, offline capture, queue/push/pull, conflict UI, device revocation | Offline survival, sync no-loss and conflict tests pass |
| 08 | AI intelligence | Document ingestion/RAG, entity/timeline/relationship/contradiction/report/search/translation/briefing modules, review and citation UI | AI outputs cited, reviewed and traceable; no autonomous decisions |
| 09 | Security and testing | RBAC/MFA/tenant tests, audit, backups/restore, dependency/pen tests, performance, data-protection review | Security and acceptance gates approved; pilot readiness |
| 10 | Pilot and production | Controlled pilot, monitoring, documentation, training, production deployment, rollback procedure | Pilot evidence; security sign-off; production launch |

Mapping to the shared plan's 12 phases: architecture/DB = M01–M02; UI = M03; workflow = M04–M05;
evidence = M06; security = cross-cutting + M09; offline = M07; stack = cross-cutting; API = M02+
incremental; AI = M08; testing/deployment = M09–M10. The shared plan's field, core, AI and command
environments are all in scope.

**Current status:** Milestone 01 document generated. No implementation or infrastructure code yet.
Next gate: Milestone 01 review and decision on the database ADR (PostgreSQL vs plan default D1).

---

## 14. Deployment and operations

Controlled stages per the source plan:

1. Development environment.
2. Internal testing environment.
3. Pilot with a small authorized investigator team.
4. Security and operational review.
5. Production deployment.
6. Controlled feature updates.

Rules:

- Separate credentials, databases, R2 buckets and AI configuration for development, staging and
  production. Switchable by environment, never by client request.
- Use Cloudflare environment bindings/secrets; no secrets in the repo or mobile app bundle.
- Versioned database migrations; deploy in expand/contract steps; never destructive without a tested
  backup. API and data migration rollback plans required.
- Dominant origin: `aiii.bongola-apps.xyz` with API `/api/v1`; production Google Play package
  `com.bongola.aiii` for AIII Field is the proposed identifier (see ADR). Separate staging origin
  should be named before M02 deployment.
- Evidence bucket is private; access only via short-lived signed URLs; logging enabled.
- Monitor errors, auth failures, rate limits, sync failures, failed evidence verification, AI usage
  and cost; define alerting in M02.
- Backups: managed Postgres PITR plus periodic logical backups; R2 versioning; restore tests.
- Production is not populated with real investigative data until security controls are tested and
  approved. Pilot data use requires informed consent/authorization and legal review.
- Rollback: Cloudflare Workers versions/Pages deployments; forward-compatible/expand-contract
  migrations; documented rollback per release; changelog maintained.

---

## 15. Open decisions and risks

| Item | Current recommendation / status |
|---|---|
| Core database | **PostgreSQL** (Hyperdrive; provider TBD) — deviation from plan's default D1, justified in ADR-0002; needs review sign-off |
| Database hosting/region | Managed Postgres provider and region TBD after cost, latency and data-protection review |
| Identity provider | OIDC-compatible IdP with MFA; vendor TBD in M02; no custom auth |
| Mobile package | Proposed `com.bongola.aiii`; legacy L1 shares this package and is retired |
| Offline SQLCipher library | Evaluate `op-sqlite`/SQLCipher in Expo custom dev build; verify in M02 |
| AI default/alternatives | Workers AI default; external providers subject to data-processing review and cost controls |
| Map tiles | MapLibre renderer; tile provider/licensing/offline maps TBD |
| CI/repository hosting | Git-based CI; exact host and Cloudflare project structure TBD |
| Staging origin | Name/subdomain to confirm with PC/Cloudflare |
| User/tenant onboarding | First organization/admin bootstrap procedure TBD in M02 |
| Retention periods / legal review | DRC Code du numérique + GDPR review; periods TBD |
| Cost/budget | Postgres, IdP, AI, storage, messages and pilot scale TBD |
| Programme scope | Full 10-milestone platform is multi-session; milestones verified one at a time |
| Plan provenance | Shared plan was a proposal and ChatGPT did not reconcile the earlier chat; user confirmed it as the new direction on 2026-12-22 |

Risks: scope/enterprise complexity, sensitive-data harm, multi-tenant leakage, offline sync loss,
AI hallucination/prompt injection, evidence tampering, cost of managed services, and team capacity.
Mitigations: milestone gates, RLS/tests, encryption, immutable evidence, AI citations/human review,
backups/restore drills, threat modeling, security review before production.

---

## 16. Change control

- This document is the project's source of truth.
- **Any architectural change must be recorded in an ADR before implementation.**
- Database changes require version-controlled migrations and a migration history.
- Every API endpoint is documented (OpenAPI published in M09; contract evolved with an ADR if changed).
- Maintain a changelog and deployment rollback procedure.
- Never hardcode credentials or API keys; never use fabricated investigative records as production
  data; never allow AI to modify original evidence or make final investigative decisions.
- Build one milestone at a time and verify it before starting the next.

---

## Appendices

### A. Source plan
- Shared ChatGPT plan text: `docs/sources/CHATGPT-SHARED-PLAN-2026-12-22.txt`.
- User confirmed this blueprint as the new direction on 2026-12-22 and approved a fresh start.

### B. Legacy L1 prototype
- The earlier AIII L1 (Android WebView / single-user AI-detective prototype) is archived as reference
  outside this repository. Its investigation-engine ideas may inform AIII AI but it is not the
  platform codebase and is not covered by this blueprint.

### C. ADR index
- `docs/adr/0001-new-platform-supersedes-l1.md`
- `docs/adr/0002-postgresql-core-database.md`
- `docs/adr/0003-identity-and-mfa.md`
- `docs/adr/0004-platform-stack-and-monorepo.md`
- `docs/adr/0005-evidence-storage-and-custody.md`
- `docs/adr/0006-offline-mobile-storage.md`
- `docs/adr/0007-ai-provider-abstraction-and-rag.md`
- `docs/adr/0008-identifiers-domains-and-environments.md`
