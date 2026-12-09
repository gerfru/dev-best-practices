# Dev Best Practices

Nine focused engineering skills and shared instructions for AI-assisted software
development. Use native agent capabilities for routine implementation, debugging
and testing. Use domain skills for significant decisions and focused reviews.

**Status:** Version 5.0.0. Central plugin installation and instruction discovery
confirmed in Copilot for VS Code during UAT. Claude Code local skill discovery
was reported successful. See compatibility status for remaining limitations.

## Quick Start

### Central installation in VS Code

Open Agent Customizations > Plugins > Manage Marketplaces and add
`gerfru/dev-best-practices` for the default branch. Install or enable
`dev` at User scope. Do not retain a second active installation of the same
plugin. Refresh the marketplace and update through the client, not Git pull.

The plugin includes shared engineering guidance in
`plugins/dev/rules/engineering.instructions.md`. Rule discovery in the Copilot VS Code harness was confirmed during UAT;
Copilot reported automatic activation in a project without local AGENTS.md.
Verify activation in your own harness. A visible rule alone is not evidence that it is always applied.
Check the Instructions inventory and actual request context in a fresh session.
If the rule is not applied, use the native user instruction mechanism: create a
user instruction via Agent Customizations, or use
`~/.copilot/copilot-instructions.md` in the Copilot harness. Merge the shared
rule body with existing personal instructions; do not overwrite them.
For Claude Code and Codex, use their native instruction locations until plugin
rule activation is confirmed. Do not assume portable always-on plugin rules.

Keep project-specific instructions in each project's AGENTS.md. Once the global
rule is verified, remove only duplicated framework text from local files.

### Standalone installation (alternative)

#### 1. Download the framework

In PowerShell, clone the default branch outside your target project:

```powershell
git clone --branch master https://github.com/gerfru/dev-best-practices.git devbp-v5
```

If you already have a checkout, use `git pull origin master` on that branch
instead. Keep the framework checkout separate from your target project.

#### 2. Install project skills

From the target project's root, set the path to the framework checkout and
select the native skill directory for your client:

| Client | Skill directory |
| --- | --- |
| Claude Code | `.claude/skills/` |
| GitHub Copilot in VS Code (local sessions) | `.claude/skills/` or `.agents/skills/` |
| Codex | `.agents/skills/` |

For Claude Code and Copilot together, one copy in `.claude/skills/` is sufficient
for the tested local setup. Avoid duplicate skill discovery.

Example for Copilot and Claude Code (Windows PowerShell):

```powershell
$framework = 'C:\path\to\devbp-v5'
$destination = '.claude/skills'
$skills = Get-ChildItem (Join-Path $framework 'plugins/dev/skills') -Directory
$collisions = @($skills | Where-Object {
    Test-Path (Join-Path $destination $_.Name)
})
if ($collisions.Count -gt 0) {
    throw "Existing skill directories found. Review before copying."
}
New-Item -ItemType Directory -Force $destination | Out-Null
$skills | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse
}
```

For Codex, set `$destination = '.agents/skills'` instead. Copy only the desired
skill directories if you do not need all nine. Each directory includes its
references. Do not copy both sets into the same test project.

#### 3. Add engineering instructions

If shared guidance is not centrally active, review [AGENTS.md](AGENTS.md) and merge applicable rules into your project's
`AGENTS.md`. Remove the framework-maintenance paragraph at the end; it applies
only to this repository. Preserve existing project requirements.

Claude Code users can add `@AGENTS.md` to their project-root `CLAUDE.md`.
Do not replace an existing instruction file. Existing legacy users should follow
the [migration guide](docs/migration.md).

#### 4. Verify discovery

Reload VS Code and start a new agent session. Check the skill list and try
`/architecture` or ask for an architecture review without file changes.
In Codex, check native skill discovery in the client before using a skill.

For testing this framework itself, run `bash scripts/validate-skills.sh` from
its checkout. This validator is not needed in target projects.

## Skills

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

Use natural-language requests or select a skill explicitly. Examples:

- Review the architecture for unnecessary coupling. Do not edit files.
- Assess the data pipeline for integrity and reproducibility.
- Investigate a measured performance bottleneck and verify any improvement.

Use [scoped quality guidance](reference/quality-requirements.md) as needed.
Run existing project tests, linters and scanners directly.

For reusable task instructions, see [best-practice prompt templates](docs/prompts.md).

## Engineering principles

The shared instructions define three levels of execution: routine, significant
and critical. Use the smallest change that satisfies the acceptance criteria.
Load only relevant skills and references. Report actual verification results.

## Compatibility

See [compatibility status](docs/v4/compatibility.md) for tested and untested
installation paths. Central installation and update were observed in Copilot
for VS Code. Other clients can use standalone installation; their full v5
marketplace migration and rollback have not been validated.

Official client documentation:

- [VS Code Agent Skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Codex skills](https://developers.openai.com/codex/skills)

## Migration

See the [migration guide](docs/migration.md) for the legacy-to-v5 mapping,
safe updates and rollback.

## Evaluation

See the [evaluation protocol](evals/README.md). No controlled benchmark results
are available yet.

## Contributing

Run `bash scripts/validate-skills.sh` and existing CI checks before proposing
changes. Consult the [research basis](docs/skill-research-basis.md) for historical
sources and the [implementation status](docs/v4/implementation.md) for open work.
New skills require a distinct purpose and measurable benefit.

Pull requests should add at most 400 lines (excluding lockfiles and changelog).
For a justified exception, a maintainer records the reason in the PR and applies
the `size-exception` label. The label waives only the size limit; all other CI
checks and review requirements remain in force. Reassess the exception when the
PR scope changes.

## License

See [LICENSE](LICENSE).
