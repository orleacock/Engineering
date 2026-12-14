---
project: "Alchemical_Web_Docs"
entity: "Alchemical-3D"
compartment: "public"
project_type: "software"
status: "Verified & Complete"
local_path: "/home/orin/Projects/Alchemical3D/alchemical-3d.github.io"
repo_head_sha: "7ead85eb1601"
tree_hash: "ec10f9c864ed"
checkpoint_head_sha: "55b4795b1e8d"
checkpoint_tree_hash: "adeb4e18f33b"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-12-13"
---

## 🧭 Homunculus Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Alchemical_Web_Docs.md`](Alchemical_Web_Docs.md) | Canonical architecture overview, `SESSION-HANDOFF`, `AUTO-TREE`, and `[TBD]` Ledger. |
| **Software Telemetry** | [`Alchemical_Web_Docs_Software.md`](Alchemical_Web_Docs_Software.md) | Runtime entrypoints, CLI flags, public symbols, and JSON schemas. |
| **Lessons Learned & Post-Mortems** | [`Alchemical_Web_Docs_Lessons_Learned.md`](Alchemical_Web_Docs_Lessons_Learned.md) | Root-cause post-mortems (`Symptom -> Root Cause -> Permanent Guardrail`). |
| **Procedural Playbooks (`PB-xx`)** | [`Alchemical_Web_Docs_Playbooks.md`](Alchemical_Web_Docs_Playbooks.md) | Portable multi-step engineering workflows (`Trigger -> Ordered Procedure -> Verification Gate`). |
| **Unverified Quarantine Zone** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md#Alchemical_Web_Docs) | Single-writer task tracker for `Alchemical-3D` (zero duplicate checkboxes in hub). |

---

# 🌐 Alchemical-3D Web Docs (`alchemical-3d.github.io` / `alchemical3d.net`)

Part of the [`README.md`](../../README.md)

## 🔒 Concept & Design Philosophy ("Why")
- **Public Dual-Pillar Documentation Portal & Ecosystem Storefront (`mkdocs.yml`, `docs/CNAME`):** Modernized **Material for MkDocs `9.x`** site serving **`https://alchemical3d.net`** (with **`alchemical3d.com`** and **`alchemical3d.org`** configured as Cloudflare HTTPS `301` redirects), deployed via GitHub Actions Pages (`actions/deploy-pages`) with custom Alchemical-3D dark/light CSS (`#FF3985` / `#C90448` / `#1E1E24` + `#FFFFFF` toggle) and custom hero template (`overrides/home.html`). Showcases both **AI Engineering & Local Tooling** (`Apprentice`, `Homunculus`) and **3D Printing Hardware & Maker Ecosystem** (`Alembic`, `Pneuma`, `A3DP Gantry`, `Pestle`, `Maker-Tools`, `Extras`, `Brand`).

## 📍 Repository & File Inventory
- **Local Path:** `/home/orin/Projects/Alchemical3D/alchemical-3d.github.io`
- **GitHub Remote:** `https://github.com/Alchemical-3D/alchemical-3d.github.io`
- **Living Documentation & Config:** `mkdocs.yml` (`mkdocs-material>=9.6,<10`, `mkdocs>=1.6,<2`, `mkdocs-redirects`, `mkdocs-minify-plugin`), `.github/workflows/ci.yml` (`actions/deploy-pages`), `overrides/home.html`, `docs/stylesheets/alchemical.css`, `docs/CNAME` (`alchemical3d.net`), `docs/index.md`, `docs/ai/{index,apprentice,homunculus}.md`, `docs/hardware/{index,alembic,pneuma,a3dp-gantry,pestle}.md`, `docs/resources/{maker-tools,extras,brand,partners}.md`
- **Assets:** `docs/assets/images/` (Brand SVGs, Apprentice/Homunculus SVGs, `#FFFFFF` formatted hardware PNG cards)
- **Archived Specs:** [`Archive/Retired_Retort_and_LightSense_Snapshot.md`](Archive/Retired_Retort_and_LightSense_Snapshot.md) and [`Archive/Retired_Core_Printer_Snapshot.md`](Archive/Retired_Core_Printer_Snapshot.md) (`Core Printer`, `Retort`, and `Light-Sense` retired from the public portal on `2026-12-08`)
- **Standards Applied:** [`Verifiable_Accuracy_and_Anti_Hallucination`](../../Standards_and_Specs/Verifiable_Accuracy_and_Anti_Hallucination.md), `Author_Voice_and_Cadence`, `Image_and_Style_Rules`, `Alchemical_Ecosystem_Links_and_Brand`

