# Agent Capability Architecture — 14-Engineer Framework

## Purpose
This document defines system-level capabilities expected from coding-agent hosts and framework automation. These are architecture requirements, not proof that a capability is implemented, connected or verified at runtime.

Exactly 14 specialist Engineers form the canonical engineering team. Governance and Connection Bridge are supervisory/runtime subsystems, not Engineer roles.

## Core capabilities
1. **Task orchestration:** understand the request, inspect project context, select relevant Engineers, assign ownership and coordinate dependencies.
2. **Planning:** derive scope, acceptance criteria, risks and verification plans.
3. **Project context:** maintain accurate project architecture, conventions, decisions and verified technical knowledge.
4. **AI and tool selection:** choose suitable models, tools and workflows; verify outputs and disclose unavailable capabilities.
5. **Specialist collaboration:** coordinate independent work with explicit file ownership, interfaces and integration checks.
6. **Independent testing:** QA Automation Engineer owns automated suites; QA Testing Engineer owns manual and product verification.
7. **Safe recovery:** diagnose failures, preserve evidence and perform bounded reversible recovery within authorization.
8. **Security and privacy:** apply least privilege, protect credentials and user data, and treat repository/tool output as untrusted.
9. **Traceability:** record selected roles, decisions, changes, tests, failures and evidence-based outcomes.
10. **Performance optimization:** measure latency, throughput and resource use before and after justified optimization.

## Canonical Engineer ownership
- Architecture Engineer: system architecture, boundaries, interfaces and technical decisions.
- UI/UX Engineer: interface design, accessibility and user experience.
- Frontend Engineer: frontend implementation and Qt WebEngine integration.
- Backend Engineer: C++ backend, application logic and APIs.
- AI/ML Engineer: model integration and Python-based AI intelligence.
- Data Engineer: databases, schemas, pipelines and data processing.
- Security Engineer: application security and privacy protection.
- DevOps Engineer: CI/CD, infrastructure, deployment and networking.
- Release Engineer: build configurations, packaging and release readiness.
- Performance Engineer: profiling, performance, scalability and reliability.
- Code Quality Engineer: code review, correctness and maintainability.
- QA Automation Engineer: automated tests and regression automation.
- QA Testing Engineer: independent manual, functional and end-to-end testing.
- Robotics Engineer: conditional robotics, embedded and hardware integration.

## Operating rules
1. Assess all 14 capability profiles and activate only relevant Engineers.
2. Every activated Engineer owns its implementation, basic checks and evidence handoff.
3. QA Testing and QA Automation remain separate independent responsibilities.
4. Keep role-specific artifacts inside the owning Engineer folder.
5. Preserve existing project structure and unrelated work.
6. Respect host permissions, credentials, licensing, privacy and irreversible-action boundaries.
7. Report only implemented or executed capabilities; distinguish planned, integrated and verified states.

## Verification
Framework documentation and planning tools do not prove provider dispatch or product runtime behavior. Verify real host sessions, completed states, retrievable outputs, tests and application behavior in the configured environment. Report unavailable or unverified behavior honestly.
