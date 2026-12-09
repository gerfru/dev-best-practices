# Version 4 implementation

Baseline: `0fb1ec903ea21e4547bfd7e1ec6d383c420c832d`.

| Work | Status |
| --- | --- |
| Inventory and reduction review | Complete |
| Nine consolidated domain skills | Implemented |
| Shared core and adaptive execution | Implemented |
| Remove duplicate rule files and custom gate runner | Implemented |
| Native client installation and legacy project migration | Pending |
| Internal links, CI and reference currency checks | Pending verification |
| Controlled agent evaluations | Not run |
| Release | Pending |

Use existing project checks rather than a custom gate runner. Preserve specialized
references; historical rules and workflows are recoverable from the baseline commit.
The development branch is an alpha, not a validated release.
