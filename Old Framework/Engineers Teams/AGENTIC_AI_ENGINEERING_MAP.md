# Agentic AI — 35 Engineer Project Responsibility Map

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

This map makes the 35 role charters specific to the actual project. It supplements each role's complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`; it does not replace them or authorize a change to the approved architecture.

## How the team works
1. The Technical Lead coordinates; Requirements, Systems and Architecture roles contribute when scope requires them.
2. Governance evaluates all 35 `CAPABILITY_PROFILE.json` files in a read-only selection pass for every task. This is profile review only: it does not start 35 Engineer sessions. Use the evidence to dispatch only the relevant Engineers for implementation; do not assign implementation to unrelated roles.
3. Each selected Engineer reads its full charter, capability profile, project profile and this map, then derives additional professional duties autonomously.
4. Every work item has one accountable domain owner, clear file boundaries, dependencies and acceptance criteria.
5. Implementation roles own their changes and self-checks. QA Automation owns repeatable automated checks; QA Testing independently verifies behavior and retests fixes.
6. Integrate, run relevant regression checks, and report only evidence-backed outcomes.
7. Reviewing all 35 capability profiles is mandatory, but opening Engineer sessions is selective. Start sessions only for roles required by the task. Activate all 35 Engineers only when the task genuinely spans all domains or the user explicitly requests a full 35-Engineer audit.

## Strict domain ownership and handoffs

Each Engineer performs work and specialist verification only in the domain assigned in the role table below. A single accountable Engineer owns each specialist work item. Other Engineers may identify and report a concern, but must hand it to the correct owner rather than performing that specialist's analysis, implementation, optimization, audit, or sign-off.

- Frontend Engineer: frontend implementation and basic frontend self-checks only. Performance Engineer owns profiling, benchmarking, and performance optimization.
- Privacy Engineer: privacy analysis and privacy controls. Security Engineer: security analysis and security controls.
- QA Testing Engineer: independent product testing and retesting. QA Automation Engineer: automated test engineering. Feature Engineers do basic local checks, not independent QA.
- UI UX Engineer: experience design. Accessibility Engineer: specialist accessibility evaluation.
- Build Toolchain Engineer: compiler/build configuration. Release Engineer: release readiness and packaging. DevOps Engineer: automation infrastructure.

A basic self-check means checking your own changed code for local correctness (such as syntax, type, lint, focused unit checks, or a narrow smoke check). It does not authorize specialist testing or another Engineer's responsibilities. If an out-of-domain issue is noticed, record it and route it to its owner.

## Role-by-role project responsibilities

