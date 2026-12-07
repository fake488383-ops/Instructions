# Tool Manager

## Purpose

This folder is the single home for Intelligent System tool management. Keep the manager implementation, its documentation, approved tool catalog/configuration (currently maintained in code), isolated installations, caches, inventory, temporary files and manager-owned logs here.

## Files and runtime layout

- `tool_manager.py`: technology detection, task-aware tool planning, allowlisted package installation and reuse, verification, command execution, cleanup, health checks, resource snapshots, learning summaries and recovery guidance.
- `README.md`: this folder's ownership, storage layout and safety rules.
- `data/venv/`: isolated Python environment for approved QA tools.
- `data/installed_tools.json`: managed tool inventory, versions, usage metadata and bounded audit history.
- `data/pip-cache/`, `data/pyright-cache/`, `data/pyright-node-env/`, `data/tmp/`: manager-owned package and runtime caches.

Runtime data is created on demand and ignored by Git. Do not place installed tools, caches, logs or generated state in the Intelligent System root, the application project, or a user-wide/system-wide Python environment.

## Ownership and integration

- The MCP Server imports this module and exposes its approved functions to the connected AI Agent.
- QA Automation Engineer owns the automated test cases for this module; its test files remain in `../QA Automation Engineer/`.
- The connected AI Agent owns production-code changes and native build/application execution. Tool Manager supplies evidence-backed tool setup and QA results; it does not silently edit application source.
- The root `Intelligent System/requirements.txt` remains the single Python dependency source for the framework runtime.

## Safety

- Automatic installs are limited to the reviewed allowlist in `tool_manager.py`.
- Manual installs require an explicit approval token and user approval.
- Commands run with `shell=False` and bounded timeouts.
- Cleanup is preview-only by default and may remove only stale, managed, unpinned, unprotected allowlist packages.
- Never remove unknown packages, shared dependencies, project files, QA evidence or source files.
- Native C++/Qt, MSVC, CMake, Node.js and browser/UI tools remain host-managed unless a verified integration is added.
