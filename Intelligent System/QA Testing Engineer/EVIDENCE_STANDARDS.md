# Manual QA Evidence Standards

## Required fields
- Task ID and manual test/session ID
- Application name, exact executable path and build configuration
- OS/runtime/environment details relevant to the result
- Feature, test objective, preconditions and exact steps
- Expected result and actual result
- PASS / FAIL / BLOCKED / NOT_VERIFIED
- Timestamp and screenshot/log/artifact references
- Failure reproduction details and severity rationale

## Evidence quality
- Capture screenshots from the actual running application.
- Preserve relevant application output and process exit status when available.
- Keep evidence linked to the exact build and test case.
- Redact personal data, tokens, passwords and secrets.
- Do not fabricate, edit misleadingly or infer evidence.
- Missing evidence means no PASS for that check.

## Retention
Keep task evidence in the project's designated QA evidence location and follow project retention policy. Do not auto-delete project source files or user data.