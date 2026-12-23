"""Detect supported host details without changing host configuration."""
from __future__ import annotations
import os
import platform
import shutil
from pathlib import Path


def detect() -> dict:
    home = Path.home()
    candidates = []
    if os.getenv("KILO_CONFIG_PATH"):
        candidates.append(Path(os.environ["KILO_CONFIG_PATH"]))
    candidates.extend([
        home / ".config" / "kilo" / "kilo.json",
        Path(os.getenv("APPDATA", home)) / "Kilo" / "kilo.json",
    ])
    config = next((p for p in candidates if p.is_file()), None)
    return {
        "os": platform.system(),
        "python": shutil.which("python") or shutil.which("python3"),
        "kilo_config": str(config) if config else None,
        "workspace": os.getenv("INTELLIGENT_SYSTEM_ROOT") or os.getenv("WORKSPACE"),
        "intelligent_agent_url_configured": bool(os.getenv("INTELLIGENT_AGENT_URL")),
    }
