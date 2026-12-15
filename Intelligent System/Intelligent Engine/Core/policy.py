import json
from pathlib import Path
from dataclasses import dataclass


@dataclass
class GovernancePolicy:
    require_evidence_for_pass: bool = True
    qa_order: tuple = ("QA Automation Engineer", "QA Testing Engineer")
    max_retries: int = 1
    retry_delay_seconds: float = 0.0

    @classmethod
    def from_file(cls, path=None):
        candidate = Path(path) if path else Path(__file__).resolve().parents[1] / "Configuration" / "governance.json"
        if not candidate.exists():
            return cls()
        data = json.loads(candidate.read_text(encoding="utf-8"))
        return cls(
            bool(data.get("require_evidence_for_pass", True)),
            tuple(data.get("qa_order", ["QA Automation Engineer", "QA Testing Engineer"])),
            max(0, int(data.get("max_retries", 1))),
            max(0.0, float(data.get("retry_delay_seconds", 0.0))),
        )
