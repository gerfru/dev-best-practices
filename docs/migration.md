# Migration to version 5

Version 5 replaces 29 skills with nine domains. The old workflows remain in Git
history. No automatic migration or marketplace update has been validated.

## Skill mapping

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


## Existing projects

1. Commit or back up the existing instructions and skill directories.
2. Review the mapping above.
3. Merge only applicable instructions from [AGENTS.md](../AGENTS.md).
   Preserve project requirements, exceptions and existing Claude instructions.
4. Copy only desired domain skill directories using the [Quick Start](../README.md#quick-start). Stop on
   name collisions; review before replacing any existing directory.
5. Disable the old plugin or remove only confirmed obsolete framework-owned
   skill copies from discovery. Never delete unrelated skills.
6. Start a new session. Check discovery, relevant skill activation and a routine
   task that should not require any skill. Run existing project checks.
7. Roll back using the saved instructions and skill directories if needed.

Do not overwrite existing instruction files or remove old managed rule blocks
without reviewing the changes. No automatic migration or marketplace update is
validated for this release candidate.


## Updates and rollback

Use a separate branch or backup before updating. Pull the desired framework
revision, compare installed skill directories with the source, then replace
only confirmed framework-owned directories. A recursive overwrite alone can
leave obsolete files behind. Preserve unrelated skills and project instructions.

For rollback, restore the backed-up instructions and skill directories and
re-enable the previous plugin if applicable. Restart the client and verify
discovery. Do not combine legacy and v5 skill copies for a comparative test.

## Version and distribution

The previous published repository release is v4.1.0; the older plugin manifest
used a separate version series (3.x). The consolidated replacement targets
5.0.0. Do not treat 4.0.0-alpha.1 as the stable release.

The default branch already contains the consolidation. Marketplace consumers
tracking it may have received those changes. Disable automatic updates in the
client during UAT. The marketplace default is set to false in this candidate;
this does not guarantee that existing client preferences change.

## Marketplace installations

For Claude Code, inspect the Installed and Marketplaces views via `/plugin`.
Record the installed version, scope and marketplace source. Disable marketplace
auto-update locally. Refresh the marketplace and update the named plugin only
when the intended candidate is available from the registered source. Restart
or reload the client and inspect the resulting skill inventory.

For Copilot CLI, inspect the current installation:

```bash
copilot plugin list
copilot plugin marketplace list
```

For a deliberately selected candidate source, refresh and update:

```bash
copilot plugin marketplace update gerald-dev-best-practices
copilot plugin update dev@gerald-dev-best-practices
```

Use the client's uninstall or disable function if the old plugin remains active
while testing standalone skills. In VS Code, inspect Agent Customizations >
Plugins and the active Copilot harness's plugin inventory separately where
applicable. Use its update, disable or uninstall action; restart the session.

Do not run an update from a marketplace that still points to an unintended
revision. For candidate testing, the native standalone path in the README
avoids this ambiguity. Verify plugin scope and version before and after updates.

## Standalone installations and managed instructions

Inspect project and user skill directories recognized by the active client,
including `.claude/skills`, `.github/skills` and `.agents/skills` where supported.
Legacy skill directories may use old names or dev-prefixed names. Confirm
ownership by inspecting SKILL.md and comparing against the prior installation.
Do not delete by name alone. Move confirmed obsolete copies into a backup
outside all discovery paths. Install complete candidate directories.

Review existing CLAUDE.md, AGENTS.md and Copilot instruction files for old
framework guidance. Compare any DEV-BEST-PRACTICES marked block to its original
version before removing it. Preserve project-specific modifications and merge
applicable shared instructions manually. Do not remove unrelated imports.

For Codex, follow the native standalone installation path; no legacy marketplace
migration has been verified for Codex.

## Rollback source

Use the original installed revision if known. The previous published repository
release is [v4.1.0](https://github.com/gerfru/dev-best-practices/releases/tag/v4.1.0).
Restore backed-up project files, select the previous plugin source or install
from a verified checkout if the client supports it, and verify discovery.
Do not assume the previous repository tag exactly matches every installed client.

## UAT acceptance

- Clean install discovers nine intended domain skills.
- Upgrade removes legacy framework skill discovery without removing custom skills.
- Project instructions and documented exceptions survive migration.
- A repeated migration does not introduce duplicates.
- A routine task and a domain review behave as expected.
- Rollback restores the prior usable installation.
- Record client version, installation scope, source revision and actual results.

Sources: [Claude Code](https://code.claude.com/docs/en/plugins/install),
[Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference),
[VS Code](https://code.visualstudio.com/docs/agent-customization/agent-plugins),
[Codex skills](https://learn.chatgpt.com/docs/build-skills).

## Shared instruction migration

The candidate packages a single shared rule derived from AGENTS.md. Verify its
activation in the active client before removing duplicated local guidance.
If unsupported, use native user instructions instead. Preserve project-specific
rules and avoid simultaneous copies of the same shared instructions.
