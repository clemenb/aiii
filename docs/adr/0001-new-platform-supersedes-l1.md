# ADR-0001 — New platform supersedes the L1 AI-detective prototype

- **Status**: Accepted — 2026-12-22 (Clement confirmed the new direction and a fresh start)
- **Context**: Two product definitions existed: the earlier SureLock/AI-detective concept and L1
  Android WebView prototype (`com.bongola.aiii`) versus the shared ChatGPT AIII Field / Intelligence
  Core / AI / Command platform blueprint. They differ in user model (single user vs multi-organization
  teams), AI role (autonomous detective vs assistant with human review), scope and stack.
- **Decision**: The shared platform blueprint is the source of truth. A new AIII platform repository
  and stack are created. The L1 prototype remains archived as a reference (its engine/prompts may
  inform the future AIII AI module) but is not the production codebase and must not be distributed as
  the platform.
- **Consequences**: New monorepo, React Native/Expo mobile app, React/TS Command web app, TypeScript
  Workers API, PostgreSQL core, R2 evidence. The L1 package name `com.bongola.aiii` will be replaced
  by the production AIII Field app; no L1 feature is considered delivered platform functionality.
