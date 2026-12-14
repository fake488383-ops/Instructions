# Architecture

Root-level engine.py is the public entry point. core handles task intake and policy; observation captures event traces; coordination collects all 25 assessments and plans dependencies; execution dispatches through the IDE-agent gateway; verification checks evidence; qa runs the final two QA roles; monitoring tracks state; recovery classifies failures; governance defines protected actions; knowledge stores project-scoped reusable records; improvement creates reviewable proposals. tests, config, and docs complete the package.

The Engine is the orchestrator, not an LLM. MCP Server is transport. Host adapters enforce actual workspace boundaries, approvals, and tool permissions.
