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

**Current verification status:** test files are committed but have not been executed in the target Python environment. Do not report PASS until the command is actually run and its output/exit code are captured.

## Remaining live tests

- `MCP/`: actual stdio handshake, complete tool discovery and successful tool-call round trips from the connected AI Agent host.
- `End-to-End/`: dispatch a real task, receive host activity events, report results, review evidence, and verify failure/recovery behavior.
- Host diagnostics: obtain real Terminal, VS Code Problems and Debug Console evidence where supported. Unsupported/unavailable surfaces remain NOT VERIFIED.

Keep transient logs and test output out of source control unless explicitly required.
