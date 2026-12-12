# Autonomous Tool Management Engine

## Purpose
Provide each of the 23 non-QA Engineers with an independent, bounded tool lifecycle. Engineers discover requirements, choose domain-appropriate tools, install, verify, update, use, and retire them without asking the user for routine approvals.

## Components
- `tool_manager.py`: safe CLI for isolated Python and Node.js package environments.
- `TOOL & PERMISSION POLICY.md`: autonomy, permission boundaries, limits, lifecycle and cleanup rules.
- Each Engineer's `Tools/manifest.json`: domain profile and managed tool declarations.
- Each Engineer's runtime `Tools/inventory.json`: installed-tool inventory maintained by the manager.

## CLI
Run from the repository root:
```powershell
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" list
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" ensure --tool-id fastapi --manager pip --package fastapi
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" verify --tool-id fastapi
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" touch --tool-id fastapi
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" prune
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" update --tool-id fastapi
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" touch --tool-id fastapi
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" maintain
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Backend Engineer" prune --dry-run
```

## Current supported installation backends
- Python packages from the official PyPI index, installed into a dedicated per-tool virtual environment using binary wheels only.
- Node packages from the official npm registry, installed into a dedicated per-tool prefix with lifecycle scripts disabled.
- Other native/system tools must be accessed from an already provisioned host SDK or added through a separately reviewed backend. The manager never silently invokes OS-wide installers, sudo, or Administrator elevation.

## Important boundaries
A package environment is isolated from other Engineers but is not a complete OS sandbox. Package installation and imported code can still execute code with the connected AI Agent's user privileges. Run the host agent as a non-admin user and use OS/container sandboxing where stronger isolation is required. Never store secrets in tool manifests or logs.
