# Agentic AI Project Integration Guide — 35-Engineer Package

## 1. Intended project layout
The GitHub repository `fake488383-ops/Instructions` is the canonical source of the 35-Engineer framework. The complete `Engineering Team/` directory from this repository is intended to be present at the Agentic AI project root:

```text
Agentic_AI/
├── AGENTS.md
├── Engineering Team/
│   ├── [35 canonical Engineer folders]
│   ├── ENGINEERING_GOVERNANCE.md
│   ├── AGENT_INTEGRATION_CONTRACT.md
│   ├── MULTI_AGENT_EXECUTION_ARCHITECTURE.md
│   ├── CONTINUOUS_ENGINEERING_WORKFLOW.md
│   ├── PROJECT_AGENTS_TEMPLATE.md
│   ├── PROJECT_INTEGRATION_GUIDE.md
│   ├── PROJECT_PROFILE.json
│   └── ...
├── Governance/
├── Infrastructure/
├── OmniCore/
└── Testing/
```

Preserve the existing Agentic AI project structure. The list above illustrates the framework integration boundary; it does not authorize creating or renaming unrelated project folders.

## 2. Source of truth and local package
- GitHub `main` remains the canonical, version-controlled source for Engineer charters, capability profiles, shared governance, schemas, and framework tests.
- The project-root `Engineering Team/` directory is the synchronized runtime package consumed by the local coding-agent coordinator.
- Keep exactly one active runtime copy of the 35 Engineer package in the project. Do not create a second duplicate `Engineering Team/` tree elsewhere in the project.
- Synchronize updates from GitHub using the project's safe, reviewed sync mechanism. Check the source revision, validate the package, and update the project-root package without force-resetting or discarding unrelated user changes.
- Do not copy the entire Instructions repository into the Agentic AI project. Copy/synchronize its complete `Engineering Team/` directory only.
- Keep product source code in its existing Agentic AI architecture, not in this instruction package.

## 3. Root AGENTS.md
The Agentic AI project must have a root `AGENTS.md` when the selected coding agent supports it. Use `PROJECT_AGENTS_TEMPLATE.md` as the source for the project-level framework entry rules, then merge them carefully with existing project-specific Golden Rules.

The root file should:
1. identify `Engineering Team/` as the local framework package;
2. require reading the project profile, engineering map, governance, integration contract, continuous workflow, and multi-agent architecture before substantial work;
3. require reading the complete charter and capability profile for each activated Engineer;
4. invoke the existing Engineering Coordination Engine and existing adapters rather than creating duplicate orchestrators;
5. require QA Automation and independent QA Testing according to the continuous workflow;
6. require evidence-based reporting and honest status states;
7. preserve project architecture, user data, permissions, and existing root cleanliness rules.

Do not copy all 35 role charters into root `AGENTS.md`. Keep specialized rules in each Engineer's own `ENGINEER.md` and `CAPABILITY_PROFILE.json`.

## 4. Adapter responsibilities
### Instructions Adapter
- Reads the local project-root `Engineering Team/` package.
- Discovers exactly the canonical 35 roles.
- Loads the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for each activated role.
- Validates profile/schema/version compatibility and reports missing, stale, or malformed instructions.
- Does not execute agents and does not modify the GitHub source.

### Agent Execution Adapter
- Connects the Engineering Coordination Engine to the actual configured OpenCode runtime.
- Detects supported agent/subagent capabilities rather than guessing.
- Dispatches genuinely separate sessions, captures runtime-generated session IDs, retrieves status/results, and reports unsupported operations.
- Applies bounded concurrency, timeouts, permission/scope controls, failure classification, and evidence collection.
- Does not silently replace independent execution with parent-agent simulation.

### Existing project engines
Reuse the existing Engineering Coordination Engine, Instructions Adapter, Agent Execution Adapter, Result Validator, Audit Recorder, and Testing integration. Inspect actual project files before implementation. Extend sound components; do not create duplicate engines or a separate Governance Engine.

## 5. Continuous testing and coordination
Follow `CONTINUOUS_ENGINEERING_WORKFLOW.md` for every development task:
- assess all 35 roles, activate only the relevant roles for normal work;
- run domain checks during implementation;
- use QA Automation for repeatable suites and CI;
- use QA Testing for independent verification and retesting;
- route defects to their domain owners and re-run impacted regression checks;
- involve Release Engineer for release-bound work;
- periodically or on request run a full 35-role independent health audit using 35 real sessions.

The repository contains automated framework tests and a bootstrap runner that can execute them inside the active coding-agent environment. A GitHub Actions workflow is not currently present in this package, so no hosted CI pass should be assumed. The local Agentic AI runtime must separately verify actual provider agent dispatch and the product's build/runtime behavior. These are different test boundaries and must be reported separately.

## 6. Installation and update acceptance checklist
Before treating the package as integrated:
- [ ] Complete `Engineering Team/` directory is present at the project root.
- [ ] Exactly 35 canonical Engineer folders are discovered.
- [ ] Every role has `ENGINEER.md`, `README.md`, and `CAPABILITY_PROFILE.json`.
- [ ] All 35 capability profiles parse and pass schema/registry validation.
- [ ] Shared governance, project profile, responsibility map, integration contract, and continuous workflow are present.
- [ ] Root `AGENTS.md` has been created or safely merged from the template.
- [ ] Instructions Adapter reads from project-root `Engineering Team/`, not a stale or duplicate copy.
- [ ] Execution Adapter capability detection is run against the actual OpenCode installation.
- [ ] A real single-Engineer smoke test completes with a runtime session ID and retrievable output.
- [ ] An independent QA Engineer session verifies the smoke-test result where provider capacity permits.
- [ ] QA Automation quality gate passes.
- [ ] Full 35-agent verification is reported separately and is not inferred from the smoke test.

A checked box requires evidence. If a provider quota, credential, permission, or runtime feature blocks a step, record BLOCKED with the exact reason.

## 7. Important boundaries
This guide defines the package and integration contract; it does not claim that the user's local project has already been modified, that the adapter has been reconfigured, or that 35 real agents are currently executing. Those claims require inspection and tests in the actual Agentic AI workspace.
