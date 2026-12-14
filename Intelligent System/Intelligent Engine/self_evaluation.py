"""Self-evaluation capability used internally by the single Intelligent Engine.

The IDE Agent/AgentGateway performs actual repository inspection. This module
validates its structured findings; it is not a separate Engine and does not
grant additional filesystem or host permissions.
"""


def inspect_system(gateway, workspace):
    inspector = getattr(gateway, "evaluate_system", None)
    if not callable(inspector):
        raise RuntimeError(
            "AgentGateway does not provide evaluate_system; "
            "autonomous workspace evaluation is unavailable."
        )

    report = inspector(
        workspace,
        scope="entire Intelligent System, including the Intelligent Engine itself",
    )
    if not isinstance(report, dict):
        raise TypeError("evaluate_system must return a dictionary.")

    status = str(report.get("status", "")).upper()
    if status != "PASS":
        raise ValueError(
            "System evaluation must return status PASS with a completed inspection."
        )

    findings = report.get("findings")
    evidence = report.get("evidence")
    if not isinstance(findings, list):
        raise ValueError("System evaluation findings must be a list.")
    if not isinstance(evidence, list) or not evidence:
        raise ValueError("System evaluation requires non-empty inspection evidence.")

    for index, finding in enumerate(findings):
        if not isinstance(finding, dict):
            raise ValueError(f"Finding {index} must be a structured object.")
        for field in ("domain", "summary", "severity", "evidence"):
            value = finding.get(field)
            if not value:
                raise ValueError(
                    f"Finding {index} is missing required field: {field}."
                )
    return {"status": status, "findings": findings, "evidence": evidence}
