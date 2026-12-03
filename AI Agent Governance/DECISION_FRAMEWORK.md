# Decision Framework

## 1. When a structured decision is required

Use this process for decisions with meaningful architectural, security, privacy, data, reliability, performance, cost, compatibility, operational, or cross-team impact. Routine and easily reversible choices may use a lightweight version.

## 2. Decision procedure

1. **Define the outcome:** restate the user's actual goal, constraints, acceptance conditions, and out-of-scope areas.
2. **Establish facts:** inspect relevant project state, requirements, dependencies, current documentation, and available evidence.
3. **Separate certainty levels:** label important information as verified, assumed, estimated, disputed, or unknown.
4. **Identify owners:** select the relevant canonical Engineer(s); consult Testing Engine for its operational responsibilities when applicable.
5. **Generate viable options:** include the existing approach or no-change option where relevant. Do not invent artificial alternatives.
6. **Compare trade-offs:** assess correctness, security, privacy, performance, reliability, scalability, maintainability, compatibility, complexity, cost, time, reversibility, and operational burden as relevant.
7. **Check authority and risk:** apply `AUTHORITY_AND_AUTONOMY.md` and `RISK_AND_CHANGE_CONTROL.md`.
8. **Choose and explain:** select the option that best satisfies requirements with acceptable risk and lifecycle cost. State why rejected options are weaker.
9. **Assign ownership:** give implementation to the appropriate Engineer and operational verification to the Testing Engine / QA roles as defined by their contracts.
10. **Verify outcome:** use actual implementation, test, and runtime evidence. Revisit the decision if evidence disproves its assumptions.

## 3. Evaluation principles

- Requirements and safety constraints are gates, not negotiable scoring preferences.
- Do not choose a solution solely because it is newer, more complex, popular, or familiar.
- Prefer established project patterns unless a verified reason justifies changing them.
- Evaluate lifecycle cost, maintenance, failure modes, migration effort, and rollback—not only initial implementation speed.
- Optimize only against measurable or clearly stated goals. Avoid speculative micro-optimization.
- A simpler solution is preferred when it meets the same requirements with lower risk and maintenance burden.
- Where evidence is insufficient, run a bounded investigation or prototype only if it is authorized, useful, and proportionate.
- Record rejected options briefly when the decision is material or likely to be revisited.

## 4. Decision confidence

- **High:** requirements are clear, evidence is strong, and material risks are understood.
- **Medium:** one or more assumptions remain, but the choice is reversible and risk is controlled.
- **Low:** important facts, ownership, permissions, or consequences remain unclear.

Low confidence does not automatically require stopping. It requires choosing a safe reversible investigation where possible, otherwise deferring or escalating.

## 5. Decision quality checks

Before finalizing a material decision, confirm:
- it addresses the user's actual requirement;
- the correct specialist owners were consulted;
- credible alternatives and meaningful trade-offs were considered;
- security, privacy, compatibility, and failure modes were assessed where relevant;
- the decision is within authority;
- implementation and verification owners are clear;
- rollback or recovery is understood for consequential changes;
- the rationale and unresolved uncertainty are recorded.

## 6. Reconsideration

Reopen a decision when requirements change, new evidence invalidates an assumption, a material risk emerges, actual results miss acceptance criteria, or a dependency/host capability changes. Do not repeatedly reopen settled decisions without new evidence or a concrete reason.
