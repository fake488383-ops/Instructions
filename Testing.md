# Testing System

## 1. Mission and Authority
The Testing System verifies that implemented features work correctly, reliably, securely, and as intended in the real application. Follow the project's `Instructions.md` and preserve its established architecture. This document defines testing responsibilities and does not replace the engineering rules in `Instructions.md`.

## 2. One Central Autonomous Testing Engine
Use one central Autonomous Testing Engine for the entire project. It coordinates test planning, prioritization, execution, tool management, evidence collection, failure analysis, retesting, regression, and release certification. Internal modules and specialized runners are allowed, but do not create competing independent testing engines.

## 3. Autonomous Testing Intelligence
Inspect each change, understand affected components and dependencies, assess risk, and independently decide appropriate test scope, depth, methods, environments, tools, and engineer involvement. Compare suitable alternatives and choose the most effective practical approach. Do not require the user to specify routine testing details. Scale effort to risk: avoid unnecessary full-project workflows for small isolated changes, and broaden testing when impact or evidence requires it. When multiple viable strategies or tools exist, compare their effectiveness, reliability, compatibility, maintenance status, security, resource cost, and integration effort. Select the best practical option for the task, explain material trade-offs, and keep routine decisions autonomous. Reassess the decision when new evidence changes the risk or the suitability of the selected approach.

## 4. Continuous Testing Lifecycle
Integrate testing throughout development: identify test needs before implementation; test relevant changes during development; run impact-based regression; investigate failures; fix root causes; retest; and perform final verification. Trigger tests from meaningful code, configuration, dependency, build, runtime, and environment changes. Do not defer all testing until the end. Automatically activate the applicable Testing Engine workflow for implementation, code modification, debugging, integration, and verification tasks. Load the approved project testing configuration and determine the required workflow without asking the user to manually start routine testing. If activation or a required trigger is unavailable, report the limitation and provide a supported alternative; do not imply that testing ran when it did not.

## 5. Testing Types and Techniques
Select techniques dynamically as appropriate, including unit, component, integration, system, end-to-end, UI, functional, acceptance, regression, compatibility, installation, upgrade, recovery, performance, load, stress, endurance, resource, accessibility, usability, negative, boundary, concurrency, reliability, and fault-recovery testing. This is guidance, not a mandatory checklist for every task. Add specialized techniques when product needs or risk require them.

## 6. Actual Application, EXE, and Runtime Verification
A successful compile, build, source inspection, mocked test, or EXE launch alone does not prove a feature works. Where possible, run the actual application/EXE and verify real user workflows and runtime behavior. Verify real integrations such as microphone input, audio output, network communication, AI/API services, device access, and persistence when relevant. Distinguish real-service tests from mocks and simulations; never present a mock as proof of a real integration. Check runtime logs, exceptions, crashes, communication failures, and visible application behavior.

## 7. Autonomous Testing Tool Management
Discover, evaluate, select, install, configure, update, reuse, and maintain testing tools autonomously when authorized and technically possible. Prefer suitable tools already available. Compare purpose, reliability, maintenance, security and source trust, compatibility, supported platforms, license, dependencies, resource cost, and integration effort. Use trusted official sources and package registries. Avoid unnecessary, duplicate, abandoned, or incompatible tools. Verify a newly installed tool with a health check or representative test before relying on it.

## 8. Tool Registry and Adapters
Maintain a machine-readable Tool Registry recording each managed tool's name, version, purpose, source, installation location, capabilities, supported platforms, dependencies, configuration, and known limitations. Use adapters or equivalent boundaries so the Engine can invoke and replace tools without coupling core logic to one vendor or framework. Keep the tool collection extensible; do not hardcode a fixed mandatory set.

## 9. Environments, Permissions, and Test Data
Select and prepare isolated, reproducible environments and safe test data. Protect user data, credentials, production services, and unrelated system files. Distinguish coding-agent permissions from permissions granted to the running application and test environment. A tool accessing a device in the terminal does not prove the application has the same permission. Never bypass operating-system security or access controls. Project-scoped dependency installation may occur within authorized project boundaries; system-wide changes, administrator access, drivers, security settings, destructive operations, or external side effects require appropriate authorization.

## 10. Live Testing
Support event-driven and continuous testing where useful. Run focused tests when relevant files, builds, configurations, dependencies, or runtime states change. Debounce repeated file events, avoid conflicting concurrent runs, and prioritize tests by impact and risk. Surface failures promptly and preserve context needed to reproduce them. Live testing must not destabilize the development environment or corrupt project data.

## 11. Live Development and Live Visual Preview
Coordinate with Live Development so the user can see actual implementation changes in the running application, especially the Dashboard. The preview must show real UI, layout, styling, and feature changes—not merely verbal progress reports or a text-only activity feed. Use suitable file watching, build monitoring, refresh mechanisms, or preview runtime. HTML/CSS/JavaScript changes may live-reload when the architecture permits. C++ backend changes generally require rebuilding and restarting the affected application or process; do not promise unsupported instant hot reload. If the EXE is closed, its screen cannot update. Background development, builds, and tests may continue only while required agents and services remain active. On reopening, show the latest successfully built and available application state. Clearly distinguish a live preview from a fully verified runtime feature.

## 12. Cross-Platform and Compatibility Testing
Test Windows, macOS, Linux, and Raspberry Pi targets when supported by the project and when required hardware, operating systems, toolchains, and environments are available. Verify platform-specific builds, dependencies, permissions, UI behavior, paths, packaging, and runtime differences. Do not claim a platform is verified if it was not actually tested; report unavailable platforms as UNVERIFIED or BLOCKED with the reason.

