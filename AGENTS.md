# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Allow additional frontend languages, frameworks, and libraries when useful, while keeping Qt 6, the C++ backend, and the Python AI layer unchanged; Qt WebEngine remains rendering-only. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place the file inside it. Never place files arbitrarily or create unnecessary folders.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Engineering Team

Follow the complete `Engineering Team/` framework in the project root for Engineer roles, responsibilities, domain ownership, collaboration, implementation procedures, and professional standards.

## 5 Governance Engine

Follow the complete `Governance Engine/` framework in the project root for governance rules, orchestration, coordination, supervision, runtime oversight, and verification responsibilities.

## 6 Framework Execution

Before any task, read and follow the authoritative instructions in both root framework packages:

- **Engineering Team:** Start with `Engineering Team/README.md`, then follow its linked engineering governance, agent integration, multi-agent execution, continuous workflow, capability and role-profile documents. This package owns the 35 Engineer roles, domain responsibilities, assessment standards, implementation, self-checks and QA ownership.
- **Governance Engine:** Start with `Governance Engine/README.md`, then follow `Governance Engine/ENGINEERING_CONTRACT.md` and `Governance Engine/Verification/REPORTING_POLICY.md`. This package owns agent/runtime integration, adapter readiness, dispatch coordination, supervision, recovery, evidence verification, task closure, reporting and project-health governance.

The active Agent must load these packages automatically; the user must not need to repeat these instructions. Keep each rule in its owning framework and do not create duplicate instructions or framework packages. If a framework capability is unavailable in the active host, continue safe work where possible and report the exact limitation as BLOCKED/NOT VERIFIED. Never claim unverified execution.

