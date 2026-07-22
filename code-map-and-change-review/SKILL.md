---
name: code-map-and-change-review
description: "Map a codebase's dependencies and review changed code with caller, flow, blast-radius, and test-gap evidence. Use for a risky code review, PR or branch review, debugging an issue across files, understanding an unfamiliar repository, or planning a refactor where simple text search is not enough. Requires the configured code-review-graph MCP server; use the bundled review-agent for an ordinary read-only diff review without a graph."
---

# Code Map and Change Review

Use the local code-review-graph MCP server as a structural evidence source. It builds a project-local SQLite map under `.code-review-graph/`; it is not a substitute for reading the actual diff or proving a defect.

## Start safely

1. Confirm that `code-review-graph` MCP tools are available. If they are not, use `$review-agent` or normal repository inspection; do not install hooks, a daemon, or another MCP configuration during the task.
2. Check whether the current project already has a graph with `list_graph_stats_tool`.
3. If no graph exists or it is stale, explain that building it creates or updates only `.code-review-graph/` in the active repository. Build or update it with `build_or_update_graph_tool` only when the user asked to use the map or accepted that project-local data change.
4. Start every graph-assisted task with `get_minimal_context_tool(task="...")`. Request `detail_level="minimal"` from later tools until more context is justified.

## Choose the right route

| User need | Use graph evidence |
| --- | --- |
| Review current changes or a branch/PR | `detect_changes_tool`, then `get_affected_flows_tool` or `get_impact_radius_tool` for high-risk items |
| Explore unfamiliar code | `get_architecture_overview_tool`, `list_communities_tool`, `semantic_search_nodes_tool`, then narrow `query_graph_tool` calls |
| Debug a cross-file issue | `semantic_search_nodes_tool`, `query_graph_tool` for callers/callees, `get_flow_tool`, and recent-change evidence where relevant |
| Plan a refactor | `get_impact_radius_tool`, affected flows, and `refactor_tool` preview; use `apply_refactor_tool` only after the user explicitly asks to make the change |
| Improve module shape or testability | Map callers and dependencies first; assess whether the public interface hides meaningful behavior, whether a seam is real, and whether tests exercise the behavior through that seam |

## Review rules

- Keep `$review-agent`'s defect-first standard: flag only concrete, introduced, actionable problems. Graph risk scores and missing test edges are leads, not findings by themselves.
- Read the relevant source and diff for every reported issue. Do not turn a broad blast radius into a vague warning.
- Scope graph queries to changed symbols and two-hop relationships before expanding. Graph data can cost more than direct file reading for a trivial one-file edit.
- Treat parser edges and flow detection as incomplete evidence, especially in dynamic or convention-heavy code. State uncertainty clearly.
- Use **module** for code with a public interface and hidden implementation. Prefer a deeper module—more useful behavior behind a simpler interface—over pass-through layers. A seam is earned by real variation; do not introduce an abstraction for a hypothetical second adapter.
- Treat the public interface as the primary test surface. If a bug or test requires reaching through it, report the missing or poorly shaped seam as an architectural finding.
- Default to read-only review and planning. `apply_refactor_tool`, graph builds, embeddings, hooks, watchers, daemons, and configuration changes require their own explicit authorization.

## Report

Return the normal review findings first. Then add a compact evidence note: changed symbols, affected callers/flows, test gaps that were confirmed in source, and any graph limitation or stale-data risk. Do not dump raw graph output.
