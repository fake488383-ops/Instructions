# Adaptive Intelligence Engine

Evidence-gated experience memory for continuous improvement.

- adaptive_learning_engine.py: records experiences, retrieves relevant lessons and validates them.
- experience_history.jsonl: local task history, created on first use.
- tests/test_adaptive_learning_engine.py: standard-library unit tests.

New lessons are always PENDING. Only an independent PASS with evidence and a named verifier promotes a lesson to VERIFIED. Search returns VERIFIED lessons by default; pending records require explicit opt-in. This is keyword-based experience retrieval, not model training. It never changes source code or governance automatically.

Run:
```powershell
python -m unittest discover -s "Intelligent System/Adaptive Intelligence Engine/tests" -v
```
