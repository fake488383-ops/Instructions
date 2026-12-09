"""Tests for the OpenCode background-service adapter; no network is contacted."""
import base64
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

FRAMEWORK_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRAMEWORK_ROOT / 'Engineers Teams'))

from runtime.adapters import service_api_adapter as module
from runtime.adapters.service_api_adapter import ServiceApiAdapter

EXPORT_OK = {
    "info": {"id": "ses-test-1", "outcome": "succeeded"},
    "messages": [
        {"type": "user"},
        {"type": "assistant", "content": [{"type": "text", "text": json.dumps({
            "engineer_name": "Security Engineer",
            "domain_understood": True,
            "status": "PASS",
            "summary": "ok",
            "evidence": "reviewed the adapter",
            "findings": [],
        })}]},
        {"type": "idle", "outcome": "succeeded"},
    ],
}


class FakeService:
    """Records requests and serves canned responses keyed by (method, path)."""

    def __init__(self, responses):
        self.responses = responses
        self.calls = []

    def __call__(self, method, path, body=None, *, timeout=60):
        self.calls.append((method, path, body))
        key = (method, path)
        if key not in self.responses:
            raise module.AdapterError(f"unexpected request {method} {path}")
        value = self.responses[key]
        if isinstance(value, Exception):
            raise value
        return value


def _adapter(tmp: str, **overrides) -> ServiceApiAdapter:
    context = {"engineers_root": tmp}
    adapter = ServiceApiAdapter(context)
    adapter.base_url = "http://127.0.0.1:1"
    adapter.password = "test-password"
    adapter._parent_override = overrides.get("parent")
    for name, value in overrides.items():
        setattr(adapter, name, value)
    return adapter


