# Data

Stores structured test definitions, run records, evidence indexes and defect references.

Rules:
- use versioned JSON schemas;
- link artifacts by stable IDs or repository-relative paths;
- do not store secrets, access tokens or unnecessary personal data;
- distinguish current-run evidence from historical records;
- keep retention configurable and do not silently purge audit records;
- validate all incoming records before accepting them.
