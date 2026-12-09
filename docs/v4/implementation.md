# Version 4 implementation

Baseline: `0fb1ec903ea21e4547bfd7e1ec6d383c420c832d`.

| Work | Status |
| --- | --- |
| Inventory, reduction, nine domain skills | Implemented |
| Shared core and removal of redundant components | Implemented |
| Claude and Copilot local discovery | User smoke test reported successful |
| Native installation and migration instructions | Documented |
| Codex and existing project migration | Runtime tests pending |
| CI at e4bbcb0 | Passed |
| Full reference currency and semantic coverage | Pending |
| Controlled agent evaluations | Not run |
| Copilot central installation and instruction discovery | Accepted by maintainer |
| Release | Finalization in progress |

Use existing project checks. No custom installer or runner is needed.
This document records the historical consolidation phase. The consolidated architecture now targets v5.0.0; Copilot UAT accepted; remaining compatibility tests are documented.
