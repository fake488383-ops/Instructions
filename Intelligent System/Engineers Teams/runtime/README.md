# Intelligent Development Framework — Runtime

## One-command entry point

From the project root, run:

```powershell
python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .
```

`Follow AGENTS.md` is the only user instruction required. The active agent validates the 14-role registry, discovers the project, runs framework test suites, initializes framework-owned runtime state and verifies local readiness.

## Single MCP connection

The shared MCP service at `Intelligent System/MCP Server/server.py` is the only framework connection configured in compatible AI Agents. Configure it through the matching example under `Intelligent System/Agent Adapters/config_templates/`.

The active Agent verifies the live client connection by invoking `framework_status` and `list_engineers`. Local bootstrap cannot independently prove that a host MCP client is connected, so it reports MCP client status as `NOT VERIFIED` until those tools are called successfully.

MCP provides Engineer discovery, task assessment, task ledger, handoff records, verification evidence and Governance completion gates. It does not execute product code, run arbitrary shell commands or spawn provider subagents.

Where the host exposes documented native subagent/session tools, the active Agent may use them directly. Otherwise it coordinates the selected Engineer roles in its own session, clearly distinguishing role-based work from independent agent sessions. No separate Connection Bridge, host adapter, provider connection or duplicate runtime is required.

## Runtime state and self-repair

Framework-owned caches, readiness reports and transient logs stay under `Engineers Teams/.runtime/`; this directory is ignored by Git. Automatic repair may recreate this runtime directory and rebuild derived indexes. It must not delete project source, Engineer instructions, user evidence or unrelated data.

## Exit status

- `0`: local framework validation is READY.
- `1`: bootstrap execution error.
- `2`: one or more local framework checks failed.

A local READY result does not claim that the host's MCP client or optional native subagent features have been verified.
