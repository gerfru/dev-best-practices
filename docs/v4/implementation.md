# Version 4 implementation

Baseline: 0fb1ec903ea21e4547bfd7e1ec6d383c420c832d

## Scope
Preserve the existing plugin and all domain knowledge until evaluated.
Use short shared instructions, scoped requirements, adaptive workflows, portable skills,
deterministic verification and controlled agent evaluations.

## Work packages
- AP0: Inventory and baseline; run existing CI.
- AP1: Classify rules and define shared core.
- AP2: Consolidate knowledge; verify sources and preserve exceptions.
- AP3: Pilot debug, test, security review, API design, app review and structural UX.
- AP4: Risk-based execution and escalation.
- AP5: Evidence-producing quality gates using existing project tools.
- AP6: Verify native integrations and implement safe installation and migration.
- AP7: Compare native, v3, v4 core and v4 full configurations.
- AP8: Regression, compatibility, migration and release.

## Decisions
Use AGENTS.md as shared entry point, with platform adapters where necessary.
Do not require new dependencies, subagents or documents for routine changes.
Keep legacy paths and behavior available until migration is verified.
Use technical evidence rather than agent confidence as acceptance criteria.
Do not release or remove existing skills before the evaluation and migration gates.

## Status
This branch is experimental. No agent benchmark or platform runtime test has been completed.
