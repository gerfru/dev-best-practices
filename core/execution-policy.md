# Adaptive execution

Classify work by impact, reversibility, data sensitivity and uncertainty, not line count.
Use the highest applicable level. Reassess if scope changes.

| Level | Criteria | Required work |
| --- | --- | --- |
| R1 | Local, reversible, low impact | Inspect, change, test |
| R2 | Feature, interface or substantial behavior change | Acceptance criteria, targeted plan, relevant skills, review and tests |
| R3 | Sensitive data, authorization, destructive migration, breaking interface or major operational risk | Risk analysis, recovery plan, required authorization, targeted implementation and independent verification |

A review or diagnosis request is read-only unless implementation is authorized.
An implementation request authorizes in-scope edits and ordinary local tests, not production
deployment, destructive operations or bypassing approval controls.
Use subagents only when supported and beneficial; otherwise review sequentially and disclose
the lack of independence. Do not require standalone design artifacts for routine changes.
Preserve existing project rules and documented exceptions. Report conflicts instead of silently
overriding security or integrity requirements.
