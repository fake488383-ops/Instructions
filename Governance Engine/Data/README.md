# Data

Stores structured test definitions, run records, evidence indexes, defect references and generated framework cache metadata.

- The 35-Engineer capability index is fingerprinted and cached under `.cache/role_index.json`.
- Cache files are generated and ignored by Git. Source fingerprints are checked each run; only Engineer entries whose charter, README or capability profile changed are refreshed.

Rules:
- use versioned JSON schemas;
- link artifacts by stable IDs or repository-relative paths;
- do not store secrets, access tokens or unnecessary personal data;
- distinguish current-run evidence from historical records;
- keep retention configurable and do not silently purge audit records;
- validate all incoming records before accepting them.
