# AI Agent Integration Contract

## Startup sequence
1. Detect project root and active coding-agent host.
2. Read this package's `AGENT_ENTRYPOINT.md`.
3. Probe host capabilities using `config/agent_adapters.json`.
4. Validate that exactly 35 Engineer roles and their required files exist.
5. Load role registry and task orchestration policy.
6. Start in `hybrid_direct_bridge`; use sequential work unless real independent sub-agent support is verified.

## Per-task sequence
1. Convert user request into scope, acceptance criteria and affected domains.
2. Scan all 35 role profiles; select only relevant roles and dependencies.
3. Read each selected Engineer's complete charter and capability profile.
4. Assign one accountable owner per workstream; avoid conflicting file ownership.
5. Execute using the primary agent's actual tools or verified independent sessions.
6. Require Engineer self-check and traceable handoff.
7. Invoke QA Automation and QA Testing according to their separate responsibilities.
8. Run project-specific tests, build and real runtime/UI checks as applicable.
9. Fix defects, re-run failed checks and collect evidence.
10. Report PASS/FAIL/BLOCKED/NOT_CONFIGURED/NOT_VERIFIED truthfully.

## Host integration modes
- Native tools: preferred; use only advertised tools.
- MCP/API: use only configured, authenticated, documented endpoints.
- CLI: verify executable, version, auth and command behavior before relying on it.
- File-based: read role instructions and coordinate in task ledger; explicitly report that no independent Engineer process was launched.

## No false guarantees
A folder, prompt, adapter config, role profile or successful bootstrap does not prove live dispatch. A successful build does not prove the UI rendered. A launched process does not prove user-facing behavior. Every claim must cite the check and evidence that proves it.
