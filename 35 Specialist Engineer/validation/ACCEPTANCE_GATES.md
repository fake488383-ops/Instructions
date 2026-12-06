# Acceptance Gates

Integration is READY only when all applicable gates have evidence. A config file existing is not a passing runtime test.

| Gate | Required evidence | Failure status |
|---|---|---|
| Roster integrity | Exactly 35 unique role directories; each has ENGINEER.md and CAPABILITY_PROFILE.json | FAIL |
| Host detection | Actual provider/runtime and version detected | NOT_CONFIGURED / NOT_VERIFIED |
| Host capabilities | File, terminal, output and sub-agent capabilities probed individually | NOT_SUPPORTED / BLOCKED |
| Single-role smoke test | One selected Engineer charter read, task scoped, real work/check completed, handoff returned | FAIL |
| Multi-role coordination | Two or more relevant roles have non-overlapping ownership and traceable handoffs | FAIL |
| QA automation | QA Automation Engineer runs applicable automated tests and returns output | FAIL / NOT_CONFIGURED |
| QA product testing | QA Testing Engineer performs applicable manual product/runtime checks | FAIL / NOT_CONFIGURED |
| Defect recovery | Failure logged, owner assigned, fix applied, same check rerun | FAIL |
| Runtime verification | Actual app/page loads and visible behavior is checked; process start alone is insufficient | FAIL / NOT_VERIFIED |
| Final evidence | Task ID, checks, outcomes, artifacts, unresolved risks and limitations recorded | FAIL |

## PASS rules
- PASS requires a reproducible command/action, observed result and evidence.
- If a capability cannot be tested in this environment, use NOT_VERIFIED.
- If a required executable, account connection or API is absent, use NOT_CONFIGURED or NOT_SUPPORTED.
- If blocked by permissions, network or quota, use BLOCKED and name the blocker.
- Never convert skipped tests into PASS.
- A build PASS and EXE launch PASS do not establish frontend rendering, WebChannel operation, visual correctness or interaction success.
