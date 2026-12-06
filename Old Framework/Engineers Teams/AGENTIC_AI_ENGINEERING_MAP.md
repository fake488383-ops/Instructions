# Agentic AI — 27 Engineer Project Responsibility Map

## Project baseline
- Overall project: `Agentic AI`
- AI assistant being developed: `OMNIXX`
- Current development and CI target: Windows 11 / `windows-latest`
- Application framework and rendering host: Qt 6 + Qt WebEngine
- Frontend: separate HTML, CSS, JavaScript and TypeScript files
- Application backend: C++
- AI and agent intelligence: Python
- QML, Qt Quick and Qt Widgets are not part of the frontend architecture.
- Ubuntu/Linux CI is not a current requirement.

This map defines the canonical 27 Engineer roles. Seven overlapping role pairs/groups have been consolidated into broader roles while retaining their distinct capabilities and verification duties. Each role's `ENGINEER.md` and `CAPABILITY_PROFILE.json` remain authoritative for its complete domain.

## How the team works
1. Technical Lead coordinates the team; Requirements Engineer defines scope and acceptance criteria.
2. Governance evaluates all 27 capability profiles in a read-only selection pass for each task. This does not start 27 Engineer sessions. Activate only the relevant Engineers.
3. Each selected Engineer reads its complete charter, capability profile, project profile and this map.
4. Every work item has one accountable domain owner, clear file boundaries, dependencies and acceptance criteria.
5. Engineers perform their own implementation and basic self-checks. QA Automation owns repeatable automated checks; QA Testing independently verifies product behavior and retests fixes.
6. Integrate, run relevant regression checks, and report only evidence-backed outcomes.
7. Review all 27 profiles; open sessions only for relevant roles. Activate all 27 only for a genuinely cross-domain audit or explicit user request.

