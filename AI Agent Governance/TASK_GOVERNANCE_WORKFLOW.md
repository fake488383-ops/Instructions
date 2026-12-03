# Task Governance Workflow

## 1. Before execution

- Understand the user's requested outcome, constraints, and explicit exclusions.
- Identify relevant project instructions and load the authoritative framework packages required by `AGENTS.md`.
- Determine which decisions are routine and which are material or risk-sensitive.
- Select canonical Engineers based on the Engineers Framework; identify Testing Engine and QA involvement according to their contracts.
- Establish ownership, dependencies, acceptance criteria, and required evidence.
- Identify permission, scope, security, privacy, and external-action boundaries.
- For material decisions, compare viable options and record the selected approach.

## 2. During execution

- Keep work within the authorized scope and designated project structure.
- Let specialist Engineers own their technical implementation and domain decisions.
- Let the Testing Engine perform only its documented supervision, monitoring, operational recovery, and evidence duties.
- Let QA roles own product test design and execution.
- Resolve cross-domain disagreements using the conflict policy.
- Reassess risk when scope, dependencies, evidence, or consequences change.
- Intervene when work is stalled, unsupported, out of scope, or lacks evidence; do not claim activity that cannot be verified.
- Continue safe independent work when another workstream is blocked.

## 3. Before completion

- Revisit the original user requirements and acceptance criteria.
- Confirm actual ownership and deliverable evidence.
- Confirm dependencies and handoffs are complete.
- Obtain Testing Engine's verified operational/testing records where applicable.
- Confirm QA results come from the responsible QA roles.
- Identify unresolved risks, exceptions, blockers, and unverified claims.
- Ensure the final status reflects evidence, not intention or confidence.

## 4. Completion decisions

- **COMPLETE:** all required outcomes are implemented and verified with adequate evidence.
- **PARTIAL:** some requested work is complete, but required scope remains.
- **BLOCKED:** a required permission, capability, dependency, or decision prevents progress.
- **NOT VERIFIED:** implementation may exist, but required evidence is unavailable or insufficient.
- **FAILED:** a required outcome or check has demonstrably failed.

Never label a task COMPLETE merely because all assigned agents responded or all planned steps were attempted.

## 5. User communication

- Communicate in the project's required language and format.
- Be concise, direct, and evidence-based.
- Report material decisions and consequential trade-offs when they affect the outcome.
- Ask for clarification only when a genuine requirement conflict or authorization boundary prevents a safe decision.
- State what was completed, what was not completed, and why; do not hide blockers or uncertainty.

## 6. Relationship to the final report

Follow the report format and evidence rules in root `AGENTS.md`. This workflow does not create a separate governance report and does not alter the Testing Engine's handoff contract.
