# 14 Engineer Project Responsibility Map

## Project baseline
- AI assistant product: `OMNIXX`
- Qt 6 + Qt WebEngine; separate HTML/CSS/JavaScript/TypeScript frontend; C++ application backend; Python AI/automation.
- QML, Qt Quick and Qt Widgets are not part of the frontend architecture.

Governance assesses all 14 capability profiles and activates only relevant Engineers. Each selected Engineer owns its domain implementation, basic self-checks and evidence handoff. QA Testing and QA Automation remain independent roles.

| # | Engineer | Domain ownership |
|---:|---|---|
| 1 | Architecture Engineer | System architecture, technical decisions, boundaries, interfaces, dependencies and integration. |
| 2 | UI/UX Engineer | User experience, interface design, accessibility, localization and visual resources. |
| 3 | Frontend Engineer | HTML, CSS, JavaScript, TypeScript, UI state and Qt WebEngine integration. |
| 4 | Backend Engineer | C++ backend services, application logic, APIs and provider connectivity. |
| 5 | AI/ML Engineer | AI/ML behavior, model integration, Python agent intelligence, inference and evaluation. |
| 6 | Data Engineer | Databases, schemas, data pipelines, storage and data processing. |
| 7 | Security Engineer | Application security, threat modeling, privacy, data minimization and protection. |
| 8 | DevOps Engineer | CI/CD, infrastructure, deployment, networking and environment automation. |
| 9 | Release Engineer | Build systems, compilers, SDKs, CMake/Ninja, packaging and release readiness. |
| 10 | Performance Engineer | Profiling, performance, scalability, observability, reliability and recovery. |
| 11 | Code Quality Engineer | Independent code review, correctness, maintainability and coding standards. |
| 12 | QA Automation Engineer | Automated test frameworks, fixtures, CI quality gates and regression suites. |
| 13 | QA Testing Engineer | Independent manual, functional, integration, end-to-end and regression testing. |
| 14 | Robotics Engineer | Conditional robotics, embedded systems and hardware-control development. |

## Mandatory boundaries
- Every Engineer performs basic checks of its own changes.
- QA Testing Engineer owns independent manual/product verification.
- QA Automation Engineer owns automated testing and automation reliability.
- UI/UX Engineer owns design; Frontend Engineer owns frontend implementation.
- DevOps and Robotics work are activated only when project scope requires them.
- Performance Engineer owns performance analysis; feature fixes stay with their domain owner.
- No Engineer claims another Engineer's independent sign-off.

## Evidence
Each activated Engineer reports scope, decisions, files changed, checks actually run, handoffs, risks and unresolved blockers. Only verified evidence can be marked PASS.