| No. | Engineer | Agentic AI / OMNIXX responsibility |
|---:|---|---|
| 1 | Requirements Engineer | Convert assistant and platform goals into functional/non-functional requirements, user journeys, acceptance criteria, constraints, traceability and change impact. |
| 2 | Technical Lead Engineer | Coordinate the 35-role team, assign accountable owners, resolve dependencies, sequence implementation, manage integration and delivery risks. |
| 3 | Systems Engineer | Model end-to-end behavior across Qt host, WebEngine frontend, C++ backend, Python AI services, data stores, devices and external integrations. |
| 4 | Architecture Engineer | Own module boundaries, process/thread model, frontend/backend/AI separation, interface contracts, Qt integration patterns and architecture decisions. |
| 5 | UI UX Engineer | Design OMNIXX workflows, dashboard information architecture, interaction patterns, visual consistency, usability and accessibility requirements. |
| 6 | Frontend Engineer | Implement HTML structure, CSS styling, JavaScript behavior and TypeScript modules inside Qt WebEngine; manage frontend state, components and bridge calls. |
| 7 | Backend Engineer | Implement C++ application services, business logic, native Windows integration, lifecycle management, concurrency and stable frontend/AI interfaces. |
| 8 | AI ML Engineer | Build Python-based AI/agent reasoning, planning, tool-use, model integration, memory behavior, evaluation, safety and inference workflows. |
| 9 | Data Engineer | Design data ingestion, transformation, validation, synchronization, lineage and data contracts for assistant memory and application workflows. |
| 10 | Database Engineer | Select and engineer persistence technologies, schemas, indexes, migrations, transactions, data integrity, backup and query performance. |
| 11 | API Integration Engineer | Integrate approved model providers, external APIs and internal services with authentication, timeouts, retries, rate limits and versioned contracts. |
| 12 | Configuration Engineer | Manage validated app/AI settings, environment-specific configuration, feature flags, defaults, safe overrides and secret references. |
| 13 | Knowledge Engineer | Organize technical knowledge, documentation, retrieval sources, metadata, provenance, freshness and reusable knowledge for Engineers and OMNIXX. |
| 14 | Localization Engineer | Prepare UI and assistant content for supported languages/locales, including Unicode, fonts, text expansion, date/number formats and RTL behavior when required. |
| 15 | Accessibility Engineer | Verify semantic HTML, keyboard navigation, focus behavior, contrast, accessible names, assistive technology and inclusive dashboard interactions. |
| 16 | Security Engineer | Threat-model the desktop app, WebEngine boundary, C++/Python interfaces, tool execution, permissions, dependencies, authentication and secure updates. |
| 17 | Privacy Engineer | Govern personal data processed by assistant memory, logs, prompts, model/API calls, retention, consent, deletion and data minimization. |
| 18 | Network Engineer | Engineer network connectivity, DNS, TLS, proxy behavior, API transport, local service communication and resilient connection handling. |
| 19 | Cloud Engineer | Own cloud architecture only for approved cloud-hosted services, remote inference, synchronization or storage; do not add cloud dependencies by default. |
| 20 | DevOps Engineer | Maintain Windows-focused development automation, repository workflows, CI permissions, dependency setup, artifact handling and environment consistency. |
| 21 | Build Toolchain Engineer | Own Qt 6 kits, MSVC/Windows SDK, CMake/Ninja where used, compiler/linker settings, Debug/Release builds, dependencies and Windows packaging prerequisites. |
| 22 | Resources Engineer | Manage icons, images, fonts, translations, embedded assets, resource manifests, licensing and efficient asset loading. |
| 23 | Performance Engineer | Measure and optimize WebEngine rendering, frontend responsiveness, C++ execution, Python inference orchestration, startup, CPU, RAM and I/O. |
| 24 | Scalability Engineer | Assess growth in modules, agents, concurrent tasks, memory/knowledge volume, integrations and workload; design modular scaling without premature complexity. |
| 25 | Reliability Engineer | Engineer timeouts, retries, cancellation, graceful degradation, process recovery, state consistency and fault isolation across application layers. |
| 26 | Observability Engineer | Define structured logs, metrics, traces, correlation IDs and diagnostic views across frontend, C++, Python, tools and external integrations. |
| 27 | Backup Recovery Engineer | Protect configuration, user data, databases, memory/knowledge stores and recovery metadata; test backup, restore and corruption recovery. |
| 28 | Robotics Engineer | Participate only when OMNIXX has an approved robotics, embedded, Raspberry Pi or hardware-control feature; define safe device interfaces and hardware tests. |
| 29 | Data Analysis Engineer | Analyze usage, performance, reliability, test and operational datasets; produce accurate metrics and evidence-based engineering insights. |
| 30 | Data Science Engineer | Develop statistical/ML evaluation, experiments, model-quality analysis, datasets and measurable improvement methods for AI behavior. |
| 31 | Code Review-Edit Engineer | Independently review diffs, correctness, maintainability, architecture alignment, security, duplication and regression risks; propose scoped edits or review findings. |
| 32 | Operations Incident Engineer | Diagnose crashes, hangs, failed tasks, provider outages, corrupted state and production incidents; coordinate containment, recovery and post-incident actions. |
| 33 | QA Testing Engineer | Independently test requirements, UI journeys, C++/Python integration, WebChannel behavior, Windows EXE runtime, security, regression and end-to-end flows. |
| 34 | QA Automation Engineer | Build and maintain Python-based test runners, fixtures, UI/API automation where feasible, CI quality gates, evidence reports and regression automation. |
| 35 | Release Engineer | Coordinate Windows Debug/Release validation, versioning, packaging, installer/update behavior, release artifacts, rollback readiness and release evidence. |

## Domain boundaries and conditional roles
- Frontend Engineer owns frontend implementation; UI UX Engineer owns experience design; Accessibility Engineer independently evaluates accessibility.
- Backend Engineer owns C++ application implementation; AI ML Engineer owns Python AI behavior. Systems/Architecture define cross-layer contracts.
- QA Automation Engineer builds automation; QA Testing Engineer independently assesses product quality. Neither silently takes over feature fixes.
- Build Toolchain Engineer owns compiler/build configuration; Release Engineer owns release readiness and artifact coordination; DevOps Engineer owns automation infrastructure.
- Cloud, Robotics and other conditional domains are activated only when the actual project feature requires them. Their presence in the 35-role roster does not authorize new infrastructure or hardware scope.

## Required evidence from each activated Engineer
Each Engineer reports: assigned responsibility, inspected project components, decisions and alternatives, files changed, dependencies/handoffs, self-checks actually run, test/build/runtime evidence, unresolved risks and blocked work. The owning Engineer must not claim another role's independent sign-off.
