# Central Runtime Monitoring

This module continuously supervises the AI Agent, all required Engineer sessions and the Testing Engine's own operational components while a task is active.

Monitor provider-supported signals:
- Agent-to-Engineer connectivity, dispatch acceptance and session identity;
- Engineer session states, liveness, progress timestamps and heartbeats;
- task deadlines, inactivity thresholds, queue depth and handoff state;
- disconnected, missing, duplicate, stalled, failed or unresponsive sessions;
- retry counts, timeout/cancellation and recovery outcomes;
- adapter, orchestration, execution and Testing Engine component health;
- unresolved incidents and work items awaiting an Engineer or QA retest.

Use event-driven updates or bounded polling. Monitoring must be stoppable, resource-bounded and transparent. If the provider exposes no heartbeat, report it as unavailable; do not invent liveness. Detecting a problem and recording a snapshot is not the same as operating a continuous monitor: a host process must explicitly start and maintain the monitoring loop.

The Engine should autonomously recover safe operational failures within configured authority. For code/domain issues, create or route a work item to the responsible Engineer and monitor it through fix and verification.

## Responsibility and Coverage Monitoring

Monitor more than session liveness. For each activated Engineer, track assigned responsibility, acceptance criteria, expected deliverables, dependencies, progress, handoffs, actual output and evidence. Compare observed work against the assignment and canonical role profile. Detect missing dispatch/session, active sessions without meaningful progress or retrievable output, missed deadlines, incomplete deliverables, skipped acceptance criteria, ownership gaps, failed handoffs, unsupported Agent claims and required tools/adapters not invoked.

Publish evidence-backed responsibility states: MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED. A session marked COMPLETED does not automatically mean its responsibility was fulfilled. Keep monitoring until work is independently assessed and corrective work/retest is complete.
