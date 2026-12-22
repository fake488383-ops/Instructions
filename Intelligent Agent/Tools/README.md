# Shared Tools Library

This is the one central storage location for managed tools used by the connected IDE AI Agent and all 25 Engineers.

## Layout

- `Installed/<tool-id>/` — isolated installation directory for each managed tool.
- `Registry.json` — authoritative inventory of installed managed tools, package identity, version, install path and timestamp.
- `Installed/<tool-id>/intelligent-tool.json` — per-tool manifest written by Intelligent Brain.

Intelligent Brain creates `Installed/` when the first installation is requested. No Engineer-local Tools folders and no duplicate per-Engineer installations are permitted for managed tools.

## Request and installation lifecycle

1. An Engineer or IDE AI Agent identifies a real task-specific missing tool.
2. It invokes MCP `request_tool` with `tool_id`, exact PyPI `package`, pinned `version`, `requested_by` and a task-specific `reason`.
3. Intelligent Brain validates the request and directly installs the package into `Installed/<tool-id>/`.
4. Brain writes the manifest and updates `Registry.json`; the request and installer output are persisted in Brain's SQLite state.
5. The requesting Engineer/Agent verifies the installed version and performs a real invocation before using or reporting the tool as ready.

Use `get_tool_registry` to discover tools, `get_tool_request_status` to inspect a request, and `retry_tool_install` after a diagnosed installation failure.

## Supported installer and safety boundary

The initial Brain installer supports pinned Python packages from PyPI only. It uses the active Brain Python interpreter, pip `--target`, wheel-only resolution (`--only-binary=:all:`), an isolated staging directory, a 300-second timeout and no shell invocation. It does not execute arbitrary URLs, source distributions/build scripts, EXE installers, desktop installers or browser extensions. Unsupported tool types must not be falsely marked installed; they need a separately designed and verified installer adapter.

A successful package installation is not proof that a tool works. Verify its version, import/launch and task-relevant invocation. Failed installation attempts and their output remain available in Brain request history. Never overwrite an existing tool directory automatically.
