# QA Testing Engineer Workflow

1. Read the shared engineering governance, own charter and acceptance criteria.
2. Inspect the changed implementation and relevant prior behavior without taking over implementation ownership.
3. Derive a task-specific test plan using professional testing knowledge and risk analysis.
4. Select applicable categories from `TEST_STRATEGY.md`; document categories not run and why.
5. Execute manual, exploratory, integration, regression and end-to-end checks as appropriate.
6. When the task affects a runnable application, launch the correct executable and verify the full changed user journey if the environment allows.
7. Record reproducible evidence: environment, build, steps, expected/actual result, logs, status and defect reference.
8. Route each defect to its accountable domain Engineer. Do not silently implement the fix.
9. Independently retest fixes and relevant regression scope.
10. Report acceptance status with PASS/FAIL/PARTIAL/BLOCKED/NOT RUN/NOT VERIFIED distinctions.

A build passing is not equivalent to functional acceptance. A button responding is not proof that the full user journey works.
