# OmniXX Autonomous Testing & Verification System

## 1. Overview

This file defines how OmniXX's testing system operates throughout the complete software lifecycle—from the first code change to integration, platform verification, and release. It establishes testing responsibilities, test selection, tool management, execution workflows, regression strategy, evidence preservation, and quality gates.

Testing is continuous and change-aware. The system must grow in capability as OmniXX gains features, components, integrations, AI capabilities, and supported platforms. The objective is to detect defects early, preserve trustworthy test evidence, avoid unnecessary repetition, and maintain enterprise-grade quality as the project evolves.

This file governs testing operations. General engineering conduct, project architecture, and engineer-wide discipline remain governed by `Instructions.md`.

## 2. Core Testing Principles

- **Continuous Quality Growth:** The testing ecosystem must grow continuously with the project's size, complexity, features, integrations, and supported platforms. Expand testing depth, automation, specialized tools, and system-level verification as the project evolves.
- **Test During Development:** Start relevant testing as soon as a meaningful feature, component, or code change is implemented. Do not postpone testing until the project or feature is finished.
- **Quality by Evidence:** Base every pass, completion, and release claim on actual execution results and traceable evidence—not assumptions, a successful build alone, or a green dashboard.
- **Risk- and Impact-Based Testing:** Select test scope according to changed code, dependencies, affected behavior, risk, requirements, and platform impact. Do not run every test or tool after every change.
- **Preserve Valid Test History:** Preserve successful test cases, results, execution history, and evidence against the exact code revision, dependency state, configuration, platform, and test environment.
- **No Permanent Pass Assumption:** A historical pass is reusable only while its relevant implementation, dependencies, configuration, requirements, and test conditions remain unchanged. Revalidate evidence when any relevant condition changes.
- **No Deferred Testing Backlog:** Keep testing aligned with development so that unfinished verification does not accumulate until the end of the project.
- **No False Zero-Defect Promise:** Continuously reduce defects and prevent regressions, but never claim that software is defect-free solely because selected tests passed.

## 3. Continuous Quality Growth & Test History Preservation

The testing ecosystem must scale with OmniXX. As the project grows, the system must progressively strengthen its test coverage, test automation, tool catalogue, test environments, dependency analysis, performance baselines, security checks, and release verification.

For every completed test, preserve its test case, result, evidence, and execution context. Associate the record with the relevant commit or code version, build configuration, tool and tool version, dependencies, platform, environment, and test-data version where applicable.

For every subsequent change:

1. Detect changed files, components, interfaces, APIs, dependencies, configuration, data models, and requirements.
2. Trace direct and indirect dependencies to identify potentially affected features and test cases.
3. Reuse historical evidence only for tests whose relevant code, dependencies, configuration, environment, and acceptance criteria remain valid.
4. Automatically rerun tests that cover changed behavior and affected dependencies.
5. Expand regression testing when shared components, interfaces, security boundaries, data flows, or architectural behavior are affected.
6. Preserve unaffected valid results instead of needlessly repeating their full test suites.
7. Record why tests were selected, reused, skipped, blocked, or expanded.

A feature passing once does not mean it can never need testing again. A relevant code change, dependency update, environment change, newly discovered defect, changed requirement, or regression signal invalidates the affected evidence and triggers appropriate retesting.

Before release, run the complete applicable regression and release-readiness suite. Historical results reduce unnecessary repetition during development; they do not replace final system-level verification.

## 4. Testing Ownership & Orchestration

- **Domain Engineers:** Each engineer owns the quality of their domain, creates or maintains relevant tests, verifies implementation behavior, and reports dependencies and risks.
- **QA Test Responsibilities:** QA Test responsibilities include test strategy, acceptance verification, exploratory testing, risk analysis, and independent quality assessment.
- **QA Automation Responsibilities:** QA Automation responsibilities include automation architecture, reusable test frameworks, reliable execution, test data, reporting, and automation maintenance.
- **Testing Orchestrator:** A central Testing Orchestrator coordinates test discovery, impact analysis, tool selection, execution order, resource limits, regression scope, evidence collection, and consolidated reporting across engineers.
- **Shared Accountability:** The orchestrator does not replace domain-engineer ownership. Relevant engineers remain accountable for verifying their changes and fixing defects.
- **Independent Verification:** Critical, security-sensitive, architectural, and high-risk changes require an appropriately independent verification method in addition to implementation-agent self-checks.

The testing system must remain operational even if a dedicated QA role is unavailable or not assigned.

