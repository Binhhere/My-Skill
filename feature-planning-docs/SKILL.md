---
name: feature-planning-docs
description: >-
  Use this skill when Codex needs to turn a rough feature, module, subsystem,
  architecture idea, MVP scope, API/UI contract, database design, implementation
  roadmap, or handoff request into structured planning-phase documentation before
  implementation. Trigger for prompts such as "plan this feature", "create
  planning docs", "write the planning phase", "prepare implementation waves",
  "turn this idea into docs", "make an architecture plan", or "prepare Codex
  prompts for execution". This skill is project-agnostic: it inspects the current
  repository's instructions and documentation conventions, creates or updates
  planning docs only, separates planning from implementation, marks open
  decisions explicitly, and produces execution-ready wave prompts only after the
  planning scope is stable.
---

# Planning Phase Docs Workflow

This file is the repository reference copy of the personal Codex skill:

```text
C:\Users\PC\.codex\skills\feature-planning-docs\SKILL.md
```

The active Codex skill should live in the personal skills directory above. This repo copy exists so the workflow remains discoverable from project documentation.

## Repository Reference Copy

Keep this reference copy under:

```text
docs/codex-skills/feature-planning-docs-skill.md
```

When updating this workflow, keep the personal Codex skill and this repository reference copy in sync.

## Purpose

Use this workflow to turn a rough project idea into structured planning-phase documents that can later drive implementation safely.

The workflow is documentation-first:

1. Inspect the repository's local instructions and docs conventions.
2. Choose a documentation location and scaffold size.
3. Create or update planning docs only.
4. Ask one focused discovery round when needed.
5. Mark unresolved business, product, architecture, data, permission, or safety decisions explicitly.
6. Produce implementation wave prompts only after the planning baseline is stable.

Do not silently modify implementation code while using this workflow unless the user explicitly switches from planning to implementation.

Do not use this workflow for typo fixes, tiny copy changes, one-line bug fixes, small styling tweaks, or already-approved implementation batches.

## Project Context Intake

Before creating or editing planning docs:

- Read local agent instructions first when present, such as `AGENTS.md`, `CLAUDE.md`, `.cursor/rules`, `.github/copilot-instructions.md`, or project-specific README guidance.
- Respect document precedence if the project defines one.
- Prefer the current user prompt over older docs.
- Treat older specs as background only when newer planning docs or current code disagree.
- Inspect nearby docs before inventing a structure.
- Keep planning-only tasks documentation-only.

If the current project is SOHE, also obey the SOHE `AGENTS.md` rules and active blueprint/wave docs. Do not reopen completed SOHE workstreams unless explicitly instructed.

## Documentation Location

Choose the smallest documentation location that fits the work.

Use a top-level docs workspace for large engines, reusable subsystems, cross-module architecture, or project-wide planning packages:

```text
docs/{feature-slug}/
```

Use a module-owned docs workspace for features tightly owned by an existing module:

```text
docs/{existing-module}/{planning-folder}/{feature-slug}/
```

Use a small note for narrow decisions:

```text
docs/{module-or-feature}/notes/{topic}.md
```

Use kebab-case for new folder and file slugs unless the repo already uses a different convention.

## Scaffold Tiers

Choose only the tier needed for the request.

### Tier 1: Planning Note

Use for small decisions that need a written trail but not a full docs workspace.

Example files:

```text
00_Planning_Note.md
01_Open_Questions.md
```

### Tier 2: Feature Planning Pack

Use for a medium feature owned by one module or product area.

Example files:

```text
00_Project_Charter.md
01_MVP_Scope.md
02_Design_Notes.md
03_API_UI_Contract.md
04_Implementation_Waves.md
05_QA_Checklist.md
```

### Tier 3: System Or Subsystem Planning Workspace

Use for large reusable subsystems, major refactors, platform work, or multi-module features.

Example structure:

```text
docs/{feature-slug}/
  README.md
  00_project/
    00_Project_Charter.md
    01_PRD.md
    02_MVP_Scope.md
    03_Open_Decisions.md
  01_domain/
  02_research/
  03_system_design/
  04_api_ui/
  05_implementation/
  06_quality_release/
```

Do not create every possible file. Start with the minimum useful set and expand only when the feature needs it.

## File Name Pool

Use this pool as optional source material. Follow the target repo's existing naming convention when one exists.

`00_project/`:

- `00_Project_Charter.md`
- `01_PRD.md`
- `02_MVP_Scope.md`
- `03_Demo_Story.md`
- `04_Open_Decisions.md`

`01_domain/`:

- `01_Domain_Model.md`
- `02_Terminology.md`
- `03_Business_Rules.md`
- `04_Workflow_Lifecycle.md`
- `05_Data_Ownership.md`
- `06_Safety_Rules.md`

`02_research/`:

- `00_Source_Report.md`
- `01_External_Standards.md`
- `02_Dataset_Notes.md`
- `03_Competitor_Notes.md`

`03_system_design/`:

