# Agent Supervision

Tracks the coding Agent and the 35 Engineer workstreams.

Required observations:
- actual runtime provider and session ID;
- canonical Engineer role and assigned work item;
- dispatch, running, completed, failed, cancelled or unknown state;
- heartbeat/progress only when the provider exposes it;
- retrievable final output and handoff;
- claimed files/findings compared with available repository evidence.

A role is not independently executed until a real provider session is dispatched and its output retrieved. Never fabricate heartbeats or infer liveness from a stale status.
