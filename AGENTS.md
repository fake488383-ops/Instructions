# Repository Agent Instructions

This repository's active lightweight workflow is defined in [New Framework/AGENTS.md](New%20Framework/AGENTS.md).

All coding agents must:
1. Read `New Framework/AGENTS.md` before making project changes.
2. Use the controller and configuration in `New Framework/` for task tracking, runtime checks, testing, and reports.
3. Use the active agent host's native tools for reasoning, editing, terminal, and file operations. Do not invent or assume private APIs or unsupported headless dispatch.
4. Verify actual results. Never report PASS without executed evidence; use NOT CONFIGURED or NOT VERIFIED when evidence is missing.
5. Keep the archived implementation under `Old Framework/` unchanged unless the user explicitly requests otherwise.
