# Intelligent Engine

Central autonomous decision and orchestration component of Intelligent System. It owns task intake, planning, coordination of the fixed 25 Engineers, dependency scheduling, execution monitoring, governance, recovery decisions, final QA, and evidence-based reporting.

The Engine is the coordinator, not an LLM. A connected IDE AI Agent supplies reasoning and execution through AgentGateway; MCP Server is the communication interface, not a second brain. Without a real gateway, execution fails closed. Host adapters must enforce workspace boundaries and protected-action approvals; JSON policy is not OS security.

Workflow: normalize task -> collect all 25 assessments in canonical order -> build dependency plan -> dispatch domain-owned work -> validate evidence -> QA Automation Engineer -> QA Testing Engineer -> final evidence-based result.

Python 3.10+, standard library only. Run tests: `python -m unittest discover -s tests -v`.