## 5. Test Levels & Coverage

Choose applicable test levels and categories based on the feature, architecture, requirements, risk, and platform. This is a coverage catalogue—not a requirement to run every category after every change.

### 5.1 Functional & Structural Testing

- Unit, component, module, subsystem, and integration testing.
- API, contract, end-to-end, system, acceptance, and workflow testing.
- Smoke, sanity, exploratory, and regression testing.
- Boundary-value, equivalence-partitioning, negative, and input-validation testing.
- Error-handling, timeout, retry, cancellation, recovery, and fault-tolerance testing.

### 5.2 Frontend & User Experience Testing

- UI behavior, interaction, navigation, and responsive-layout testing.
- Browser and embedded Qt WebEngine compatibility testing.
- Accessibility, keyboard navigation, and usability testing.
- Visual regression and screenshot comparison.
- Form validation, state transitions, loading, empty, and error-state testing.

### 5.3 Backend, Data & Integration Testing

- C++ backend, Python service, and JavaScript-to-C++ bridge testing.
- Qt WebChannel, IPC, process lifecycle, and message-delivery testing.
- API schema, authentication, authorization, and contract testing.
- Database schema, migration, transaction, integrity, backup, and restore testing.
- Network, external-service, offline, reconnect, and distributed-communication testing.

### 5.4 Quality Attributes & Operational Testing

- Performance, load, stress, spike, endurance, and scalability testing.
- CPU, memory, resource-leak, thread-safety, concurrency, and race-condition testing.
- Reliability, resilience, fault-injection, recovery, and availability testing.
- Security, privacy, dependency, secret, and vulnerability testing.
- Compatibility, cross-platform, installation, upgrade, packaging, and release testing.
- Logging, monitoring, tracing, diagnostics, and observability verification.

### 5.5 AI & Agent Testing

- Model output quality, accuracy, relevance, groundedness, consistency, and robustness.
- Prompt, context-window, conversation-state, and structured-output testing.
- Tool discovery, tool selection, argument validation, execution, and result-handling tests.
- Agent planning, task decomposition, delegation, coordination, and decision-flow tests.
- Memory retrieval, relevance, isolation, persistence, and update tests.
- Permission checks, user-approval gates, refusal behavior, and safe-action boundaries.
- Hallucination, prompt-injection, adversarial-input, and unsafe-tool-response testing.
- AI latency, throughput, token usage, cost, fallback, and provider-failure testing.
- Voice input/output, speech recognition, interruption, streaming, and real-time conversation testing when implemented.

Discover additional relevant testing methods when project requirements or evidence justify them.

## 6. Master Testing Tool Catalogue

Maintain one central, expandable catalogue of approved and evaluated tools. The following is the initial candidate catalogue for OmniXX's confirmed Qt 6 + Qt WebEngine, C++, HTML/CSS/JavaScript, Python, and AI architecture. It is a managed tool ecosystem—not a command to install or execute every tool.

### 6.1 C++ / Qt / CMake

1. **GoogleTest** — C++ unit testing.
2. **Qt Test (QTest)** — Qt classes, signals, slots, and application tests.
3. **CTest** — CMake-integrated test discovery and execution.
4. **Catch2** — Alternative C++ test framework; use where it provides a clear benefit over the selected primary framework.
5. **Cppcheck** — C/C++ static analysis.
6. **clang-tidy** — C++ diagnostics, modernization, and static checks.
7. **AddressSanitizer (ASan)** — Memory error detection.
8. **UndefinedBehaviorSanitizer (UBSan)** — Undefined behavior detection.
9. **ThreadSanitizer (TSan)** — Data races and thread-safety checks where supported.
10. **Valgrind** — Memory and runtime analysis on supported platforms.
11. **Google Benchmark** — C++ micro-benchmarking.
12. **Tracy Profiler** — Runtime performance and frame/task profiling.

### 6.2 C++ Coverage & Platform Profiling

13. **gcov** — GCC code coverage.
14. **lcov** — Coverage capture and reporting for compatible GCC workflows.
15. **llvm-cov** — LLVM/Clang coverage reporting.
16. **perf** — Linux performance profiling.
17. **Visual Studio Profiler** — Windows-native profiling.
18. **Instruments** — Apple-platform performance and diagnostics.

Use only the coverage and profiler tools compatible with the active compiler, operating system, and build configuration.

### 6.3 Frontend / Qt WebEngine

