# Engineers Teams Framework

Exactly 16 canonical professional Engineers operate as autonomous domain owners. Each independently analyzes the task, discovers all responsibilities and improvements in its domain, implements, performs basic self-checks, fixes domain defects and hands off evidence.

## Operating rules
- Governance evaluates all 16 capability profiles and activates only relevant Engineers.
- Each activated Engineer reads its complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`.
- Each Engineer owns implementation and basic testing within its domain; routine steps do not need separate user instructions.
- QA Testing Engineer independently performs final manual/product verification.
- QA Automation Engineer independently owns automated tests, regression automation and test-pipeline quality.
- QA Testing and QA Automation remain separate. Neither replaces domain Engineers' basic self-checks.
- Connection Bridge coordinates verified host connectivity, dispatch, progress, recovery and evidence; it is not an Engineer and does not replace QA.
- Report unsupported dispatch, missing output and unrun tests honestly as BLOCKED or NOT VERIFIED.

## Canonical roster
1. Requirements Engineer
2. Software Architect & Technical Lead
3. UI/UX Engineer
4. Frontend Engineer
5. Backend & API Integration Engineer
6. AI/ML Engineer
7. Data & Analytics Engineer
8. Knowledge Engineer
9. Security & Privacy Engineer
10. Cloud, DevOps & Network Engineer
11. Build & Release Engineer
12. Site Reliability Engineer
13. Code Quality & Review Engineer
14. QA Testing Engineer
15. QA Automation Engineer
16. Robotics Engineer

## One-prompt startup
The project-root `AGENTS.md` is the single entry point. On the user's instruction to follow it, the active AI Agent must run `python "Engineers Teams/bootstrap.py" --project-root .`, establish a verified provider adapter, validate all 16 Engineer folders/charters/profiles and continue the requested lifecycle without repeated routine prompts. See `runtime/README.md` and `HOST_ADAPTER_CONTRACT.md`. A missing live adapter is a real blocker, not successful setup.
