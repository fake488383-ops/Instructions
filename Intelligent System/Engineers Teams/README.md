# Engineers Teams Framework

Exactly 14 canonical specialist Engineers operate as autonomous domain owners. Each independently analyzes its assigned work, completes its domain responsibilities, performs basic checks and hands off traceable evidence.

## Folder organization
- The 14 named Engineer folders contain each role's charter, capability profile and role-specific resources.
- Shared governance documents, schemas, registry and project-discovery utilities stay directly under `Engineers Teams/` because they apply across the whole team.
- `runtime/` contains framework bootstrap, local runtime state and self-repair utilities.
- `tests/` contains shared framework tests.
- QA-specific scripts, tests, configuration and reports stay inside their owning QA Engineer folders.
- MCP client connection examples live in `Intelligent System/Agent Adapters/`; the single shared MCP service lives in `Intelligent System/MCP Server/`.
- Core planning, execution contracts, quality planning and knowledge policy live outside the Engineer roster in `Intelligence Engine/`, `Execution Engine/`, `Testing Engine/` and `Memory & Knowledge Engine/`. These are framework components, not additional Engineer folders; QA Testing Engineer and QA Automation Engineer retain their distinct responsibilities.
- Do not create a separate Connection Bridge folder, host adapter layer or duplicate provider connection.

## Active MCP runtime roster
- The original 14 Engineer folders in `Engineers Teams/` are preserved as the canonical source copy.
- Identical role folders and all role-specific files are copied to `Intelligent System/Development Engineers/`; this is the active roster loaded by the MCP Server.
- Keep the two copies synchronized whenever a charter, profile or role-owned resource is intentionally changed. The package manifest records the active runtime path.

## Operating rules
- Governance evaluates all 14 capability profiles and activates only relevant Engineers.
- Each activated Engineer receives its complete `ENGINEER.md`, `CAPABILITY_PROFILE.json` and relevant shared project context.
- Each Engineer owns implementation and basic testing within its domain.
- QA Testing Engineer independently performs manual/product verification.
- QA Automation Engineer independently owns automated tests, regression automation and test-pipeline quality.
- QA Testing and QA Automation remain separate; neither replaces domain Engineers' basic self-checks.
- The active AI Agent connects to the framework through the shared MCP Server and coordinates Engineer work using the MCP tools and complete role instructions.
- MCP is the single framework connection. It provides discovery, task tracking, handoffs, verification records and completion gates. It does not itself spawn independent provider subagents or execute product code.
- Where the host offers native subagents, the active AI Agent may use them directly. Otherwise, the active AI Agent performs the selected Engineer workflows in its own session without pretending independent sessions exist.
- Report unsupported host-native subagent capabilities honestly; they do not block the MCP connection or local framework readiness.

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

The bootstrap validates the 14-role registry, required files, role index, project discovery, framework tests and safe self-repair. It reports local framework readiness separately from the live MCP client connection. The active AI Agent verifies the MCP client by calling `framework_status` and `list_engineers`.

A successful MCP connection does not prove native independent subagent support. Use the host's documented native subagent features when available; otherwise keep Engineer ownership, work packets, checks and handoffs within the active Agent session. Never fabricate sessions or outputs.

See `runtime/README.md` and `../AGENT_ROADMAP_AUTOMATION.md`.
