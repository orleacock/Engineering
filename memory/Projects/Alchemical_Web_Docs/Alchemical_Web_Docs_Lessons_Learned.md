---
project: "Alchemical_Web_Docs"
entity: "Alchemical-3D"
compartment: "public"
note_type: "lessons_learned"
last_synced: "2026-12-08"
---

# Alchemical_Web_Docs — Engineering Lessons Learned & Architectural Decisions

> **Root-Cause Memory Ledger (`entity: Alchemical-3D`)**: Every foundational flaw discovered during design, fabrication, debugging, or testing is recorded here using the **Symptom $\rightarrow$ Root Cause $\rightarrow$ Permanent Guardrail** protocol so solved problems never regress.

---

## 0. Subsystem Rebuild & Invariant Matrix (`Sectional Rebuild Reference`)

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Page | Must-Keep Invariants (`Chesterton's Fence`) | Retired Bloat / Anti-Patterns (`Never Re-Add`) | Canonical Owner |
| :--- | :--- | :--- | :--- |
| **`mkdocs.yml`, `ci.yml` & `docs/CNAME` (`alchemical3d.net`)** | Serves `https://alchemical3d.net` via Material for MkDocs `9.x` (`slate`/`default` custom Alchemical-3D CSS + `overrides/home.html`) deployed via GitHub Actions Pages (`actions/deploy-pages`), with `alchemical3d.com` and `alchemical3d.org` configured as Cloudflare HTTPS `301` redirects and relative internal Markdown links (`mkdocs-redirects` for `/core/` and `/pestle/`). | Hardcoding legacy `https://alchemical-3d.com/...` URLs, using deprecated `mkdocs gh-deploy --force` / stale `gh-pages` branch, or embedding Google Analytics (`G-7CJPBHEEV7`). | [`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md) |
| **Archived Legacy Portal Specs (`Core Printer`, `Retort`, `Light-Sense`)** | Retired legacy portal-only specs are preserved verbatim in [`Archive/Retired_Core_Printer_Snapshot.md`](Archive/Retired_Core_Printer_Snapshot.md) and [`Archive/Retired_Retort_and_LightSense_Snapshot.md`](Archive/Retired_Retort_and_LightSense_Snapshot.md), with `/core/` redirecting cleanly to `hardware/index.md`. | Borrowing archived Core Printer frame/rail specs onto active standalone sub-assemblies (`A3DP_Gantry_Assembly` or `Alembic_Toolhead`), or deleting portal-only specs without archiving them first. | [`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md) |
<!-- SUBSYSTEM-INVARIANTS:END -->

---

## 1. Lessons Learned Ledger (`Symptom -> Root Cause -> Guardrail`)

| ID | Date | Symptom / Failure Observed | Root Cause | Permanent Guardrail / Rule or Code Fix | Verification Anchor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `LL-AWD-01` | `2026-11-02` | Navigation cards in `docs/index.md:10,23,27` pointed to `https://alchemical-3d.com/{core,retort,pestle}/` while `docs/CNAME` and `mkdocs.yml` served `alchemical3d.net` | Legacy domain links remained hardcoded in `docs/index.md` after migrating the GitHub Pages custom domain to `alchemical3d.net` | Replaced hardcoded legacy domain links with relative MkDocs page links (`core.md`, `retort.md`, `pestle.md`) and verified `0` broken links via `audit_repo_docs.py` | [`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md) |
| `LL-AWD-02` | `2026-11-02` | Showcase images (`Award.png`, `alchemical-3d_core.png`, `PestleExploded3.png`, `3dprofilefront.png`) risked inconsistent border/shadow presentation across dark/light browser themes | Raw unframed raster images lacked standardized corner radius and drop-shadow alpha margins | Verified all showcase cards via `format_image.py --inspect` (`[PASS]`) and `verify_claims.py --fail-on-tbd` (`0` unbacked claims across all `5` Markdown files) | [`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md) |

### `LL-AWD-01` [ARCHIVED] [TRAP] — Relative MkDocs Page Links vs. Hardcoded Legacy Domain URLs (`2026-11-02`)
- **Status Note (ARCHIVED — 2026-12-13):** Superseded: 4-page layout (core.md, retort.md, pestle.md) replaced by modernized 12-page Material for MkDocs portal.
- **Symptom / Trap:** Navigation cards in `docs/index.md:10,23,27` pointed to `https://alchemical-3d.com/{core,retort,pestle}/` while `docs/CNAME` and `mkdocs.yml` served `alchemical3d.net`.
- **Root Cause:** Legacy domain links remained hardcoded in `docs/index.md` after migrating the GitHub Pages custom domain to `alchemical3d.net`.
- **Verified Resolution & Permanent Guardrail:** Replaced hardcoded legacy domain links with relative MkDocs page links (`core.md`, `retort.md`, `pestle.md`) and verified `0` broken links via `audit_repo_docs.py` ([`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md)).

## 2. Architectural Decision Records (`ADR`)

### `ADR-01`: Initial Project Architecture (`2026-11-05`)
- **Context**: Initial repository and memory scaffolding for `Alchemical_Web_Docs` (`project_type: software`).
- **Decision**: Governed under Homunculus Governing Priority Law (`1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed`) with strict `entity: Alchemical-3D` isolation.
- **Consequences**: All quantitative claims require primary source anchors or explicit `[TBD: ...]` tags; unverified notes remain isolated in [`Quarantine/`](Quarantine/Quarantine_README.md).
