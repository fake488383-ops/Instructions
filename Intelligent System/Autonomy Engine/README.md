# Autonomy Engine (Capabilities 2–6)

1. `evidence_verifier.py`: checks structured command records, evidence files and SHA-256 hashes. It does not execute tests.
2. `tool_installer.py` / `Core Configuration/install_qa_tools.ps1`: controlled, allowlisted installation into each engineer's isolated Tools directory.
3. `project_impact_analyzer.py`: lightweight changed-file/reference analysis. Uncertain impact means full regression.
4. `self_improvement_engine.py`: analyzes verified history and emits recommendations only. It cannot edit source, governance, security policy or dependencies.
5. `health_monitor.py`: read-only checks for MCP state, stale tasks, tool directories and evidence storage. No automatic restart or process termination.

All scripts are repository implementations, not proof of local Windows execution. Run and verify them in the project environment before marking runtime status PASS.
