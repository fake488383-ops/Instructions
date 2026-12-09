# Engineer Team

18 specialized engineers with strict, non-overlapping domain ownership. Intelligent System dispatches and coordinates; engineers execute only their assigned domain.

## Domain ownership
| # | Engineer | Exclusive responsibility |
|---:|---|---|
| 1 | UI-UX Engineer | UX research, user journeys, wireframes, prototypes, visual design, interaction states, design systems, usability and accessibility design. |
| 2 | Architecture Engineer | System architecture, module boundaries, dependency direction, folder/file structure standards, interface contracts and technical decisions. |
| 3 | Frontend Engineer | Client-side application code, UI components, state, routing, browser rendering, client validation and responsive/accessibility implementation. |
| 4 | Backend Engineer | Server-side code, business rules, internal services, internal API handlers, server validation and background jobs. |
| 5 | Database Engineer | Data models, schemas, migrations, constraints, indexes, query plans, integrity, database access and backup/recovery strategy. |
| 6 | API Integration Engineer | External/cross-service API and SDK clients, protocols, auth/token exchange integration, mapping, retries, rate limits and contract tests. |
| 7 | AI-ML Engineer | AI/ML models, model selection/evaluation, training/fine-tuning, inference, embeddings/retrieval, model pipelines and metrics. |
| 8 | Robotics Engineer | Robotic hardware interfaces, sensors, actuators, embedded control, motion planning, simulation and hardware-in-loop testing. |
| 9 | Security Engineer | Threat modeling, vulnerability analysis, secure design, security controls, access-control review and security verification. |
| 10 | Privacy Engineer | Personal-data flows, minimization, consent, retention/deletion controls, privacy-by-design and privacy verification. |
| 11 | Performance Engineer | Performance baselines, profiling, load/stress benchmarks, bottleneck analysis, latency/throughput/resource measurement. |
| 12 | Reliability Engineer | Resilience, availability objectives, failure-mode analysis, graceful degradation, recovery and fault-tolerance practices. |
| 13 | Observability Engineer | Logs, metrics, traces, telemetry schemas, dashboards, alerts, instrumentation standards and signal quality. |
| 14 | DevOps Engineer | CI/CD workflows, build automation, developer tooling, environment automation and pipeline reliability. |
| 15 | Cloud Engineer | Cloud resources, hosting, networking, infrastructure-as-code, managed services, scaling, cloud IAM and capacity/cost controls. |
| 16 | Release Engineer | Versioning, packaging, artifact manifests, signing, distribution preparation, release notes and rollback readiness. |
| 17 | QA Automation Engineer | Automated test frameworks, scripts, fixtures, test data, test tools, CI test jobs, regression suites and automation reports. |
| 18 | QA Testing Engineer | Manual verification of real applications/build outputs: launch, startup, user workflows, runtime behavior, shutdown and retesting. |

## Mandatory routing rules
- Activate only engineers required by the task; never activate all by default.
- Every work package names one accountable owner, scope, allowed files, dependencies, acceptance criteria and required evidence.
- No engineer may take over another engineer's implementation or claim another domain's deliverables.
- Collaboration is limited to requirements, interface contracts, reviews, findings and evidence. The receiving domain owner implements its own changes.
- For shared files, Intelligent System must explicitly name one primary owner and authorize the limited shared change before work begins.
- Every engineer reads its own `ENGINEER.md`, performs a domain self-check and reports evidence.
- If ownership is unclear, stop and request routing clarification; never silently expand scope.

## QA separation
**QA Automation Engineer:** owns automated test frameworks, scripts, fixtures, tools, CI test execution, regression coverage and automation reports. It does not replace manual launch testing or implement production fixes.

**QA Testing Engineer:** manually discovers relevant build outputs and launch targets, runs every required available build/configuration (Debug, Release and other declared targets), exercises real workflows, inspects runtime behavior/logs, records exact artifacts/evidence, reports defects and manually retests fixes. An unlaunched build is never PASS; unavailable execution is `NOT VERIFIED`. It does not own automation framework development or production fixes.

## Completion report
Each engineer returns status (`PASS`, `FAIL`, `BLOCKED`, `NOT VERIFIED`, `PARTIAL`), completed scope, changed paths, checks actually run, evidence, risks and next handoff. These role files define instructions, not proof of deployed independent runtime agents.
