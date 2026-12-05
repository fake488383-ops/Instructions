# Host AI Agent Runtime Adapter Template

This template is for a provider-specific bridge between the active coding-agent host and the Governance Engine. It is **not** an external-service adapter for Jira, Azure DevOps, GitLab, or similar APIs.

## Components
- `adapter.py`: provider-neutral wrapper that loads the provider bridge.
- `manifest.template.json`: metadata template for a detected host provider.
- `bridge.py`: provider-specific implementation created only when the active host exposes documented, callable runtime interfaces.

## Safe setup
1. Detect the actual host, version, permission boundary and supported runtime interfaces.
2. Reuse an existing provider adapter when its identity and source fingerprints still match.
3. The current `AdapterFactory` discovers and loads existing adapters; it does **not** generate provider folders or provider-specific `bridge.py` implementations.
4. Create a provider bridge only when its required methods can be implemented from documented interfaces genuinely callable by the active host. Otherwise report `BLOCKED/NOT VERIFIED`; do not create a placeholder bridge.
5. Keep provider files under `Governance Engine/Adapters/<provider-id>/`, keep credentials outside the repository, and preserve host permissions.
6. Verify a live handshake, real dispatch, runtime-issued session ID, completed status and retrievable output before reporting the adapter connected.

A template, manifest, imported module, CLI executable or generated file is not proof of a live connection. Never simulate sessions or claim unsupported capabilities.
