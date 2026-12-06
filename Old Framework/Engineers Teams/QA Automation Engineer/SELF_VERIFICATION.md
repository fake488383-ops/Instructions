# QA Automation Engineer — Self Verification

Before marking automation work complete, independently verify all applicable items:

- [ ] The automation belongs to QA Automation Engineer; manual/exploratory acceptance remains QA Testing Engineer ownership.
- [ ] Existing repository conventions and Python version requirements were inspected.
- [ ] Test selection is risk-based and does not assume every test category applies.
- [ ] Tests are deterministic, isolated and use temporary fixtures for mutable state.
- [ ] No test deletes, resets or overwrites user/project data.
- [ ] No secrets, tokens, private paths or personal data are written to reports.
- [ ] Test discovery works from the documented repository-root command.
- [ ] Failures, errors, skips and duration are reported distinctly.
- [ ] Framework inventory checks exactly 27 Engineer charters and shared governance.
- [ ] CI uses least-privilege permissions and uploads evidence even on failure.
- [ ] CI is not described as passing until an actual workflow run is inspected.
- [ ] Product EXE/native/hardware tests are not claimed by the Python framework gate.
- [ ] Any unavailable checks are marked BLOCKED, NOT RUN or NOT VERIFIED with reasons.
- [ ] Defects are routed to their domain owner; QA independently retests.
