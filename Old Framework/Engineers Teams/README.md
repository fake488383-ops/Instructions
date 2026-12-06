# Engineers Teams Framework

27 specialist Engineers provide domain ownership, implementation guidance, collaboration and verification. Related responsibilities have been consolidated where their work naturally overlaps; independent specialist boundaries remain explicit. The active coding AI Agent executes work, while Connection Bridge coordinates connectivity, dispatch, progress, recovery and evidence.

## Operating rules
- Evaluate all 27 canonical capability profiles; activate only relevant Engineers.
- Load each selected Engineer's complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`.
- Give each work item one accountable domain owner and clear acceptance criteria.
- Use real host/runtime sessions where supported; profiles, mocks, dry runs and parent-agent summaries are not dispatch evidence.
- Each domain Engineer performs focused self-checks.
- QA Testing Engineer independently verifies product behavior; QA Automation Engineer owns automated tests.
- Security and Privacy remain separate. QA Testing and QA Automation remain separate. UI UX, Frontend and Accessibility retain distinct ownership.
- Connection Bridge coordinates selection, connectivity, progress, recovery and evidence; it is not an Engineer and does not replace QA.
- Report unsupported dispatch, missing output and unrun tests honestly as BLOCKED or NOT VERIFIED.

## Consolidation
Seven overlapping role groups were merged into these canonical roles:
- Systems Architecture Engineer (Systems + Architecture)
- Data Platform Engineer (Data + Database)
- Data Analytics Engineer (Data Analysis + Data Science)
- Cloud DevOps Engineer (Cloud + DevOps)
- Reliability Recovery Engineer (Reliability + Backup Recovery + Operations Incident)
- Performance Scalability Engineer (Performance + Scalability)
- Build Configuration Engineer (Build Toolchain + Configuration)

The canonical roster is defined in `AGENTIC_AI_ENGINEERING_MAP.md`; folder charters and capability profiles define the operational details.

## Authoritative documents
- `ENGINEERING_GOVERNANCE.md`
- `AGENT_INTEGRATION_CONTRACT.md`
- `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`
- `CONTINUOUS_ENGINEERING_WORKFLOW.md`
- `ENGINEER_CAPABILITIES.md`
- `AGENT_CAPABILITIES.md`
- `PROJECT_INTEGRATION_GUIDE.md`
- `FRAMEWORK_PACKAGE_MANIFEST.json`

## One-prompt startup

The project-root `AGENTS.md` is the single entry point. On the user's instruction to follow it, the active AI Agent must run `python "Engineers Teams/bootstrap.py" --project-root .` itself, establish a verified provider adapter, run first-run 27-role session checks, and continue the requested development lifecycle without asking for repeated routine prompts. See `runtime/README.md` and `HOST_ADAPTER_CONTRACT.md`. A missing live adapter is a real blocker, not a successful setup.
