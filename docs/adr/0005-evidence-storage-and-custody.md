# ADR-0005 — R2 evidence storage with database-backed chain of custody

- **Status**: Accepted for design (source plan mandates this)
- **Context**: Evidence includes photographs, video, audio, PDFs, Office and scans. Originals must never
  be overwritten. R2 storage alone does not constitute a custody system.
- **Decision**: Store originals in a private Cloudflare R2 bucket under immutable, content-addressed
  keys; enable versioning/object lock where available; record SHA-256, size, provenance, uploader,
  acquisition details, versions, custody/access events and legal hold in PostgreSQL. Redactions,
  annotations, OCR text, transcripts, translations and thumbnails are separate derivative versions with
  their own hashes and parent references. Content access uses short-lived signed URLs and is audited.
- **Consequences**: Upload/finalize flow must verify hashes and record custody; no deletion of
  originals without retention/legal process. R2 access and retention tests are required in Milestone 06/
  09. AI never modifies original evidence.