<!-- AUTO-TREE:START -->
```text
Repository: alchemical-3d.github.io | HEAD SHA: 7ead85eb1601 | Tree Hash: ec10f9c864ed
  .github/
  .github/workflows/
  .github/workflows/ci.yml
  .gitignore
  README.md
  docs/
  docs/CNAME
  docs/ai/
  docs/ai/apprentice.md
  docs/ai/homunculus.md
  docs/ai/index.md
  docs/assets/
  docs/assets/images/
  docs/assets/images/!Alchemical-3D-Badge-Gradient-PRIMARY.png
  docs/assets/images/!Alchemical-3D-Badge-Gradient-PRIMARY.svg
  docs/assets/images/Alchemical-3D-Banner-Primary.svg
  docs/assets/images/Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.png
  docs/assets/images/Alchemical-3D-Logo-Primary.svg
  docs/assets/images/ai/
  docs/assets/images/ai/chart_real_world_proof_dashboard.svg
  docs/assets/images/ai/diagram_workflows_and_packs.svg
  docs/assets/images/ai/flowchart_ai_ecosystem.png
  docs/assets/images/ai/flowchart_apprentice.png
  docs/assets/images/ai/flowchart_homunculus.png
  docs/assets/images/alchemical-3d-icon.png
  docs/assets/images/alchemical_fire1_web.png
  docs/assets/images/banner.png
  docs/assets/images/brand/
  docs/assets/images/brand/alchemical-cd-master-guideline.png
  docs/assets/images/img_a3dp/
  docs/assets/images/img_a3dp/LHSF_Complete.png
  docs/assets/images/img_a3dp/RHSF_Complete.png
  docs/assets/images/img_alembic/
  docs/assets/images/img_alembic/alembic_angle_down.png
  docs/assets/images/img_alembic/alembic_face.png
  docs/assets/images/img_pestle/
  docs/assets/images/img_pestle/Pestle Wallpaper Dark.png
  docs/assets/images/img_pestle/PestleExploded3.png
  docs/assets/images/img_pestle/PestleExploded3_Formatted.png
  docs/assets/images/img_pestle/pestle_kit.png
  docs/assets/images/img_pneuma/
  docs/assets/images/img_pneuma/Pneuma_Complete_Ext.png
  docs/assets/images/img_pneuma/Pneuma_Explode.png
  docs/assets/images/social-card.png
  docs/hardware/
  docs/hardware/a3dp-gantry.md
  docs/hardware/alembic.md
  docs/hardware/index.md
  docs/hardware/pestle.md
  docs/hardware/pneuma.md
  docs/index.md
  docs/resources/
  docs/resources/brand.md
  docs/resources/extras.md
  docs/resources/maker-tools.md
  docs/resources/partners.md
  docs/stylesheets/
  docs/stylesheets/alchemical.css
  mkdocs.yml
  overrides/
  overrides/home.html
  overrides/main.html
  requirements.txt
  site/
  site/404.html
  site/CNAME
  site/ai/
  site/ai/apprentice/
  site/ai/apprentice/index.html
  site/ai/homunculus/
  site/ai/homunculus/index.html
  site/ai/index.html
  site/assets/
  site/assets/images/
  site/assets/images/!Alchemical-3D-Badge-Gradient-PRIMARY.png
  site/assets/images/!Alchemical-3D-Badge-Gradient-PRIMARY.svg
  site/assets/images/Alchemical-3D-Banner-Primary.svg
  site/assets/images/Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.png
  site/assets/images/Alchemical-3D-Logo-Primary.svg
  site/assets/images/ai/
  site/assets/images/ai/chart_real_world_proof_dashboard.svg
  site/assets/images/ai/diagram_workflows_and_packs.svg
  site/assets/images/ai/flowchart_ai_ecosystem.png
  site/assets/images/ai/flowchart_apprentice.png
  site/assets/images/ai/flowchart_homunculus.png
  site/assets/images/alchemical-3d-icon.png
  site/assets/images/alchemical_fire1_web.png
  site/assets/images/banner.png
  site/assets/images/brand/
  site/assets/images/brand/alchemical-cd-master-guideline.png
  site/assets/images/favicon.png
  site/assets/images/img_a3dp/
  site/assets/images/img_a3dp/LHSF_Complete.png
  site/assets/images/img_a3dp/RHSF_Complete.png
  site/assets/images/img_alembic/
  site/assets/images/img_alembic/alembic_angle_down.png
  site/assets/images/img_alembic/alembic_face.png
  site/assets/images/img_pestle/
  site/assets/images/img_pestle/Pestle Wallpaper Dark.png
  site/assets/images/img_pestle/PestleExploded3.png
  site/assets/images/img_pestle/PestleExploded3_Formatted.png
  site/assets/images/img_pestle/pestle_kit.png
  site/assets/images/img_pneuma/
  site/assets/images/img_pneuma/Pneuma_Complete_Ext.png
  site/assets/images/img_pneuma/Pneuma_Explode.png
  site/assets/images/social-card.png
  site/assets/javascripts/
  site/assets/javascripts/bundle.a5f9d56c.min.js
  site/assets/javascripts/bundle.a5f9d56c.min.js.map
  site/assets/javascripts/lunr/
  site/assets/javascripts/lunr/min/
  site/assets/javascripts/lunr/min/lunr.ar.min.js
  site/assets/javascripts/lunr/min/lunr.da.min.js
  site/assets/javascripts/lunr/min/lunr.de.min.js
  site/assets/javascripts/lunr/min/lunr.du.min.js
  site/assets/javascripts/lunr/min/lunr.el.min.js
  site/assets/javascripts/lunr/min/lunr.es.min.js
  site/assets/javascripts/lunr/min/lunr.fi.min.js
  site/assets/javascripts/lunr/min/lunr.fr.min.js
  site/assets/javascripts/lunr/min/lunr.he.min.js
  site/assets/javascripts/lunr/min/lunr.hi.min.js
  site/assets/javascripts/lunr/min/lunr.hu.min.js
  site/assets/javascripts/lunr/min/lunr.hy.min.js
  site/assets/javascripts/lunr/min/lunr.it.min.js
  site/assets/javascripts/lunr/min/lunr.ja.min.js
  site/assets/javascripts/lunr/min/lunr.jp.min.js
  site/assets/javascripts/lunr/min/lunr.kn.min.js
  site/assets/javascripts/lunr/min/lunr.ko.min.js
  site/assets/javascripts/lunr/min/lunr.multi.min.js
  site/assets/javascripts/lunr/min/lunr.nl.min.js
  site/assets/javascripts/lunr/min/lunr.no.min.js
  site/assets/javascripts/lunr/min/lunr.pt.min.js
  site/assets/javascripts/lunr/min/lunr.ro.min.js
  site/assets/javascripts/lunr/min/lunr.ru.min.js
  site/assets/javascripts/lunr/min/lunr.sa.min.js
  site/assets/javascripts/lunr/min/lunr.stemmer.support.min.js
  site/assets/javascripts/lunr/min/lunr.sv.min.js
  site/assets/javascripts/lunr/min/lunr.ta.min.js
  site/assets/javascripts/lunr/min/lunr.te.min.js
  site/assets/javascripts/lunr/min/lunr.th.min.js
  site/assets/javascripts/lunr/min/lunr.tr.min.js
  site/assets/javascripts/lunr/min/lunr.vi.min.js
  site/assets/javascripts/lunr/min/lunr.zh.min.js
  site/assets/javascripts/lunr/tinyseg.js
  site/assets/javascripts/lunr/wordcut.js
  site/assets/javascripts/workers/
  site/assets/javascripts/workers/search.a7633da7.min.js
  site/assets/javascripts/workers/search.a7633da7.min.js.map
  site/assets/stylesheets/
  site/assets/stylesheets/main.57a0d79d.min.css
  site/assets/stylesheets/main.57a0d79d.min.css.map
  site/assets/stylesheets/palette.fb2fffe2.min.css
  site/assets/stylesheets/palette.fb2fffe2.min.css.map
  site/core/
  site/core/index.html
  site/hardware/
  site/hardware/a3dp-gantry/
  site/hardware/a3dp-gantry/index.html
  site/hardware/alembic/
  site/hardware/alembic/index.html
  site/hardware/index.html
  site/hardware/pestle/
  site/hardware/pestle/index.html
  site/hardware/pneuma/
  site/hardware/pneuma/index.html
  site/index.html
  site/pestle/
  site/pestle/index.html
  site/resources/
  site/resources/brand/
  site/resources/brand/index.html
  site/resources/extras/
  site/resources/extras/index.html
  site/resources/maker-tools/
  site/resources/maker-tools/index.html
  site/resources/partners/
  site/resources/partners/index.html
  site/search/
  site/search/search_index.json
  site/sitemap.xml
  site/sitemap.xml.gz
  site/stylesheets/
  site/stylesheets/alchemical.css
```
<!-- AUTO-TREE:END -->

