# Scripts

Contains safe, reusable command-line entry points for validation and reporting.

Scripts must:
- use explicit arguments and validated paths;
- default to read-only inspection;
- avoid arbitrary shell evaluation;
- return documented exit codes;
- emit structured machine-readable results;
- enforce timeouts and output limits;
- be covered by tests.

Do not add cleanup, deletion, deployment or privileged scripts without a separately approved use case.
