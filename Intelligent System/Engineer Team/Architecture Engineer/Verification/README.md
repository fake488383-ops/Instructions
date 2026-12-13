# Architecture Engineer — Verification and Evidence

## Verification ownership
Define and maintain verification methods for the system architecture and technical structure domain. Verification must test actual behavior, not merely the presence of files or documentation.

## Required verification areas
- dependency and boundary checks
- architecture conformance
- cyclic-dependency checks
- documented design review

## Evidence record
For each completed task, record:
- What was examined and what was changed.
- Environment, versions, prerequisites, and commands or procedures used.
- Checks actually executed and their results.
- Relevant logs, outputs, measurements, or reproducible evidence.
- Known limitations, untested areas, and remaining risks.

## Status discipline
Use **PASS** only when required checks were executed successfully. Use **FAIL** when a required check fails. Use **BLOCKED** when execution is prevented by missing access, dependencies, or authorization. Use **NOT RUN** when no execution occurred. Never invent evidence or report a planned check as completed.