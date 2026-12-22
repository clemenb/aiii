# ADR-0008 — Identifiers, domain and environment names

- **Status**: Proposed; domain chosen by Clement, package/staging names need review
- **Context**: The platform needs stable identifiers for the mobile app, web app, API and
  environments. Clement confirmed the production domain `aiii.bongola-apps.xyz`.
- **Decision**:
  - Production Command + API origin: `https://aiii.bongola-apps.xyz`; API base `/api/v1`.
  - Production AIII Field package: proposed `com.bongola.aiii` (legacy L1 prototype retired).
  - Cloudflare environments: development, staging, pilot, production with separate credentials,
    databases, R2 buckets and AI configuration. Exact staging hostname and R2 bucket names TBD in
    Milestone 02.
  - R2 evidence buckets are private, never public.
- **Consequences**: Domain DNS/Cloudflare attachment is pending for PC/Cloudflare access. LEGACY L1
  shares the package name and must not be shipped as production. Package changes must be approved
  before the first production build.
