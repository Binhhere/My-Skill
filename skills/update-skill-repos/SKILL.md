---
name: update-skill-repos
description: Check, clone, and safely update the Git repositories that supply locally managed Codex skills, then rebuild the generated skill catalog and junctions. Use when the user asks to check skill updates, update all skills from their original sources, refresh installed repository skills, or repair the generated skill index.
---

# Update Skill Repositories

Treat `%USERPROFILE%/.codex/repos/local/binh-skills/registry.json` as the source registry. Git repositories remain unmodified upstream clones; personal and merged skills remain local repositories.

## Workflow

1. Create a local registry from `registry.example.json`, replacing placeholder paths with your own authorized skill repositories. Run `scripts/update-skill-repos.ps1 -RegistryPath <your-registry.json>` in PowerShell. The script uses Windows junctions; it is not a Unix installer.
2. Use `-CheckOnly` when the user asks only whether updates exist. This may fetch remote Git metadata but must not clone repositories, pull changes, write a catalog, or update junctions.
3. Never force-reset, clean, or overwrite a dirty repository. Report it and skip its update.
4. Let the script refresh `catalog.json` and only the junctions listed in `managed-links.json`.
5. Report updated, current, skipped, and failed repositories separately.
6. Tell the user to restart Codex only if new or removed skills do not appear automatically.

Do not add metadata files inside third-party Git clones. Git remote and commit state are authoritative; the central registry and generated catalog hold local management metadata.
