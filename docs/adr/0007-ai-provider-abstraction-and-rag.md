# ADR-0007 — Provider-independent AI layer with RAG and human review

- **Status**: Accepted for design (source plan mandates provider independence and traceability)
- **Context**: AIII must use different AI providers without rewriting modules; outputs must be traceable;
  the plan prohibits autonomous decisions and fabricated sources.
- **Decision**: Define a provider-independent AI interface (request, model identity, prompt version,
  input scope, output, token/cost metadata, errors). Default to Cloudflare Workers AI but support
  configured external providers. All case/document analysis uses RAG over authorized case data
  (PostgreSQL pgvector/full-text), with citations to record IDs/document/page/passages. Outputs are
  stored in `ai_analyses` + source references, labeled AI-assisted, and reviewed by a human before
  official use. AI services can only read authorized/minimized case data and cannot modify official
  records, evidence, reports or decisions.
- **Consequences**: Provider contracts (no training, retention, data location) must be reviewed in
  Milestone 02; AI evaluation and prompt-injection tests are required. The previous L1 engine is not
  adopted wholesale; any reused idea must respect the new human-review policy.
