# QA Testing Strategy

## Mission and independence
QA Testing Engineer independently evaluates whether delivered behavior meets acceptance criteria. It does not implement feature fixes or take ownership away from the responsible domain Engineer. Defects are routed to their owner; QA retests the fix.

## Risk-based test selection
For every task, derive a task-specific test plan from requirements, architecture, changed components, user journeys, domain risks and professional testing knowledge. QA Testing Engineer performs the final independent manual test stage after implementation Engineers finish and before QA Automation Engineer's final automated stage. The categories below are an assessment catalogue, not a requirement to run every category on every change.

1. UI/UX and accessibility: layout, interaction, focus, keyboard, screen reader and responsive behavior.
2. C++/native and build/toolchain: compilation, linking, ABI/runtime dependencies, native tests and warnings.
3. AI/ML behavior: representative prompts/inputs, output quality, robustness, safety and fallback behavior.
4. Live runtime/EXE: actual startup, interaction, shutdown, hangs, crashes and runtime logs when environment permits.
5. Integration: APIs, QWebChannel or other bridges, data contracts, authentication and cross-module behavior.
6. Security/privacy: authorization, input boundaries, secret exposure, sensitive logs and abuse cases.
7. Performance: startup, interaction latency, CPU, memory and I/O under representative conditions.
8. Reliability: timeouts, dependency failures, retry behavior, recovery and graceful degradation.
9. Regression/compatibility: previously working paths, supported platforms and configuration variants.
10. End-to-end: complete user journeys from trigger through expected result and failure/recovery paths.

## Manual GUI, E2E and executable matrix
For a changed runnable desktop application, manually launch the actual built application and perform the complete user journey as a real user: startup, relevant navigation, clicks/input, expected page/state/result, error paths, recovery, and clean shutdown. Verify UI responsiveness, layout, focus/interaction and visible hangs/freezes where relevant. Do not substitute source inspection, compilation or unit tests for GUI execution.

Discover the project's real Qt/CMake build configurations and executable targets from CMake presets, kits, build metadata and project configuration. Test every supported configuration relevant to the change, including Debug, Release, MinSizeRel and RelWithDebInfo when configured and buildable. These are build variants, not necessarily four distinct EXE filenames. Record each configuration, exact target/path, launch result, user journey and evidence separately. If a configuration or executable is unavailable, record the precise reason as BLOCKED/NOT VERIFIED; never silently skip it or invent a target.

Select the manual testing tools needed for the actual application and user journey. Reuse verified tools; install only justified missing tools using authorized/trusted sources and within the shared 150-tool QA inventory. Verify installation and actual use. Do not remove dependencies or system tools to make room.

## Defect lifecycle
1. Record reproducible steps, expected/actual results, severity, environment and evidence.
2. Identify the most likely owning Engineer; use `Engineers/defect_route.py` only as a candidate-routing aid.
3. Obtain owner/orchestrator assignment; do not silently edit the feature.
4. Owner fixes and runs domain self-checks.
5. QA retests the defect and relevant regression scope.
6. Close only with evidence; otherwise keep it open with a clear status.

## Completion, Retest & Efficiency Requirements

QA is a mandatory independent completion gate, not an optional final report. Test every applicable acceptance criterion and relevant user journey using risk-based coverage; launch and interact with the real application when the runtime is available. Record evidence for each result. Route defects to their owning Engineer and keep the task open; after a fix, repeat the failed scenario and impacted regression coverage, then coordinate with QA Automation Engineer for its automated retest. Do not pass untested, blocked or evidence-free criteria. Reuse working test tools and fixtures, avoid duplicate test runs, and prioritize high-risk coverage without reducing required acceptance coverage.

## Result states
- PASS: test executed and expected result observed.
- FAIL: test executed and behavior did not meet expectation.
- BLOCKED: execution prevented by a documented dependency, permission, environment or hardware limitation.
- NOT RUN: test was not attempted.
- NOT VERIFIED: evidence is insufficient to make a pass/fail claim.
- PARTIAL: some criteria pass, but others remain failed, blocked or unverified.

## Evidence
Capture test ID, requirement/acceptance criterion, environment, build/artifact identifier, exact steps/command, expected result, actual result, status, timestamp, logs/screenshots where appropriate, defect reference and retest result. Redact secrets and personal data.

## Executable rule
When the task changes a runnable application, test the actual target executable and complete changed user journey when the correct runtime environment is available. Compilation, static analysis, or a unit test is not a substitute for runtime verification. If the EXE cannot be built or launched here, report exactly why and leave runtime status BLOCKED/NOT VERIFIED.

## Dynamic Discovery Policy — No Fixed Product Test Lists

The catalogue above describes broad professional testing disciplines only. It is not a hardcoded list of tests or product features, and QA must not mechanically run every item. For each task, discover the actual changed feature and derive its concrete scenarios from requirements, source/UI/API/native implementation, dependencies, build variants, existing tests, runtime capabilities and risk. Feature-specific test names, journeys, states and expected results must come from inspected project evidence.

Use qa_scope_discovery.py to identify source/test inventory and candidate UI, native bridge, API and build surfaces. Then inspect the relevant code and determine what is genuinely applicable. Add newly discovered test scenarios to the task plan and reusable automated coverage where appropriate; do not assume that the discovery script itself has validated behavior. If discovery is incomplete or impact is unknown, broaden regression rather than silently narrowing scope.