## Consolidated roles
| No. | Engineer | Combined responsibilities |
|---:|---|---|
| 1 | Requirements Engineer | Functional/non-functional requirements, user journeys, acceptance criteria, constraints, traceability and change impact. |
| 2 | Technical Lead Engineer | Team coordination, accountable ownership, dependencies, sequencing, integration and delivery risks. |
| 3 | Systems Architecture Engineer | Combines Systems + Architecture: end-to-end system model, module boundaries, process/thread model, dependency direction, interfaces, Qt integration patterns, subsystem lifecycle and architecture decisions. |
| 4 | UI UX Engineer | OMNIXX workflows, dashboard information architecture, interaction patterns, visual consistency, usability and experience design. |
| 5 | Frontend Engineer | HTML, CSS, JavaScript and TypeScript implementation inside Qt WebEngine; frontend state, components and bridge calls. |
| 6 | Backend Engineer | C++ application services, business logic, native Windows integration, lifecycle, concurrency and stable frontend/AI interfaces. |
| 7 | AI ML Engineer | Python AI/agent reasoning, planning, tool use, model integration, memory behavior, evaluation, safety and inference workflows. |
| 8 | Data Platform Engineer | Combines Data + Database: ingestion, transformation, validation, synchronization, data contracts, schemas, persistence, indexes, migrations, transactions, integrity, lineage, backup compatibility and query performance. |
| 9 | API Integration Engineer | Approved model providers, external APIs and internal services; authentication, timeouts, retries, rate limits and versioned contracts. |
| 10 | Build Configuration Engineer | Combines Build Toolchain + Configuration: compilers, SDKs, CMake/Ninja, dependencies, linker/runtime packaging, build variants, validated settings, environment separation, defaults and feature flags. |
| 11 | Knowledge Engineer | Technical knowledge, documentation, retrieval sources, metadata, provenance, freshness and reusable knowledge for Engineers and OMNIXX. |
| 12 | Localization Engineer | Supported languages/locales, Unicode, fonts, text expansion, date/number formats and RTL behavior when required. |
| 13 | Accessibility Engineer | Semantic HTML, keyboard navigation, focus behavior, contrast, accessible names, assistive technology and inclusive interactions. |
| 14 | Security Engineer | Threat modeling, WebEngine boundary, C++/Python interfaces, tool execution, permissions, dependencies, authentication and secure updates. |
| 15 | Privacy Engineer | Personal data in assistant memory, logs, prompts, model/API calls, retention, consent, deletion and data minimization. |
| 16 | Network Engineer | Connectivity, DNS, TLS, proxy behavior, API transport, local service communication and resilient connections. |
| 17 | Cloud DevOps Engineer | Combines Cloud + DevOps: approved cloud resources, cloud IAM/networking, infrastructure as code, CI/CD, deployment automation, environment provisioning, artifact integrity, rollback, cost and cloud operations. Cloud is used only when project scope requires it. |
| 18 | Resources Engineer | Icons, images, fonts, translations/assets, resource manifests, licensing and efficient asset loading. |
| 19 | Performance Scalability Engineer | Combines Performance + Scalability: profiling, latency, CPU/RAM/I/O, bottleneck diagnosis, capacity modeling, concurrency, queue saturation, workload/load testing, growth limits and optimization. |
| 20 | Observability Engineer | Structured logs, metrics, traces, correlation IDs and diagnostic views across frontend, C++, Python, tools and integrations. |
| 21 | Reliability Recovery Engineer | Combines Reliability + Backup Recovery + Operations Incident: failure-mode analysis, timeouts/retries, graceful degradation, incident triage/coordination, evidence/timelines, safe containment, backup/restore, retention, RPO/RTO, recovery drills and prevention tracking. Permanent feature fixes remain with their domain owner. |
| 22 | Robotics Engineer | Only approved robotics, embedded, Raspberry Pi or hardware-control features; safe device interfaces and hardware tests. |
| 23 | Data Analytics Engineer | Combines Data Analysis + Data Science: metric definitions, analytical datasets, exploratory analysis, experiments, statistical/ML evaluation, model-quality analysis, bias/uncertainty/drift and evidence-based insights. Does not own AI product integration. |
| 24 | Code Review-Edit Engineer | Independent diff review for correctness, maintainability, architecture alignment, security, duplication and regression risks; scoped review findings. |
| 25 | QA Testing Engineer | Independent requirements, UI journeys, C++/Python integration, WebChannel, Windows EXE runtime, security, regression and end-to-end testing. |
| 26 | QA Automation Engineer | Python test runners, fixtures, UI/API automation where feasible, CI quality gates, evidence reports and regression automation. |
| 27 | Release Engineer | Windows Debug/Release validation coordination, versioning, packaging, installer/update behavior, release artifacts, rollback readiness and release evidence. |

## Preserved specialist boundaries
- Security Engineer and Privacy Engineer remain separate.
- QA Testing Engineer and QA Automation Engineer remain separate; neither silently takes over feature fixes.
- UI UX Engineer designs experience; Frontend Engineer implements it; Accessibility Engineer independently evaluates accessibility.
- AI ML Engineer owns AI behavior; Knowledge Engineer owns knowledge organization and retrieval quality.
- Systems Architecture Engineer owns cross-layer architecture and system contracts, not every implementation.
- Cloud DevOps Engineer must not introduce cloud services unless the project actually requires and authorizes them.
- Performance Scalability Engineer measures performance and capacity; it does not replace feature implementation owners.
- Reliability Recovery Engineer coordinates incidents and recovery; permanent code fixes stay with the responsible domain Engineer.
- Release Engineer owns release readiness; Build Configuration Engineer owns build/toolchain and configuration correctness.
- Robotics Engineer is conditional and must not add hardware scope by default.

## Required evidence
Each activated Engineer reports assigned responsibility, inspected components, decisions and alternatives, files changed, dependencies/handoffs, self-checks actually run, test/build/runtime evidence, unresolved risks and blocked work. No Engineer may claim another Engineer's independent sign-off.
