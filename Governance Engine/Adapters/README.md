# Governance Engine Adapters

This is the permanent shared parent directory for provider-specific AI Agent runtime adapters.

- Keep each provider implementation in its own `Governance Engine/Adapters/<provider-id>/` subfolder.
- Create a provider subfolder automatically only when the active AI Agent/runtime is detected and a dedicated adapter is genuinely required.
- Multiple provider adapters may coexist here; do not place provider-specific adapters at the project root.
- Reuse and validate an existing provider adapter before creating or replacing files.
- Build adapters only against verified, documented host interfaces. Never claim `CONNECTED` without real runtime verification.
- Do not add placeholder provider folders or duplicate adapter implementations.
