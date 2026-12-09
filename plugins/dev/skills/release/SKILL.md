---
name: release
description: >
  Assess release readiness or prepare a repository for public distribution.
---
# Release

Choose release or publication scope. For release, inspect relevant existing test, build, architecture, security and operations evidence; use focused domain skills only when needed. For publication, check history for secrets and personal data, licensing, governance, platform settings and supply-chain controls. Never print secrets, test live credentials or rewrite history without explicit authorization. Report blockers, missing checks and residual risks; do not publish or deploy implicitly.

Follow project constraints and scope. Review-only requests do not authorize edits.
Report actual checks, results, uncertainties and blockers. Load only relevant references.

For publication, unresolved credential exposure or sensitive data is a blocker; recommend rotation through the authorized owner. Do not equate passing CI with security or release approval.

## References

- [design-public: industry-sources.md](references/design-public/industry-sources.md)
- [design-public: scan-checklist.md](references/design-public/scan-checklist.md)
- [review-public: industry-sources.md](references/review-public/industry-sources.md)
- [review-public: scan-checklist.md](references/review-public/scan-checklist.md)
