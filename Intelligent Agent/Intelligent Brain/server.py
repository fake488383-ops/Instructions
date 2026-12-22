"""HTTP API for Intelligent Brain; workflow rules remain in Runtime/Brain.py."""
import hmac
import json
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from Runtime import Brain

HOST = os.environ.get("INTELLIGENT_BRAIN_HOST", "127.0.0.1")
PORT = int(os.environ.get("INTELLIGENT_BRAIN_PORT", "8765"))
TOKEN = os.environ.get("INTELLIGENT_BRAIN_API_TOKEN", "")
MAX_BODY = 1_048_576
TOOL_CLEANUP_INTERVAL_SECONDS = 24 * 60 * 60

if HOST not in ("127.0.0.1", "localhost", "::1") and not TOKEN:
    raise RuntimeError("Non-loopback binding requires INTELLIGENT_BRAIN_API_TOKEN.")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print("[IntelligentBrain] " + (fmt % args))

    def authorized(self):
        return not TOKEN or hmac.compare_digest(
            self.headers.get("Authorization", ""), "Bearer " + TOKEN
        )

    def send_json(self, code, data):
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def body(self):
        try:
            size = int(self.headers.get("Content-Length", ""))
        except ValueError:
            self.send_json(411, {"status": "error", "message": "Content-Length required"})
            return None
        if size <= 0 or size > MAX_BODY:
            self.send_json(413, {"status": "error", "message": "Invalid request body size"})
            return None
        try:
            value = json.loads(self.rfile.read(size).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {"status": "error", "message": "Invalid JSON"})
            return None
        if not isinstance(value, dict):
            self.send_json(400, {"status": "error", "message": "JSON object required"})
            return None
        return value

    def do_GET(self):
        if not self.authorized():
            self.send_json(401, {"status": "error", "message": "Unauthorized"})
            return
        path = urlparse(self.path).path.rstrip("/") or "/"
        if path == "/readiness/status":
            try:
                self.send_json(200, {"status": "success", "readiness": Brain.readiness_status()})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        elif path == "/readiness/ensure":
            try:
                self.send_json(200, {"status": "success", "readiness": Brain.ensure_readiness_plan()})
            except ValueError as e:
                self.send_json(409, {"status": "error", "message": str(e)})
        elif path == "/readiness/next":
            try:
                self.send_json(200, {"status": "success", "action": Brain.readiness_next()})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        elif path == "/tools/registry":
            try:
                self.send_json(200, {"status": "success", "registry": Brain.tool_registry()})
            except ValueError as e:
                self.send_json(409, {"status": "error", "message": str(e)})
        elif path.startswith("/tools/requests/"):
            try:
                request_id = path.rsplit("/", 1)[-1]
                self.send_json(200, {"status": "success", "request": Brain.tool_request_status(request_id)})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        elif path == "/evolution/status":
            try:
                self.send_json(200, {"status": "success", "evolution": Brain.evolution_status()})
            except (ValueError, RuntimeError) as e:
                self.send_json(409, {"status": "error", "message": str(e)})
        elif path.startswith("/evolution/requests/"):
            try:
                request_id = path.rsplit("/", 1)[-1]
                self.send_json(200, {"status": "success", "request": Brain.evolution_request_status(request_id)})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        elif path == "/health":
            self.send_json(200, {
                "status": "healthy", "service": "intelligent-brain",
                "workflow_controller": "ready", "engineer_count": len(Brain.ENGINEERS),
                "assessment_gate": "25/25", "readiness_dispatcher": "available",
                "readiness_check_count": len(Brain.READINESS_CHECKS),
                "readiness_check_policy": "fixed_infrastructure_baseline_plus_engineer_discovered_domain_checks",
                "dynamic_readiness_checks": "registered_from_25_engineer_activation_reports",
                "project_inspection_owner": "domain_engineers_and_qa_only",
                "tool_management": "available", "tool_install_root": "Intelligent Agent/Tools",
                "autonomous_evolution": Brain.evolution_status(),
                "qa_sequence": [Brain.QA_AUTO, Brain.QA_TEST],
                "execution_boundary": "connected IDE agent executes; Brain coordinates",
            })
        elif path.startswith("/tasks/") and path.endswith("/report"):
            try:
                self.send_json(200, {"status": "success", "report": Brain.report(path.split("/")[-2])})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        elif path.startswith("/tasks/"):
            try:
                self.send_json(200, {"status": "success", "task": Brain.status(path.split("/")[-1])})
            except ValueError as e:
                self.send_json(404, {"status": "error", "message": str(e)})
        else:
            self.send_json(404, {"status": "error", "message": "Not found"})

    def do_POST(self):
        if not self.authorized():
            self.send_json(401, {"status": "error", "message": "Unauthorized"})
            return
        data = self.body()
        if data is None:
            return
        parts = [p for p in urlparse(self.path).path.split("/") if p]
        try:
            if parts == ["evolution", "invoke"]:
                result = Brain.evolution_invoke(data.get("name", ""), data.get("arguments", {}))
            elif parts == ["evolution", "discover"]:
                result = Brain.evolution_discover(data.get("signals", []))
            elif parts == ["evolution", "proposals"]:
                result = Brain.evolution_propose(data)
            elif parts == ["evolution", "assessments"]:
                result = Brain.evolution_assessments(data.get("request_id", ""), data.get("assessments", []))
            elif parts == ["evolution", "approve-high-risk"]:
                result = Brain.evolution_approve_high_risk(data.get("request_id", ""), data.get("approval_ref", ""))
            elif parts == ["evolution", "implementation-started"]:
                result = Brain.evolution_implementation_started(data.get("request_id", ""), data.get("execution_ref", ""))
            elif parts == ["evolution", "validation"]:
                result = Brain.evolution_validation(data.get("request_id", ""), data.get("evidence", {}))
            elif parts == ["evolution", "qa"]:
                result = Brain.evolution_qa(data.get("request_id", ""), data.get("engineer", ""),
                    data.get("result", ""), data.get("evidence", {}))
            elif parts == ["evolution", "integrate"]:
                result = Brain.evolution_integrate(data.get("request_id", ""), data.get("manifest", {}))
            elif parts == ["evolution", "rollback"]:
                result = Brain.evolution_rollback(data.get("request_id", ""), data.get("evidence", {}))
            elif parts == ["tools", "requests"]:
                result = Brain.request_tool(data.get("tool_id", ""), data.get("package", ""),
                    data.get("version", ""), data.get("requested_by", ""), data.get("reason", ""))
            elif parts == ["tools", "install"]:
                result = Brain.install_tool(data.get("request_id", ""))
            elif parts == ["tools", "install-results"]:
                result = Brain.submit_tool_install_result(
                    data.get("request_id", ""), data.get("result", ""), data.get("evidence", {}))
            elif parts == ["tools", "usage"]:
                result = Brain.record_tool_usage(data.get("tool_id", ""), data.get("used_by", ""), data.get("task_id", ""))
            elif parts == ["tools", "cleanup", "plan"]:
                result = Brain.tool_cleanup_plan()
            elif parts == ["tools", "cleanup", "results"]:
                result = Brain.submit_tool_cleanup_result(data.get("tool_id", ""), data.get("result", ""), data.get("evidence", {}))
            elif parts == ["readiness", "ensure"]:
                result = Brain.ensure_readiness_plan()
            elif parts == ["readiness", "cache", "reuse"]:
                result = Brain.reuse_readiness_cache(
                    data.get("check_id", ""), data.get("source_revision", ""),
                    data.get("environment_fingerprint", ""))
            elif parts == ["readiness", "plan"]:
                result = Brain.readiness_plan()
            elif parts == ["readiness", "checks"]:
                result = Brain.record_runtime_check(data.get("check_id", ""), data.get("result", ""), data.get("evidence"))
            elif parts == ["tasks"]:
                result = Brain.start(data.get("task", ""), data.get("project_root", ""))
            elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "assessments":
                result = Brain.assessment(parts[1], data.get("engineer", ""),
                    data.get("decision", ""), data.get("reason", ""), data.get("scope", ""),
                    data.get("findings"), data.get("risks"), data.get("dependencies"),
                    data.get("recommendations"), data.get("technical_plan"))
            elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "authorize":
                result = Brain.authorize_deliverable(parts[1], data.get("engineer", ""))
            elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "engineer-results":
                result = Brain.engineer_result(parts[1], data.get("engineer", ""),
                    data.get("result", ""), data.get("evidence"))
            elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "qa-results":
                result = Brain.qa_result(parts[1], data.get("engineer", ""),
                    data.get("result", ""), data.get("evidence"), data.get("defect_owner", ""),
                    data.get("defect_scope", "PROJECT"))
            elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "system-recovery-results":
                result = Brain.system_recovery_result(parts[1], data.get("result", ""), data.get("evidence"))
            else:
                self.send_json(404, {"status": "error", "message": "Not found"})
                return
            self.send_json(200, {"status": "success", "result": result})
        except ValueError as e:
            self.send_json(409, {"status": "error", "message": str(e)})
        except Exception as e:
            self.send_json(500, {"status": "error", "message": "Internal workflow error", "detail": str(e)})


def _tool_cleanup_loop():
    while True:
        try:
            result = Brain.tool_cleanup_plan()
            print("[IntelligentBrain] Scheduled tool lifecycle check: " + json.dumps(result, ensure_ascii=False))
        except Exception as exc:
            print("[IntelligentBrain] Scheduled tool lifecycle check failed: " + str(exc))
        time.sleep(TOOL_CLEANUP_INTERVAL_SECONDS)


def main():
    cleanup_thread = threading.Thread(target=_tool_cleanup_loop, name="tool-lifecycle-cleanup", daemon=True)
    cleanup_thread.start()
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Intelligent Brain API listening on http://{HOST}:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
