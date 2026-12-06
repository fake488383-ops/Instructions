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
`Autonomous Development System/AGENTS.md` is the single entry point. On the user's instruction to follow it, the active AI Agent must run `python "Autonomous Development System/Engineers Teams/bootstrap.py" --project-root .`, establish a verified provider adapter, validate all 14 Engineer folders/charters/profiles and continue the requested lifecycle without repeated routine prompts. See `runtime/README.md` and `HOST_ADAPTER_CONTRACT.md`. A missing live adapter is a real blocker, not successful setup.
