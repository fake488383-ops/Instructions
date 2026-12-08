# Adapters

This folder owns the shared universal adapter manager and dynamically generated host-agent profiles.

- `adapter_manager.py`: validates agent identity/capability reports and creates or updates profiles.
- `<agent-id>/adapter.json`: generated at runtime after the connected host agent registers through MCP.

Do not create provider-specific servers here. Host-specific MCP configuration and permissions remain controlled by the user and host application. Profiles are evidence records, not permission grants or protocol shims.
