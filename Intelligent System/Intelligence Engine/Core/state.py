from __future__ import annotations
import json,sqlite3
from pathlib import Path
from datetime import datetime,timezone
def now(): return datetime.now(timezone.utc).isoformat()
class StateStore:
    """Transactional SQLite store; the Engine owns the single authoritative task state."""
    def __init__(self,path):
        self.path=Path(path).expanduser().resolve(); self.path.parent.mkdir(parents=True,exist_ok=True)
        with self.db() as c:
            c.execute("CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY,payload TEXT NOT NULL,updated TEXT NOT NULL)")
            c.execute("CREATE TABLE IF NOT EXISTS lessons(id TEXT PRIMARY KEY,payload TEXT NOT NULL,created TEXT NOT NULL)")
    def db(self):
        c=sqlite3.connect(self.path,timeout=15); c.row_factory=sqlite3.Row; return c
    def save(self,t):
        with self.db() as c: c.execute("INSERT INTO tasks VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET payload=excluded.payload,updated=excluded.updated",(t["task_id"],json.dumps(t,ensure_ascii=False),t["updated_at"]))
    def get(self,task_id):
        with self.db() as c: r=c.execute("SELECT payload FROM tasks WHERE id=?",(task_id,)).fetchone()
        return json.loads(r["payload"]) if r else None
    def add_lesson(self,x):
        with self.db() as c: c.execute("INSERT OR REPLACE INTO lessons VALUES(?,?,?)",(x["id"],json.dumps(x,ensure_ascii=False),x["created_at"]))
    def lessons(self,limit=100):
        with self.db() as c: rows=c.execute("SELECT payload FROM lessons ORDER BY created DESC LIMIT ?",(max(1,min(limit,1000)),)).fetchall()
        return [json.loads(r["payload"]) for r in rows]
