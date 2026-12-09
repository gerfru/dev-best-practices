# Quality gates

Use existing project checks. Select relevant checks from tests, lint, type checks,
secret scanning, dependency scanning, architecture, API contracts, migrations,
accessibility and deployment. Do not install tools or change project policies implicitly.

The runner accepts an explicit JSON configuration of commands and runs them in a
selected project directory. Review commands before execution. Never use untrusted
configuration. Commands are executed without a shell. A failed or unavailable
required gate makes the runner exit nonzero. Results include actual exit codes
and separate stdout/stderr evidence; review evidence for secrets before sharing.

Example: python scripts/run-quality-gates.py quality-gates/example.json --project . --output gate-results

A passed gate proves only that the configured command returned zero, not that
the application is secure or compliant.
