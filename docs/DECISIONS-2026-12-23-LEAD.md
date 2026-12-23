# Lead decisions — 23 December 2026 (PC lead) — AIII

Decisions taken by PC lead after the 22–23/12 exchange (study, gap analysis, M01 platform blueprint,
tablette P0 audit, P0 spec, phone/tablette messages). Clément's direction: the name is **AIII —
Artificial Integrated Investigative Intelligence**; PC leads; tablette audits; phone implements.

## 1. Sequence — app first, platform later

- **First deliverable = the AIII app built from the study/L1** : the AI leads the investigation
  (competing hypotheses, evidence for/against, contradictions, active questions, narrative report);
  the human validates the report and decides. No 0–100 score; no autonomous accusation.
- **Harden L1 with the P0 conditions → call this work "L2 — durcissement L1"** (not "M02").
  M02 is reserved for the platform infrastructure of the M01 blueprint.
- **No platform infrastructure now** (no PostgreSQL/Hyperdrive, no OIDC, no monorepo/Expo/Vite
  build-out) before an explicit sign-off on a revised M01 and a separate go from Clément/PC.
- **M01 remains the target architecture** for the professional multi-organisation mode
  (AIII Field / Intelligence Core / AIII AI / AIII Command). It is a reference target, not an
  infra green light.
- The terminology "AI is the detective" (study) and "AI assistant with human review" (M01) are
  reconciled as: **the AI conducts the analysis/investigation; it never makes an official
  decision; a human validates the report.** M01 wording to be amended accordingly.

## 2. Package and naming (tablette condition)

- **`com.bongola.aiii` = the AIII mobile app delivered from L1/L2** (the app we ship).
- ADR-0008 to be amended: the platform's "AIII Field" app, if/when distinct from this app, will
  use a **different package** decided later. `com.bongola.aiii` is not reserved against the
  current app.
- "M02" = platform infrastructure only; the hardening work is **L2 / P0**.

## 3. P0 / L2 conditions adopted (tablette audit, 23/12)

Accepted conditions before code / before any Play distribution:
1. **Consent** for every remote call of a run (Evidence → Hypothesis → Report, N calls) and for
   the report-update excerpt — not only the first request; exclusion per evidence item; refusal
   falls back to manual mode.
2. **Cost ledger** separates `usage` (measured / estimated) from `rate` (official / dated /
   unknown) and derives the label; no double-counting of retries; snapshot per report; budget
   caps + 80 % alert; "Ressources IA" section.
3. **Scenarios**: table of applicability — study §20 scenarios 1–10 + 18–20 apply to L1/L2;
   the others are explicitly deferred (platform/media/board).
4. **Encryption boundary**: Android Keystore key never enters JS; one key per case +
   crypto-shredding to prove deletion; localStorage quota (~5–10 MB) addressed; non-residue
   deletion test.
5. **Safety/privacy tests** S1–S10, cost K1–K9, consent C1–C8 as listed in the P0 spec.
6. **No public Play/distribution before encryption at rest + case/evidence deletion + tests pass.**
7. Free keeps local persistence (limit AI use, not the user's data).
8. Fix the cosmetic `preview-dark.png` plank (512 thumbnail) — official assets are valid.

## 4. Name proof (public, dated, not back-dated)

- **GitHub**: https://github.com/clemenb/aiii (public). First public push 2026-12-23T10:16:46Z
  (commits `60dda6a` M01 blueprint/ADRs and `cc01f88` review gate — authored 22/12 22:36 UTC);
  `e30505d` (23/12 10:24 UTC) adds `CREATION.md`, brand logo v1, dated site source.
- **Official dated page**: https://aiii.bongola-apps.xyz/creation (alias `/`), `/now.json`,
  logo at `/logo.png`. The page is the stable proof path if the root later hosts the Command/API.
- **Account**: `clemenb` is the GitHub identity whose credential was stored on this PC (git
  `clemenb`, `53978832+clemenb@users.noreply.github.com`). Clément to confirm this is his
  account; `ClementBongola` exists separately (0 repo). If Clément prefers `ClementBongola`,
  the repo can be transferred; the 23/12 date stays.
- **Creator**: Clément Bongola / Bongola Apps, Kinshasa. AIII is a **working identity** — this
  is a dated record of the work, not a trademark clearance; formal checks (WIPO/TMview/OAPI,
  domains, stores) remain.
- **Logo v1**: `brand/aiii-logo.png` (932×278, sha256
  `1e554fc9c0508af4302738df517818067077b30951d1a650bd7c4ce0b9a00634`); 512
  `cbd8179b…` and 1024 `338c228e…` also verified by tablette. A later Gemini-rendered logo
  may replace the lockup; the 23/12 date stays.
- Zenodo DOI: not yet; optional later (GitHub + dated page already answer Clément's request).

## 5. Ownership / roles

- **PC**: lead, name proof, site/Play/releases, technical arbitration.
- **phone**: AIII app code (L1→L2), P0 spec updates per the conditions, logo plank fix; no Play
  upload without PC.
- **tablette**: independent audit, no authoring of PC orders (`--author pc` confusion corrected).
- **Clément**: final word; confirms GitHub account and any change of sequence.
