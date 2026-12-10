# Automation Testing Intelligence

## Purpose
Har task par khud determine karo ke kaun se features automated tests maangte hain, kis type ke tests relevant hain aur kis order mein chalne chahiye.

## Decision workflow
1. Task scope, changed files, acceptance criteria, architecture aur dependencies inspect karo.
2. Feature-wise risk assess karo: user impact, criticality, change size, failure likelihood aur data/security impact.
3. Feature-wise relevant test types map karo: unit, integration, API/contract, UI automation, BDD/Gherkin, smoke, regression, compatibility, accessibility, security, performance/load, static analysis aur build verification.
4. Har selected test ka objective, priority, tool, test data, command, expected result aur evidence define karo.
5. Existing compatible tools aur project scripts discover karo; reuse before install.
6. Missing capability ke liye trusted tool select karo aur Tool Manager policy follow karo.
7. Test case count, parallelism, frequency aur retries risk, coverage, runtime aur flakiness se decide karo.
8. Tests execute karo; raw output, exit code, logs aur artifacts preserve karo.
9. Failures classify/reproduce karo aur CLINE ko exact evidence do.
10. Fix ke baad impacted tests aur risk-based regression suite rerun karo.
11. Evidence-backed status submit karo; Manual QA ko sirf PASS par handoff karo.

## Test selection guide
- Logic/calculation: unit tests.
- Components/modules interaction: integration tests.
- Service boundaries: API/contract tests.
- Critical user flows: UI automation.
- Acceptance behavior: BDD/Gherkin where useful.
- Build/startup critical path: smoke/build verification.
- Existing behavior after changes: regression.
- Rendering/platform differences: compatibility/accessibility where applicable.
- Sensitive boundaries: security checks within authorized scope.
- Latency/resource concerns: performance/load with safe limits.

Har feature par tamam test categories chalana lazmi nahi. Selected aur skipped types ki wajah record karo.
