# Architecture

The Engine owns task lifecycle, planning, Engineer coordination, governance, monitoring, recovery decisions, QA gates, and final reporting. Engineers own implementation in their domains. The connected IDE AI Agent provides reasoning and tools through AgentGateway. MCP Server is the communication interface, not a second brain.

All 25 assessments are collected in fixed order. Work is dependency-aware and sequential by default. QA Automation Engineer runs before QA Testing Engineer. Host adapters must enforce workspace scope, approvals, tool permissions, and audit logging. Never store credentials in task or knowledge records.
