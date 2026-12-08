"""Focused tests for Engineer dispatch glue; no host is contacted."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "runtime"))

import engineer_dispatch
from engineer_dispatch import build_engineer_task, dispatch_task


class FakeAdapter:
    provider_name = "unit-test-fake"

    def __init__(self, *, mismatch=False):
        self.sessions = []
        self.mismatch = mismatch

    def probe(self):
        return {"connected": True, "supports_independent_sessions": True, "supports_dispatch": True,
                "supports_wait": True, "supports_output_retrieval": True}

    def dispatch(self, task, *, engineer):
        self.sessions.append(engineer)
        return {"session_id": f"ses-test-{len(self.sessions)}", "engineer": engineer}

    def wait(self, session_id, *, timeout_seconds=90):
        return {"completed": True}

    def get_output(self, session_id):
        engineer = self.sessions[int(session_id.rsplit("-", 1)[1]) - 1]
        return {
            "engineer_name": "Wrong Engineer" if self.mismatch else engineer,
            "status": "PASS",
            "domain_understood": True,
            "summary": "unit fixture",
            "evidence": "unit-test fixture only",
        }


def _engineers(root: Path, names):
    for name in names:
        folder = root / name
        folder.mkdir(parents=True)
        (folder / "ENGINEER.md").write_text(f"# {name}", encoding="utf-8")
        (folder / "CAPABILITY_PROFILE.json").write_text('{"profile_id": "x"}', encoding="utf-8")


class EngineerDispatchTests(unittest.TestCase):
    def test_task_includes_charter_profile_and_context_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Backend Engineer"])
            context = Path(tmp) / "context.md"
            context.write_text("framework evidence", encoding="utf-8")
            task = build_engineer_task(root, "Backend Engineer", {
                "title": "Review",
                "instructions": "Inspect.",
                "context_files": [str(context)],
            })
        self.assertEqual(task["engineer"], "Backend Engineer")
        self.assertIn("# Backend Engineer", task["charter_content"])
        self.assertIn("framework evidence", task["context"])
        self.assertEqual(task["kind"], "engineer_development_task")

    def test_dispatch_uses_one_distinct_session_per_engineer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            names = ["Architecture Engineer", "QA Automation Engineer"]
            _engineers(root, names)
            result = dispatch_task(root, {"title": "Audit", "instructions": "Check."},
                                   engineers=names, adapter=FakeAdapter())
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["passed"], 2)
        session_ids = [item["session_id"] for item in result["results"]]
        self.assertEqual(len(set(session_ids)), 2)

    def test_identity_mismatch_is_not_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Security Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Security Engineer"],
                                   adapter=FakeAdapter(mismatch=True))
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["results"][0]["status"], "FAIL")

    def test_missing_context_file_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Data Engineer"])
            with self.assertRaises(FileNotFoundError):
                build_engineer_task(root, "Data Engineer", {"context_files": ["missing.md"]})

    def test_no_selected_engineers_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = dispatch_task(Path(tmp), {"title": "Empty"}, engineers=[], adapter=FakeAdapter())
        self.assertEqual(result["status"], "BLOCKED")

    def test_missing_domain_understanding_is_not_pass(self):
        class ShallowAdapter(FakeAdapter):
            def get_output(self, session_id):
                output = super().get_output(session_id)
                output.pop("domain_understood", None)
                return output

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Data Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Data Engineer"],
                                   adapter=ShallowAdapter())
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["results"][0]["status"], "FAIL")

    def test_simulated_dispatch_is_rejected(self):
        class SimulatedAdapter(FakeAdapter):
            def dispatch(self, task, *, engineer):
                return {"session_id": "ses-simulated", "simulated": True}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Security Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Security Engineer"],
                                   adapter=SimulatedAdapter())
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["results"][0]["status"], "BLOCKED")

    def test_missing_host_adapter_is_blocked(self):
        class LoaderResult:
            adapter = None
            reason = "no verified adapter"

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            engineer_dispatch, "load_adapter", return_value=LoaderResult()
        ):
            result = dispatch_task(Path(tmp), {"title": "Audit"}, engineers=["Architecture Engineer"])
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("no verified adapter", result["reason"])

    def test_adapter_dispatch_exception_is_blocked_not_crashed(self):
        class RaisingAdapter(FakeAdapter):
            def dispatch(self, task, *, engineer):
                raise RuntimeError("provider rejected the run")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Security Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Security Engineer"],
                                   adapter=RaisingAdapter())
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["results"][0]["status"], "BLOCKED")
        self.assertIn("provider rejected", result["results"][0]["reason"])

    def test_adapter_wait_failure_is_blocked(self):
        class WaitFailAdapter(FakeAdapter):
            def wait(self, session_id, *, timeout_seconds=90):
                return {"completed": False, "reason": "session outcome: failed"}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Security Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Security Engineer"],
                                   adapter=WaitFailAdapter())
        self.assertEqual(result["results"][0]["status"], "BLOCKED")

    def test_missing_provider_session_id_is_blocked(self):
        class EmptyIdAdapter(FakeAdapter):
            def dispatch(self, task, *, engineer):
                return {"engineer": engineer}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _engineers(root, ["Security Engineer"])
            result = dispatch_task(root, {"title": "Audit"}, engineers=["Security Engineer"],
                                   adapter=EmptyIdAdapter())
        self.assertEqual(result["results"][0]["status"], "BLOCKED")
        self.assertIn("no provider session id", result["results"][0]["reason"].casefold())


if __name__ == "__main__":
    unittest.main()
