# Adaptive Intelligence Engine

Evidence-gated experience memory for continuous improvement.

- adaptive_learning_engine.py: records experiences, retrieves relevant lessons and validates them.
- experience_history.jsonl: local task history, created on first use.
- tests/test_adaptive_learning_engine.py: standard-library unit tests.

New lessons are PENDING until independent verification. At every task start, MCP `start_task` automatically searches and returns relevant VERIFIED lessons to the connected AI Agent. The agent must check each lesson against current project context and use applicable lessons in its actual implementation plan—not merely display or summarize them. After both QA Automation Engineer and QA Testing Engineer return evidence-backed PASS, the MCP server automatically records the completed implementation/repair approach and promotes that experience to VERIFIED using the QA evidence. Search returns VERIFIED lessons by default; pending records are diagnostic only. This is keyword-based experience retrieval, not model training. It never blindly replays old actions or changes governance automatically.

Run:
```powershell
python -m unittest discover -s "Intelligent System/Adaptive Intelligence Engine/tests" -v
```
