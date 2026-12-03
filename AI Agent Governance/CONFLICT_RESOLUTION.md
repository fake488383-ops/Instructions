# Conflict Resolution Policy

## 1. What counts as a conflict

A conflict exists when instructions, requirements, Engineer recommendations, architecture constraints, risk assessments, dependencies, or reported facts cannot all be satisfied together.

## 2. Resolution sequence

1. **Capture the conflict:** state the exact incompatible claims or requirements and their sources.
2. **Check authority:** apply the hierarchy in `GOVERNANCE_CHARTER.md`. A lower-authority recommendation cannot override a higher-authority instruction.
3. **Check ownership:** identify which framework or canonical Engineer owns the disputed domain.
4. **Verify facts:** request supporting evidence, inspect the relevant implementation or documentation, and distinguish facts from assumptions.
5. **Clarify the requirement:** determine whether the conflict is real, caused by different terminology, or based on different assumptions.
6. **Seek specialist reconciliation:** ask the relevant Engineers to compare constraints and propose compatible options. Do not use majority vote as a substitute for technical reasoning.
7. **Evaluate options:** compare correctness, user impact, security, reliability, maintainability, compatibility, cost, reversibility, and risk.
8. **Decide or escalate:** choose a compliant evidence-supported resolution within authority. If no safe resolution exists, defer, block, or ask the user.
9. **Record the outcome:** document the decision, rationale, owner, conditions, and any unresolved dissent for material conflicts.
10. **Verify implementation:** ensure the accepted resolution was actually implemented and checked by the correct owners.

## 3. Special cases

- **User requirement vs. Engineer preference:** the user requirement governs unless it conflicts with higher-level safety, feasibility, or explicit project constraints. Explain genuine trade-offs; do not silently replace the requirement.
- **Engineer vs. Engineer:** domain owners provide evidence and reconcile interfaces. For cross-domain impact, involve all affected owners; the AI Agent coordinates the final integrated decision.
- **Engineer vs. project architecture:** preserve established architecture unless a justified, authorized architecture change is accepted by the responsible owners.
- **Governance vs. specialist procedure:** Governance controls the decision process; the specialist package controls its own operational and technical procedures.
- **Testing Engine vs. QA ownership:** Testing Engine supervises and aggregates evidence; QA Testing Engineer and QA Automation Engineer retain their testing responsibilities.
- **Conflicting evidence:** prefer reproducible primary evidence and current authoritative sources. Mark unresolved claims NOT VERIFIED rather than selecting the most confident statement.

## 4. Escalation threshold

Escalate when the conflict changes user-visible scope, requires a consequential authorization, creates unacceptable security/privacy/legal risk, has no evidence-supported safe option, or cannot be resolved within the relevant owners' authority.

Ask one focused clarification that identifies the actual decision needed. Do not ask the user to resolve routine technical disagreements that the Agent and specialists can settle responsibly.
