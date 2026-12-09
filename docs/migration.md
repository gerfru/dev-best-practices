# Migration from v3 to v4

Version 4 replaces 29 skills with nine domains. The old workflows remain in Git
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
validated for this alpha.


## Updates and rollback

Use a separate branch or backup before updating. Pull the desired framework
revision, compare installed skill directories with the source, then replace
only confirmed framework-owned directories. A recursive overwrite alone can
leave obsolete files behind. Preserve unrelated skills and project instructions.

For rollback, restore the backed-up instructions and skill directories and
re-enable the previous plugin if applicable. Restart the client and verify
discovery. Do not combine v3 and v4 skill copies for a comparative test.
