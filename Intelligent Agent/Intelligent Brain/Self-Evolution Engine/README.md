# Autonomous Self-Evolution Engine

## Purpose

Autonomous Self-Evolution Engine is one integrated capability owned and controlled by Intelligent Brain. It combines self-thinking/reasoning, self-analysis, self-discovery, self-learning, self-improvement, self-optimization, self-adaptation, self-repair, self-healing, self-testing, self-verification, self-reflection and continuous evolution. These are capabilities of one component, not separate engines or agents.

## Ownership

- **Intelligent Brain:** observes verified outcomes, identifies root causes and improvement opportunities, creates bounded proposals, selects owners, dispatches work, evaluates evidence and decides whether an improvement can be promoted.
- **Connected IDE AI Agent:** executes authorized file edits, commands, tests and rollback operations through existing MCP capabilities.
- **Relevant Domain Engineer:** owns project/application changes in its domain. Intelligent Brain owns Intelligent Agent framework/runtime changes.
- **QA Automation Engineer and QA Testing Engineer:** independently verify applicable changes.
- **MCP Server:** remains a passive connection/capability/evidence gateway. It receives no evolution logic.

## Autonomous lifecycle

1. OBSERVE runtime, Engineer, test, QA and user-feedback signals.
2. ANALYZE evidence and distinguish confirmed root causes from hypotheses.
3. LEARN only from verified outcomes; unverified signals remain observations, not facts.
4. DISCOVER improvement opportunities and assess impact, dependencies and risk.
5. PLAN the smallest scoped change with affected files, expected result, tests and rollback.
6. DISPATCH to the correct owner and connected execution actor.
7. EXECUTE within approved workspace, file ownership and permission boundaries.
8. SELF-TEST and run relevant regression checks.
9. QA-VERIFY independently through both QA roles where applicable.
10. REFLECT on measured outcomes; reject regressions and revise failed strategies.
11. PROMOTE only when fresh evidence, exact scope, tests, both QA results and rollback reference pass.
12. CONTINUE monitoring and retain verified reusable lessons.

## Autonomous authority and hard boundaries

- During initial READINESS_ONLY, analyze/repair only Intelligent Agent framework and readiness infrastructure; never modify product/application source.
- Outside READINESS_ONLY, routine, reversible, in-scope improvements may proceed automatically under existing authorization and complete evidence gates.
- Never modify AGENTS.md, identity, governance, permission/security boundaries, MCP Server responsibilities or system-wide authority policy through self-evolution.
- Never grant itself new permissions, bypass user/host authorization, invent successful tool execution, or rewrite failed tests to manufacture PASS.
- Product fixes remain owned by the relevant Domain Engineer; framework fixes remain owned by Intelligent Brain. QA never implements product fixes.
- Destructive, irreversible, externally visible, credential-dependent or out-of-scope operations stop for required authorization or a genuine external dependency.
- Every change must have before/after evidence, tests, independent QA evidence and a usable rollback reference.
- No arbitrary retry cap; use changed strategies, checkpoints, timeouts, resource limits and no-progress detection. Pause only for a proven hard blocker.

## Runtime contract

Runtime/SelfEvolution.py provides evidence-based finding, proposal and promotion gates. Brain.py invokes this capability from task-outcome review checkpoints and persists proposals/verified lessons through the Brain's existing improvement and learning stores under Runtime/learning/. It does not create a competing memory store, edit files or execute host operations. The connected IDE AI Agent remains the execution actor. This is not a second brain or independent orchestration loop.

## Verification

Run the Brain suite from Intelligent Agent/Intelligent Brain:

```powershell
python -m unittest discover -s Tests -v
```

Passing unit tests proves only tested decision logic. Live autonomous execution, persistence, MCP handoff, rollback and end-to-end evolution require fresh connected-host evidence.