## 📐 Verified Specs, COTS Hardware & Key Content
- **AI Engineering & Local Tooling (`docs/ai/`):** **Apprentice** (`r1.1.1 Public Beta`, PyPI `apprentice-mcp`, `VRF-48775e2981d6`) and **Homunculus** (`r1.1.1 Public Beta`, `CoreGuard` + 8 Core workflows + 4 optional packs, `VRF-a0b29a2ea4c1`), both `Apache 2.0` pure Python `3.10+` stdlib.
- **3D Hardware (`docs/hardware/`):** **Alembic Toolhead** (`VRF-c0d83deaa7c6`), **Pneuma Remote Air** (`VRF-d77c101f8376`), **A3DP Gantry Assembly** (`VRF-4ef71670cd54`), and **Pestle Rotational Bowden** (`Rev 1.2`, `GPL v3.0`, `VRF-d8bbaf005f0e`).
- **Resources & Active Sponsors (`docs/resources/`):** **Maker-Tools**, **Extras** (`Alchemical_20mm_Cube`, `VRF-f7d8279bb361`), **Brand** (`VRF-bbff2136cbc6`), and **Active Sponsors** (`KB-3D`, `West3D`, `Fabreeko`, `3DO`, `LDO Motors` — `Linneo` removed; Google Analytics `G-7CJPBHEEV7` removed).
- **Retired / Archived Projects:** `Core Printer`, `Retort`, and `Light-Sense` archived cleanly in [`Archive/Retired_Core_Printer_Snapshot.md`](Archive/Retired_Core_Printer_Snapshot.md) and [`Archive/Retired_Retort_and_LightSense_Snapshot.md`](Archive/Retired_Retort_and_LightSense_Snapshot.md) (`/core/` redirects to `hardware/index.md`).

