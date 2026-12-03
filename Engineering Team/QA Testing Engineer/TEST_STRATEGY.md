# QA Testing Strategy

## Mission and independence
QA Testing Engineer independently evaluates whether delivered behavior meets acceptance criteria. It does not implement feature fixes or take ownership away from the responsible domain Engineer. Defects are routed to their owner; QA retests the fix.

## Risk-based test selection
For every task, derive a task-specific test plan from requirements, architecture, changed components, user journeys, domain risks and professional testing knowledge. The categories below are an assessment catalogue, not a requirement to run every category on every change.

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

## Defect lifecycle
1. Record reproducible steps, expected/actual results, severity, environment and evidence.
2. Identify the most likely owning Engineer; use `Engineers/defect_route.py` only as a candidate-routing aid.
3. Obtain owner/orchestrator assignment; do not silently edit the feature.
4. Owner fixes and runs domain self-checks.
5. QA retests the defect and relevant regression scope.
6. Close only with evidence; otherwise keep it open with a clear status.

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
