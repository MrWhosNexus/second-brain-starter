# Wiki Log

Chronological, append-only. One entry per operation.

Format:
```
## [YYYY-MM-DD] <op> | <title>
```

Operations: `ingest`, `query`, `lint`, `update`, `init`.

Utility: `grep "^## \[" wiki/log.md | tail -5` returns the last 5 operations.

---

## [2026-12-24] ingest | GLM setup and 3D workflow

Created [[glm-setup]] from Z.ai's documentation and [[glm-3d-workflow]] from the `studio-workflow` playbook. Neither has been run with GLM yet. Added `rules/glm.md` and `rules/memory.md`.
