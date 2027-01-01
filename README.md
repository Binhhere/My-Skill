# My-Skill

A personal collection of reusable AI-assisted software-development workflows, created and curated by Tran Khanh Binh (Binhhere). It documents how I turn product requirements into implementation plans, review quality and security, choose tools, and guide product delivery. These materials are practical working guides rather than claims of mastery of every technology.

## Quick Start

Each skill is a self-contained folder with a SKILL.md file and optional supporting references or scripts. Start with one relevant skill rather than installing everything.

### Install a skill in Codex

Clone this repository, copy the entire skill folder into your user-level Codex skills directory, then start a new Codex session in the project you want to work on. For example, install **during-coding**:

**PowerShell (Windows)**

    git clone https://github.com/Binhhere/My-Skill.git
    New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
    if (-not (Test-Path "$HOME/.agents/skills/during-coding")) {
        Copy-Item -Recurse "./My-Skill/skills/during-coding" "$HOME/.agents/skills/"
    }

**Bash (macOS/Linux)**

    git clone https://github.com/Binhhere/My-Skill.git
    mkdir -p ~/.agents/skills
    if [ ! -e ~/.agents/skills/during-coding ]; then
      cp -R My-Skill/skills/during-coding ~/.agents/skills/
    fi

These commands do not replace an existing installation. For project-only use, copy the skill to .agents/skills/ in the target project instead. See OpenAI's [skill installation guidance](https://developers.openai.com/api/reference/cli) and [explicit skill invocation examples](https://developers.openai.com/blog/eval-skills).

### Invoke a skill

In a Codex chat or CLI session, reference the installed skill by name:

> Use $during-coding to review the checkout workflow in this project. Identify missing states and propose a test plan before editing.

### Manage a collection of skills (Windows)

The [update-skill-repos](skills/update-skill-repos/) skill includes a PowerShell script for managing multiple skill repositories. From the folder containing your My-Skill checkout, copy the [example registry](skills/update-skill-repos/registry.example.json) and configure it with the paths to your own repositories. Preview the result first:

    cd My-Skill
    if (-not (Test-Path ../my-skill-registry.json)) {
        Copy-Item ./skills/update-skill-repos/registry.example.json ../my-skill-registry.json
    }
    # Edit ../my-skill-registry.json to reflect your local paths and repositories.
    & ./skills/update-skill-repos/scripts/update-skill-repos.ps1 -RegistryPath ../my-skill-registry.json -CheckOnly

After reviewing the results, run the command without -CheckOnly to update configured repositories and rebuild managed junctions. The script skips dirty repositories and preserves unmanaged links.

## Coding toolkit

| Skill | Purpose |
| --- | --- |
| [around-coding](skills/around-coding/) | Product planning, launch, growth, and commercial considerations. |
| [during-coding](skills/during-coding/) | Implementation workflow, interface development, code quality, testing and review. |
| [coding-infra-security](skills/coding-infra-security/) | Infrastructure, database, access control, cloud security and operational checks. |
| [coding-techstack-radar](skills/coding-techstack-radar/) | Technology and dependency selection, trade-offs, and legal or licensing checks. |

## Other personal skills

The `skills/` directory contains the active personal toolkits that are suitable for sharing. Each skill starts with a `SKILL.md` file; supporting references and scripts are included when they belong to the workflow. Original instructions have been translated or edited into professional English for readability. Skills that synthesize public learning materials identify their sources; attribution does not imply sponsorship or endorsement.

| Skill | Focus |
| --- | --- |
| [app-launch-checklist](skills/app-launch-checklist/) | Audit, plan, and prepare an application launch across demand capture, waitlists, beta testing, product analytics, feedback intake, lifecycle email, App Store or Play Store presentation, launch landing pages, go/no-go readiness, staged rollout, and post-launch learning. |
| [app-security-check](skills/app-security-check/) | Audit application repositories and deployed configurations for exploitable authorization failures, broken tenant isolation, unsafe RLS or security rules, user-editable privileged fields, missing server-side rate limits, exposed secrets, direct client calls to sensitive providers, and unbounded cost-abuse paths. |
| [compare-skills](skills/compare-skills/) | Find multiple relevant installed skills from different repositories, apply each skill independently to the same brief, and compare the resulting approaches or artifacts. |
| [directing-stickman-videos](skills/directing-stickman-videos/) | Use when turning copy, notes, articles, or topics into one-minute English stick-figure videos, kinetic line-animation explainers, motivational shorts, or Gemini Omni Flash prompt packages. |
| [flutter](skills/flutter/) | Build, implement, choose, or review Flutter UI transitions and Material motion. |
| [logo-design](skills/logo-design/) | Design, research, sketch, critique, refine, or build a logo, brand mark, wordmark, monogram, icon, favicon, or visual identity system. |
| [mobile-subscription-paywalls](skills/mobile-subscription-paywalls/) | Design, critique, and optimize mobile subscription paywalls, trials, pricing presentation, upgrade flows, win-back offers, and cancellation-adjacent experiences. |
| [product-localization](skills/product-localization/) | Add, audit, or complete a product language across application UI, marketing and policy websites, data exchange, server-delivered messages, authentication emails, and distribution channels. |
| [product-rewards-and-progress](skills/product-rewards-and-progress/) | Design, critique, and experiment with gamification in non-game digital products, including streaks, points, badges, leaderboards, progress loops, challenges, social competition, variable rewards, mastery feedback, and completion systems. |
| [update-skill-repos](skills/update-skill-repos/) | Check, clone, and safely update the Git repositories that supply locally managed Codex skills, then rebuild the generated skill catalog and junctions. |
| [visual-design-review](skills/visual-design-review/) | Critique and improve static visual communication such as social posts, posters, campaign graphics, editorial layouts, key visuals, presentation covers, and color-led compositions. |
| [yagni](skills/yagni/) | Apply YAGNI and the simplest-working-solution principle across planning, coding, writing, research, automation, and decision-making. |
| [youtube-strategy](skills/youtube-strategy/) | Apply and expand a reusable YouTube knowledge base when analyzing channel strategy, audience, content, Shorts, performance or creator education. |

## Use

Read the relevant skill and its references before applying the workflow. Adapt the guidance to the actual project and confirm current technical, security, legal or provider-specific claims against official documentation. These workflows do not replace testing, security review, or independent judgment. Figures, examples, and time-sensitive claims quoted or summarized in the original research notes are source-reported, not independent measurements or current legal advice.

## Attribution

The skill documentation credits its underlying research and learning sources where known. Third-party-derived material retains applicable license notices.

## License

Original workflows and supporting code authored by Tran Khanh Binh are available under the [MIT License](LICENSE). Third-party material remains subject to its original terms; see the [Flutter upstream notice](skills/flutter/LICENSE-UPSTREAM.txt) and attribution within individual skills. The MIT license does not grant rights to third-party source material.
