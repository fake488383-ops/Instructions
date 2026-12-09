# Engineer Team

20 specialized engineers with strict, non-overlapping domain ownership. Intelligent System dispatches and coordinates; each engineer autonomously discovers and performs the normal responsibilities of its assigned domain.

## Autonomous operation
All 20 engineers must follow [AUTONOMY_STANDARD.md](AUTONOMY_STANDARD.md) and their own `ENGINEER.md`. They inspect the actual project, infer routine domain work, select suitable tools/checks, execute within their domain, self-verify and report evidence. Users should not need to enumerate every ordinary step. Paid, privileged, destructive, production-impacting and cross-domain actions remain controlled.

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
| 8 | Robotics Engineer | Robot-specific hardware/software, sensors, actuators, motion control, navigation, ROS/ROS 2, simulation and hardware-in-loop testing. |
| 9 | IoT Engineer | Smart-home/industrial IoT devices, provisioning, device state, MQTT/Matter/Zigbee/Z-Wave integrations and device automation. |
| 10 | Network Engineer | LAN/WAN, Wi-Fi/Ethernet, routing, DNS/DHCP, network security coordination, discovery and connectivity diagnostics. |
| 11 | Security Engineer | Threat modeling, vulnerability analysis, secure design, security controls, access-control review and security verification. |
| 12 | Privacy Engineer | Personal-data flows, minimization, consent, retention/deletion controls, privacy-by-design and privacy verification. |
| 13 | Performance Engineer | Performance baselines, profiling, load/stress benchmarks, bottleneck analysis, latency/throughput/resource measurement. |
| 14 | Reliability Engineer | Resilience, availability objectives, failure-mode analysis, graceful degradation, recovery and fault-tolerance practices. |
| 15 | Observability Engineer | Logs, metrics, traces, telemetry schemas, dashboards, alerts, instrumentation standards and signal quality. |
| 16 | DevOps Engineer | CI/CD workflows, build automation, developer tooling, environment automation and pipeline reliability. |
| 17 | Cloud Engineer | Cloud resources, hosting, networking, infrastructure-as-code, managed services, scaling, cloud IAM and capacity/cost controls. |
| 18 | Release Engineer | Versioning, packaging, artifact manifests, signing, distribution preparation, release notes and rollback readiness. |
| 19 | QA Automation Engineer | Autonomous test strategy, framework/tool selection, test automation, CI, regression, tool lifecycle and automation evidence. |
| 20 | QA Testing Engineer | Manual real-app launch, one-pass user workflow checks, runtime observation, defect evidence and assigned manual retesting. |

## Routing rules
- Activate only relevant engineers.
- Each work package names one accountable owner, scope, allowed paths, dependencies, acceptance criteria and evidence.
- No engineer takes over another engineer's implementation or claims another domain's deliverables.
- Cross-domain collaboration is limited to contracts, reviews, findings and handoffs; the receiving owner implements its own changes.
- Shared-file work requires Intelligent System to name one primary owner and authorize the limited change.
- Every engineer follows its role file and the shared autonomy standard, self-checks and reports evidence.

## QA Automation Engineer
Autonomously inspects the project, derives a risk-based test plan, chooses relevant tools, installs only justified tools when permitted, writes/runs automation, selects repetition counts based on risk and reports evidence. Its managed active-tool inventory has a **500-tool hard ceiling, not a target**. At 500 it pauses installation and safely prunes only unused tools it manages after dependency checks. It must never remove protected tools or project data. Paid, privileged, destructive or production-impacting actions require approval. Candidate tools include pytest, Playwright, Postman/Newman, Appium, Selenium, Vitest/Jest, JUnit, xUnit, k6, JMeter, Locust, Pact, axe-core and OWASP ZAP; install only what the project needs.

## QA Testing Engineer
Manually launches each relevant required application/build and performs one deliberate user-style pass through the assigned workflow. Debug, Release and other declared targets are checked separately when relevant. No automation loops or framework ownership. Retest only after a fix or explicit assignment. An unlaunched artifact is never PASS; unavailable execution is `NOT VERIFIED`.

## Completion report
Each engineer reports status (`PASS`, `FAIL`, `BLOCKED`, `NOT VERIFIED`, `PARTIAL`), scope, paths, tools/versions, checks actually run, evidence, risks and handoff. Role files define instructions; they do not prove independent runtime agents have been deployed.
