# Knowledge Engineer — Execution System

This directory holds actual executable implementations for the knowledge ingestion, normalization, metadata, indexing, retrieval, provenance, deduplication, freshness and versioning domain. Documentation alone is not an execution capability.

## Expected implementation types
- ingestion pipelines
- indexing/retrieval modules
- deduplication and freshness checks

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.