# Implementation Gaps and Solutions

This document distinguishes implemented local planning logic from host capabilities that must be verified through the live Kilo Code ↔ MCP connection.

## Confirmed source gaps addressed in this update

1. **Unwanted AgentAdapter contract.** The old Coordinator required an `AgentAdapter` Protocol for health, assessment, execution, QA and recovery calls.  
   **Change:** Removed the adapter protocol and host-callback dependency. The Coordinator is now a pure Intelligence Engine planner. Kilo Code is the direct MCP-connected host executor.

2. **Sequential assessment/execution loop.** The old `assess_all()` and `execute_domains()` methods called the adapter serially.  
   **Change:** Replaced that host-execution loop with evidence validation for all 23 Domain Engineer assessments, work-package construction and bounded ready-batch generation. Kilo Code performs actual dispatch.

3. **No dependency/resource scheduler.** The previous Coordinator had no dependency graph or shared-resource serialization.  
   **Change:** The planner validates dependency IDs, releases only packages whose prerequisites are complete, limits batch size and avoids placing packages with overlapping declared resources in the same batch.

4. **QA roles mixed into the domain assessment pass.** The old `ENGINEER_ORDER` combined 23 Domain Engineers and two QA roles.  
   **Change:** The planner requires exactly the 23 Domain Engineer assessments. QA remains a later sequential stage: QA Automation Engineer, then QA Testing Engineer.

5. **Engine entry point required an AgentAdapter.** The previous CLI rejected normal use unless a host adapter was supplied.  
   **Change:** The local entry point now initializes the Engine state and planner without an adapter and reports its actual scope.

## Remaining live integration work

6. **Kilo Code dispatch integration is host-owned.** An MCP server cannot launch or control its MCP client through the same server-side stdio channel.  
   **Solution:** Kilo Code must invoke the Engine workflow tools, read the returned ready work packages, dispatch them through its supported agent/task capabilities, and submit fresh results through MCP. No reverse callback or adapter layer is assumed.

7. **Real parallel execution is not yet proven.** A planner batch is not proof that several Engineer sessions actually ran concurrently.  
   **Solution:** Add end-to-end Kilo Code tests that capture overlapping start/end times, package IDs, owners and completion evidence. If the host cannot run concurrent sessions, use sequential batches and report that honestly.

8. **Peer collaboration is a host workflow.** The Engine can define package interfaces and record decisions, but the MCP server cannot force two Kilo sessions to message each other.  
   **Solution:** Use Kilo Code's supported peer/subagent context-sharing mechanism. Record concise interface decisions and dependency updates through the existing MCP evidence flow.

9. **MCP recovery depends on the client host.** A disconnected stdio process cannot restore its own client-owned pipes.  
   **Solution:** Use Kilo Code's supported reconnect/reload behavior and verify process health, live tool discovery and a harmless invocation before resuming. Do not add a second Engine or adapter.

10. **Autonomy must respect actual grants.** Policy text cannot grant Windows, Kilo Code, repository or sandbox permissions.  
    **Solution:** Run without repeated prompts inside the user's explicitly pre-authorized Kilo Code scope. Never self-grant or bypass a real host security boundary. Attempt permitted recovery and continue unaffected work; block only the operation that truly cannot proceed.

11. **Fresh evidence remains mandatory.** Stored state, tool manifests and previous PASS results do not prove current host readiness or resumed execution.  
    **Solution:** Require current Kilo Code/MCP invocation evidence, per-Engineer activation/assessment evidence, actual execution results and both QA reports before final PASS.

## Architecture constraints

- One Intelligence Engine; one MCP Server; direct Kilo Code MCP connection.
- No `AgentAdapter`, host-adapter protocol, duplicate coordinator, separate recovery Engine or parallel workflow brain.
- Preserve all 23 mandatory Domain Engineer assessments; only relevant Engineers implement.
- QA Automation Engineer owns automated QA/tools; QA Testing Engineer owns manual/runtime QA/tools.
- The Coordinator plans and schedules only. Kilo Code performs host actions and reports evidence.
- Never claim parallel execution, host access, recovery or test success without live evidence.
- Follow the existing project architecture and avoid unnecessary layers, folders and refactors.
