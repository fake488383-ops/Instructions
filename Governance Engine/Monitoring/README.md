# Central Runtime Monitoring

This module defines monitoring responsibilities and snapshot checks for the AI Agent, required Engineer sessions and Governance Engine components. Continuous supervision requires an active host event loop, polling task or event subscription.

Monitor provider-supported signals:
- Agent-to-Engineer connectivity, dispatch acceptance and session identity;
- Engineer session states, liveness, progress timestamps and heartbeats;
- task deadlines, inactivity thresholds, queue depth and handoff state;
- disconnected, missing, duplicate, stalled, failed or unresponsive sessions;
- retry counts, timeout/cancellation and recovery outcomes;
- adapter, orchestration, execution and Governance Engine component health;
- unresolved incidents and work items awaiting an Engineer or QA retest.

Use event-driven updates or bounded polling. Monitoring must be stoppable, resource-bounded and transparent. If the provider exposes no heartbeat, report it as unavailable; do not invent liveness. Detecting a problem and recording a snapshot is not the same as operating a continuous monitor: a host process must explicitly start and maintain the monitoring loop. Start the real monitor when a task begins, observe dispatch/progress/handoffs/tool use/QA and recovery events throughout the task, and stop it cleanly at task closure. If the host cannot maintain a live loop, report the exact monitoring limitation instead of describing snapshots as continuous monitoring.

The Engine should autonomously recover safe operational failures within configured authority. For code/domain issues, create or route a work item to the responsible Engineer and monitor it through fix and verification.

## Responsibility and Coverage Monitoring

Monitor more than session liveness. For each activated Engineer, track assigned responsibility, acceptance criteria, expected deliverables, dependencies, progress, handoffs, actual output and evidence. Compare observed work against the assignment and canonical role profile. Detect missing dispatch/session, active sessions without meaningful progress or retrievable output, missed deadlines, incomplete deliverables, skipped acceptance criteria, ownership gaps, failed handoffs, unsupported Agent claims and required tools/adapters not invoked.

Publish evidence-backed responsibility states: MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED. A session marked COMPLETED does not automatically mean its responsibility was fulfilled. Keep monitoring until work is independently assessed and corrective work/retest is complete.

## Sequential Work and Tool Governance

Verify that all 35 canonical domains were assessed. For ordinary tasks, relevant Engineer sessions must run one at a time in the agreed dependency-aware order; the current Engineer must finish its owned work, self-check and handoff before the next relevant Engineer is activated. Record `NOT APPLICABLE` with a reason for irrelevant roles. Detect skipped relevant roles, premature handoffs and unfinished assignments.

The current `Engineering Team/tool_discovery.py` checks PATH availability for recommended executables and enforces a hard limit of 150 unique tools per inventory scan. This does not prove installation health or provide a complete installed-tool inventory. Full inventory, installation source/version/location, ownership, dependencies, actual use and cleanup require host-level evidence. Tool discovery itself does not install or remove tools. If a requested task requires tool changes, the user's standing task-scope approval applies; verify that a tool is obsolete and unused, check dependencies and active workflows, and stay within the 150-tool cap. Do not ask for repeated per-action approval.


## Stalled Work, Performance & Log Lifecycle

For each active task, monitor meaningful progress against the Engineer's deliverables and expected handoff—not just session liveness. Detect stalled work, repeated failures, missing output, slow tools and bottlenecks. Governance must identify the cause and accountable owner, issue a concrete corrective direction through supported controls, coordinate dependencies and bounded authorized recovery, and monitor the task through owner fix, QA retests and verified closure. Do not leave a blocker as a passive status or close unfinished work.

Track execution duration, queue wait, tool latency, repeated scans/commands, cache effectiveness and resource use when the host exposes reliable measurements. Recommend or coordinate evidence-based optimization while preserving role ownership, sequential dependencies, QA and security gates.

Run the centralized configurable log cleanup daily. Default retention: routine logs 30 days, errors/failures 90 days, critical governance/security audit evidence 180 days. Exclude active files, open-task/unresolved-incident evidence and protected records. Record cleanup results and verify the scheduler actually ran; do not treat a configured schedule as proof of execution.

## Provider-Aware Monitoring Contract

The host must explicitly start and supervise the monitoring lifecycle for each task. Prefer provider event subscriptions; otherwise use bounded polling with configured intervals, timeouts and shutdown. Capture provider identity, authentic session ID, last observed state/time, progress/output changes, tool events, file changes, handoffs and QA state only when the host actually exposes them. Missing heartbeat/progress APIs must remain unavailable rather than synthesized. A one-time health snapshot is never represented as a continuous monitor.

Monitoring coverage is capability-specific. If the active AI Agent cannot dispatch independent sessions, retrieve status/output, cancel sessions or expose desktop interaction, record the exact unsupported capability and its impact. Do not emulate a provider response or mark an Engineer active from a plan alone.

## Dynamic QA Coverage Observation

Compare the discovered project/task coverage matrix with actual QA evidence. QA scenarios are derived dynamically from the changed feature and implementation; the monitor checks that each selected scenario has an execution record and a valid result, not that a hardcoded example list was followed. Detect missing scenario ownership, tests discovered but never executed, failed retests, and user-visible behavior that lacks independent verification.