19. **Vitest** — JavaScript and frontend unit testing.
20. **Playwright** — Browser and end-to-end UI automation; validate Qt WebEngine compatibility before relying on it for embedded-app coverage.
21. **ESLint** — JavaScript and TypeScript linting.
22. **Prettier** — Consistent code formatting.
23. **Stylelint** — CSS linting.
24. **Storybook** — Isolated UI component development and verification.
25. **MSW (Mock Service Worker)** — Mock API and network behavior.
26. **axe-core** — Automated accessibility checks.
27. **Lighthouse** — Web performance, accessibility, and quality audits.
28. **Percy** — Visual regression service; evaluate licensing and hosted-service requirements before adoption.

### 6.4 Python / AI / ML

29. **pytest** — Python testing framework.
30. **pytest-cov** — Python coverage reporting.
31. **Hypothesis** — Property-based and generative testing.
32. **Ruff** — Python linting and formatting.
33. **mypy** — Static type checking.
34. **Pyright** — Python type analysis; select alongside or instead of mypy only when justified.
35. **Bandit** — Python security linting.
36. **DeepEval** — LLM and AI application evaluation.
37. **Ragas** — Retrieval-augmented generation evaluation.
38. **promptfoo** — Prompt, model, and LLM evaluation and red-team checks.

### 6.5 API / Contract / Integration

39. **Postman** — API request collections and manual/automated API checks.
40. **Newman** — Command-line execution of Postman collections.
41. **Schemathesis** — OpenAPI/GraphQL schema-based API testing.
42. **Pact** — Consumer-driven contract testing.
43. **Testcontainers** — Disposable containerized dependencies for integration tests.

### 6.6 Performance / Load / Observability

44. **k6** — Scriptable load and performance testing.
45. **Apache JMeter** — Load and protocol testing.
46. **Locust** — Python-based load testing.
47. **OpenTelemetry** — Standardized telemetry instrumentation and collection.
48. **Jaeger** — Distributed tracing visualization and analysis.

k6, JMeter, and Locust overlap in some workloads. Select the best fit rather than running all three by default.

### 6.7 Security / Supply Chain / Dependency Analysis

49. **Semgrep** — Static application security and code-pattern analysis.
50. **CodeQL** — Semantic code analysis and security queries.
51. **OWASP ZAP** — Dynamic web application security testing.
52. **OWASP Dependency-Check** — Known vulnerable dependency identification.
53. **Trivy** — Vulnerability and configuration scanning for supported targets.
54. **Gitleaks** — Secret detection in repositories and changes.
55. **TruffleHog** — Credential and secret discovery.
56. **Syft** — Software Bill of Materials (SBOM) generation.
57. **Grype** — Vulnerability scanning for images and SBOMs.
58. **ScanCode Toolkit** — Software license and component inventory analysis.
59. **pip-audit** — Python package vulnerability auditing.

### 6.8 Reporting / CI / Desktop Automation

60. **Allure Report** — Test result reporting and history visualization.
61. **GitHub Actions** — Continuous integration and automated workflow execution.
62. **Squish for Qt** — Commercial Qt GUI automation; evaluate licensing and platform coverage before adoption.

The catalogue may be extended with additional specialized tools when a real project requirement, platform gap, risk, or measurable quality benefit is identified. Do not treat this initial list as a maximum.

## 7. Tool Registry & Lifecycle Management

For every candidate or approved tool, maintain a registry record with:

- Tool name, category, purpose, and responsible domain.
- Supported languages, frameworks, platforms, and test types.
- Current approved version and compatibility constraints.
- Status: Evaluated, Approved, Available, Installed, Disabled, Deprecated, or Rejected.
- Installation source, license, dependencies, and security considerations.
- Configuration, invocation method, required permissions, and execution environment.
- Input/output formats, report locations, and evidence-retention rules.
- Known limitations, overlap with other tools, maintenance status, and replacement plan.

Keep all useful evaluated tools discoverable in the registry. Install baseline tools needed for the active stack; install specialist tools only when a justified requirement appears. Verify integrity, source, version, license, compatibility, and security before installation or upgrade. Do not silently download or execute untrusted tools.

## 8. Intelligent Tool Selection & Execution Planning

For each change, the Testing Orchestrator must:

1. Understand the task, acceptance criteria, changed code, and affected behavior.
2. Identify relevant engineers, components, interfaces, dependencies, and platforms.
3. Determine the test objectives and applicable test levels.
4. Select the smallest sufficient set of reliable tools for the initial checks.
5. Add complementary tools when independent verification, risk, or coverage gaps require them.
6. Prioritize fast, focused checks before expensive system-wide suites.
7. Expand testing when a failure, shared dependency, architectural change, security boundary, or uncertain result warrants it.
8. Record the selection rationale and tests intentionally not selected.
9. Avoid duplicate tools and overlapping test suites unless independent coverage provides measurable value.

