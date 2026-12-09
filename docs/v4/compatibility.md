# Compatibility status

| Check | Evidence |
| --- | --- |
| Claude Code local skills | User reported successful VS Code smoke test |
| Copilot local skills | User reported successful VS Code smoke test; user-scope plugin showed 9 skills and 9 commands on master |
| Codex local skills | Not tested |
| Plugin marketplace installation | User-scope VS Code installation and candidate update observed |
| Shared plugin instructions | VS Code Copilot: engineering rule visible at User scope; Copilot reported automatic loading |
| Migration of existing projects | Not tested |
| CI at e4bbcb0 | Run 48327633091 passed lint, links, skill validation and gitleaks |

## Acceptance evidence (2026-12-09)

The maintainer accepted the practical Time Series review (mixed legacy and new
skills) and the central Copilot installation test in PulseBase. Screenshots
showed the engineering rule attributed to plugin dev at User scope and no
workspace rules in the customization inventory. Copilot reported one loaded
engineering block, nine domain skills available on demand, and no local
AGENTS.md, CLAUDE.md or Copilot instruction file. This supports acceptance of
the Copilot workflow; automatic context injection was not independently traced.
Full migration, rollback, Codex and other harnesses remain untested.
Controlled comparative evaluation has not been run.

Client version was not recorded. See the [Quick Start](../../README.md#quick-start) and [migration guide](../migration.md).
