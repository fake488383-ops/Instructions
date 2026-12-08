"""Advisory, process-safe file scope locks for cooperating engineering agents.

Locks are metadata files under .git/agent-state/file-locks by default, so runtime
state is not committed as project source. This is coordination, not an OS security
boundary: agents must still obey repository permissions and user authorization.
"""
from __future__ import annotations
import argparse, hashlib, json, os, socket, time, uuid
from pathlib import Path
from typing import Any

def _repo_root(value: str | None = None) -> Path:
    root = Path(value or os.getcwd()).resolve()
    if not (root / ".git").exists():
        raise RuntimeError(f"Not a Git repository: {root}")
    return root

def _safe_relative(root: Path, raw: str) -> Path:
    p = Path(raw)
    if p.is_absolute():
        raise ValueError("Lock paths must be repository-relative")
    resolved = (root / p).resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError("Lock path escapes repository root")
    return resolved

def _lock_path(root: Path, target: Path) -> Path:
    rel = target.relative_to(root).as_posix()
    key = hashlib.sha256(rel.encode("utf-8")).hexdigest()
    return root / ".git" / "agent-state" / "file-locks" / f"{key}.json"

def acquire(path: str, owner: str, ttl: int = 900, repo: str | None = None) -> dict[str, Any]:
    if ttl < 30 or ttl > 86400:
        raise ValueError("ttl must be between 30 and 86400 seconds")
    root = _repo_root(repo)
    target = _safe_relative(root, path)
    lock = _lock_path(root, target)
    lock.parent.mkdir(parents=True, exist_ok=True)
    now = time.time()
    record = {"path": target.relative_to(root).as_posix(), "owner": owner,
              "host": socket.gethostname(), "pid": os.getpid(),
              "token": uuid.uuid4().hex, "created_at": now, "expires_at": now + ttl}
    for attempt in range(2):
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(record, stream, indent=2)
                stream.write("\n")
            return record
        except FileExistsError:
            try:
                current = json.loads(lock.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                current = {"expires_at": 0, "owner": "unknown"}
            if float(current.get("expires_at", 0)) >= now:
                raise RuntimeError(f"File is locked by {current.get('owner', 'unknown')}: {path}")
            # Expired metadata may be reclaimed; no source file is touched.
            try:
                lock.unlink()
            except FileNotFoundError:
                pass
    raise RuntimeError(f"Could not acquire lock: {path}")

def release(path: str, token: str, repo: str | None = None) -> bool:
    root = _repo_root(repo)
    target = _safe_relative(root, path)
    lock = _lock_path(root, target)
    if not lock.exists():
        return False
    try:
        record = json.loads(lock.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise RuntimeError("Lock metadata is unreadable; inspect it manually")
    if record.get("token") != token:
        raise PermissionError("Lock token mismatch; refusing to release another owner's lock")
    lock.unlink()
    return True

def main() -> int:
    parser = argparse.ArgumentParser(description="Advisory repository file-scope lock")
    sub = parser.add_subparsers(dest="action", required=True)
    a = sub.add_parser("acquire"); a.add_argument("path"); a.add_argument("--owner", required=True); a.add_argument("--ttl", type=int, default=900); a.add_argument("--repo")
    r = sub.add_parser("release"); r.add_argument("path"); r.add_argument("--token", required=True); r.add_argument("--repo")
    args = parser.parse_args()
    try:
        result = acquire(args.path, args.owner, args.ttl, args.repo) if args.action == "acquire" else {"released": release(args.path, args.token, args.repo)}
        print(json.dumps(result, indent=2)); return 0
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2

if __name__ == "__main__":
    raise SystemExit(main())
