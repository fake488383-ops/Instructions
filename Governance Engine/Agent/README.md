# AI Agent and Engineer Supervision

This module defines the connection/execution contract and validates session evidence between the coding AI Agent and each assigned specialist Engineer. It does not create provider connections or dispatch sessions by itself; a concrete adapter and active-host integration are required.

Responsibilities:
- verify that the Agent can discover and dispatch the required Engineer through the configured provider adapter;
- confirm the provider accepted the dispatch and returned a real, unique runtime session ID;
- track observed connection, availability, running/completed/failed state and progress where runtime signals exist;
- retrieve independent Engineer output and validate that it belongs to the expected role and work item;
- detect missing, duplicate, disconnected, stalled, unresponsive or failed sessions;
- record handoffs, retries, timeouts, cancellation and recovery outcomes;
- compare Agent/Engineer completion claims with available repository and runtime evidence;
- provide incidents and evidence to Monitoring, Diagnose and Verification modules.

A role profile, planned dispatch, simulated session, parent-agent summary or fabricated session ID is not proof of a real Engineer connection or execution. Never invent heartbeats or infer liveness from stale status.

## Corrective Agent Control

Compare the Agent's actual actions with the independently derived expected-action model. When a required step is skipped, an Engineer is not dispatched, a handoff is missing, or an available required tool/adapter is not used: record the expected action and observed gap; verify runtime/adapter capability and connection state; issue a precise corrective instruction through the supported control interface; require the Agent to perform the missing action and return verifiable output; then monitor the resulting session/tool event and verify it against acceptance criteria.

A corrective instruction is not evidence of compliance. Only observed runtime events and retrievable outputs count. If the Agent repeatedly fails, preserve the incident, use bounded escalation/retry policy and report a blocker when recovery is unsupported. The supervisor directs and monitors; Engineers perform all specialist implementation.
