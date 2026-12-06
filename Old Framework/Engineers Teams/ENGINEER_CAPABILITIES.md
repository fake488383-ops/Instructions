# 14 Engineer Capability Profiles

Every specialist folder contains a machine-readable CAPABILITY_PROFILE.json describing domain capabilities, task signals, inputs, outputs, recommended tools, collaboration links, verification focus and safe operating rules.

## Autonomous responsibility discovery — mandatory for all 14 roles
Every activated Engineer follows ENGINEERING_GOVERNANCE.md. Capability lists are not exhaustive: independently discover missing duties, risks, dependencies and lifecycle work inside your own specialist domain. Choose the solution, execute within your authority, perform basic self-checks and report evidence. Do not take over another Engineer's specialist work or sign-off; route those concerns to the correct owner.

## Canonical roles
Architecture Engineer; UI/UX Engineer; Frontend Engineer; Backend Engineer; AI/ML Engineer; Data Engineer; Security Engineer; DevOps Engineer; Release Engineer; Performance Engineer; Code Quality Engineer; QA Automation Engineer; QA Testing Engineer; Robotics Engineer.

## Shared read-only tools
- project_technology_detector.py: bounded project-language/framework detection from repository markers and file extensions.
- tool_discovery.py: checks whether recommended executables are on PATH; it does not execute, install or health-check tools.
- capability_registry.py: validates all 14 Engineer profiles, required fields, folder-name consistency and unique profile IDs.
- TOOLCHAIN_CATALOG.json: project technology markers and common executable hints.
- ENGINEER_CAPABILITY_SCHEMA.json: profile schema contract.

## Operating workflow
1. Read the selected Engineer's complete charter and shared governance.
2. Load its capability profile for domain signals, capabilities, tool hints and verification focus.
3. Detect project technologies before selecting technology-specific tooling.
4. Check tool availability only for activated Engineers and relevant tasks.
5. Choose the minimum suitable toolset; listed or installed does not prove suitable or healthy.
6. Implement only within the assigned Engineer's specialist domain.
7. Record actual tool versions and execution results separately from availability checks.

## Safety and implementation status
Shared discovery utilities are read-only and bounded. They do not execute arbitrary shell commands, install dependencies, access credentials, deploy services or connect to a provider/runtime automatically. Tool presence is not proof of functionality. Coding-agent integration must be explicitly invoked and separately tested.
