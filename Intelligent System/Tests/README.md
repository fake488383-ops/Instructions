# Intelligent System Tests

## Test files currently present

- `Unit/test_core_modules.py` — Core service behavior and safety boundaries.
- `Integration/test_core_workflow.py` — planning, diagnosis, recovery-plan, activity and evidence flow.
- `Integration/test_governance_workflow.py` — Governance supervision, evidence review and explicit event health.
- `MCP/test_server_contract.py` — static AST checks for required MCP tool declarations and wiring.
- `Security/test_policy_boundaries.py` — destructive-action approval and self-improvement safety boundaries.

Run from the `Intelligent System` directory:

```powershell
python -m unittest discover -s Tests -p "test_*.py" -v
```

**Current verification status:** Unit, Integration, static MCP-contract and Security suites passed in GitHub Actions run #65. This does not prove a live MCP host handshake or real IDE visibility.

## Remaining live tests

- `MCP/`: The in-process MCP server dispatch/activity/result/governance flow passed in CI. Actual stdio handshake, external host tool discovery and host-to-server tool-call round trips remain NOT VERIFIED.
- `End-to-End/`: dispatch a real task, receive host activity events, report results, review evidence, and verify failure/recovery behavior.
- Host diagnostics: obtain real Terminal, VS Code Problems and Debug Console evidence where supported. Unsupported/unavailable surfaces remain NOT VERIFIED.

Keep transient logs and test output out of source control unless explicitly required.
