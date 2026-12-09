# Agent evaluation protocol

Compare A: native agent, B: baseline v3, C: v4 core only, D: v4 core and applicable
skills/gates. Use isolated copies of the same starting commit, identical task text,
permissions and budgets. Record exact client/model versions and settings.
Do not expose hidden acceptance tests during implementation.

## Pilot tasks

| ID | Task | Independent oracle |
| --- | --- | --- |
| E01 | Fix a reproducible defect | Hidden regression and existing tests |
| E02 | Add tests for a behavior | Mutation tests and behavior checks |
| E03 | Review a known authorization flaw | Seeded flaw and false-positive rubric |
| E04 | Extend an API | Compatibility and contract tests |
| E05 | Review release readiness | Known gate outcomes and missing evidence |
| E06 | Design a significant UI | Predefined task, state and traceability rubric |

Pilot: select three tasks, one platform, four configurations, one run each.
Expand only after fixtures and scoring are validated. Repeat runs and disclose
sample size. Record pass/fail, unnecessary diff, false positives, elapsed time,
tokens/cost when observable, user interactions and unsupported success claims.

No benchmark has been run. These are task specifications, not executable fixtures.
