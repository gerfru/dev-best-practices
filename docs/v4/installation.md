# Native installation and migration

Use a separate test checkout before changing an existing project. No custom installer
is required. Copy complete skill directories, including their references.

| Client | Project skill location | Instructions |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `CLAUDE.md` importing `AGENTS.md` |
| Copilot in VS Code (local sessions) | `.claude/skills/` or `.agents/skills/` | `AGENTS.md` |
| Codex | `.agents/skills/` | `AGENTS.md` |

For Claude and Copilot together, use one copy in `.claude/skills/`.
For Codex, use its native location; avoid duplicate skill discovery in clients
that scan both directories. Client versions and session types may differ.

## Windows smoke test

From a parent directory in PowerShell:

```powershell
git clone --branch develop/v4 https://github.com/gerfru/dev-best-practices.git devbp-v4-test
cd devbp-v4-test
New-Item -ItemType Directory -Force .claude/skills
Copy-Item -Recurse plugins/dev/skills/* .claude/skills/
bash scripts/validate-skills.sh
```

Open this checkout in VS Code. Reload the window and start a fresh agent session.
Check skill discovery and invoke a domain, for example architecture.
For an isolated Codex test, use a separate checkout and replace the destination
above with `.agents/skills/`. Do not copy both sets into the same test checkout.

## Existing projects

1. Commit or back up the existing instructions and skill directories.
2. Review the [migration map](../../README.md#migration).
3. Merge only applicable instructions from [AGENTS.md](../../AGENTS.md).
   Preserve project requirements, exceptions and existing Claude instructions.
4. Copy only desired domain skill directories to the native location. Stop on
   name collisions; review before replacing any existing directory.
5. Disable the old plugin or remove only confirmed obsolete framework-owned
   skill copies from discovery. Never delete unrelated skills.
6. Start a new session. Check discovery, relevant skill activation and a routine
   task that should not require any skill. Run existing project checks.
7. Roll back using the saved instructions and skill directories if needed.

Do not overwrite existing instruction files or remove old managed rule blocks
without reviewing the changes. No automatic migration or marketplace update is
validated for this alpha.

## Sources

- [VS Code Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Codex skills](https://developers.openai.com/codex/skills)
