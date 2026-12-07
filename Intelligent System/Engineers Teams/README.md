# Engineers Teams Framework

Exactly 14 canonical professional Engineers operate as autonomous domain owners. Each independently analyzes its task, discovers responsibilities and improvements in its domain, implements, performs basic self-checks, fixes domain defects and hands off evidence.

## Operating rules
- Governance evaluates all 14 capability profiles and activates only relevant Engineers.
- Each activated Engineer reads its complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`.
- Each Engineer owns implementation and basic testing within its domain.
- QA Testing Engineer independently performs final manual/product verification.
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

## One-prompt startup
`AGENTS.md` at the project root is the single entry point. The framework lives in `Intelligent System/`. On the user's instruction to follow it, the active AI Agent must run `python "Intelligent System/Engineers Teams/bootstrap.py" --project-root . --skip-host-dispatch` for local framework validation, then follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` for any separately authorized host setup and live dispatch checks. Validate exactly 14 Engineer folders, charters and profiles. See `runtime/README.md` and `HOST_ADAPTER_CONTRACT.md`. Local bootstrap is not proof of a live provider connection.

## One-prompt startup — authoritative correction

The earlier local-only --skip-host-dispatch example is not the first-run integration procedure. On the user's instruction to follow the project-root AGENTS.md, the active AI Agent must complete setup autonomously: inspect the exact host, validate the framework, install/reuse MCP dependencies, merge/reuse the host's native MCP configuration, reload and verify MCP tools, then reuse or create/repair the provider adapter and verify real live dispatch.

Run python "Intelligent System/Engineers Teams/bootstrap.py" --project-root . without --skip-host-dispatch. If the first run is BLOCKED only because the provider adapter is missing or invalid, do not stop: inspect documented native host APIs, implement/repair the adapter when supported, configure it and rerun the full bootstrap. If a healthy adapter already exists, reuse it rather than creating another. Validate exactly 14 Engineer folders, charters and profiles and require real session IDs, completion states and retrievable outputs for first-run readiness. Report DEVELOPMENT READY only after all mandatory local, MCP and live-provider gates pass. If a host-only approval or capability is genuinely unavailable, report the exact blocker and minimum user-only action. See runtime/README.md, HOST_ADAPTER_CONTRACT.md and ../AGENT_ROADMAP_AUTOMATION.md.
