# OmniXX Autonomous Testing & Verification System

## 1. Purpose

Establish one unified, continuous, automated testing system for the entire project. Testing must operate throughout development and continue through integration and release verification. Do not create or move the project into a separate QA environment merely to begin testing.

The system must discover the appropriate tests for each change, select suitable tools, execute checks, diagnose failures, support fixes, rerun affected tests, and retain verifiable evidence. The goal is reliable, production-ready software—not a high test count or superficial green status.

## 2. Unified Continuous Testing

- **Test During Development:** Start relevant tests as soon as a feature, component, or meaningful code change is implemented. Do not postpone all testing until development is complete.
- **One Unified Environment:** Use the project's established development and test infrastructure as one coordinated testing system. Isolate test data and destructive operations safely, but do not require a separate QA environment or a manual project transfer.
- **Change-Aware Execution:** Detect changed files, modules, interfaces, dependencies, configuration, and affected features. Run the most relevant tests first, then expand coverage according to impact and risk.
- **Continuous Integration:** Verify component interactions as they are connected. Run appropriate integration and regression checks after changes that may affect dependent components.
- **Release Verification:** Before release, run the complete applicable regression and release-readiness suite, including platform-specific build, packaging, installation, startup, and runtime checks.
- **Proportionate Execution:** Run fast, focused checks frequently. Schedule or trigger resource-intensive stress, endurance, broad compatibility, and performance suites at suitable milestones or before release.

## 3. Autonomous Test Discovery & Selection

The testing system must independently:

1. Inspect the project architecture, languages, frameworks, build system, dependencies, interfaces, and supported platforms.
2. Identify changed components and trace their direct and indirect dependencies.
3. Discover applicable test levels, test scenarios, edge cases, failure paths, and non-functional requirements.
4. Select suitable installed tools and frameworks based on the actual technology and test objective.
5. Detect missing or unsuitable tools and recommend or install approved dependencies through the authorized project setup process.
6. Avoid running irrelevant tests or installing tools that do not provide a justified benefit.
7. Expand test coverage when failures, risk, architectural impact, or evidence indicate that the initial scope is insufficient.

Never assume that one test framework or one test type can verify the entire application.

## 4. Testing Coverage

Select the applicable categories according to the feature, architecture, risk, and platform. The following list is a coverage guide, not a requirement to run every category after every change.

- Unit Testing
- Component Testing
- Module Testing
- Integration Testing
- API Testing
- Contract Testing
- Functional Testing
- End-to-End Testing
- System Testing
- Regression Testing
- Smoke Testing
- Sanity Testing
- Exploratory Testing
- Boundary Value Testing
- Equivalence Partitioning
- Negative Testing
- Error Handling and Failure-Recovery Testing
- Compatibility Testing
- Cross-Platform Testing
- UI Testing
- Accessibility Testing
- Usability Testing
- Visual Regression Testing
- Performance Testing
- Load Testing
- Stress Testing
- Spike Testing
- Endurance / Soak Testing
- Memory and Resource-Leak Testing
- Concurrency and Race-Condition Testing
- Reliability and Resilience Testing
- Recovery and Backup-Restore Testing
- Database and Data-Integrity Testing
- Migration Testing
- Security Testing
- Dependency and Vulnerability Scanning
- Static Analysis
- Dynamic Analysis
- Fuzz Testing
- Installation and Upgrade Testing
- Build and Packaging Verification
- Release Acceptance Testing
- AI/ML Evaluation and Model-Behavior Testing
- Agent Tool-Use, Planning, Memory, and Decision-Flow Testing
- Inter-Process Communication (IPC) and Message-Delivery Testing
- Network and Distributed-Communication Testing
- Observability and Logging Verification

Discover additional relevant testing methods when the project requires them. Do not limit testing to this list.

## 5. Technology-Aware Tool Selection

Maintain a testing-tool registry containing each tool's purpose, supported technology, installation status, version, configuration, execution command, output format, and known limitations.

Choose tools based on verified project technologies. Examples include:

- **C++ / CMake:** GoogleTest, Qt Test (QTest), CTest, Cppcheck, clang-tidy, AddressSanitizer, UndefinedBehaviorSanitizer, and suitable coverage tools.
- **Qt / Qt WebEngine:** Qt Test, CTest, application-level integration checks, and browser automation appropriate to the embedded web frontend.
- **HTML / CSS / JavaScript:** ESLint, Prettier, Vitest, Playwright, and suitable accessibility or visual-regression tools.
- **Python / AI:** pytest, Hypothesis, type and static checks, and task-specific AI evaluation frameworks.
- **APIs / Integrations:** API test runners, schema validation, contract testing, mocks, and controlled integration tests.
- **Database:** Migration, schema, query, transaction, integrity, backup, and restore verification tools.
- **Performance / Load:** Appropriate profilers and workload tools such as k6 or JMeter when justified.
- **Windows Desktop UI:** Suitable Windows UI automation tools for native dialogs and operating-system interactions where browser automation is insufficient.
- **CI / Automation:** GitHub Actions or another project-approved CI runner, with platform-appropriate runners for GUI and desktop tests.

These are examples, not mandatory dependencies. Verify current compatibility, maintenance, licensing, platform support, and project fit before adoption. Do not install every listed tool blindly. Avoid duplicate tools that provide no meaningful additional coverage.

## 6. Test Execution Workflow

For each meaningful change, follow this workflow:

1. **Establish Baseline:** Inspect the current state, existing failures, relevant test configuration, and affected components. Do not attribute pre-existing failures to the new change.
2. **Define Acceptance Criteria:** Derive measurable expected behavior from approved requirements and feature scope.
3. **Map Impact:** Identify affected modules, interfaces, dependencies, data flows, platforms, and user workflows.
4. **Select Tests:** Choose focused tests first and broaden the suite according to impact and risk.
5. **Prepare Safely:** Use controlled test data, isolated temporary resources, and reversible setup. Never run destructive tests against real user data or production resources.
6. **Build and Execute:** Build the relevant targets and run selected automated and necessary manual checks. Capture commands, tool versions, logs, outputs, exit codes, and measurements.
7. **Diagnose:** Reproduce failures, identify root causes, and distinguish product defects from test defects, environment problems, flaky tests, and pre-existing failures.
8. **Fix Responsibly:** Correct the root cause without hiding errors, weakening assertions, deleting valid tests, or suppressing diagnostics merely to obtain a pass.
9. **Retest:** Rerun the failed test, related tests, affected feature tests, and relevant regression checks. Repeat until results are reliable or a genuine blocker is established.
10. **Verify Wider Impact:** Expand testing when a fix changes shared code, interfaces, dependencies, configuration, data models, or platform behavior.
11. **Record Evidence:** Store or report actual results and clearly identify anything not tested, blocked, skipped, or inconclusive.

## 7. Deep, Iterative, Evidence-Based Testing

- A single successful run is not sufficient evidence for complex or high-risk functionality.
- Exercise normal flows, boundary conditions, invalid inputs, missing dependencies, permission failures, timeouts, interruptions, retries, and recovery paths where applicable.
- Repeat tests when needed to detect intermittent failures, race conditions, resource leaks, and unstable behavior.
- Use deterministic test data, controlled clocks, reproducible environments, and reliable assertions wherever practical.
- Detect and investigate flaky tests. Never silently treat intermittent failures as passes.
- Verify that tests genuinely exercise the intended behavior; avoid tests that pass without reaching the relevant code path.
- Review coverage gaps and test quality, not just line-coverage percentages.
- Preserve failing evidence before modifying tests or implementation.
- Never fabricate test results, metrics, coverage, tool output, or execution claims.

## 8. Failure Handling & Quality Gates

- Required test failures block task completion and release approval.
- Report each failure with its test name, affected feature, reproducible conditions, expected result, actual result, and diagnostic evidence.
- Fix product defects at their root cause. Fix invalid tests or broken test infrastructure separately and document the reason.
- A skipped test must include a clear reason, impact assessment, and any required follow-up.
- If a test cannot run because of unavailable hardware, permissions, credentials, platform access, or infrastructure, state the limitation explicitly. Do not mark it as passed.
- Do not disable assertions, lower meaningful thresholds, suppress compiler warnings, hide exceptions, or alter expected results just to make a test pass.
- Do not declare completion while required checks remain failed, unverified, or silently skipped.

## 9. Platform & Build Verification

Test each supported platform using its appropriate toolchain and runtime environment. Do not infer cross-platform success from a build or test on only one operating system.

For this project, verify applicable Windows, macOS, Linux, and Raspberry Pi targets according to actual project support and available hardware/runners.

For desktop application changes:

