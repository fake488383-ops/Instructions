# 16 Engineer Project Responsibility Map

## Project baseline
- AI assistant product: `OMNIXX`
- Qt 6 + Qt WebEngine; separate HTML/CSS/JavaScript/TypeScript frontend; C++ application backend; Python AI/automation.
- QML, Qt Quick and Qt Widgets are not part of the frontend architecture.

Governance assesses all 16 capability profiles and activates only relevant Engineers. Each selected Engineer autonomously discovers domain work and improvements, implements, performs basic self-checks and hands off evidence. QA Testing and QA Automation independently perform final QA in separate roles.

| # | Engineer | Domain ownership |
|---:|---|---|
| 1 | Requirements Engineer | Requirements, user journeys, acceptance criteria, constraints and traceability. |
| 2 | Software Architect & Technical Lead | Technical leadership, system architecture, boundaries, interfaces, dependencies, sequencing and integration. |
| 3 | UI/UX Engineer | User experience, interface design, accessibility, localization and visual-resource integration. |
| 4 | Frontend Engineer | HTML, CSS, JavaScript and TypeScript frontend implementation, UI state and Qt WebEngine integration. |
| 5 | Backend & API Integration Engineer | C++ backend services, application logic, APIs, provider connectivity and resilient service communication. |
| 6 | AI/ML Engineer | AI/ML behavior, model integration, Python agent intelligence, inference, planning and evaluation. |
| 7 | Data & Analytics Engineer | Data engineering, databases, pipelines, schemas, analytics, metrics and statistical evaluation. |
| 8 | Knowledge Engineer | Knowledge architecture, documentation, retrieval sources, metadata, provenance and freshness. |
| 9 | Security & Privacy Engineer | Application security, threat modeling, privacy engineering, data minimization, retention and consent. |
| 10 | Cloud, DevOps & Network Engineer | CI/CD, infrastructure, deployment, cloud when needed, networking, DNS, TLS and connectivity. |
| 11 | Build & Release Engineer | Build systems, compilers, SDKs, CMake/Ninja, configuration, packaging and release readiness. |
| 12 | Site Reliability Engineer | Performance, scalability, observability, reliability, incident response, recovery and capacity. |
| 13 | Code Quality & Review Engineer | Independent code review, correctness, maintainability, architecture consistency and regression-risk analysis. |
| 14 | QA Testing Engineer | Independent manual product verification, exploratory, functional, integration, end-to-end and regression testing. |
| 15 | QA Automation Engineer | Automated test engineering, frameworks, fixtures, CI quality gates and repeatable regression suites. |
| 16 | Robotics Engineer | Conditional robotics, embedded, Raspberry Pi and hardware-control development and validation. |

## Mandatory boundaries
- Every Engineer performs basic testing of its own changes.
- QA Testing Engineer owns independent final manual/product verification.
- QA Automation Engineer owns final automated testing and automation reliability.
- UI/UX Engineer owns design/accessibility/localization; Frontend Engineer owns frontend implementation.
- Cloud and Robotics work are activated only when task/project scope requires them.
- Site Reliability Engineer owns performance, observability and reliability; feature fixes stay with their domain owner.
- No Engineer claims another Engineer's independent sign-off.

## Evidence
Each activated Engineer reports scope, decisions, files changed, self-checks actually run, handoffs, risks and unresolved blockers. Only verified evidence can be marked PASS.
