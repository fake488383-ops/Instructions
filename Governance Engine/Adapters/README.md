# Agent Execution Adapters

This directory is intentionally separate from the Governance Engine core.

An adapter bridges the provider-neutral Governance Engine contract to one real coding-agent runtime. It is responsible for capability discovery, real session dispatch, session identity, status retrieval, output collection, cancellation/timeouts where supported, and normalized evidence.

## Rules
- Inspect the installed provider version and its official/current runtime interface before implementation.
- Do not invent CLI flags, API methods, config locations or tool names.
- Do not treat a shell process that merely prints a role prompt as an independent AI session.
- Do not simulate session IDs or fabricate results.
- Preserve provider-native permissions and approval boundaries.
- Keep provider-specific code in its own subfolder.
- Report unsupported capabilities explicitly.

## Current state
Provider-neutral adapter contract is defined. OpenCode runtime binding remains pending inspection and a real local integration test. Therefore adapter status is DOCUMENTED, not RUNTIME-INTEGRATED.


## Automatic First-Use Adapter Setup

When `AGENTS.md` is followed, the active coding agent must identify itself and complete its own adapter integration rather than asking the user for a separate long prompt.

- Inspect the live host identity, exact version and supported tools/API. Do not infer identity from VS Code or from an installed extension list alone.
- Create the provider folder only when needed, using a stable lowercase provider ID under this directory. Reuse an existing provider folder and adapter if present.
- Read current official documentation and local help. Implement only operations that are actually exposed: discovery, dispatch, provider-generated session ID, status, output retrieval, timeout/cancellation where supported.
- Configure the provider using its documented settings and native credential store. Never place tokens, passwords, cookies or private keys in source files, logs or manifests.
- Run a harmless real integration test. Independent dispatch is verified only after two separate real sessions return different runtime-generated IDs and their own retrievable outputs.
- Write `runtime_capabilities.json` beside the provider adapter, following `provider_manifest.schema.json`. Store sanitized test evidence under `Governance Engine/Logs/`.
- Run `python "Governance Engine/bootstrap.py" --root .` again. Fix local implementation/configuration problems and retest. If the provider cannot expose a required operation, mark it unsupported and do not claim full readiness.

The currently active agent may use its native in-session tools for ordinary work even when it cannot expose a separate dispatch API. That is not independent multi-agent execution and must be reported separately. Switching hosts must not modify or break other provider adapters.
