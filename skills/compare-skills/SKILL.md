---
name: compare-skills
description: Find multiple relevant installed skills from different repositories, apply each skill independently to the same brief, and compare the resulting approaches or artifacts. Use when the user wants several frontend, security, branding, engineering, or other skill-driven versions to evaluate which source or author works best.
---

# Compare Skills

Use `~/.codex/repos/catalog.json` to find candidates. Use the configured Codex home instead of the default if applicable. If no generated catalog exists, inspect only relevant installed skills and use known Git provenance; do not invent source or commit metadata. Do not scan every repository when the catalog is current.

## Workflow

1. Extract the task, constraints, output type, and comparison criteria.
2. Search catalog names and descriptions for relevant active skills.
3. Prefer candidates from different repositories. Report the candidates and their sources.
4. Read each selected `SKILL.md` completely.
5. Produce one independent result per skill using the exact same brief. Do not blend instructions, terminology, or conclusions between runs.
6. Use separate subagents when available and appropriate. Otherwise execute sequentially while keeping each result isolated.
7. Label every result with skill name, repository, and commit.
8. Compare results against the user's criteria after all independent results are complete.
9. Recommend a preferred skill only from observed output quality; do not treat popularity or repository stars as proof.

If the user asks only how many approaches are available, list candidates without generating artifacts. Multiple full artifacts cost more usage, so state the number of proposed runs before starting when it is not already explicit.
