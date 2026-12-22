#!/usr/bin/env bash
set -euo pipefail

LAB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$LAB_DIR/../.." && pwd)"
VENV_DIR="$LAB_DIR/.venv"
MCP_REQUIREMENTS="$REPO_ROOT/Intelligent Agent/MCP Server/requirements.txt"
MCP_SERVER="$REPO_ROOT/Intelligent Agent/MCP Server/server.py"
BRAIN_SERVER="$REPO_ROOT/Intelligent Agent/Intelligent Brain/server.py"
BRAIN_LOG="$LAB_DIR/brain.log"
BRAIN_PID="$LAB_DIR/brain.pid"
KILO_DIR="$REPO_ROOT/.kilo"
KILO_CONFIG="$KILO_DIR/kilo.json"

fail() {
  printf '\n[Testing Lab] ERROR: %s\n' "$1" >&2
  exit 1
}

printf '\n=== Intelligent Agent Testing Lab ===\n'
printf 'Workspace: %s\n' "$REPO_ROOT"

command -v python3 >/dev/null 2>&1 || fail "python3 available nahi. Codespace mein Python 3 install karein."
[[ -f "$MCP_REQUIREMENTS" ]] || fail "MCP requirements file nahi mili: $MCP_REQUIREMENTS"
[[ -f "$MCP_SERVER" ]] || fail "MCP server nahi mila: $MCP_SERVER"
[[ -f "$BRAIN_SERVER" ]] || fail "Brain server nahi mila: $BRAIN_SERVER"

if [[ ! -d "$VENV_DIR" ]]; then
  python3 -m venv "$VENV_DIR"
fi
"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/python" -m pip install -r "$MCP_REQUIREMENTS"

# Start Brain only when its local health endpoint is not already responding.
if ! "$VENV_DIR/bin/python" -c 'import urllib.request; urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=2)' >/dev/null 2>&1; then
  nohup env INTELLIGENT_BRAIN_HOST=127.0.0.1 INTELLIGENT_BRAIN_PORT=8765 \
    "$VENV_DIR/bin/python" "$BRAIN_SERVER" >"$BRAIN_LOG" 2>&1 &
  echo "$!" > "$BRAIN_PID"
fi

HEALTH_OK=0
for attempt in $(seq 1 20); do
  if "$VENV_DIR/bin/python" -c 'import json,urllib.request; d=json.load(urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=2)); assert d.get("status") == "healthy"; assert d.get("engineer_count") == 25; print("Brain health PASS | Engineers:", d.get("engineer_count"), "| Gate:", d.get("assessment_gate"))' ; then
    HEALTH_OK=1
    break
  fi
  sleep 1
done
[[ "$HEALTH_OK" -eq 1 ]] || {
  echo "Brain startup log: $BRAIN_LOG" >&2
  tail -n 80 "$BRAIN_LOG" 2>/dev/null || true
  fail "Brain health ya 25-Engineer roster verification fail hui."
}

# Keep Codespace-only runtime artifacts out of Git commits.
EXCLUDE_FILE="$REPO_ROOT/.git/info/exclude"
mkdir -p "$(dirname "$EXCLUDE_FILE")"
touch "$EXCLUDE_FILE"
for rule in \
  "/.kilo/kilo.json" \
  "/Intelligent Agent/Testing Lab/.venv/" \
  "/Intelligent Agent/Testing Lab/brain.log" \
  "/Intelligent Agent/Testing Lab/brain.pid" \
  "/Intelligent Agent/Intelligent Brain/Runtime/brain_tasks.sqlite3*" ; do
  grep -Fqx "$rule" "$EXCLUDE_FILE" || printf '%s\n' "$rule" >> "$EXCLUDE_FILE"
done

# Do not overwrite another project-level Kilo configuration.
for existing in "$REPO_ROOT/kilo.json" "$REPO_ROOT/kilo.jsonc" "$REPO_ROOT/.kilo/kilo.jsonc"; do
  [[ ! -f "$existing" ]] || fail "Existing Kilo config found at $existing. Isay overwrite nahi kiya; existing MCP config mein server entry manually merge karein."
done

mkdir -p "$KILO_DIR"
if [[ -f "$KILO_CONFIG" ]]; then
  KILO_CONFIG_PATH="$KILO_CONFIG" REPO_ROOT="$REPO_ROOT" VENV_PY="$VENV_DIR/bin/python" MCP_SERVER="$MCP_SERVER" \
  "$VENV_DIR/bin/python" - <<'PY'
import json, os, sys
path = os.environ["KILO_CONFIG_PATH"]
try:
    with open(path, encoding="utf-8") as f:
        config = json.load(f)
except Exception as exc:
    sys.exit(f"Existing {path} is not plain JSON; left unchanged. Merge the testing server manually. Details: {exc}")
servers = config.setdefault("mcp", {})
if not isinstance(servers, dict):
    sys.exit("Existing Kilo config has a non-object 'mcp' value; left unchanged.")
name = "intelligent-agent-testing"
entry = {
    "type": "local",
    "command": [os.environ["VENV_PY"], os.environ["MCP_SERVER"]],
    "environment": {
        "INTELLIGENT_BRAIN_URL": "http://127.0.0.1:8765",
        "INTELLIGENT_PROJECT_ROOT": os.environ["REPO_ROOT"]
    },
    "enabled": True,
    "timeout": 60000
}
if name in servers:
    if servers[name] != entry:
        sys.exit(f"Existing MCP server '{name}' differs; left config unchanged. Review it manually.")
    print("Existing identical Kilo MCP entry already present.")
else:
    servers[name] = entry
    with open(path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
        f.write("\n")
    print("Added isolated Kilo MCP entry without replacing other settings.")
PY
else
  KILO_CONFIG_PATH="$KILO_CONFIG" REPO_ROOT="$REPO_ROOT" VENV_PY="$VENV_DIR/bin/python" MCP_SERVER="$MCP_SERVER" \
  "$VENV_DIR/bin/python" - <<'PY'
import json, os
config = {
    "mcp": {
        "intelligent-agent-testing": {
            "type": "local",
            "command": [os.environ["VENV_PY"], os.environ["MCP_SERVER"]],
            "environment": {
                "INTELLIGENT_BRAIN_URL": "http://127.0.0.1:8765",
                "INTELLIGENT_PROJECT_ROOT": os.environ["REPO_ROOT"]
            },
            "enabled": True,
            "timeout": 60000
        }
    }
}
with open(os.environ["KILO_CONFIG_PATH"], "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)
    f.write("\n")
print("Created Codespace-only Kilo project config.")
PY
fi

printf '\n[Testing Lab] Setup complete.\n'
printf 'Brain API: http://127.0.0.1:8765/health\n'
printf 'Kilo config: %s\n' "$KILO_CONFIG"
printf 'Next: install/enable Kilo Code in this Codespace, reload the window, then verify MCP tools.\n'
printf 'Do not commit or push Codespace test artifacts.\n'
