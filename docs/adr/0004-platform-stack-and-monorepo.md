# ADR-0004 — Platform stack and monorepo

- **Status**: Proposed for Milestone 01 review
- **Context**: The plan recommends React Native/Expo, React/TypeScript, TypeScript Workers,
  version-controlled SQL, Vitest + Playwright, OpenAPI. The team needs one repository with shared
  types/validation and independent app deploys.
- **Decision**: pnpm monorepo with:
  - `apps/field` — React Native/Expo + TypeScript (Expo Router);
  - `apps/command` — React + TypeScript + Vite;
  - `services/api` — Cloudflare Worker, Hono, Zod, OpenAPI, Drizzle with SQL migrations;
  - `packages/shared` — Zod schemas/types and shared utilities;
  - `docs/` — architecture, ADRs, API, migrations.
  AI provider adapters live behind a provider-independent interface. Tests: Vitest (unit/integration/e2e) and Playwright (Command); mobile E2E with Maestro/Detox when the mobile environment is scaffolded. Exact package tooling is finalized in Milestone 02.
- **Consequences**: New skills/tooling for the team (React Native/Expo, Postgres/Hyperdrive). No code
  is moved from the L1 prototype unless an ADR explicitly approves reuse.