class ServiceApiAdapterTests(unittest.TestCase):
    def test_auth_header_uses_basic_opencode_password(self):
        adapter = ServiceApiAdapter({})
        adapter.password = "secret"
        header = adapter._auth_header()
        expected = base64.b64encode(b"opencode:secret").decode()
        self.assertEqual(header["Authorization"], f"Basic {expected}")
        self.assertNotIn("secret", header["Content-Type"])

    def test_probe_reports_capabilities_when_service_answers(self):
        adapter = ServiceApiAdapter({})
        adapter.base_url = "http://127.0.0.1:1"
        adapter.password = "p"
        adapter._request = FakeService({
            ("GET", "/openapi.json"): {"openapi": "3.0.0"},
            ("GET", "/api/session/active"): {"data": {"ses-parent": {"type": "running"}}},
        })
        with mock.patch.dict(module.os.environ, {"OPENCODE_SESSION_ID": ""}, clear=False):
            probe = adapter.probe()
        self.assertTrue(probe["connected"])
        self.assertTrue(probe["supports_independent_sessions"])
        self.assertTrue(probe["supports_dispatch"])
        self.assertEqual(probe["parent_session_id"], "ses-parent")

    def test_probe_reports_disconnected_without_service(self):
        adapter = ServiceApiAdapter({})
        adapter.base_url = "http://127.0.0.1:1"
        adapter.password = "p"
        adapter._request = FakeService({})
        probe = adapter.probe()
        self.assertFalse(probe["connected"])
        self.assertFalse(probe["supports_dispatch"])
        self.assertIn("unexpected request", probe["reason"])

    def test_dispatch_creates_child_session_with_task_title(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(
            module.os.environ, {"OPENCODE_SESSION_ID": "ses-parent"}, clear=False
        ):
            adapter = _adapter(tmp, password="p")
            service = FakeService({
                ("POST", "/api/session"): {"data": {"id": "ses-child"}},
                ("POST", "/api/session/ses-child/prompt"): {"data": {"id": "msg-1"}},
            })
            adapter._request = service
            result = adapter.dispatch(
                {"kind": "engineer_development_task", "engineer": "Security Engineer",
                 "title": "Retest", "instructions": "Review."},
                engineer="Security Engineer",
            )
        self.assertEqual(result["session_id"], "ses-child")
        self.assertFalse(result["simulated"])
        self.assertEqual(service.calls[0][2]["parentID"], "ses-parent")
        self.assertEqual(service.calls[0][2]["title"], "Engineer task: Security Engineer")
        self.assertIn("Engineer task: Retest", service.calls[1][2]["text"])

    def test_terminal_success_marks_channel_healthy(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = _adapter(tmp, password="p")
            adapter._request = FakeService({
                ("POST", "/api/experimental/session/ses-child/wait"): {},
                ("GET", "/api/experimental/session/ses-child/export"): {"data": {
                    "info": {"id": "ses-child", "outcome": "succeeded"},
                    "messages": [{"type": "idle", "outcome": "succeeded"}],
                }},
            })
            adapter._sessions["ses-child"] = {"engineer": "Security Engineer", "model": adapter.model}
            waited = adapter.wait("ses-child", timeout_seconds=5)
            quota = json.loads((Path(tmp) / ".runtime" / "quota_state.json").read_text())
        self.assertTrue(waited["completed"])
        self.assertFalse(quota["blocked"])
        self.assertEqual(quota["channel"], "service_api")

    def test_dispatch_refuses_while_quota_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Path(tmp) / ".runtime"
            runtime.mkdir(parents=True)
            (runtime / "quota_state.json").write_text(json.dumps({
                "channel": "service_api", "blocked": True,
                "retry_at_epoch_ms": 9_999_999_999_999,
            }), encoding="utf-8")
            adapter = _adapter(tmp)
            adapter._request = FakeService({})
            with self.assertRaises(module.AdapterError) as ctx:
                adapter.dispatch({"engineer": "Security Engineer"}, engineer="Security Engineer")
        self.assertTrue(ctx.exception.retryable)
        self.assertEqual(adapter._request.calls, [])

    def test_dispatch_ignores_other_channel_quota_block(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(
            module.os.environ, {"OPENCODE_SESSION_ID": "ses-parent"}, clear=False
        ):
            runtime = Path(tmp) / ".runtime"
            runtime.mkdir(parents=True)
            (runtime / "quota_state.json").write_text(json.dumps({
                "channel": "cli", "blocked": True, "retry_at_epoch_ms": 9_999_999_999_999,
            }), encoding="utf-8")
            adapter = _adapter(tmp, password="p")
            adapter._request = FakeService({
                ("POST", "/api/session"): {"data": {"id": "ses-child"}},
                ("POST", "/api/session/ses-child/prompt"): {"data": {}},
            })
            result = adapter.dispatch({"engineer": "Security Engineer"}, engineer="Security Engineer")
        self.assertEqual(result["session_id"], "ses-child")
        self.assertTrue(adapter.quota_blocked()["blocked"] is False)

    def test_wait_completes_only_on_terminal_outcome(self):
        adapter = ServiceApiAdapter({})
        adapter._request = FakeService({
            ("POST", "/api/experimental/session/ses-test-1/wait"): {},
            ("GET", "/api/experimental/session/ses-test-1/export"): {"data": EXPORT_OK},
        })
        waited = adapter.wait("ses-test-1", timeout_seconds=5)
        self.assertTrue(waited["completed"])
        self.assertEqual(waited["outcome"], "succeeded")

    def test_wait_reports_failed_outcome(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = ServiceApiAdapter({"engineers_root": tmp})
            failed = {
                "info": {"id": "ses-f", "outcome": "failed"},
                "messages": [{"type": "idle", "outcome": "failed",
                              "error": {"type": "provider.free-limit", "status": 429,
                                        "message": "limit", "retryAfterMs": 1000}}],
            }
            adapter._request = FakeService({
                ("POST", "/api/experimental/session/ses-f/wait"): {},
                ("GET", "/api/experimental/session/ses-f/export"): {"data": failed},
            })
            waited = adapter.wait("ses-f", timeout_seconds=5)
        self.assertFalse(waited["completed"])
        self.assertEqual(waited["outcome"], "failed")

    def test_get_output_validates_identity_and_status(self):
        adapter = ServiceApiAdapter({})
        adapter._request = FakeService({
            ("GET", "/api/experimental/session/ses-test-1/export"): {"data": EXPORT_OK},
        })
        adapter._sessions["ses-test-1"] = {"engineer": "Security Engineer"}
        output = adapter.get_output("ses-test-1")
        self.assertEqual(output["status"], "PASS")
        self.assertEqual(output["engineer_name"], "Security Engineer")

        adapter._sessions["ses-test-1"] = {"engineer": "Architecture Engineer"}
        output = adapter.get_output("ses-test-1")
        self.assertEqual(output["status"], "FAIL")
        self.assertIn("identity mismatch", output["evidence"].casefold())

    def test_get_output_normalises_invalid_status_and_findings(self):
        adapter = ServiceApiAdapter({})
        bad = {"info": {"id": "ses-bad", "outcome": "succeeded"}, "messages": [
            {"type": "assistant", "content": [{"type": "text", "text": json.dumps({
                "engineer_name": "Security Engineer", "status": "MAYBE",
                "evidence": "x", "findings": "not-a-list",
            })}]},
        ]}
        adapter._request = FakeService({
            ("GET", "/api/experimental/session/ses-bad/export"): {"data": bad},
        })
        adapter._sessions["ses-bad"] = {"engineer": "Security Engineer"}
        output = adapter.get_output("ses-bad")
        self.assertEqual(output["status"], "FAIL")
        self.assertEqual(output["findings"], [])

    def test_provider_rate_limit_retries_on_unused_compatible_model(self):
        failed = {
            "info": {"id": "ses-1", "outcome": "failed"},
            "messages": [{"type": "idle", "outcome": "failed",
                          "error": {"type": "provider.free-limit", "status": 429,
                                    "message": "Free usage limit reached", "retryAfterMs": 1000}}],
        }
        succeeded = {"info": {"id": "ses-2", "outcome": "succeeded"},
                     "messages": [{"type": "idle", "outcome": "succeeded"}]}
        adapter = ServiceApiAdapter({})
        adapter._request = FakeService({
            ("POST", "/api/experimental/session/ses-1/wait"): {},
            ("POST", "/api/experimental/session/ses-2/wait"): {},
            ("GET", "/api/experimental/session/ses-1/export"): {"data": failed},
            ("GET", "/api/experimental/session/ses-2/export"): {"data": succeeded},
            ("POST", "/api/session"): {"data": {"id": "ses-2"}},
            ("POST", "/api/session/ses-2/prompt"): {},
        })
        adapter._sessions["ses-1"] = {
            "engineer": "Security Engineer", "title": "Engineer task: Security Engineer",
            "prompt_text": "real task", "model": "opencode/big-pickle",
            "tried_models": ["opencode/big-pickle"], "parent": "ses-parent",
        }
        adapter._fallback_models = lambda tried: ["opencode/nemotron-3.5-lightning-free"]
        waited = adapter.wait("ses-1", timeout_seconds=30)
        self.assertTrue(waited["completed"])
        self.assertEqual(waited["session_id"], "ses-2")
        create_call = next(call for call in adapter._request.calls
                           if call[0] == "POST" and call[1] == "/api/session")
        self.assertEqual(create_call[2]["model"]["id"], "nemotron-3.5-lightning-free")
        prompt_call = next(call for call in adapter._request.calls
                           if call[0] == "POST" and call[1] == "/api/session/ses-2/prompt")
        self.assertEqual(prompt_call[2]["text"], "real task")

    def test_get_output_rejects_foreign_export(self):
        adapter = ServiceApiAdapter({})
        foreign = json.loads(json.dumps(EXPORT_OK))
        foreign["info"]["id"] = "ses-other"
        adapter._request = FakeService({
            ("GET", "/api/experimental/session/ses-test-1/export"): {"data": foreign},
        })
        with self.assertRaises(module.AdapterError):
            adapter.get_output("ses-test-1")


if __name__ == "__main__":
    unittest.main()
