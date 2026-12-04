# Data

Stores structured test definitions, run records, evidence indexes, defect references, and generated role/project baseline cache metadata.

- The project baseline index records bounded repository structure, file metadata/fingerprints, build/test markers and technology evidence without storing source contents or secret files.
- Added, changed and removed files are tracked between runs; cached technology detection is reused when the project baseline is unchanged.

- The 35-Engineer capability index is fingerprinted and cached under `.cache/role_index.json`.
- Cache files are generated and ignored by Git. Source fingerprints are checked each run; only Engineer entries whose charter, README or capability profile changed are refreshed.

Rules:
- use versioned JSON schemas;
- link artifacts by stable IDs or repository-relative paths;
- do not store secrets, access tokens or unnecessary personal data;
- distinguish current-run evidence from historical records;
- keep retention configurable and do not silently purge audit records;
- validate all incoming records before accepting them.
