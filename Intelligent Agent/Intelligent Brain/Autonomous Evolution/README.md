# Intelligent Brain — Autonomous Evolution

## Purpose

This directory contains the Brain's controlled, evidence-gated self-evolution system. It is not a collection of independent generic helper scripts. Each retained module has a distinct runtime responsibility.

## Retained modules

| Module | Responsibility |
|---|---|
| Capability_Discovery.py | Converts evidence-backed gap signals into capability discovery results; does not implement or activate capabilities |
| Evolution_Manager.py | Persists proposals and enforces 25 Engineer assessments, risk approval, implementation evidence, validation, independent dual QA, integration, and rollback |
| Capability_Runtime.py | Loads and invokes only registered ACTIVE capabilities after path, identity, and SHA-256 checks |
| Capability_Registry.json | Stores dynamically evolved capability manifests |
| Autonomous_System_Recovery.py | Classifies Brain/system and project failures, routes accountable ownership, and defines retest/re-audit sequence |

Core orchestration and workflow validation remain in ../Runtime/Brain.py. The HTTP interface remains in ../server.py.

## Lifecycle

Evidence → Discover → Propose → 25/25 Engineer Assessments → Risk Gate → Authorized Implementation → Validation → QA Automation PASS → QA Testing PASS → Hash/Identity Validation → Register → Invoke

If validation or QA fails, the proposal remains recoverable and must be repaired/retested or rolled back. High-risk changes require explicit user approval. A new capability cannot grant permissions, bypass workflow gates, change Brain's ownership boundary, or modify protected AGENTS.md.

## Discovery contract

Capability_Discovery.discover(signals) accepts evidence-backed gap signals. It returns discovery/proposal metadata only. It does not create files, execute tools, or register a capability.

## Integration contract

The connected IDE AI Agent performs authorized source changes and submits actual execution evidence. Evolution_Manager validates the complete lifecycle. Capability_Runtime independently verifies the registered module's location, identity, source hash, and callable entrypoint before invocation.

## Design cleanup

The previous standalone Capability_Development, Capability_Validation, Capability_Integration, Capability_Monitoring, and Capability_Recovery helper files duplicated lifecycle stages already owned by the Brain runtime, Evolution_Manager, or Autonomous_System_Recovery. They were not wired into the Brain runtime and have been removed with their obsolete helper-only test. The authoritative implementations and their dedicated tests remain.

## Verification

File presence and source inspection are not runtime proof. Run the Brain test suite and verify the live Brain API/MCP calls in the connected environment before declaring autonomous operation READY.
