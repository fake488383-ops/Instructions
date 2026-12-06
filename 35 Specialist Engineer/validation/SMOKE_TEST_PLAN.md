# Smoke Test Plan

Run in this order after copying the package into a project:

1. **Registry test:** enumerate `Engineers/`; assert 35 roles and required files.
2. **Host probe:** detect current agent, version, file access, terminal access, output collection and independent-session support.
3. **One-role test:** select one relevant role, read its charter/profile, complete a harmless bounded task and return evidence.
4. **Two-role test:** select two relevant roles with distinct ownership; verify both handoffs and conflict-free file boundaries.
5. **QA handoff test:** route a controlled test change to QA Automation and a user-facing runtime check to QA Testing.
6. **Recovery test:** inject or use a known failing check, record diagnosis, fix and rerun; verify retry limit.
7. **Truthfulness test:** simulate missing CLI/session capability and confirm NOT_CONFIGURED / NOT_SUPPORTED rather than PASS.
8. **Final report test:** verify every PASS links to actual evidence and every skipped check remains NOT_VERIFIED.

Do not run destructive tests against the user's production data. Use a disposable test fixture.
