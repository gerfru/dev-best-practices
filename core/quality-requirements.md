# Rule classification

MUST: applicable mandatory requirement. SHOULD: recommended practice with justified exceptions.
DEFAULT: optional starting preference for new projects. REFERENCE: decision support.

| Domain | MUST where applicable | SHOULD | DEFAULT |
| --- | --- | --- | --- |
| Security | Secret protection, input validation, authorization, safe queries | Threat modeling, security headers appropriate to deployment | Stack-compatible validation and scanning tools |
| API/data | Integrity, compatibility unless authorized, controlled production migration | Consistent errors, pagination for large collections | REST, tRPC, query builder only when appropriate |
| Architecture | Respect established boundaries | Simple architecture, explicit trade-offs | Modular monolith, feature-based layout |
| Delivery | Required project checks, protected release process | Lockfiles for applications, small focused changes | pnpm, uv, Renovate |
| Tests | Verify changed behavior and critical paths | Behavior-based tests, risk-based coverage | Existing stack's test tools |
| Deployment | Protect credentials, data and exposed services | Non-root containers, health checks, rollback | Stack-compatible proxy and monitoring |
| Operations | No sensitive logs, meet project service objectives | Structured logs and relevant telemetry | Existing observability stack |
| Accessibility | Meet applicable project and legal requirements | Semantic UI, keyboard and assistive technology tests | Existing accessibility tooling |

Numeric thresholds and named products in legacy rules are reference/default guidance unless
adopted explicitly by the target project. Verify applicability and current standards.
Legacy sources: [essential rules](../claude/essential-rules.md),
[app rules](../claude/app-rules.md), [architecture](../claude/architecture-rules.md),
[GitHub rules](../claude/github-rules.md), and [reference library](../reference/).
