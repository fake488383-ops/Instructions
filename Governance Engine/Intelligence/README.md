# Intelligence

Owns Governance-side task planning, role assessment coordination and risk-based verification planning. It consumes task scope, acceptance criteria, project technology profile, Engineer capability profiles, change impact and prior verified test history.

Responsibilities:
- classify task type, impact and risk;
- derive relevant verification dimensions and edge cases;
- recommend applicable Engineers and QA involvement;
- identify missing acceptance criteria and coverage gaps;
- prioritize checks by severity, likelihood and blast radius;
- explain rationale and uncertainty.

It is the decision authority for Engineer selection and activation. It evaluates all 35 capability profiles, validates relevant roles against task scope, project context, dependencies and risk, and dispatches only selected Engineers through the verified host adapter. Neither the user nor individual Engineers choose the workforce. Retain factors and rationale with each decision. It does not claim tests ran or override actual test evidence.

## Independent Task Intelligence

Before execution, independently translate the user's request into a structured expected-action model. Do not simply copy the AI Agent's plan. Include user intent and constraints; acceptance criteria; required work items and dependencies; relevant canonical Engineers and why each is needed; each Engineer's expected responsibility, deliverables and evidence; required tools, adapters and integrations; QA, integration, security, privacy, build and release checks; and risks, uncertainty and permission boundaries.

Maintain a task coverage matrix mapping every requirement to its accountable Engineer, expected action, acceptance criteria, evidence source and verification status. Compare actual execution against this model throughout the run. Detect omitted actions and responsibility gaps early, not only at final review.

The Intelligence layer recommends and explains; it does not perform domain implementation or claim a planned action was executed. All implementation work is delegated to Engineers. Update the model when verified scope changes, retaining the reason and audit history.
\n\n## Task orchestration\n\n- `task_orchestrator.py` prepares the five-phase task plan, evaluates all 35 role profiles, creates a task-specific activation roster, and records ownership candidates, project context and QA discovery handoff.\n- This module plans and records requirements only; it does not dispatch real provider sessions, implement product changes or execute QA. The active host adapter and Governance controller own real dispatch and observation. Only selected roles are dispatched for ordinary tasks; all 35 real sessions are reserved for full-team audit/readiness mode.\n- QA Automation Engineer remains responsible only for automated test engineering; task lifecycle orchestration belongs to Governance Engine.\n