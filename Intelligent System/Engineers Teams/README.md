# Engineers Teams Framework

Exactly 14 canonical specialist Engineers operate as autonomous domain owners. Each independently analyzes its assigned work, discovers routine responsibilities and edge cases in its domain, implements within its ownership, performs basic self-checks, fixes domain defects and hands off traceable evidence.

## Operating rules
- Governance evaluates all 14 capability profiles and activates only relevant Engineers.
- Each activated Engineer receives its complete `ENGINEER.md`, `CAPABILITY_PROFILE.json` and relevant shared project context.
- Each Engineer owns implementation and basic testing within its domain.
- QA Testing Engineer independently performs manual/product verification.
- QA Automation Engineer independently owns automated tests, regression automation and test-pipeline quality.
- QA Testing and QA Automation remain separate; neither replaces domain Engineers' basic self-checks.
- Connection Bridge coordinates verified host connectivity, dispatch, progress, recovery and evidence; it is not an Engineer and does not replace QA.
- Report unsupported dispatch, missing output and unrun tests honestly as BLOCKED or NOT VERIFIED.

## Canonical roster
1. Architecture Engineer
2. UI/UX Engineer
3. Frontend Engineer
4. Backend Engineer
5. AI/ML Engineer
6. Data Engineer
7. Security Engineer
8. DevOps Engineer
9. Release Engineer
10. Performance Engineer
11. Code Quality Engineer
12. QA Automation Engineer
13. QA Testing Engineer
14. Robotics Engineer

## One-command startup
The project-root `AGENTS.md` is the only user-facing entry point. From the project root, run:

```powershell
python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .
```

The full bootstrap performs local registry, required-file, project-discovery, quality-gate and self-repair checks, then verifies the active host adapter through real dispatch and exact-session output retrieval. Do not add `--skip-host-dispatch` to a readiness run. That option is only for local development diagnostics and can never produce READY.

A CLI, MCP connection, configuration template or importable adapter is not proof of live dispatch. First-run readiness requires a supported provider-native adapter, a live handshake and 14 distinct real role sessions with completed states and retrievable outputs. A later unchanged run may reuse a previously verified role fingerprint but must perform a fresh live handshake.

If a provider adapter is missing, inspect documented host APIs and implement it only when the active host exposes a supported callable interface. Reuse healthy existing adapters and MCP configuration. Never invent provider APIs, simulate sessions or bypass host permissions, credentials, quotas or security controls.

See `runtime/README.md`, `HOST_ADAPTER_CONTRACT.md` and `../AGENT_ROADMAP_AUTOMATION.md`.
