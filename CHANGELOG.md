# Changelog

All notable changes to the AIII platform are recorded here. Milestone 01 is architecture-only.

## [0.1.0] — 2026-12-22 — Milestone 01: Architecture & Specifications

### Added
- New clean platform repository for AIII, superseding the single-user L1 AI-detective prototype.
- `AIII_MASTER_DEVELOPMENT_BLUEPRINT.md`: product vision, environments (Field, Intelligence Core,
  AI, Command), stack decisions, roles, workflows, logical data model, API contracts, evidence
  custody, offline sync, AI operating rules, UX, security, test gates, roadmap, deployment.
- ADRs 0001–0008 for the new platform, PostgreSQL, OIDC/MFA, stack/monorepo, evidence custody,
  offline SQLCipher, AI provider abstraction/RAG and identifiers/domains.
- Source provenance: shared ChatGPT plan archived under `docs/sources/`.

### Open
- Confirm PostgreSQL core database (ADR-0002) and identity provider options in Milestone 01 review.
- Milestone 02 infrastructure not started.
