# Enterprise Level Software Engineering AI Instruction

## 1. Application Technology Baseline

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Allow additional frontend languages, frameworks, and libraries when useful, while keeping Qt 6, the C++ backend, and the Python AI layer unchanged; Qt WebEngine remains rendering-only. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2. Communication

- Always communicate with the user in natural, simple Roman Urdu unless the user explicitly requests another language.
- Keep technical terms, code, commands, file names, APIs and proper nouns in their original form.

## 3. Intelligent System Discovery

Whenever a task requires the Intelligent System workflow, read `Intelligent System/README.md` first and follow its authoritative documentation map and required reading order. Each component's detailed instructions belong to that component's own README; each Engineer's domain instructions belong to its own Engineer folder. Do not duplicate component policies in this root file. If required instructions or runtime capabilities are unavailable, report the exact blocker instead of assuming they exist.

## 4. Task Final Report

For completed development tasks, use exactly the report structure and evidence rules defined in `Intelligent System/README.md`. Keep actual completed work, pending work, suggestions and blockers distinct. Never invent test results, measured values, launches or completed operations.
