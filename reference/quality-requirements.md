# Scoped engineering guidance

MUST means an applicable mandatory requirement. SHOULD means a preferred practice
with justified exceptions. DEFAULT means an optional starting preference, not a mandate.
REFERENCE means decision support. Project requirements and applicable obligations govern.

| Domain | MUST where applicable | SHOULD | DEFAULT examples |
| --- | --- | --- | --- |
| Security | Secret protection, input validation, authorization, safe queries | Threat modeling, context-appropriate headers and scanning | Existing stack tools |
| API/data | Integrity, authorized compatibility changes, controlled migrations | Consistent errors, bounded collections, recovery tests | REST or other suitable contract |
| Architecture | Respect established boundaries | Simple architecture, documented trade-offs | Modular monolith |
| Delivery | Required checks, authorized release process | Reproducible builds, focused changes | Existing CI and package manager |
| Tests | Verify changed behavior and critical paths | Risk-based coverage, boundary tests | Existing test framework |
| Deployment | Protect credentials, data and exposed services | Least privilege, health checks, rollback | Existing deployment stack |
| Operations | No sensitive logs; meet service objectives | Structured logs, actionable telemetry | Existing monitoring |
| Accessibility | Meet applicable project and legal requirements | Semantic UI and manual accessibility checks | Existing accessibility tools |

Use detailed guidance in [application](app-best-practices.md),
[architecture](architecture-best-practices.md) and [delivery](github-best-practices.md)
references selectively. Named products, numeric thresholds and legal summaries in
historical references require applicability and currency checks.

The original condensed rules remain available at baseline commit
`0fb1ec903ea21e4547bfd7e1ec6d383c420c832d`. They are not active v4 instructions.
