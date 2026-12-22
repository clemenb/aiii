# ADR-0002 — PostgreSQL as the core relational database

- **Status**: Proposed for Milestone 01 review
- **Context**: The shared plan recommends Cloudflare D1 but explicitly requires evaluating PostgreSQL
  or another relational database for advanced querying, high concurrency and stronger multi-tenant
  controls. AIII needs organization isolation, cross-case joins, RLS, full-text/vector search
  (`pgvector`), geospatial data (PostGIS), concurrent multi-investigator writes and a mature backup/
  migration story for sensitive data.
- **Decision**: Use managed **PostgreSQL** as the authoritative core; Workers access it through
  Cloudflare Hyperdrive. Use PostgreSQL RLS with a transaction-local `app.current_org_id` plus
  application-level org filters. D1 is not used for the production relational core.
- **Consequences**: New managed Postgres vendor/region and Hyperdrive configuration in Milestone 02;
  higher operational/cost complexity than D1. Query layer and migrations use version-controlled SQL
  (Drizzle SQL migrations). If D1 is mandated later, the data-access and migration strategy must be
  re-reviewed before implementation.
