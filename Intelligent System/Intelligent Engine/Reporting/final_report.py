"""Canonical, evidence-preserving Task Final Report renderer."""
from __future__ import annotations

from typing import Any


def _cell(value: Any, fallback: str = "N/A") -> str:
    if value is None or value == "":
        value = fallback
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", "<br>")


def _table(headers: list[str], rows: list[list[Any]], empty: str = "Pending") -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    if not rows:
        rows = [[empty] + ["N/A"] * (len(headers) - 1)]
    for row in rows:
        normalized = list(row[:len(headers)]) + ["N/A"] * max(0, len(headers) - len(row))
        lines.append("| " + " | ".join(_cell(value) for value in normalized) + " |")
    return "\n".join(lines)


def render_task_final_report(task_id: str, data: dict[str, Any]) -> str:
    """Render the required report sections without inventing absent evidence."""
    if not isinstance(data, dict):
        raise TypeError("Report data must be a dictionary.")
    required = (
        "before_after", "engineer_summary", "testing_summary",
        "execution_summary", "problem_solution", "suggestions", "completion",
    )
    missing = [key for key in required if key not in data]
    if missing:
        raise ValueError("Missing report sections: " + ", ".join(missing))

    suggestions = data["suggestions"]
    if not isinstance(suggestions, list) or len(suggestions) != 7:
        raise ValueError("Exactly seven evidence-grounded suggestions are required.")

    before_after = data["before_after"]
    engineers = data["engineer_summary"]
    testing = data["testing_summary"]
    execution = data["execution_summary"]
    problems = data["problem_solution"]
    completion = data["completion"]
    for name, value in (
        ("before_after", before_after), ("engineer_summary", engineers),
        ("testing_summary", testing), ("execution_summary", execution),
        ("problem_solution", problems), ("completion", completion),
    ):
        if not isinstance(value, (list, dict)):
            raise TypeError(f"{name} has an invalid structure.")

    lines = [
        f"# Task Final Report — {_cell(task_id)}",
        "",
        "## BEFORE / AFTER",
        _table(["BEFORE", "AFTER"], [
            [item.get("before", "Missing"), item.get("after", "N/A")]
            for item in before_after if isinstance(item, dict)
        ]),
        "",
        "## ENGINEER SUMMARY",
        _table(["Engineer Title", "Short Contribution"], [
            [item.get("engineer", "N/A"), item.get("contribution", "N/A")]
            for item in engineers if isinstance(item, dict)
        ]),
        "",
        "## TESTING SUMMARY",
        _table(["Testing Tool", "Testing Type", "Tested Feature", "Measured Latency", "Test Count", "Status"], [
            [item.get("tool"), item.get("type"), item.get("feature"),
             item.get("latency"), item.get("count"), item.get("status")]
            for item in testing if isinstance(item, dict)
        ]),
        "",
        "## EXECUTION SUMMARY",
        _table(["Execution Type / EXE", "Startup", "CPU", "RAM", "GPU", "Disk I/O", "Status"], [
            [item.get("mode_exe"), item.get("startup"), item.get("cpu"),
             item.get("ram"), item.get("gpu"), item.get("disk_io"), item.get("status")]
            for item in execution if isinstance(item, dict)
        ]),
        "",
        "## PROBLEM & SOLUTION",
        _table(["Problem", "Solution"], [
            [item.get("problem"), item.get("solution")]
            for item in problems if isinstance(item, dict)
        ], empty="None"),
        "",
        "## SUGGESTION SUMMARY",
        _table(["# / Feature Suggestion", "Expected Benefit"], [
            [f"{index}. {item.get('title', 'N/A')}", item.get("benefit", "N/A")]
            if isinstance(item, dict) else [f"{index}. {_cell(item)}", "N/A"]
            for index, item in enumerate(suggestions, 1)
        ] + [["Apply All", "Only after Owner approval."]]),
        "",
        "## COMPLETION",
        _table(["Terminal Status", "Summary", "Stop Reason"], [[
            completion.get("status", "NOT VERIFIED"),
            completion.get("summary", "N/A"),
            completion.get("stop_reason", "N/A"),
        ]]) if isinstance(completion, dict) else "",
        "",
        "Missing evidence is shown as N/A/Pending/Not Verified; no result is inferred.",
        "",
    ]
    return "\n".join(lines)
