# ADR-0006 — Encrypted offline SQLite on AIII Field

- **Status**: Accepted for design; library verification in Milestone 02
- **Context**: Field investigators work with unreliable connectivity and must open assignments and
  create records offline. The source plan requires encrypted local storage and no silent overwrites.
- **Decision**: AIII Field uses a local encrypted SQLite database (SQLCipher or equivalent), with the
  key protected by the device Keystore/SecureStore and an app lock/biometric. A local operation queue
  carries client IDs, authorship, original capture timestamps and base versions. Sync uses idempotent
  push/pull with server-side version checks and explicit conflict results. Exact library (e.g.
  op-sqlite/SQLCipher in an Expo custom dev build) is verified during Milestone 02; Expo Go is not a
  target for encrypted builds.
- **Consequences**: Requires custom dev/release builds and mobile secure-storage/Keychain testing.
  Device revocation and remote wipe/denial on next online check are required.
