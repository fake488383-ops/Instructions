"""Generate task reports from recorded evidence only."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ReportManager:
    def __init__(self, reports_dir: Path):
        self.reports_dir = reports_dir
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, task: dict[str, Any]) -> dict[str, str]:
        task_id = task["id"]
        verification = task.get("verification") or {"status": "NOT VERIFIED"}
        lines = [
            f"# Task Report: {task_id}",
            "",
            f"- **Task:** {task['description']}",
            f"- **Task status:** {task['status']}",
            f"- **Created:** {task['created_at']}",
            f"- **Verification:** {verification.get('status', 'NOT VERIFIED')}",
            "",
            "## Verification evidence",
            "",
        ]
        self_test = verification.get("framework_self_test")
        if self_test:
            lines.extend([
                f"- Framework self-tests: **{self_test.get('status')}**",
                f"- Command: `{' '.join(self_test.get('command', []))}`",
                f"- Exit code: {self_test.get('exit_code')}",
                f"- Duration: {self_test.get('duration_seconds')} seconds",
            ])
        else:
            lines.append("- Framework self-tests: NOT VERIFIED")
        project_tests = verification.get("project_tests", [])
        if not project_tests:
            lines.append("- Project tests: NOT CONFIGURED / NOT VERIFIED")
        for result in project_tests:
            lines.extend([
                f"- {result['name']}: **{result['status']}**",
                f"  - Command: `{' '.join(result.get('command', []))}`",
                f"  - Exit code: {result.get('exit_code')}",
                f"  - Duration: {result.get('duration_seconds')} seconds",
            ])
        lines.extend(["", "## Work notes", ""])
        if task.get("notes"):
            lines.extend(f"- {note['at']}: {note['text']}" for note in task["notes"])
        else:
            lines.append("- No notes recorded.")
        lines.append("")
        md_path = self.reports_dir / f"task-{task_id}.md"
        json_path = self.reports_dir / f"task-{task_id}.json"
        md_path.write_text("\n".join(lines), encoding="utf-8")
        json_path.write_text(json.dumps(task, indent=2, ensure_ascii=False), encoding="utf-8")
        return {"markdown": str(md_path), "json": str(json_path)}
