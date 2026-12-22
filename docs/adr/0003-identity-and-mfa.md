# ADR-0003 — Delegate identity to an OIDC provider with mandatory MFA

- **Status**: Proposed for Milestone 01 review; provider selection in Milestone 02
- **Context**: AIII requires MFA, secure sessions, device/session revocation, RBAC and organization
  isolation for a sensitive multi-tenant platform. Building authentication and MFA from scratch is a
  high-risk distraction.
- **Decision**: Authenticate users through an **OIDC/OAuth 2.1 + PKCE** identity provider with
  mandatory MFA (passkeys/TOTP or stronger). AIII stores only the user's IdP subject reference and
  application profile/membership; it does not store passwords or MFA secrets. Organizations, roles and
  case assignments remain authoritative in AIII's database. Cloudflare Access/Zero Trust is only an
  additional infrastructure/admin layer.
- **Consequences**: Vendor and cost selected in Milestone 02 after security/privacy review; a
  vendor-independent OIDC abstraction is required. The exact API contract for session/step-up/device
  revocation must be finalized before implementation.
