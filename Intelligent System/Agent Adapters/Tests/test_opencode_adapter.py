"""Focused unit tests for the OpenCode host adapter.

These tests never contact the host; live dispatch is verified by bootstrap.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

FRAMEWORK_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRAMEWORK_ROOT / 'Engineers Teams'))

from runtime.adapters import opencode_adapter as adapter_module
from runtime.adapters.opencode_adapter import (
    OpenCodeAdapter,
    build_engineer_task_prompt,
    build_readiness_prompt,
    extract_json_object,
)


class OpenCodeAdapterParsingTests(unittest.TestCase):
    def test_extracts_plain_json_object(self):
        result = extract_json_object('{"engineer_name": "Backend Engineer", "status": "PASS"}')
        self.assertEqual(result["engineer_name"], "Backend Engineer")

    def test_extracts_fenced_json_from_surrounding_text(self):
        text = (
            "Here is my result:\n```json\n"
            '{"engineer_name": "QA Testing Engineer", "charter_read": true, "status": "PASS"}\n'
            "```\nThanks."
        )
        result = extract_json_object(text)
        self.assertEqual(result["engineer_name"], "QA Testing Engineer")
        self.assertTrue(result["charter_read"])

    def test_returns_none_without_json(self):
        self.assertIsNone(extract_json_object("No structured result was produced."))

    def test_extracts_nested_object_and_prefers_structured_candidate(self):
        text = 'noise {"outer": {"inner": 1}} then {"engineer_name": "Data Engineer", "status": "PASS"}'
        result = extract_json_object(text)
        self.assertEqual(result["engineer_name"], "Data Engineer")

    def test_array_payload_is_not_mistaken_for_role_output(self):
        text = '[{"engineer_name": "Data Engineer", "status": "PASS"}, {"x": 1}]'
        result = extract_json_object(text)
        self.assertIsNotNone(result)
        self.assertEqual(result["engineer_name"], "Data Engineer")

    def test_malformed_fenced_json_is_ignored(self):
        text = "```json\n{\"engineer_name\": \"Broken\", \"status\": \n```"
        self.assertIsNone(extract_json_object(text))

    def test_malformed_json_is_ignored(self):
        self.assertIsNone(extract_json_object('{"engineer_name": "broken", '))

    def test_prompt_contains_identity_documents_and_schema(self):
        prompt = build_readiness_prompt(
            {
                "engineer": "Security Engineer",
                "instructions": "Read-only readiness check.",
                "charter_content": "# Security Engineer charter",
                "profile_content": '{"profile_id": "security-privacy-engineer"}',
            }
        )
        self.assertIn("Security Engineer", prompt)
        self.assertIn("# Security Engineer charter", prompt)
        self.assertIn("security-privacy-engineer", prompt)
        self.assertIn('"domain_understood": true', prompt)
        self.assertIn("Do not modify files", prompt)

    def test_engineer_task_prompt_requires_evidence_schema(self):
        prompt = build_engineer_task_prompt(
            {
                "engineer": "Code Quality Engineer",
                "title": "Adapter review",
                "instructions": "Review the adapter for correctness.",
                "acceptance_criteria": ["No unresolved defect"],
                "context": "Adapter evidence block",
                "charter_content": "# Code Quality Engineer charter",
                "profile_content": "{}",
            }
        )
        self.assertIn("Code Quality Engineer", prompt)
        self.assertIn("Adapter evidence block", prompt)
        self.assertIn('"summary"', prompt)
        self.assertIn('"findings"', prompt)
        self.assertIn("Do not modify files", prompt)


class FakeTime:
    def __init__(self):
        self.value = 0

    def time(self):
        self.value += 10
        return self.value

    def sleep(self, _seconds):
        pass


class FakePopen:
    captured = []

    def __init__(self, args, cwd=None, stdout=None, stderr=None):
        FakePopen.captured.append(list(args))
        stdout.write(json.dumps({"type": "step_start", "sessionID": "ses-fake-dispatch"}) + "\n")
        stdout.flush()

    def poll(self):
        return 0


class OpenCodeAdapterBehaviorTests(unittest.TestCase):
    def test_probe_without_cli_reports_disconnected(self):
        adapter = OpenCodeAdapter({})
        adapter.executable = None
        result = adapter.probe()
        self.assertFalse(result["connected"])
        self.assertFalse(result["supports_dispatch"])
        self.assertTrue(result["reason"])

    def test_wait_requires_provider_terminal_state(self):
        adapter = OpenCodeAdapter({})
        adapter._sessions["ses-1"] = {"process": None}
        adapter._export = lambda _sid: {"info": {"outcome": "succeeded"}}
        self.assertTrue(adapter.wait("ses-1", timeout_seconds=5)["completed"])
        adapter._export = lambda _sid: {"info": {"outcome": "failed"}}
        self.assertFalse(adapter.wait("ses-1", timeout_seconds=5)["completed"])

    def test_wait_timeout_does_not_claim_completion(self):
        adapter = OpenCodeAdapter({})
        adapter._sessions["ses-1"] = {"process": None}
        adapter._export = lambda _sid: None
        with mock.patch.object(adapter_module, "time", FakeTime()):
            result = adapter.wait("ses-1", timeout_seconds=5)
        self.assertFalse(result["completed"])
        self.assertEqual(result["outcome"], "timeout")

    def test_get_output_rejects_identity_mismatch_and_invalid_status(self):
        adapter = OpenCodeAdapter({})
        adapter._sessions["ses-1"] = {"engineer": "Backend Engineer", "process": None}
        payload = {"engineer_name": "Frontend Engineer", "status": "PASS", "evidence": "claim"}
        adapter._export = lambda _sid: {
            "info": {"id": "ses-1"},
            "messages": [{"type": "assistant", "content": [{"type": "text", "text": json.dumps(payload)}]}],
        }
        output = adapter.get_output("ses-1")
        self.assertEqual(output["status"], "FAIL")
        self.assertIn("identity mismatch", output["evidence"])

        payload = {"engineer_name": "Backend Engineer", "status": "NOT A STATUS", "evidence": "claim"}
        adapter._sessions["ses-2"] = {"engineer": "Backend Engineer", "process": None}
        adapter._export = lambda _sid: {
            "info": {"id": "ses-2"},
            "messages": [{"type": "assistant", "content": [{"type": "text", "text": json.dumps(payload)}]}],
        }
        self.assertEqual(adapter.get_output("ses-2")["status"], "FAIL")

    def test_dispatch_uses_task_specific_title_and_message(self):
        adapter = OpenCodeAdapter({})
        adapter.executable = "opencode"
        FakePopen.captured = []
        with mock.patch.object(adapter_module.subprocess, "Popen", FakePopen):
            result = adapter.dispatch(
                {"kind": "engineer_development_task", "engineer": "Security Engineer", "instructions": "Review."},
                engineer="Security Engineer",
            )
        self.assertEqual(result["session_id"], "ses-fake-dispatch")
        args = FakePopen.captured[0]
        self.assertIn("Engineer task: Security Engineer", args)
        self.assertNotIn("Engineer readiness: Security Engineer", args)
        self.assertIn("attached Engineer task", args[-1])
        adapter._cleanup("ses-fake-dispatch")

    def test_get_output_raises_when_export_is_unavailable(self):
        adapter = OpenCodeAdapter({})
        adapter._sessions["ses-missing"] = {"engineer": "Security Engineer", "process": None}
        adapter._export = lambda _sid: None
        with self.assertRaises(adapter_module.AdapterError):
            adapter.get_output("ses-missing")

    def test_dispatch_fails_closed_when_no_session_id_is_returned(self):
        class NoSessionPopen:
            def __init__(self, args, cwd=None, stdout=None, stderr=None):
                stdout.write("no session id yet\n")
                stdout.flush()
                if stderr is not None:
                    stderr.write("fatal: provider rejected the run\n")
                    stderr.flush()

            def poll(self):
                return 1

            def kill(self):
                raise OSError("already exited")

        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            adapter.work_root = Path(tmp) / "work"
            adapter.work_root.mkdir(parents=True, exist_ok=True)
            adapter.executable = "opencode"
            with mock.patch.object(adapter_module.subprocess, "Popen", NoSessionPopen):
                with self.assertRaises(adapter_module.AdapterError) as ctx:
                    adapter.dispatch({"engineer": "Security Engineer"}, engineer="Security Engineer")
            self.assertEqual(list(adapter.work_root.rglob("readiness_prompt.md")), [])
        self.assertTrue(ctx.exception.retryable)
        self.assertIn("provider rejected", str(ctx.exception).casefold())

    def test_dispatch_cleans_prompt_when_popen_fails(self):
        def failing_popen(args, cwd=None, stdout=None, stderr=None):
            raise OSError("could not start process")

        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            adapter.work_root = Path(tmp) / "work"
            adapter.work_root.mkdir(parents=True, exist_ok=True)
            adapter.executable = "opencode"
            with mock.patch.object(adapter_module.subprocess, "Popen", failing_popen):
                with self.assertRaises(adapter_module.AdapterError):
                    adapter.dispatch({"engineer": "Security Engineer"}, engineer="Security Engineer")
            self.assertEqual(list(adapter.work_root.rglob("readiness_prompt.md")), [])

    def test_dispatch_releases_handles_when_tracking_raises(self):
        class HangingPopen:
            killed = False

            def __init__(self, args, cwd=None, stdout=None, stderr=None):
                pass

            def poll(self):
                return None

            def kill(self):
                HangingPopen.killed = True

        opened = []
        real_open = open

        def tracking_open(file, *args, **kwargs):
            handle = real_open(file, *args, **kwargs)
            opened.append(handle)
            return handle

        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            adapter.work_root = Path(tmp) / "work"
            adapter.work_root.mkdir(parents=True, exist_ok=True)
            adapter.executable = "opencode"
            with mock.patch.object(adapter_module.subprocess, "Popen", HangingPopen), \
                    mock.patch.object(adapter_module.time, "sleep",
                                      side_effect=RuntimeError("injected tracking failure")), \
                    mock.patch("builtins.open", side_effect=tracking_open):
                with self.assertRaises(RuntimeError):
                    adapter.dispatch({"engineer": "Security Engineer"}, engineer="Security Engineer")
            session_dirs = [path for path in adapter.work_root.iterdir() if path.is_dir()]
        self.assertTrue(HangingPopen.killed)
        self.assertEqual(len(session_dirs), 1)
        self.assertTrue(opened)
        self.assertTrue(all(handle.closed for handle in opened))
        self.assertFalse((session_dirs[0] / "readiness_prompt.md").exists())

    def test_capture_bounds_oversized_output(self):
        import sys as _sys
        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            adapter.executable = _sys.executable
            with mock.patch.object(adapter_module, "MAX_EXPORT_BYTES", 64):
                result = adapter._capture(["-c", "print('x' * 4096)"], timeout=30)
        self.assertEqual(result["returncode"], -2)
        self.assertIn("capture bound", result.get("bounded_error", ""))

    def test_successful_wait_releases_handles_and_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            prompt = Path(tmp) / "prompt.md"
            prompt.write_text("secret context", encoding="utf-8")
            out = open(Path(tmp) / "out.log", "w", encoding="utf-8")
            err = open(Path(tmp) / "err.log", "w", encoding="utf-8")
            adapter._sessions["ses-done"] = {
                "process": None, "prompt_path": prompt,
                "stdout_handle": out, "stderr_handle": err,
            }
            adapter._export = lambda _sid: {"info": {"outcome": "succeeded"}}
            waited = adapter.wait("ses-done", timeout_seconds=5)
            self.assertTrue(waited["completed"])
            self.assertTrue(out.closed)
            self.assertTrue(err.closed)
            self.assertFalse(prompt.exists())

    def test_quota_state_is_persisted_and_blocks_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = OpenCodeAdapter({"engineers_root": tmp})
            adapter._sessions["ses-quota"] = {"process": None}
            adapter._export = lambda _sid: {
                "info": {"outcome": "failed"},
                "messages": [{"type": "assistant", "error": {
                    "type": "provider.free-limit", "status": 429,
                    "message": "limit reached", "retryAfterMs": 60000,
                }}],
            }
            with mock.patch.object(adapter_module.time, "time", lambda: 1000.0):
                adapter.wait("ses-quota", timeout_seconds=5)
                blocked = adapter.quota_blocked(now_ms=1_030_000)
                allowed = adapter.quota_blocked(now_ms=1_100_000)
        self.assertTrue(blocked["blocked"])
        self.assertFalse(allowed["blocked"])


if __name__ == "__main__":
    unittest.main()
