# AIII — Artificial Integrated Investigative Intelligence

> **Creation record:** working name adopted 23 December 2026 · public dated record: this repository and https://aiii.bongola-apps.xyz/ · see [CREATION.md](CREATION.md).

> **Status (23 December 2026):** app-first — the L2 Android milestone **0.4.5 / vc16** is archived (signed, tested, **not published**); **L3 — Product Completion** is in progress (encrypted native storage, attachments, OCR, external research, Detective Board, real multi-agents, FR/EN then six more languages). M01 remains the professional architecture target; M02 is not open. The dated creation record and the logo are on https://aiii.bongola-apps.xyz/creation (logo v2 adopted 23 December 2026; logo v1 preserved in history).

# AIII Platform

**Artificial Integrated Investigative Intelligence — Field Investigation & Intelligence Platform**

New, clean repository for the AIII platform defined by the shared ChatGPT blueprint adopted on
2026-12-22. This is **not** the earlier single-user L1 AI-detective prototype; that prototype is
archived as a reference only.

## Current status

- **Milestone 01 — Architecture & Specifications**: completed and **draft for review**.
- No application or infrastructure code has been written yet; Milestone 02 is the infrastructure
  milestone.
- Product definition: **AIII Field** (mobile), **AIII Intelligence Core** (central backend/case/
  intelligence), **AIII AI** (assistant), **AIII Command** (management web dashboard).

## Start here

1. [AIII_MASTER_DEVELOPMENT_BLUEPRINT.md](AIII_MASTER_DEVELOPMENT_BLUEPRINT.md) — the source of truth for product, architecture, data model, roles, workflows, API contracts, security, AI rules, milestones and deployment.
2. [Milestone 01 review gate](docs/milestone-01-review.md).
3. [docs/adr/](docs/adr/) — architecture decision records; read these before changing the architecture.
4. [CHANGELOG.md](CHANGELOG.md) — project history.
5. [docs/sources/](docs/sources/) — the shared plan text and provenance.

## Decisions needing Milestone 01 review

- **PostgreSQL vs D1**: the blueprint chooses PostgreSQL (via Cloudflare Hyperdrive) for the core
  database. This is a justified deviation from the plan's default D1 diagram (ADR-0002).
- **Identity provider**: OIDC with mandatory MFA; vendor to be selected in Milestone 02 (ADR-0003).
- **Mobile package**: proposed `com.bongola.aiii` for production AIII Field; the legacy L1 prototype
  shares it and is retired (ADR-0008).
- **Production domain**: `https://aiii.bongola-apps.xyz` (Command + `/api/v1`), chosen by Clement.
- Remaining open decisions are listed in section 15 of the master blueprint.

## Next milestone

**Milestone 02 — Infrastructure**: monorepo skeleton, CI, Cloudflare environments, PostgreSQL/
Hyperdrive, R2, identity provider, secret management, migration harness, health checks. Do not start
until Milestone 01 is reviewed and the database ADR is accepted.

## Repository status

Initialized as a local Git repository. Cloudflare Artifacts/GitHub remote to be decided with PC/team.
