# Dev Best Practices

Version 4 alpha — nine domain skills. Local Claude Code and Copilot smoke tests reported successful; Codex and comparative evaluation pending.

Use native agent capabilities for ordinary implementation, debugging and testing.
Use domain skills for significant decisions and focused reviews.

| Skill | Scope |
| --- | --- |
| architecture | Design or assess significant software architecture decisions and boundaries. |
| security | Design security controls or perform focused application security reviews. |
| api | Design or review API contracts, compatibility and versioning. |
| data | Design data models or plan and review data and schema migrations. |
| ux | Design or audit information architecture, interaction, AI UX, visual systems or accessibility. |
| llm | Design or review LLM applications, RAG, agent architectures and evaluation. |
| operations | Design or review deployment pipelines, infrastructure and observability. |
| performance | Investigate measured performance problems and validate optimizations. |
| release | Assess release readiness or prepare a repository for public distribution. |

## Usage

[AGENTS.md](AGENTS.md) contains the shared engineering instructions and adaptive execution rules.
Use [scoped quality guidance](reference/quality-requirements.md) only as needed.
Run existing project tests, linters and scanners directly; no custom gate runner is required.

The existing plugin layout is retained for Claude Code and Copilot CLI.
Select a domain by natural language or its native skill invocation.
See [native installation and migration](docs/v4/installation.md) for a separate test checkout.
Marketplace installation and Codex runtime testing are pending.
Do not install this alpha over an existing production setup without review.

## Migration

- `design-app`, `review-arch` → `architecture`
- `design-secure`, `review-secure` → `security`
- `design-api` → `api`
- `design-data`, `design-migration` → `data`
- `design-ux`, `review-ux`, `design-ux-artifacts`, `review-ux-artifacts`, `tool-style`, `tool-a11y` → `ux`
- `design-llm`, `review-llm` → `llm`
- `design-observability`, `design-cicd`, `design-iac` → `operations`
- `tool-perf` → `performance`
- `review-app`, `design-public`, `review-public` → `release`
- Debug and test: native agent and project checks.
- Meta skills: native discovery, Git and existing CI; manual migration documented.

Original workflows remain in Git history. Project exceptions must be preserved.
See [reduction review](docs/v4/reduction-review.md) and [implementation](docs/v4/implementation.md).

## Maintenance

Run `bash scripts/validate-skills.sh` and existing CI checks.
Use [research basis](docs/skill-research-basis.md) for historical sources.
