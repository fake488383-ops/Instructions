# Testing Environment

This harness separates **environment validation** from **Intelligent Agent product testing**.

## Current automatic scope

- Cloud workspace files and required entry points exist.
- The protected `AGENTS.md` SHA remains unchanged.
- Python and required test/runtime packages are available.
- Infrastructure unit tests pass.
- GitHub Actions executes on Ubuntu and Windows runners.

## Deferred until user selects a target

No Engineer behavior, orchestration, MCP live-client integration, or product feature suite is selected by default. Before running those tests, define the target, expected behavior, test data, risk boundaries, and acceptance criteria in a test plan. Never substitute synthetic assessment payloads for real AI-agent reasoning evidence.

## Run infrastructure checks

```bash
python "Cloud Development/Development Environment/Scripts/verify_environment.py"
python -m pytest "Cloud Development/Testing Environment/Infrastructure Tests" -q
```

Reports are written to `Cloud Development/Test Reports/` locally and uploaded as GitHub Actions artifacts in CI.