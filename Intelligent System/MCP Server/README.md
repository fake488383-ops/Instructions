# Intelligent System MCP Server

Single MCP stdio endpoint for compatible IDE AI agents.

## Current executable features

- Fixed registry of 25 Engineers.
- One independently installable Python assessment package per Engineer.
- Fixed-order team assessment through `run_engineer_assessments`.
- Status and package-discovery tools.

## Setup

Python 3.10+ is required. From the repository's `Intelligent System` directory:

```powershell
python -m pip install -r "MCP Server/requirements.txt"
python -m "EngineerRuntime.cli" --task "Review API security and database performance"
```

Configure the MCP client to launch `MCP Server/server.py` with Python and set `INTELLIGENT_SYSTEM_ROOT` to the absolute `Intelligent System` directory.

## Important implementation boundary

The current Python packages perform deterministic domain-signal assessment and evidence-contract validation. The team runner invokes all 25 packages in fixed order. This is a real executable assessment foundation, not a complete autonomous engineering workforce.

The following remain unimplemented and must not be reported as operational: autonomous code changes, domain-specific tool execution, dependency-aware parallel scheduling, persistence/resume, actual automated test execution, manual UI testing, recovery and rollback.

The QA packages currently assess test relevance and define evidence requirements; they do not launch an application or run tests by themselves.
