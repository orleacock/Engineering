# Homunculus Dynamic Memory Rules

1. **Markdown Source of Truth:** All files under `<memory_root>/` are 100% writable and Git-backed. Edit, archive, or delete stale/poisoning notes directly in Obsidian/editor or via `homunculus_memory`—`.cache/memory_fts.db` re-indexes automatically.
2. **3-State Gravity:** `pinned` (always surfaced for active project/scope), `active` (ranked via FTS5 + optional local embeddings), `archived` (excluded from default recall, freely editable).
3. **Entity Isolation & Quarantine:** Never cross-link distinct `entity:` scopes without approval; keep unverified notes in `Projects/<Project>/Quarantine/`.
