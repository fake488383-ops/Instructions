"""Task-scoped capability suggestions; this is a transparent fallback, not an LLM."""
import re

SIGNALS = {
    "ui_frontend": ("ui", "frontend", "html", "css", "javascript", "typescript", "button", "screen", "page", "layout", "webview", "interface"),
    "backend_systems": ("backend", "api", "endpoint", "server", "service", "python", "c++", "mcp", "protocol", "integration"),
    "audio_voice": ("audio", "voice", "microphone", "speech", "stt", "tts", "transcription", "wake word"),
    "data_storage": ("storage", "database", "sqlite", "migration", "persist", "backup", "restore"),
    "security": ("security", "authentication", "authorization", "permission", "credential", "secret", "token", "encryption", "sandbox"),
    "performance": ("performance", "latency", "speed", "slow", "memory", "cpu", "gpu", "optimization", "freeze", "hang"),
    "build_release": ("build", "compile", "cmake", "ninja", "msvc", "qt", "debug", "release", "exe", "installer", "deploy"),
    "architecture": ("architecture", "refactor", "structure", "folder", "dependency", "modular", "framework", "orchestration"),
    "automated_testing": ("automated test", "unit test", "integration test", "regression", "pytest", "unittest", "test suite", "coverage"),
}
DETAILS = {
    "ui_frontend": ("UI / Frontend", "Implement and verify affected user-facing interface behavior."),
    "backend_systems": ("Backend / Systems", "Handle affected services, APIs and protocol behavior."),
    "audio_voice": ("Audio / Voice", "Handle speech input/output, microphone and audio pipeline behavior."),
    "data_storage": ("Data / Storage", "Handle persistence, data integrity and migration concerns."),
    "security": ("Security", "Review trust boundaries, permissions, secrets and input validation."),
    "performance": ("Performance", "Measure and improve affected latency and resource behavior."),
    "build_release": ("Build / Release", "Handle compilation, packaging and executable/runtime configuration."),
    "architecture": ("Architecture", "Coordinate cross-component design, dependencies and integration."),
    "automated_testing": ("Test Automation", "Design and run relevant automated and regression checks."),
}

def suggest(request: str, project_context: str = "") -> dict:
    if not isinstance(request, str) or not request.strip():
        raise ValueError("request is required")
    text = re.sub(r"[^a-z0-9+#.]+", " ", (request + " " + (project_context or "")).lower())
    roles = []
    for role_id, signals in SIGNALS.items():
        hits = [s for s in signals if s in text]
        if hits:
            title, responsibility = DETAILS[role_id]
            roles.append({"role_id": role_id, "title": title,
                          "rationale": "Matched task signals: " + ", ".join(hits[:5]),
                          "responsibilities": [responsibility], "depends_on": []})
    if len(roles) > 1 and not any(r["role_id"] == "architecture" for r in roles):
        title, responsibility = DETAILS["architecture"]
        roles.append({"role_id": "architecture", "title": title,
                      "rationale": "Multiple domains detected; integration coordination is needed.",
                      "responsibilities": [responsibility],
                      "depends_on": [r["role_id"] for r in roles]})
    visible = any(s in text for s in ("ui", "frontend", "html", "css", "button", "screen", "page", "interface", "webview"))
    qa = []
    if visible:
        qa.append({"owner": "QA Engineer", "purpose": "Manually verify the real application and user workflow."})
    if roles:
        qa.append({"owner": "QA Automation Engineer", "purpose": "Run relevant automated checks and regression tests."})
    return {
        "analysis_method": "rule_based_fallback",
        "status": "SUGGESTED" if roles else "NEEDS_HOST_ANALYSIS",
        "confidence": "MEDIUM" if roles else "LOW",
        "roles": roles, "qa_roles": qa,
        "execution_order": [r["role_id"] for r in roles],
        "lead_role": "architecture" if len(roles) > 1 else (roles[0]["role_id"] if roles else None),
        "lead_scope": "This task only" if roles else None,
        "parallel_execution": "NOT_ASSUMED",
        "limitations": ["Keyword matching is not semantic LLM reasoning.",
                        "Host AI Agent must inspect the project and submit its final role plan."]
    }
