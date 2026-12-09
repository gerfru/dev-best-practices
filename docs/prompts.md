# Best-practice prompt templates

Use these optional, platform-neutral templates with your agent. Replace bracketed
placeholders with project-specific details. Keep tasks scoped and select relevant
skills only when they add value. The templates do not need to be installed or
loaded into permanent instructions.

For implementation tasks, state whether commits, pushes, deployment or other
external actions are authorized. Unless explicitly authorized, do not request
those actions. For review-only tasks, preserve the working tree. Ask for actual
verification evidence, not confidence claims.

These are practical starting templates, not independently benchmarked prompts.

## Project assessment

```text
Assess this project against [goal or intended use]. Inspect its architecture, data
flows, dependencies, security boundaries, tests and operational readiness where
relevant. Identify concrete problems with file and code references, rank them by impact
and likelihood, and distinguish confirmed findings from hypotheses. Run relevant
non-destructive checks where available. Recommend a prioritized set of improvements. Do
not edit files.
```

## Feature implementation

```text
Implement [feature] for [user or use case]. Acceptance criteria: [criteria].
Constraints: [interfaces, compatibility, scope]. Inspect the existing implementation and
select the smallest viable change. Use relevant skills where useful. Implement and
verify the feature using existing project tools, including tests for changed behavior
and affected critical paths. Report changes, actual test results and remaining risks.
Ask only when a consequential requirement or authorization is missing.
```

## Review and remediation

```text
Use the findings from [review or report] as input. Revalidate each finding against the
current code. Prioritize confirmed issues by risk and dependency, then implement the
authorized fixes within [scope]. Preserve unrelated behavior and avoid speculative
refactoring. Add regression tests and run relevant existing checks. Report each finding
as fixed, deferred, invalid or blocked, with supporting evidence. Do not silently expand
the scope.
```

## Bug fix

```text
Investigate and fix [symptom], observed under [conditions]. Expected behavior:
[expectation]. Reproduce the issue where feasible, identify its root cause and implement
the smallest effective correction. Add a regression test that fails before and passes
after the fix where practical. Run affected existing checks. Explain the cause,
correction and any unverified assumptions.
```

## Refactoring

```text
Reduce [specific complexity or maintenance problem] within [scope] while preserving
observable behavior, interfaces and data compatibility. Establish the relevant baseline
before editing. Prefer small changes and existing abstractions; do not introduce new
dependencies without justification. Verify behavioral equivalence with existing and
targeted tests. Report the measurable improvement where possible and any trade-offs.
```

## Architecture decision

```text
Evaluate [decision] given [requirements, constraints and quality attributes]. Inspect
the current architecture and compare viable options, including keeping the current
approach. Explain relevant trade-offs, cost, migration implications and reversibility.
Recommend an option with concrete evidence and state assumptions. Record an ADR only if
appropriate to the project. Do not implement the decision.
```

## Security assessment

```text
Assess [system or component] for [security concerns] within [authorized scope]. Identify
assets and trust boundaries. Inspect relevant code and configuration, and run safe
existing checks where appropriate. Validate reachability and impact of suspected
weaknesses. Report severity, evidence, remediation and verification limits. Do not
expose secrets, test live credentials, modify files or perform intrusive testing.
```

## Test and validation

```text
Evaluate and improve verification of [behavior or component]. Identify critical paths,
boundary cases and missing regression coverage. Add focused behavior-based tests using
existing project conventions. Do not weaken existing tests or change production behavior
to make tests pass. Run relevant checks and distinguish passed, failed and unexecuted
tests. Report remaining gaps.
```

## Release readiness

```text
Assess whether [version or change set] is ready for release against [acceptance
criteria]. Inspect actual build, test, security, compatibility, migration and
operational evidence as relevant. Run safe existing checks where available. List
blockers, residual risks and missing evidence separately; provide a justified readiness
recommendation. Do not modify files, deploy, publish or create a release.
```

## Project takeover

```text
Build an evidence-based understanding of [project] for [maintenance or handover goal].
Identify entry points, architecture, dependencies, data and configuration flows,
development setup, tests, deployment and operational constraints. Distinguish documented
behavior from observed behavior. Identify knowledge gaps and a prioritized onboarding
plan. Do not modify files or expose credentials.
```