## 13. Performance, Resource, and Stability Testing
Measure relevant startup time, responsiveness, CPU, memory, disk, network, and other resource usage. Use realistic workloads and sustained runs where appropriate. Identify regressions, leaks, hangs, excessive background activity, and resource exhaustion. Apply resource limits appropriate to available hardware and avoid unnecessarily heavy test infrastructure. Schedule and parallelize tests according to available CPU, memory, disk, network, device capacity, and task priority. Prefer focused tests first, then expand coverage when impact or failures justify it. Apply timeouts, concurrency limits, and cleanup for test processes and temporary data. If resource pressure threatens development stability, safely defer or reduce non-critical workloads and report what remains untested.

## 14. Failure Diagnosis and Engineer Coordination
Capture actionable failure details, including reproduction steps, environment, logs, error output, relevant screenshots or recordings, and affected versions. Determine root cause rather than hiding symptoms. Assign fixes to the responsible domain Engineer and coordinate cross-domain issues through project engineering governance. The Testing Engine coordinates verification; it does not replace the responsible implementation Engineer.

## 15. Deep Retesting and Regression
Testing must be deep, iterative, and evidence-based—not superficial. Reproduce failures, diagnose root causes, apply fixes, and repeat relevant tests until the feature works correctly and reliably. After a fix, rerun the failed test and appropriate related integration and regression tests. Expand regression coverage according to change impact. Do not stop after one basic or successful test when meaningful risks remain. Define task-appropriate acceptance criteria and verification depth before declaring completion. For important workflows, cover realistic scenarios, negative paths, boundary conditions, and relevant failure modes. Use repeat runs or sustained tests when they provide meaningful reliability evidence; do not use an arbitrary fixed repetition count. A passing result must meet the defined criteria and be supported by evidence, not merely a high-level confidence estimate.

## 16. Git Safety, Integration, and Recovery
Use safe version-control practices and preserve recoverability. Inspect the working tree before changes; avoid overwriting unrelated user work. Use appropriate branches, commits, and checkpoints for substantial or risky changes. Keep protected or stable branches safe, review integration changes, and ensure failed experiments can be rolled back without losing user data. Never perform destructive Git operations without authorization. Make long-running testing workflows safely resumable. Preserve execution identifiers, completed and pending test states, relevant configuration, and evidence so an interrupted run can be diagnosed and continued without losing results. Before resuming, verify that the source revision, environment, dependencies, and test data are still compatible. Avoid duplicate or conflicting executions, and never treat an interrupted or partially completed run as a successful final result.

## 17. Dependency and Version Protection
Record and verify relevant compiler, SDK, library, framework, tool, and runtime versions. Prefer reproducible dependency configuration and project-scoped environments. Before changing versions, assess compatibility and downstream impact. Do not silently upgrade, downgrade, remove, or replace dependencies in ways that may break other project components.

## 18. Security and Data Integrity
Include ordinary secure-development verification where relevant: input validation, authentication and authorization behavior, secrets handling, dependency risk, safe storage, communication protection, and data integrity. Offensive penetration testing, exploitation, and adversarial Red Team operations belong to separate Offense/Defense workflows, not the Testing Engine. Do not perform intrusive security actions outside authorized scope.

## 19. Testing System Self-Verification
Verify the Testing Engine, adapters, runners, configuration, and reporting paths. Detect broken tests, flaky behavior, stale results, invalid assertions, skipped tests, false positives, false PASS outcomes, and tool failures. A test infrastructure failure must not be reported as an application pass. Re-run intermittent failures under controlled conditions and record their status transparently. Use historical test outcomes, recurring defects, flaky-test patterns, tool reliability, and coverage gaps to improve future test selection and prioritization. Treat historical results as evidence, not as proof that a current change is safe. Keep strategy changes traceable, validate them against representative tests, and do not silently weaken assertions, quality gates, or security controls to improve pass rates.

## 20. Evidence and Observability
Retain relevant results and supporting evidence such as commands, tool versions, environment details, logs, screenshots, recordings, metrics, timestamps, and reproduction steps. Keep evidence organized under the existing Testing architecture and avoid unnecessary root-level files. Do not expose secrets or sensitive user data in logs or reports. Evidence must support every verification claim.

## 21. Result Statuses and Quality Gates
Use these statuses consistently:
- **PASS / VERIFIED** — the defined test completed successfully and sufficient evidence supports the result.
- **FAIL** — a test ran and exposed incorrect behavior or a defect.
- **UNVERIFIED** — verification could not be completed or evidence is insufficient.
- **BLOCKED** — an external prerequisite, permission, credential, device, service, or environment prevented execution.

Never convert UNVERIFIED or BLOCKED into PASS. State the scope tested, scope not tested, known limitations, and evidence. Do not suppress warnings or errors merely to obtain a clean report.

## 22. Final Release Certification
Before release, verify the intended build configuration, required platforms, critical user workflows, integrations, installation/package behavior, regression results, known defects, and required quality gates. Confirm that the release artifact corresponds to the tested source and configuration. Do not certify a release while critical failures remain unresolved or material verification gaps are hidden.

## 23. Architecture and Implementation Guidance
Keep testing-related implementation, configurations, test cases, tool management, adapters, and evidence organization within the existing `Testing/` architecture wherever practical. Inspect the actual repository before creating or moving folders; preserve existing structures and names, avoid duplicate systems, and create only components justified by real responsibilities. Keep the Qt/C++ application backend separate from testing orchestration. Python may be used for Testing Engine orchestration if it is the best suitable option, but must not become the application's backend. Do not put the entire Engine in one monolithic script; use clear, maintainable modules.

## 24. Completion and Communication
For each task, report what was tested, tools and environments used, key evidence, failures fixed, regression performed, and remaining UNVERIFIED or BLOCKED items. Be concise but specific. Do not claim that a feature, platform, integration, or release is complete unless required verification has actually passed.
