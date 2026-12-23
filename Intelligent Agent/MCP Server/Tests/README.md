# MCP Server Tests

- `conftest.py`: adds the MCP Server directory to the test import path.
- `test_capabilities.py`: tests discovery, bootstrap guidance, runtime status, and handshake behavior.
- `__init__.py`: marks Tests as a Python package.

Run from the repository root:

```powershell
python -m pytest "Intelligent Agent/MCP Server/Tests" -q
```

These tests must not modify `AGENTS.md`, change the Intelligent Agent runtime, or activate Engineers.
