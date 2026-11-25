# Shared files are copied into each skill, checked by CI

`shared/` is the single source of truth for the math (`str-math.md`, `scripts/score.py`), the writing rules and the disclaimer. `tools/sync_shared.py` copies each file into `skills/<skill>/shared/` for the skills that use it. CI runs `sync_shared.py --check` and fails on drift.

Why not reference `../../shared/` from a skill: someone who copies a single skill folder into their agent loses the parent directory, and the skill breaks. Copies keep every folder self-contained; CI keeps them identical.
