# Testing System

## 1. Mission, Authority, and Architecture
The Testing System verifies that features work correctly, reliably, securely, and as intended in the real application. Follow `Instructions.md` and preserve the established project architecture. Keep testing implementation, configuration, test cases, tool management, and evidence within the existing `Testing/` architecture wherever practical. Inspect existing folders before creating or moving anything; preserve useful structures, avoid duplicates, and create only justified components. Keep the Qt/C++ application backend separate from testing orchestration. Python may be used for Testing Engine orchestration when appropriate, but never as the application backend. Use maintainable modules rather than one monolithic script.

## 2. One Central Autonomous Testing Engine
Use one central Autonomous Testing Engine for the entire project. It coordinates planning, prioritization, execution, tools, evidence, failure analysis, Engineer coordination, retesting, regression, recovery, and release certification. Internal modules and specialized runners are allowed, but do not create competing independent Testing Engines. The Engine coordinates verification; it does not replace the responsible implementation Engineer.

## 3. Autonomous Intelligence and Decision-Making
For every change, inspect affected components, dependencies, risks, and user workflows. Independently determine test scope, depth, techniques, tools, environments, and required Engineer involvement; do not ask the user to specify routine testing details. Compare viable approaches using effectiveness, reliability, compatibility, maintenance, security, resource cost, and integration effort. Select the best practical option, explain material trade-offs, and reassess when new evidence changes the decision. Scale effort to risk: avoid unnecessary full-project testing for isolated low-risk changes, and expand testing when impact or evidence requires it. Define task-appropriate acceptance criteria before completion.

## 4. Continuous Lifecycle, Automatic Activation, and Live Testing
Integrate testing throughout development: identify test needs before implementation; test relevant changes as they occur; run impact-based regression; diagnose and fix failures; retest; and perform final verification. Automatically activate the applicable Testing Engine workflow for implementation, code modification, debugging, integration, and verification tasks. Load approved project testing configuration and trigger relevant workflows from meaningful code, configuration, dependency, build, runtime, or environment changes without requiring manual routine activation. Use event-driven/live testing where useful; debounce repeated file events, prioritize by impact and risk, and prevent conflicting runs or project-data corruption. If activation or a trigger is unavailable, report the limitation and use a supported alternative. Never imply that a test ran when it did not.

## 5. Testing Types and Techniques
Select testing techniques dynamically according to task scope and risk. These may include unit, component, integration, system, end-to-end, UI, functional, acceptance, regression, compatibility, installation, upgrade, recovery, performance, load, stress, endurance, resource, accessibility, usability, negative, boundary, concurrency, reliability, and fault-recovery testing. This is guidance, not a mandatory checklist for every task. Add specialized techniques when product needs or risks require them.

## 6. Real Application, EXE, Runtime, and Live Visual Verification
A successful compile/build, source inspection, mocked test, or EXE launch alone does not prove a feature works. Where possible, run the actual application/EXE and verify real user workflows, runtime behavior, logs, exceptions, crashes, and visible behavior. Verify real integrations—such as microphone, audio, network, AI/API services, device access, and persistence—when relevant. Clearly distinguish real-service tests from mocks or simulations; never present a mock as proof of a real integration.

Coordinate with Live Development so the user can see actual implementation changes in the running application, especially the Dashboard. Show real UI, layout, styling, and feature changes—not merely verbal progress or a text-only activity feed. Use suitable file watching, build monitoring, refresh, and preview mechanisms. HTML/CSS/JavaScript may live-reload when supported. C++ backend changes generally require rebuilding and restarting the affected application or process; do not promise unsupported instant hot reload. A closed EXE screen cannot update; background work may continue only while its required agents and services remain active. On reopening, show the latest successfully built available state. Distinguish a live preview from a fully verified runtime feature.

## 7. Testing Tools, Registry, and Adapters
Discover, evaluate, select, install, configure, update, reuse, and maintain testing tools autonomously when authorized and technically possible. Prefer suitable tools already available; avoid unnecessary, duplicate, abandoned, or incompatible tools. Evaluate purpose, reliability, maintenance, security and source trust, compatibility, supported platforms, license, dependencies, resource cost, and integration effort. Use trusted official sources and package registries. Health-check new tools with a representative test before relying on them.

Maintain a machine-readable Tool Registry containing each managed tool's name, version, purpose, source, installation location, capabilities, supported platforms, dependencies, configuration, and limitations. Use adapters or equivalent boundaries so the Engine can invoke or replace tools without coupling core logic to a particular vendor or framework. Keep the tool collection extensible; do not hardcode a fixed mandatory set.

## 8. Environments, Permissions, Dependencies, and Security
Use safe, isolated, reproducible environments and suitable test data. Protect user data, credentials, production services, and unrelated system files. Distinguish coding-agent permissions from permissions granted to the running application and test environment; terminal access to a device does not prove the application has the same permission. Never bypass operating-system security or access controls. Project-scoped dependency installation may occur within authorized project boundaries; system-wide changes, administrator access, drivers, security settings, destructive operations, and external side effects require appropriate authorization.

