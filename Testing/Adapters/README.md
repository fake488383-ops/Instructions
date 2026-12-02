# Agent Execution Adapters

This directory is intentionally separate from the Testing Engine core.

An adapter bridges the provider-neutral Testing Engine contract to one real coding-agent runtime. It is responsible for capability discovery, real session dispatch, session identity, status retrieval, output collection, cancellation/timeouts where supported, and normalized evidence.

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