- `01_System_Architecture.md`
- `02_Data_Flow.md`
- `03_Database_Architecture.md`
- `04_Auth_And_Permissions.md`
- `05_Service_Design.md`
- `06_Integration_Contract.md`
- `07_Security_And_Risk_Model.md`

`04_api_ui/`:

- `01_API_Contract.md`
- `02_Frontend_UX_Guidelines.md`
- `03_User_Flow.md`
- `04_Error_States.md`

`05_implementation/`:

- `01_Implementation_Roadmap.md`
- `02_Wave_Prompt_Pack.md`
- `03_Backlog.md`
- `04_CHANGELOG_APPLIED.md`
- `05_Codex_Handoff.md`

`06_quality_release/`:

- `01_QA_And_Safety_Checklist.md`
- `02_Risk_Register.md`
- `03_Release_Checklist.md`
- `04_Demo_Checklist.md`

## Required Planning Labels

Use these labels consistently:

- `DECISION REQUIRED`
- `USER APPROVAL REQUIRED`
- `ASSUMPTION`
- `OPEN QUESTION`
- `OUT OF SCOPE`
- `DO NOT IMPLEMENT YET`
- `IMPLEMENTATION NOTE`
- `VERIFICATION REQUIRED`

## Workflow

### Step 1: Inspect Existing Context

Read the repo instructions, current docs index, nearby module docs, active roadmaps, and any user-mentioned artifacts.

Do not assume a blank-slate architecture when the repository already has patterns.

### Step 2: Select The Scaffold

Classify the request as a planning note, feature planning pack, or system/subsystem workspace.

If the feature name, owner area, documentation location, or scaffold tier is ambiguous, ask one concise clarification. Otherwise proceed with a reasonable choice.

### Step 3: Create Or Update Markdown Files

Create only planning documentation files.

Each new Markdown file should start with a repo-relative path header comment when the target repo uses that convention, for example:

```markdown
<!-- docs/example-feature/00_project/00_Project_Charter.md -->
```

Do not add comments to formats that do not support comments.

### Step 4: Ask One Discovery Round

Ask at most five high-value questions when discovery is needed.

Prefer questions that clarify:

- business goal or pain point
- target users or roles
- MVP scope versus future scope
- dependencies on existing modules or services
- data, permission, security, compliance, or safety constraints
- expected demo or validation path

After this discovery round, proceed using the repo context and engineering judgment.

For work too uncertain or broad to fit one planning pass, create a small investigation map before a full spec: list the decisions that block implementation, the evidence needed for each, and their dependency order. Resolve those decisions first; do not turn unknowns into a detailed roadmap.

### Step 5: Fill The Planning Docs

Each planning file should include:

- purpose
- scope boundaries
- decisions already made
- assumptions
- open decisions
- implementation-relevant details
- verification expectations

When domain terms are overloaded or disputed, add a concise terminology section that records the canonical term, meaning, and relevant edge case. Create an ADR only for a decision that is costly to reverse, surprising without context, and chosen after a real tradeoff.

Do not invent business rules, legal rules, medical claims, pricing models, data retention policies, authorization boundaries, or safety rules just to make docs look complete.

### Step 6: Require A Pre-Implementation Checkpoint

Before writing execution prompts or starting implementation, confirm these fields where relevant:

- Feature owner:
- MVP level:
- Input:
- Output:
- Permissions:
- Data storage:
- Review workflow:
- Out of scope:
- Demo path:
- User approval required items:

Mark unresolved fields with `DECISION REQUIRED` or `USER APPROVAL REQUIRED`.

### Step 7: Produce Execution Wave Prompts

When the planning docs are stable, create implementation wave prompts under the implementation section.

Each wave prompt should include:

- goal
- files or modules in scope
- files or modules out of scope
- acceptance criteria
- migration requirements, if any
- auth and permission requirements, if any
- validation or smoke steps
- instruction to obey the repo's local agent instructions

Prefer a vertical, end-to-end tracer slice when possible: a small change that crosses the necessary data, service, interface, and test layers and can be demonstrated or verified alone. Do not create waves that merely finish one horizontal layer unless that dependency is genuinely unavoidable.

Use "wave" terminology when the project already uses it. Otherwise "phase" or "milestone" is acceptable.

### Step 8: Maintain Handoff State

For long-running work, maintain a changelog or handoff file such as:

```text
05_implementation/CHANGELOG_APPLIED.md
```

Before writing the next execution prompt, read the changelog and current repo state.

## Guardrails

- Do not modify implementation code during planning-only tasks.
- Do not create documentation files from exploratory conversation alone unless the user asked to create planning docs.
- Do not use this workflow for tiny fixes or already-approved implementation tasks.
- Do not redesign domain rules, roles, permissions, schemas, data ownership, safety behavior, or pricing rules without explicit user approval.
- Do not use old specs to override newer active planning docs.
- Keep docs useful for execution; avoid decorative documents that do not guide decisions, implementation, or verification.
