# Engineering instructions

- Inspect existing code, requirements and project conventions before editing.
- Make the smallest change that satisfies the acceptance criteria.
- Preserve interfaces and behavior unless the task authorizes a change.
- Avoid speculative features, dependencies and architecture changes.
- Protect secrets and sensitive data; validate input and enforce authorization at trust boundaries.
- Use safe parameterized queries and established security mechanisms where applicable.
- Protect data integrity; plan recovery for irreversible changes.
- Test changed behavior and affected critical paths. Reproduce bugs where feasible.
- Do not weaken tests to obtain a passing result.
- Use existing project tools and report actual check results, limitations and residual risks.
- Apply relevant domain skills only when they add value. Load references selectively.
- Treat project-specific technology choices as constraints; generic preferences are not mandates.

## Execution

Classify by impact, reversibility, data sensitivity and uncertainty; reassess when scope changes.

- Routine: inspect, implement, test.
- Significant: define acceptance criteria, plan relevant work, implement, review and test.
- Critical: analyze risks, define recovery, obtain required authorization and independently verify.
  If independent verification is unavailable, state that limitation.

Review or diagnosis alone does not authorize edits. Implementation authorizes in-scope edits
and ordinary checks, not production deployment, destructive actions or bypassing approvals.
Use subagents only when beneficial and supported. Scale documentation to risk.

For this framework, run the existing skill validator before release. See
[implementation status](docs/v4/implementation.md) for outstanding validation.