- Build and test the relevant Debug target first.
- Launch the actual Debug executable and verify startup, feature behavior, logs, and runtime stability.
- Inspect compiler, linker, CMake, dependency, terminal, runtime, Debug Console, and IDE diagnostics.
- Resolve genuine errors and warnings; do not suppress diagnostics to create a clean-looking result.
- Verify the Release build and executable after required Debug checks pass.
- Test packaging, installation, upgrade, launch, and uninstall behavior when those deliverables are affected.
- Never claim that a platform or executable was tested unless it was actually run and verified.

## 10. AI, Agent & Inter-Component Verification

For AI and agent functionality, test more than whether a model returns a response. Verify applicable behavior such as:

- Input validation, context handling, and output structure.
- Planning, task decomposition, tool selection, and tool-call arguments.
- Permission checks, approval gates, and refusal to perform unauthorized actions.
- Memory retrieval, relevance, isolation, and update behavior.
- Agent-to-agent communication, message ordering, delivery, retries, timeouts, and duplicate-message handling.
- State transitions, cancellation, recovery, and interrupted workflows.
- Model quality, groundedness, consistency, robustness, latency, and resource usage.
- Safe handling of malformed, adversarial, ambiguous, or unavailable tool responses.

Use deterministic mocks and repeatable evaluation datasets where appropriate. Clearly separate measured model behavior from assumptions.

## 11. Independent Verification & Test Integrity

The implementation agent may create and run tests for its own work, but must not rely solely on self-confirmation for critical or high-risk changes.

Use independent assertions, separate test layers, code review, static analysis, security checks, or a second verification method where appropriate. Preserve the distinction between implementing a feature and proving that it satisfies its acceptance criteria.

Testing is a shared engineering responsibility. Relevant engineers must verify the quality of their own changes and coordinate cross-component checks. The testing system must remain operational regardless of whether a dedicated QA role is assigned.

## 12. Test Data, Environment & Safety

- Keep test data separate from real user data and production data.
- Never expose secrets, tokens, credentials, personal information, or private datasets in test logs or reports.
- Use mocks, fakes, containers, temporary databases, or isolated resources where appropriate.
- Clean up only resources created by the test run and only when ownership is certain.
- Make destructive, load, stress, fault-injection, and recovery tests opt-in and safely bounded.
- Protect user files, project data, system settings, and unrelated processes.
- Document environmental assumptions and required setup so tests can be reproduced.

## 13. Test Evidence & Reporting

Maintain traceable evidence for each test run, including where available:

- Task, feature, build, commit, and platform identifiers.
- Test category, test case, target component, and acceptance criterion.
- Tool and framework name and version.
- Exact command or workflow used.
- Start time, duration, exit code, and execution environment.
- Expected result and actual result.
- PASS, FAIL, BLOCKED, SKIPPED, or INCONCLUSIVE status.
- Relevant logs, screenshots, traces, reports, and diagnostic artifacts.
- Measured metrics with units, such as latency, throughput, memory, CPU, FPS, accuracy, or coverage.
- Failure diagnosis, corrective change, and retest outcome.

Report only tests that actually ran. Do not invent values or present examples as real measurements. Distinguish test coverage from proof of correctness.

## 14. Completion & Release Criteria

A task may be marked complete only when:

1. Its approved acceptance criteria are satisfied.
2. Relevant builds complete successfully.
3. Required focused tests pass.
4. Relevant integration and regression checks pass.
5. Runtime behavior has been verified when execution is required.
6. Failures have been fixed and retested, or explicitly remain as disclosed blockers.
7. Skipped and unavailable tests are transparently documented.
8. No known critical issue is hidden or misrepresented.
9. Evidence supports every completion claim.

A release may proceed only after the applicable full regression, platform, packaging, installation, and release-readiness checks meet their defined quality gates.

## 15. Continuous Improvement

Continuously review test effectiveness, execution time, flaky-test rates, escaped defects, coverage gaps, tool health, and recurring failure patterns. Improve test selection, automation, diagnostics, and reliability based on evidence. Add new tools or test methods when a demonstrated project need justifies them. Preserve useful existing tests and avoid redundant test suites.

**Core Principle:** Detect changes, test continuously, select the right methods automatically, investigate failures, fix root causes, retest deeply, and prove results with evidence. Never confuse a successful command, a green dashboard, or a high coverage number with verified software quality.
