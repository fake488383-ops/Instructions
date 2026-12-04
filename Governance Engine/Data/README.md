# Data

Stores structured test definitions, run records, evidence indexes, defect references and generated framework cache metadata.

- The 35-Engineer capability index is fingerprinted and cached under `.cache/role_index.json`.
- Cache files are generated, ignored by Git and rebuilt when any Engineer charter, README or capability profile changes.

Rules:
- use versioned JSON schemas;
- link artifacts by stable IDs or repository-relative paths;
- do not store secrets, access tokens or unnecessary personal data;
- distinguish current-run evidence from historical records;
- keep retention configurable and do not silently purge audit records;
- validate all incoming records before accepting them.
