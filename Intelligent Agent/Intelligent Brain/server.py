"""HTTP API for Intelligent Brain workflow orchestration."""
from __future__ import annotations
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from Runtime import Brain

HOST=os.environ.get("INTELLIGENT_BRAIN_HOST","127.0.0.1")
PORT=int(os.environ.get("INTELLIGENT_BRAIN_PORT","8765"))
MAX_BODY=1_048_576

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print("[IntelligentBrain] "+(fmt % args))
    def send_json(self, code, data):
        raw=json.dumps(data,ensure_ascii=False).encode("utf-8")
        self.send_response(code); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(raw))); self.send_header("Cache-Control","no-store")
        self.end_headers(); self.wfile.write(raw)
    def body(self):
        try: size=int(self.headers.get("Content-Length",""))
        except ValueError:
            self.send_json(411,{"status":"error","message":"Content-Length required"}); return None
        if size<0 or size>MAX_BODY:
            self.send_json(413,{"status":"error","message":"Request body too large"}); return None
        try: data=json.loads(self.rfile.read(size).decode("utf-8"))
        except (UnicodeDecodeError,json.JSONDecodeError):
            self.send_json(400,{"status":"error","message":"Invalid JSON"}); return None
        if not isinstance(data,dict):
            self.send_json(400,{"status":"error","message":"JSON object required"}); return None
        return data
    def do_GET(self):
        path=urlparse(self.path).path.rstrip("/") or "/"
        if path=="/health":
            self.send_json(200,{"status":"healthy","service":"intelligent-brain",
                "workflow_controller":"ready","engineer_count":len(Brain.ENGINEERS),
                "assessment_gate":"25/25","final_qa":["QA Automation Engineer","QA Testing Engineer"]})
            return
        if path.startswith("/tasks/"):
            try: self.send_json(200,{"status":"success","task":Brain.status(path.split("/")[-1])})
            except ValueError as e: self.send_json(404,{"status":"error","message":str(e)})
            return
        self.send_json(404,{"status":"error","message":"Not found"})
    def do_POST(self):
        data=self.body()
        if data is None: return
        parts=[p for p in urlparse(self.path).path.split("/") if p]
        try:
            if parts==["tasks"]:
                result=Brain.start(str(data.get("task","")),str(data.get("project_root","")))
            elif len(parts)==3 and parts[0]=="tasks" and parts[2]=="assessments":
                result=Brain.assessment(parts[1],str(data.get("engineer","")),
                    str(data.get("decision","")),str(data.get("reason","")),str(data.get("scope","")))
            elif len(parts)==3 and parts[0]=="tasks" and parts[2]=="engineer-results":
                result=Brain.engineer_result(parts[1],str(data.get("engineer","")),
                    str(data.get("result","")),str(data.get("evidence","")))
            elif len(parts)==3 and parts[0]=="tasks" and parts[2]=="qa-results":
                result=Brain.qa_result(parts[1],str(data.get("engineer","")),
                    str(data.get("result","")),str(data.get("evidence","")),str(data.get("defect_owner","")))
            else:
                self.send_json(404,{"status":"error","message":"Not found"}); return
            self.send_json(200,{"status":"success","result":result})
        except ValueError as e:
            self.send_json(409,{"status":"error","message":str(e)})

def main():
    server=ThreadingHTTPServer((HOST,PORT),Handler)
    print(f"Intelligent Brain workflow API listening on http://{HOST}:{PORT}")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=="__main__": main()