Never run every tool for every feature. A tool must be selected because its specific capability is relevant to the code, behavior, risk, or acceptance criteria being verified.

## 9. Change Impact & Regression Strategy

Build and maintain traceable relationships between requirements, features, code components, dependencies, test cases, tools, and historical results.

When a change occurs:

- Identify direct and transitive dependency impact.
- Re-run tests for changed behavior and affected dependencies.
- Re-run integration and contract tests where interfaces or data flows change.
- Re-run broader regression tests when shared infrastructure, architecture, configuration, or critical workflows are affected.
- Preserve valid results for demonstrably unaffected areas.
- Revalidate tests after dependency, toolchain, platform, environment, or test-data changes when those changes can affect outcomes.
- Promote newly discovered defects into repeatable regression tests.
- If impact cannot be determined reliably, broaden the test scope rather than assuming unrelatedness.

A test marked PASS must remain traceable to the exact conditions under which it passed. Never reuse stale evidence as proof for a changed system.

## 10. Standard Test Execution Workflow

For every meaningful change:

1. **Establish Baseline:** Inspect the current code state, existing failures, build status, relevant test history, and environment.
2. **Define Acceptance Criteria:** Establish measurable expected behavior from approved requirements.
3. **Map Impact:** Identify changed files, components, interfaces, dependencies, data flows, platforms, and workflows.
4. **Plan Tests:** Select test types, cases, tools, execution order, and required evidence.
5. **Prepare Safely:** Use controlled test data and isolated, reversible resources.
6. **Build and Execute:** Run the selected checks and capture actual commands, versions, outputs, exit codes, and measurements.
7. **Diagnose:** Reproduce failures and distinguish product defects from test defects, environment issues, flaky behavior, and pre-existing failures.
8. **Fix Root Causes:** Correct the underlying issue without weakening assertions, deleting valid tests, hiding exceptions, or suppressing diagnostics.
9. **Retest:** Repeat failed tests, related tests, affected feature tests, and relevant regression checks until reliable results are obtained or a genuine blocker is documented.
10. **Expand When Needed:** Increase test scope when fixes or evidence reveal wider impact.
11. **Record Evidence:** Save results and clearly report passed, failed, blocked, skipped, and inconclusive checks.

## 11. Deep, Iterative & Reliable Testing

- A single successful run is not sufficient evidence for complex, intermittent, or high-risk behavior.
- Test normal flows, boundary conditions, invalid inputs, missing dependencies, permission failures, timeouts, interruptions, retries, and recovery paths where applicable.
- Repeat tests when needed to detect race conditions, intermittent failures, resource leaks, and unstable behavior.
- Use deterministic data, reproducible environments, reliable assertions, and controlled clocks wherever practical.
- Detect and investigate flaky tests; never silently convert intermittent failures into passes.
- Verify that tests exercise the intended code path and meaningful behavior.
- Review coverage gaps and test quality, not only coverage percentages.
- Preserve failure evidence before changing implementation or tests.
- Never fabricate results, metrics, coverage, logs, or execution claims.

## 12. Failure Handling & Quality Gates

- Required test failures block task completion and release approval.
- Report the test name, affected feature, reproducible conditions, expected result, actual result, and diagnostic evidence.
- Fix product defects at their root cause. Fix invalid tests or broken infrastructure separately and document the reason.
- A skipped test requires a reason, impact assessment, and follow-up where necessary.
- If hardware, permissions, credentials, platform access, or infrastructure prevents a test, report it as BLOCKED or NOT RUN—not PASS.
- Do not disable assertions, lower meaningful thresholds, suppress compiler warnings, hide exceptions, or change expected results merely to obtain a pass.
- Do not declare completion while required checks remain failed, unverified, or silently skipped.
- Apply stricter review and approval gates to destructive, security-sensitive, privacy-sensitive, and production-impacting tests.

## 13. Platform, Build & Runtime Verification

Test supported platforms using their actual toolchains and runtime environments. Never infer cross-platform success from a build or test on only one operating system.

Verify applicable Windows, macOS, Linux, and Raspberry Pi targets according to actual project support and available hardware or runners.

For desktop application changes:

