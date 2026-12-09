# V4 reduction review

Baseline: 0fb1ec903ea21e4547bfd7e1ec6d383c420c832d

Reviewed all 29 original SKILL.md documents (workflow, scope, headings and reference
requirements). Decisions are design hypotheses, not measured agent performance.
Reference documents have not been independently fact-checked in this review.

| Current skill | Proposed disposition | Preserve | Remove or simplify |
| --- | --- | --- | --- |
| design-app | Merge → architecture | Stack trade-offs; ADRs | Drop fixed stack and setup checklist |
| design-api | Keep → api | Contract compatibility; versioning | Drop universal style prescriptions and mandatory report |
| design-secure | Merge → security | Threat model; crypto; trust boundaries | Drop universal design trigger and fixed report |
| design-data | Merge → data | Access patterns; normalization; indexes; CQRS | Drop generic schema workflow |
| design-migration | Merge → data | Expand-contract; CDC; consistency; rollback | Keep migration mode distinct |
| design-ux | Merge → ux | HAX; PAIR; GenAI trust and control | Load AI-specific guidance only for AI features |
| design-ux-artifacts | Merge → ux | IA; task models; traceability; state matrix | Drop compulsory full artifact chain |
| design-llm | Merge → llm | Integration patterns; eval design; RAG | Drop fixed metric targets and mandatory tooling |
| design-observability | Merge → operations | SLO/SLI; burn rates; incident response | Drop universal thresholds |
| design-cicd | Merge → operations | Deployment strategy; DORA; rollback | Drop fixed pipeline and environment choices |
| design-iac | Merge → operations | State safety; drift; GitOps; module tests | Drop fixed infrastructure stack |
| design-public | Merge → release | Publication blockers; licensing; history; supply chain | Combine with public review; never rewrite history automatically |
| review-app | Merge → release | Cross-domain readiness and evidence | Drop six mandatory subagents and broad competing triggers |
| review-arch | Merge → architecture | ATAM; coupling; quality attributes | Drop compulsory report and ratings |
| review-secure | Merge → security | Vulnerability evidence; compliance mapping | Keep focused audit mode; drop generic report |
| review-ux | Merge → ux | HAX/PAIR audit; dark patterns | Keep AI-specific review mode |
| review-ux-artifacts | Merge → ux | Structural audit; traceability; template detection | Combine with structural design |
| review-llm | Merge → llm | Failure patterns; OWASP LLM; eval coverage | Combine with design; preserve independent review mode |
| review-public | Merge → release | History scan; PII; platform settings; supply chain | Deduplicate publication checks; no live credential testing |
| tool-debug | Retire → native/core | Reproduction and regression evidence | Generic debugging workflow redundant by design hypothesis |
| tool-test | Retire → native/core | Behavior tests; boundaries; risk-based coverage | Keep principles in core; no separate trigger |
| tool-style | Merge → ux | Design tokens; visual patterns | Native CSS implementation; retain design system criteria |
| tool-a11y | Merge → ux | WCAG checks; keyboard; screen reader | Explicit accessibility-only mode and evidence limits |
| tool-perf | Keep → performance | USE; profiling; Bentley rules | Require measurements rather than mandatory report |
| meta-install | Retire → native installation | Preserve project exceptions and migration markers | Replace only after safe native migration verified |
| meta-drift | Retire → git/diff | Version and exception awareness | Use deterministic comparison if needed |
| meta-sync | Retire → CI | Canonical source consistency | Use existing validator; remove duplicate sources |
| meta-help | Retire → README/native discovery | Skill index | No interactive menu needed |
| meta-create-skill | Retire → contributor guide | Source verification and skill evaluation | Keep authoring checklist; no runtime skill |

## Target

Nine domain skills: architecture, security, api, data, ux, llm, operations,
performance, release. Retire seven generic/meta skills after migration checks.
Keep separate modes within merged skills and load only relevant references.
If discovery or quality degrades, split the affected domain again.

## Implementation constraints

- Preserve original version in Git history; do not copy all old workflows into the new active package.
- Keep specialized references and verify their relative links before deleting old paths.
- Do not silently drop old commands: document migration mapping and breaking changes.
- Reduce permanent rules to one canonical core; generate adapters only as needed.
- Remove the experimental quality-gate runner if native project commands suffice.
- Retain existing CI checks; verify actual compatibility with all three clients.
- Measure active skill count, instruction bytes, duplicated files and task outcomes.
- Do not claim measured improvement before controlled evaluation.

## Status

Analysis completed; consolidation and native migration not yet implemented.
