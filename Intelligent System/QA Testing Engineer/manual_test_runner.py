"""Launch and record a QA-owned desktop application test session.

This helper does not automate UI interaction or claim a test passed.
It launches only the executable explicitly supplied by the tester, captures
stdout/stderr to an evidence folder, and records process/session metadata.
"""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def main() -> int:
    parser = argparse.ArgumentParser(description="Launch a desktop app and capture manual QA session logs.")
    parser.add_argument("--exe", required=True, help="Exact verified executable path; never guessed.")
    parser.add_argument("--working-dir", help="Verified working directory; defaults to executable directory.")
    parser.add_argument("--args", nargs="*", default=[], help="Arguments passed to the executable.")
    parser.add_argument("--evidence-dir", default="qa-evidence/manual", help="Evidence output directory.")
    parser.add_argument("--monitor-seconds", type=int, default=0, help="0 means monitor until Ctrl+C; positive value limits monitoring.")
    parser.add_argument("--close-after", action="store_true", help="Close the process only if this runner launched it.")
    args = parser.parse_args()

    exe = Path(args.exe).expanduser().resolve()
    if not exe.is_file():
        print(f"ERROR: executable not found: {exe}", file=sys.stderr)
        return 2
    workdir = Path(args.working_dir).expanduser().resolve() if args.working_dir else exe.parent
    if not workdir.is_dir():
        print(f"ERROR: working directory not found: {workdir}", file=sys.stderr)
        return 2
    if args.monitor_seconds < 0:
        parser.error("--monitor-seconds cannot be negative")

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    evidence = Path(args.evidence_dir).expanduser().resolve() / f"{stamp}_{exe.stem}"
    evidence.mkdir(parents=True, exist_ok=False)
    stdout_path = evidence / "stdout.log"
    stderr_path = evidence / "stderr.log"
    metadata_path = evidence / "session.json"
    metadata = {
        "started_at": now_iso(), "executable": str(exe),
        "working_directory": str(workdir), "arguments": args.args,
        "platform": sys.platform, "python": sys.version.split()[0],
        "pid": None, "exit_code": None, "ended_at": None,
        "status": "RUNNING", "stdout_log": str(stdout_path),
        "stderr_log": str(stderr_path),
        "note": "Runner launch evidence only; manual UI checks and PASS status must be recorded separately."
    }
    with stdout_path.open("w", encoding="utf-8", errors="replace") as out, stderr_path.open("w", encoding="utf-8", errors="replace") as err:
        try:
            proc = subprocess.Popen([str(exe), *args.args], cwd=str(workdir), stdout=out, stderr=err)
        except OSError as exc:
            metadata.update({"status": "LAUNCH_FAILED", "launch_error": str(exc), "ended_at": now_iso()})
            metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
            print(f"Launch failed. Evidence: {evidence}")
            return 3
        metadata["pid"] = proc.pid
        metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
        print(f"Application launched. PID={proc.pid}")
        print(f"Evidence folder: {evidence}")
        print("Perform the manual UI checks now. This launch record alone is NOT a test PASS.")
        start = time.monotonic()
        try:
            while proc.poll() is None:
                if args.monitor_seconds and time.monotonic() - start >= args.monitor_seconds:
                    break
                time.sleep(0.5)
        except KeyboardInterrupt:
            print("Monitoring interrupted; application is left running unless --close-after was supplied.")
        if proc.poll() is None and args.close_after:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5)
        code = proc.poll()
        metadata.update({
            "ended_at": now_iso() if code is not None else None,
            "exit_code": code,
            "status": "EXITED" if code is not None else "STILL_RUNNING",
        })
        metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Session status: {metadata[chr(115)+chr(116)+chr(97)+chr(116)+chr(117)+chr(115)]}")
    print("Review logs and complete the manual test record separately.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())