Record and verify relevant compiler, SDK, library, framework, tool, and runtime versions. Prefer reproducible, project-scoped dependencies. Assess compatibility and downstream impact before version changes; never silently upgrade, downgrade, remove, or replace dependencies in ways that may break other components.

Include relevant secure-development checks such as input validation, authentication/authorization, secrets handling, dependency risk, safe storage, communication protection, and data integrity. Offensive penetration testing, exploitation, and adversarial Red Team operations belong to separate Offense/Defense workflows, not the Testing Engine. Do not perform intrusive security actions outside authorized scope.

## 9. Performance, Resource, and Stability
Measure relevant startup time, responsiveness, CPU, memory, disk, network, and other resource usage. Use realistic workloads and sustained runs where appropriate. Detect regressions, leaks, hangs, excessive background activity, and resource exhaustion. Schedule and parallelize tests according to available CPU, RAM, disk, network, device capacity, and task priority. Run focused tests first, then expand when impact or failures justify it. Apply timeouts, concurrency limits, and cleanup to test processes and temporary data. Avoid unnecessarily heavy infrastructure. If resource pressure threatens development stability, safely defer or reduce non-critical workloads and report what remains untested.

## 10. Failure Diagnosis, Engineer Coordination, Git Safety, and Recovery
Capture actionable failure details: reproduction steps, environment, logs, error output, relevant screenshots/recordings, and affected versions. Find root causes rather than hiding symptoms, then coordinate fixes with the responsible domain Engineer and project engineering governance.

Use safe version-control practices. Inspect the working tree before changes and protect unrelated user work. Use suitable branches, commits, and checkpoints for substantial or risky changes. Review integration changes and ensure experiments can be rolled back without data loss. Never perform destructive Git operations without authorization.

Make long-running testing workflows resumable. Preserve execution IDs, completed/pending states, configuration, and evidence. Before resuming, verify source revision, environment, dependencies, and test-data compatibility; avoid duplicate or conflicting executions. Interrupted or partially completed runs must never count as successful final results.

## 11. Deep Retesting, Regression, and Testing Self-Improvement
Testing must be deep, iterative, and evidence-based—not superficial. Reproduce failures, diagnose root causes, apply fixes, and repeat relevant tests until the feature works correctly and reliably. After fixes, rerun the failed tests and appropriate integration and regression tests; expand regression according to change impact. Cover realistic workflows, negative paths, boundary conditions, and relevant failure modes. Use repeat runs or sustained tests when they provide meaningful reliability evidence; do not impose arbitrary repetition counts. Do not stop after one basic or successful test while meaningful risks remain.

Verify the Testing Engine, adapters, runners, configuration, and reporting. Detect broken tests, flaky behavior, stale results, invalid assertions, skipped tests, false positives, false PASS outcomes, and tool failures. A testing-infrastructure failure is not an application pass. Use historical outcomes, recurring defects, flaky patterns, tool reliability, and coverage gaps to improve future test selection and prioritization. Treat history as evidence, not proof of current safety. Keep strategy changes traceable and validate them against representative tests. Never weaken assertions, quality gates, or security controls to improve pass rates.

## 12. Cross-Platform and Compatibility
Test Windows, macOS, Linux, and Raspberry Pi targets when supported and when the required hardware, operating systems, toolchains, and environments are available. Verify platform-specific builds, dependencies, permissions, UI behavior, paths, packaging, and runtime differences. Never claim a platform is verified unless it was actually tested; mark unavailable targets UNVERIFIED or BLOCKED and state why.

## 13. Evidence, Results, Quality Gates, and Release Certification
Retain relevant evidence: commands, tool versions, environment details, logs, screenshots, recordings, metrics, timestamps, and reproduction steps. Organize evidence within the existing Testing architecture, avoid unnecessary root-level files, and never expose secrets or sensitive user data. Evidence must support every verification claim.

Use these statuses consistently:
- **PASS / VERIFIED** — required tests completed successfully and sufficient evidence supports the result.
- **FAIL** — a test ran and exposed incorrect behavior or a defect.
- **UNVERIFIED** — verification was incomplete or evidence is insufficient.
- **BLOCKED** — a prerequisite, permission, credential, device, service, or environment prevented execution.

Never convert UNVERIFIED or BLOCKED into PASS. State tested and untested scope, limitations, and evidence. Do not suppress warnings or errors to obtain a clean report.

Before release, verify the intended build configuration, required platforms, critical workflows, integrations, installation/package behavior, regression results, known defects, and quality gates. Confirm the release artifact matches the tested source and configuration. Do not certify a release while critical failures remain unresolved or material verification gaps are hidden.

## 14. Completion and Communication
For each task, report what was tested, tools and environments used, key evidence, failures fixed, regression performed, and remaining UNVERIFIED or BLOCKED items. Be concise but specific. Never claim a feature, platform, integration, or release is complete unless the required verification has actually passed.
