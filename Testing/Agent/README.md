# AI Agent and Engineer Supervision

This module verifies the real connection and execution relationship between the coding AI Agent and each assigned specialist Engineer.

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
