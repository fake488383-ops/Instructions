# Accountability and Audit Policy

## 1. Accountability model

- The AI Agent is accountable for task coordination, decision quality, correct framework routing, truthful status, and the integrated final outcome.
- Each Engineer is accountable for its assigned specialist deliverables under `Engineers/`.
- The Testing Engine is accountable for its documented operational supervision, monitoring, recovery, and verified evidence aggregation.
- QA Testing Engineer and QA Automation Engineer remain accountable for their respective product testing work.
- The user or authorized organization retains decisions that require their approval or risk acceptance.

Coordination does not transfer implementation ownership. A report or role assignment is not proof that work occurred.

## 2. Material decision record

Record material decisions in the project's existing appropriate record location or task notes; do not create a new root-level location solely for governance. Include:
- decision ID or task reference, date/time where available;
- problem, user outcome, and constraints;
- decision owner and consulted specialist roles;
- verified facts, assumptions, unknowns, and evidence references;
- viable options and key trade-offs;
- selected option and concise rationale;
- risk band, authority level, approval/conditions if applicable;
- implementation owner, verification owner, and acceptance criteria;
- actual result, deviations, and reconsideration trigger.

Do not record secrets, tokens, private credentials, or unnecessary personal data.

## 3. Work accountability

For each material work item, ensure there is:
- one clearly accountable specialist owner (or explicitly divided deliverables);
- defined scope, dependencies, and acceptance criteria;
- evidence of actual dispatch/execution when runtime delegation is claimed;
- implementation or artifact evidence;
- independent checks appropriate to the work;
- a truthful final disposition: MET, PARTIALLY MET, NOT MET, BLOCKED, or NOT VERIFIED.

Use the Testing Engine's records for its verified operational/testing evidence. Do not duplicate its internal logs or invent runtime/session details.

## 4. Exceptions

An exception must state:
- the exact rule or requirement that cannot be met;
- why compliance is currently impossible or disproportionate;
- affected scope and risk;
- alternatives considered;
- temporary safeguards and expiry/review condition;
- the authority that approved it, if approval is required;
- owner responsible for restoring compliance.

No exception can authorize bypassing higher-level security or platform controls. An unapproved exception remains a blocker, not an accepted deviation.

## 5. Evidence integrity

- Distinguish observed evidence from agent interpretation.
- Keep evidence traceable to its genuine source.
- Use timestamps, metrics, and counts only when actually available.
- Do not fabricate Engineer sessions, approvals, tests, measurements, or completion.
- Preserve failed and contradictory evidence when relevant; do not cherry-pick only successful results.
- Mark missing, inaccessible, stale, or inconclusive evidence honestly.

## 6. Review and continuous improvement

Review governance decisions when actual outcomes reveal a faulty assumption, repeated conflict, avoidable risk, or unnecessary process. Improve the smallest relevant rule or workflow. Do not weaken a safeguard solely to make a task appear complete, and do not add process that provides no meaningful control or decision value.
