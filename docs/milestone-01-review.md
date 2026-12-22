# Milestone 01 — review gate

This is the review gate required by the plan before starting Milestone 02 (infrastructure).
No application or infrastructure code has been written yet.

## Read

- `AIII_MASTER_DEVELOPMENT_BLUEPRINT.md` (the source of truth for this milestone)
- `docs/adr/0001`–`0008`
- `docs/sources/CHATGPT-SHARED-PLAN-2026-12-22.txt` (plan provenance)

## Confirm

1. The platform definition (AIII Field / Intelligence Core / AIII AI / AIII Command) and the
   AI-as-assistant-with-human-review posture are correct. The earlier single-user L1 prototype is
   retired as product definition and kept only as reference.
2. **ADR-0002**: PostgreSQL (via Cloudflare Hyperdrive) as the core database, instead of the plan's
   default D1. This is the main deviation and needs explicit sign-off.
3. **ADR-0003**: OIDC identity provider with mandatory MFA; vendor selection in Milestone 02.
4. **ADR-0004**: pnpm monorepo with Expo mobile, Vite/React Command, TypeScript Workers/Hono API,
   Drizzle SQL migrations.
5. **ADR-0008**: production origin `aiii.bongola-apps.xyz` and production mobile package
   `com.bongola.aiii` (legacy L1 shares that package and will be replaced). Staging hostname TBD.
6. Open items in master section 15 (Postgres hosting/region, IdP, map tiles, AI providers, retention,
   CI host, staging origin, budget).

## Next after sign-off

Milestone 02 — Infrastructure: monorepo skeleton, CI, Cloudflare environments, PostgreSQL/Hyperdrive,
R2, OIDC identity, secrets, migration harness, health checks. Build one milestone at a time; verify
before M03.