- Build and test the relevant Debug target first.
- Launch the actual Debug executable and verify startup, feature behavior, runtime stability, and logs.
- Inspect compiler, linker, CMake, dependency, terminal, runtime, Debug Console, and IDE diagnostics.
- Resolve genuine errors and warnings; do not suppress diagnostics to create a clean-looking result.
- Verify the Release build and executable after required Debug checks pass.
- Test packaging, installation, upgrade, launch, and uninstall when affected.
- Never claim a platform, executable, or device was tested unless it was actually run and verified.

## 14. AI, Agent, Voice & Inter-Component Verification

For AI and agent functionality, verify more than whether a model returns a response. Test applicable behavior including:

- Input validation, context handling, structured output, and conversation state.
- Planning, task decomposition, tool discovery, tool selection, argument validation, and result handling.
- Permission checks, approval gates, and prevention of unauthorized actions.
- Memory retrieval, relevance, isolation, persistence, and update behavior.
- Agent-to-agent communication, message ordering, delivery, retries, timeouts, and duplicate-message handling.
- State transitions, cancellation, recovery, and interrupted workflows.
- Model quality, groundedness, consistency, robustness, latency, and resource usage.
- Safe handling of malformed, adversarial, ambiguous, or unavailable tool responses.

For real-time voice features, test microphone permissions, audio capture, speech recognition, streaming, interruption, turn-taking, text-to-speech, playback, device changes, network loss, latency, and recovery as applicable.

Use deterministic mocks and repeatable evaluation datasets where appropriate. Clearly distinguish measured behavior from assumptions.

## 15. Test Data, Environment & Safety

- Keep test data separate from real user data and production data.
- Never expose secrets, tokens, credentials, personal information, or private datasets in test logs or reports.
- Use mocks, fakes, containers, temporary databases, or isolated resources where appropriate.
- Clean up only resources created by the test run and only when ownership is certain.
- Make destructive, load, stress, fault-injection, and recovery tests safely bounded and approval-gated where required.
- Protect user files, project data, system settings, and unrelated processes.
- Document environment assumptions and setup so tests can be reproduced.
- Do not use production credentials or real user data for routine automated testing.

## 16. Test Evidence, History & Reporting

Maintain traceable evidence for each test run, including where available:

- Task, requirement, feature, commit, build, and platform identifiers.
- Test category, test case, target component, and acceptance criterion.
- Tool/framework name, version, configuration, and execution environment.
- Exact command or workflow, start time, duration, and exit code.
- Expected result and actual result.
- Status: PASS, FAIL, BLOCKED, SKIPPED, or INCONCLUSIVE.
- Relevant logs, screenshots, traces, reports, and diagnostic artifacts.
- Metrics with units, such as latency, throughput, memory, CPU, FPS, accuracy, or coverage.
- Failure diagnosis, corrective change, retest outcome, and evidence links.
- Reason a historical result was reused or invalidated.

Report only tests that actually ran. Do not invent values or present examples as real measurements. Distinguish test coverage from proof of correctness. Retain history in a searchable, version-aware form and protect it from accidental deletion or tampering.

## 17. Completion & Release Readiness

A feature or task may be marked complete only when:

1. Approved acceptance criteria are satisfied.
2. Relevant builds complete successfully.
3. Required focused tests pass.
4. Relevant integration and impact-based regression checks pass.
5. Runtime behavior has been verified when execution is required.
6. Failures are fixed and retested, or explicitly disclosed as blockers.
7. Skipped and unavailable tests are transparently documented.
8. No known critical issue is hidden or misrepresented.
9. Evidence supports every completion claim.

A release may proceed only after the complete applicable regression, platform, security, performance, compatibility, packaging, installation, upgrade, and release-readiness checks meet their defined quality gates. The final scope must be determined by the release's actual features, risks, platforms, and requirements.

## 18. Continuous Improvement

Continuously review test effectiveness, execution time, flaky-test rates, escaped defects, coverage gaps, tool health, tool overlap, and recurring failure patterns. Improve test selection, automation, diagnostics, evidence quality, and reliability based on measured outcomes.

Evaluate new tools when a demonstrated project need justifies them. Check maintenance, licensing, security, platform support, compatibility, and incremental value before adoption. Preserve useful existing tests and avoid redundant suites.

**Core Principle:** Build continuously, test continuously, preserve valid evidence, analyze change impact, select the right tools automatically, retest affected behavior, and expand verification as OmniXX grows. Never confuse a previous pass, successful command, green dashboard, or high coverage number with permanent proof of software quality.
