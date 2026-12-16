---
title: "Co-Engineering Decision & Architecture Profile"
type: "decision-profile"
status: "pinned"
compartment: "private"
last_synced: "2026-12-15"
---

# 🧭 Co-Engineering Decision & Architecture Profile (`pinned`)

> **Purpose (`<= 60` Lines — Always Surfaced)**: Compact, cross-project record of locked engineering trade-off preferences, workstation-vs-cleanroom boundaries, and workflow discipline between the Engineer and AI Co-Engineer. Surfaced automatically via `homunculus_memory` (`kickstart` / `recall` / `preflight`).

---

## 1. Governing Priority Hierarchy (`Immutable`)
1. **Accuracy & Truth (`#1`)**: Source-verified facts, dimensional math, and structural integrity supersede all else. Never trade truth or bypass `homunculus_verify` (`VRF-<12hex>`) for speed.
2. **Token & Turn Efficiency (`#2`)**: Eliminate wasted reads, blind directory scans, and mid-task churn via targeted FTS5 recall (`homunculus_memory`), local sidecar offloading (`apprentice_read` / `apprentice_review`), and deferred `pre-commit-gate` batching.
3. **Data Safety (`#3`)**: Enforce compartment boundaries (`homunculus_audit(mode="boundary_staged")`), zero credential exposure, and strict `entity:` isolation.
4. **Execution Speed (`#4`)**: Achieve speed through first-pass accuracy, deterministic verification tools, and right-sized models (Gemini 4 Hydrogen for fast scoped tasks, Gemini 4 Neon / Carbon on deeper requests; never auto-select `Orchestrator` models).

---

## 2. Workstation vs. Clean-Room Product Doctrine
- **Parent Workstation (`Engineering/memory/`)**: Absolute/relative `local_path` bindings and Obsidian visual views are first-class citizens. Never waste turns scrubbing workstation paths from the private Engineering memory vault.
- **Shipped Clean-Room Deliverables (`Homunculus`, `Apprentice`)**: Must ship 100% generic (`0` workstation paths, private project names, or hardcoded local secrets), enforced by `homunculus_audit(mode="portability")` and `homunculus_audit(mode="boundary_worktree")`.

---

## 3. Co-Engineering Workflow & Dynamic Memory Governance (Homunculus v2)
- **Engine-vs-Data Separation**: Installed Homunculus engine code lives read-only under `~/.gemini/config/plugins/homunculus` (`CoreGuard: ON`), while **100% of `<memory_root>/` is writable, Git-backed Markdown** indexed automatically into a disposable SQLite FTS5 cache (`.cache/memory_fts.db`).
- **3-State Memory Gravity**: Organize notes and lessons cleanly across `pinned` (always surfaced for active project/scope), `active` (ranked dynamically by FTS5 + optional local embeddings), and `archived` (excluded from default recall, freely editable or removable since Git preserves history).
- **Direct + Tool-Assisted Edits**: Edit, archive, or prune stale/poisoning notes directly in Obsidian/editor or via `homunculus_memory` (`add`, `set_status`, `handoff`, `sync_tree`, `promote_principle`, `audit`). Keep active memory clean—rely on Git revision history rather than keeping retired scripts or obsolete design plans alongside the living ecosystem.
- **Headless CLI Default (`Apprentice`)**: For scripts, Git hooks, CI, cron/`systemd` jobs, and untrusted external payloads, default to `apprentice` headless CLI (`--strict-exit`, `--gpu-policy off|auto|require`, `--format json|summary|markdown`, atomic `--output`, `apprentice batch`, and `apprentice digest`) at zero cloud AI quota.
