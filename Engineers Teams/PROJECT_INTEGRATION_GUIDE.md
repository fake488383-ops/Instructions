# Project Integration Guide — 14-Engineer Package

## 1. Intended project layout
The GitHub repository `fake488383-ops/Instructions` is the canonical source of the 14-Engineer framework. The complete `Intelligent System/` directory from this repository is intended to live inside the target project root:

```text
ProjectRoot/
├── Intelligent System/
│   ├── AGENTS.md
│   ├── AGENT_ROADMAP_AUTOMATION.md
│   ├── Engineers Teams/
│   ├── Governance Engine/
│   ├── MCP Server/
│   ├── Agent Adapters/
│   └── Configuration/
└── [existing project folders and files]
```

Preserve the existing host project structure. The diagram shows only the framework integration boundary; preserve all existing project folders and do not create or rename unrelated folders.

## 2. Source of truth and local package
- GitHub `main` remains the canonical, version-controlled source for Engineer charters, capability profiles, shared governance, schemas, and framework tests.
- The `Intelligent System/Engineers Teams/` directory is the synchronized runtime package consumed by the local coding-agent coordinator.
- Keep exactly one active runtime copy of the 14 Engineer package in the project. Do not create a second duplicate `Engineers Teams/` tree elsewhere in the project.
- Synchronize updates from GitHub using the project's safe, reviewed sync mechanism. Check the source revision, validate the package, and update the project-root package without force-resetting or discarding unrelated user changes.
- Do not copy the entire Instructions repository into the host project. Synchronize the complete `Intelligent System/` directory as one package. Do not split its runtime, Governance, MCP, configuration, or adapter-template components into separate locations.
- Keep product source code in its existing host project architecture, not in this instruction package.

## 3. Root AGENTS.md
The target project must have exactly one active root `AGENTS.md`. If one already exists, merge the required framework entry-point instructions without deleting unrelated project rules. It must point to the single `Intelligent System/` package. Do not create a second AGENTS file or load a copied template as another active entry point.

The root file should:
1. identify `Intelligent System/` as the local framework package;
2. load the core profile, map, governance and workflow on first setup; reuse the validated index and load task-relevant details incrementally;
3. require reading the complete charter and capability profile for each activated Engineer;
4. invoke the single documented Governance/Connection Bridge workflow; do not assume an executable controller or provider adapter exists unless its files and runtime behavior are verified;
5. require QA Automation and independent QA Testing according to the continuous workflow;
6. require evidence-based reporting and honest status states;
7. preserve project architecture, user data, permissions, and existing root cleanliness rules.

Do not copy all 14 role charters into root `AGENTS.md`. Keep specialized rules in each Engineer's own `ENGINEER.md` and `CAPABILITY_PROFILE.json`.

## 4. Adapter responsibilities
### Instructions Adapter
- Reads the local `Intelligent System/Engineers Teams/` package.
- Discovers exactly the canonical 14 roles.
- Loads the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for each activated role.
- Validates profile/schema/version compatibility and reports missing, stale, or malformed instructions.
- Does not execute agents and does not modify the GitHub source.

### Agent Execution Adapter
- Connects the Connection Bridge to the detected active provider/runtime through verified supported interfaces.
- Detects supported agent/subagent capabilities rather than guessing.
- Dispatches genuinely separate sessions, captures runtime-generated session IDs, retrieves status/results, and reports unsupported operations.
- Applies bounded concurrency, timeouts, permission/scope controls, failure classification, and evidence collection.
- Does not silently replace independent execution with parent-agent simulation.

### External Service Adapter
- No external service adapter template is currently included in this repository. Do not reference or instantiate `Governance Engine/Adapters/_template/` unless that directory is actually added and verified.
- Instantiate `Adapters/<service-id>/` and implement the actual documented API, authentication, resource mapping, supported operations, pagination, rate limits, and error handling. A folder/name change alone is not an adapter.
- Keep service integrations separate from the Agent Execution Adapter: a service adapter accesses platform resources; the Agent Execution Adapter dispatches real Engineer sessions.
- Verify a real authenticated request and read-after-write evidence before reporting the service as connected or a write as successful. Store secrets only in the host secret manager/environment.

### Actual framework components and implementation boundary
The repository currently contains the Engineers Teams utilities, a Connection Bridge runtime, an MCP Server, and a Governance Engine policy folder. The Governance Engine currently contains its README and completion gate configuration; this repository snapshot does not contain a verified executable Governance controller, Result Validator, Audit Recorder, or built-in provider-specific runtime adapter. Do not refer to these as existing or operational components. Use the documented Connection Bridge and MCP capabilities that are actually present. If an executable controller or provider adapter is later implemented, add it only in its designated folder, define its contract, tests and entry point, and verify it before describing it as available. Never create duplicate orchestrators or claim that documentation alone performs runtime dispatch.

## 5. Continuous testing and coordination
Follow `CONTINUOUS_ENGINEERING_WORKFLOW.md` for every development task:
- assess all 14 roles, activate only the relevant roles for normal work;
- run domain checks during implementation;
- use QA Automation for repeatable suites and CI;
- use QA Testing for independent verification and retesting;
- route defects to their domain owners and re-run impacted regression checks;
- involve Release Engineer for release-bound work;
- periodically or on request run a full 14-role independent health audit using 14 real sessions.

The repository contains automated framework tests, a bootstrap runner, and a GitHub Actions quality-gate workflow. A workflow file's presence does not prove that a run passed; verify the actual workflow run and commit status separately. Local framework tests, hosted CI, provider agent dispatch, and product build/runtime behavior are separate verification boundaries. The local host project runtime must separately verify actual provider agent dispatch and the product's build/runtime behavior. These are different test boundaries and must be reported separately.

## 6. Installation and update acceptance checklist
Before treating the package as integrated:
- [ ] Complete `Engineers Teams/` directory is present at the project root.
- [ ] Exactly 14 canonical Engineer folders are discovered.
- [ ] Every role has `ENGINEER.md`, `README.md`, and `CAPABILITY_PROFILE.json`.
- [ ] All 14 capability profiles parse and pass schema/registry validation.
- [ ] Shared governance, project profile, responsibility map, integration contract, and continuous workflow are present.
- [ ] Root `AGENTS.md` has been created or safely merged from the template.
- [ ] Instructions Adapter reads from project-root `Engineers Teams/`, not a stale or duplicate copy.
- [ ] Adapter capability detection is run against the actually detected provider/runtime.
- [ ] A real single-Engineer smoke test completes with a runtime session ID and retrievable output.
- [ ] An independent QA Engineer session verifies the smoke-test result where provider capacity permits.
- [ ] QA Automation quality gate passes.
- [ ] Full 14-agent verification is reported separately and is not inferred from the smoke test.

A checked box requires evidence. If a provider quota, credential, permission, or runtime feature blocks a step, record BLOCKED with the exact reason.

## 7. Important boundaries
This guide defines the package and integration contract; it does not claim that the user's local project has already been modified, that the adapter has been reconfigured, or that 14 real agents are currently executing. Those claims require inspection and tests in the actual host project workspace.
