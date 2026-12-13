# Implementation Gaps and Solutions

This document records concrete gaps identified from the current Intelligence Engine source review. A documented target capability is not treated as implemented until runtime evidence proves it.

## Confirmed in the inspected coordinator

1. **Assessment is sequential.** `Coordinator.assess_all()` loops through all 25 Engineers serially.  
   **Solution:** Add bounded concurrent assessment, while preserving a result for each of the 23 Domain Engineers and keeping QA execution in its designated later phase.

2. **Domain execution is sequential.** `Coordinator.execute_domains()` executes eligible Engineers one at a time.  
   **Solution:** Add bounded parallel dispatch for independent work packages; serialize shared-file and shared-contract changes.

3. **No dependency-aware scheduler exists in the coordinator contract.** The current adapter has no dependency graph or scheduling operation.  
   **Solution:** Introduce lightweight dependency metadata and schedule a package only after its prerequisites complete.

4. **No peer-collaboration operation exists in AgentAdapter.** The current protocol has no peer context/message exchange contract.  
   **Solution:** Add scoped Engineer-to-Engineer context exchange for interfaces and cross-domain dependencies, with concise decisions returned to the Engine.

5. **Work-package lifecycle is not represented in Coordinator.** Execution currently passes the task directly to each Engineer.  
   **Solution:** Create small packages with one accountable owner, scope, acceptance criteria, dependencies and integration notes.

6. **Assessment status vocabulary is inconsistent.** The coordinator accepts `RELEVANT`, `WORK_REQUIRED`, `NO CHANGE REQUIRED` and `BLOCKED`, while the policy specifies `WORK REQUIRED`, `NO CHANGE REQUIRED` and `BLOCKED`.  
   **Solution:** Define one canonical status schema, normalize legacy values at the adapter boundary and validate every result.

7. **QA roles are included in the assessment loop.** `ENGINEER_ORDER` combines all 23 Domain Engineers and both QA Engineers, although policy places final QA after domain integration.  
   **Solution:** Keep the mandatory review pass for all 23 Domain Engineers; prepare QA strategy/tool readiness separately and run acceptance QA only after integration, Automation before Manual.

## Runtime capabilities requiring implementation or live verification

8. **Hybrid workflow is documented but not operationally proven.** The README explicitly says parallel scheduling, peer collaboration and dependency-aware dispatch are not yet verified in the host integration.  
   **Solution:** Implement the required host adapter capabilities and prove them with concurrent-session, dependency-order and peer-exchange integration tests.

9. **MCP recovery is not proven end to end.** A stdio process restart alone cannot restore the client-owned pipes or prove Kilo Code reconnection.  
   **Solution:** Use an independent authorized host supervisor and a Kilo Code-supported reload/reconnect path; verify connection, tool discovery and a harmless invocation before resuming.

10. **Readiness must distinguish server baseline from live host readiness.** A server-side self-check cannot prove that Kilo Code can execute host actions.  
    **Solution:** Record separate MCP-server and host-Agent readiness evidence; never report overall READY without the required live host probes.

11. **Task recovery and final decisions need fresh evidence.** Persisted state or previous success must not be treated as proof that a resumed operation succeeded.  
    **Solution:** Add resumable checkpoints, bounded retries and fresh post-recovery evidence for each resumed phase.

## Implementation constraints

- Preserve the existing Intelligence Engine, MCP Server, AgentAdapter and folder architecture; extend existing components rather than creating duplicate Engines or managers.
- Keep all 23 Domain Engineer assessments mandatory. Only relevant Domain Engineers implement changes.
- QA Automation Engineer owns automated QA and its tools; QA Testing Engineer owns manual/runtime QA and its tools.
- Do not claim a capability is complete until its implementation and corresponding tests pass.
- Run existing Engine unit tests and targeted integration tests after each implementation slice.
