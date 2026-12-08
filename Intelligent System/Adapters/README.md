# Adapters

This folder owns the shared universal adapter manager and dynamically generated host-agent profiles.

- `adapter_manager.py`: validates agent identity/capability reports and creates or updates profiles. Registration accepts `capability_evidence`; a capability is included in `verified_capabilities` only when the host provides non-empty evidence for that declared capability.
- `<agent-id>/adapter.json`: generated at runtime after the connected host agent registers through MCP.

Do not create provider-specific servers here. Host-specific MCP configuration and permissions remain controlled by the user and host application. Profiles are evidence records, not permission grants or protocol shims. Evidence is host-reported and must be checked by the host integration procedure; a label in `capabilities` alone never enables native dispatch. A connected profile also requires non-empty MCP handshake evidence.
