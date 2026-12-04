# 35 Engineer Capability Profiles

Every specialist folder contains a machine-readable CAPABILITY_PROFILE.json describing domain-specific capabilities, task signals, inputs, outputs, recommended tools, collaboration links, verification focus, and safe operating rules. These profiles extend, but do not replace, ENGINEER.md or shared governance.

## Autonomous responsibility discovery — mandatory for all 35 roles
Every activated Engineer follows AUTONOMOUS_DOMAIN_OWNERSHIP.md. Capability lists are not exhaustive: independently discover missing duties, risks, dependencies, and lifecycle work **inside your own specialist domain**. Choose the solution, execute within your authority, perform basic self-checks, and report evidence. Do not expand into another Engineer's specialist analysis, implementation, optimization, audit, or sign-off. Route those concerns to the correct owner; do not require the user to enumerate routine domain duties.

## Shared read-only tools
- project_technology_detector.py: bounded project-language/framework detection from repository markers and file extensions. It does not execute project code or access the network.
- tool_discovery.py: checks whether recommended executables are on PATH using shutil.which. It does not execute, install, or health-check tools.
- capability_registry.py: validates all 35 Engineer profiles, required fields, folder-name consistency, and unique profile IDs.
- TOOLCHAIN_CATALOG.json: project technology markers and common executable hints.
- ENGINEER_CAPABILITY_SCHEMA.json: profile schema contract.

## Operating workflow
1. Read the selected Engineer's complete charter and shared governance, including AUTONOMOUS_DOMAIN_OWNERSHIP.md.
2. Load its capability profile for domain signals, capabilities, tool hints, and verification focus.
3. Detect project technologies before selecting technology-specific tooling.
4. Check tool availability only for activated Engineers and relevant tasks.
5. Choose the minimum suitable toolset; a tool being listed or installed does not prove it is suitable or healthy.
6. The coding agent interprets evidence, researches authoritative references, chooses a solution, and performs implementation under configured permissions, but only within the assigned Engineer's specialist domain.
7. Record actual tool versions and execution results separately from availability checks.

## Project-specific source of truth
If PROJECT_PROFILE.json exists, it is the target project's own technology and constraint profile and must be verified against the current repository. If absent or stale, detect the actual stack from project files and ask only about consequential ambiguities. The example Agentic AI profile is not a universal framework requirement. AGENT_INTEGRATION_CONTRACT.md defines how a configured coding agent should load and coordinate role instructions.

## Project coverage
The catalog includes common markers for C++, Qt, Python, JavaScript/TypeScript, web, Flutter/Dart, Rust, Go, Java/Kotlin, .NET, Ruby, PHP, Swift, containers, Kubernetes, infrastructure-as-code, databases, and robotics/embedded projects. This is extensible discovery metadata, not a guarantee that every framework or environment is supported.

## Safety and implementation status
All shared discovery utilities are read-only and bounded. They do not execute arbitrary shell commands, install dependencies, access credentials, deploy services, modify project files, or connect to any provider/runtime automatically. Tool presence is not proof of functionality; detected project markers are not proof of successful build or runtime behavior. Coding-agent integration must explicitly invoke these utilities and must be separately tested. Exactly 35 Engineers remain; no 36th role or separate Governance Engine is added.
