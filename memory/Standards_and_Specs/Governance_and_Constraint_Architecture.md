---
title: "Governance and Constraint Architecture"
entity: "shared"
compartment: "public"
status: "active"
last_synced: "2026-12-04"
---

# 🏛️ Governance, Protection & Constraint Architecture Standard

Part of [`README.md`](../README.md) and [`Standards_Index.md`](Standards_Index.md), anchored on the Supreme Governing Priority Hierarchy (`1. Accuracy & Truth > 2. Efficiency > 3. Data Safety > 4. Speed`) and companion to [`Verifiable_Accuracy_and_Anti_Hallucination.md`](Verifiable_Accuracy_and_Anti_Hallucination.md).

> [!IMPORTANT]
> **Engine-vs-Data Governance Charter (Homunculus v2)**:
> Protect the **installed execution engine** cleanly without locking the user's **engineering knowledge base**. Under Homunculus v2, installed plugin runtime files are locked read-only (`CoreGuard` via `PreToolUse` hook + installer-managed upgrades), while `<memory_root>/` remains 100% writable, Git-backed Markdown indexed automatically by FTS5.

---

## 1. Two-Zone Protection Architecture

```mermaid
flowchart TD
    E1["Zone 1: Installed Engine (~/.gemini/config/plugins/homunculus)"] --> E2["Read-Only Install + PreToolUse CoreGuard"]
    E2 -->|"Routine Agent Sessions"| SafeE["Zero Ad-Hoc Runtime Tampering"]
    E2 -->|"Explicit Upgrade / Re-Sync"| Upd["scripts/install.py (Single Unchained Invocation)"]

    M1["Zone 2: Engineering Memory (<memory_root>/)"] --> M2["100% Writable Git-Backed Markdown + Disposable .cache/memory_fts.db"]
    M2 -->|"3-State Gravity"| Grav["pinned | active | archived"]
    M2 -->|"Pre-Commit & Release"| Gate["pre-commit-gate: homunculus_memory(audit) + homunculus_audit(boundary/portability) + homunculus_verify"]
    Gate -->|"Explicit Push Gate"| Push["git push ONLY after explicit user confirmation in current turn"]
```

---

## 2. Core Governance Invariants

1. **Engine Protection (`CoreGuard`)**:
   - Installed plugin binaries, hooks, rules, and MCP server files under `~/.gemini/config/plugins/homunculus` are installed read-only and guarded by `PreToolUse` `homunculus hook`.
   - Runtime upgrades happen exclusively through single, unchained invocations of `scripts/install.py` (`install.sh` / `install.ps1`).
2. **Writable Dynamic Memory (`3-State Gravity`)**:
   - Every Markdown file under `<memory_root>/` is directly editable in Obsidian, any editor, or via `homunculus_memory`.
   - `pinned` lessons/invariants always surface for the active project; `active` entries rank via SQLite FTS5 (+ optional local embeddings); `archived` entries are excluded from default recall.
   - Retired scripts, superseded plans, and obsolete docs should be archived or removed cleanly (relying on Git history) rather than left active where they can poison recall.
3. **Multi-Entity Containment & Data Boundary**:
   - Every project dossier declares `entity:` and `compartment:` (`private`, `public`, `cleanroom`).
   - `homunculus_memory` isolates recall strictly to the active entity + `shared` shelf (`Principles/`, `Host_Runtime/`, `Profile/`).
   - `homunculus_audit(mode="boundary_staged")` runs live prior to every commit (`--no-verify` is strictly forbidden); `homunculus_audit(mode="portability")` enforces zero hardcoded user paths and pure-stdlib Python across public/cleanroom repositories.
4. **Verifiable Truth & Explicit Push Gate**:
   - Quantitative specifications and modified technical docs require deterministic verification via `homunculus_verify` (`VRF-<12hex>` receipt).
   - Never run `git push` or mutate shared remotes without explicit confirmation from the user in the active turn.