## 🔗 Companion Projects & Kinematic / System Links
- [`Apprentice`](../../Projects/Apprentice/Apprentice.md) & [`Homunculus`](../../Projects/Homunculus/Homunculus.md) — Live AI engineering documentation pages (`docs/ai/apprentice.md`, `docs/ai/homunculus.md`).
- [`Alembic_Toolhead`](../../Projects/Alembic_Toolhead/Alembic_Toolhead.md), [`Pneuma_Remote_Air`](../../Projects/Pneuma_Remote_Air/Pneuma_Remote_Air.md), [`A3DP_Gantry_Assembly`](../../Projects/A3DP_Gantry_Assembly/A3DP_Gantry_Assembly.md), & [`Pestle_Rotational_Bowden`](../../Projects/Pestle_Rotational_Bowden/Pestle_Rotational_Bowden.md) — Live hardware overview pages under `docs/hardware/`.
- [`Brand`](../../Projects/Brand/Brand.md) & [`Organization_Profile`](../../Projects/Organization_Profile/Organization_Profile.md) — Shared brand identity and outbound ecosystem navigation (`docs/resources/`).

## 🔍 Provenance Status & Open [TBD] / [CONFLICT] Ledger
> [!WARNING]
> Figures inside this ledger are quarantined by `homunculus_verify` and are **not** treated as authorized source truth until resolved.

- **Active Portal Baseline:** Modernized 12-page Material for MkDocs `9.x` portal (`docs/ai/*`, `docs/hardware/*`, `docs/resources/*`; retired 4-page `core.md`/`retort.md`/`pestle.md` layout archived cleanly under `Archive/`).
- **Open `[TBD]`s:** `None`.

## 🎯 Active Tasks
*(Transcluded live from `### Alchemical_Web_Docs` in [`Alchemical3D_Tasks`](../../Tasks/Alchemical-3D_Tasks.md))*

> **Active Task Queue**: Tracked in [`Alchemical3D_Tasks`](../../Tasks/Alchemical-3D_Tasks.md#Alchemical_Web_Docs) *(Single-Writer Task Umbrella)*.

## 🚀 Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)
<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-13` *(hygiene-synced)*
- **Summary:** Modernized 12-page Material for MkDocs portal live (`docs/ai/*`, `docs/hardware/*`, `docs/resources/*`); legacy 4-page layout and `LL-AWD-01` archived cleanly.
- **Next Steps:**
  1. Run `homunculus_memory(action="kickstart", project="Alchemical_Web_Docs")` on next session start to check repository drift.
  2. Review open tasks in [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md#Alchemical_Web_Docs).
<!-- SESSION-HANDOFF:END -->

---

## 🔒 Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `homunculus_verify` must **never** treat items in this section as verified ground truth until empirically verified.

<!-- QUARANTINE-ZONE:START -->
- `None` *(All specifications verified above; place unverified notes here or in [`Quarantine/`](Quarantine/Quarantine_README.md) prior to verification.)*
<!-- QUARANTINE-ZONE:END -->
