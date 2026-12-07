# Memory & Knowledge Engine

This component defines which project sources are authoritative and which development facts may become durable knowledge.

## Current capability
- Trusted project context source policy.
- Persistent JSON storage for verified project facts with evidence references.
- Lexical retrieval across sessions through the shared MCP Server.
- Secret-pattern rejection and evidence-backed knowledge requirements.
- Separation of durable architecture knowledge from temporary logs and diagnostics.

## Current limitation
Semantic embeddings, vector search and automatic knowledge extraction are not implemented. The active Agent must explicitly store a verified fact; unverified claims must not be promoted to durable knowledge. Task state remains in the separate task ledger.
