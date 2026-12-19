"""Regression tests for workflow evidence, concurrency and recovery primitives."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RUNTIME_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RUNTIME_ROOT))
from Experience_Store import record_lesson, validate_store
from Workflow_Integrity import (
    TaskJournal,
    atomic_write_json,
    validate_dispatch_attestation,
    validate_package_lock,
    validate_preflight_evidence,
)


class WorkflowIntegrityTests(unittest.TestCase):
    def test_empty_preflight_cannot_be_ready(self):
        valid, errors = validate_preflight_evidence(
            status="READY", capabilities={}, permission_scopes={},
            domain_permissions={}, host_tools={},
        )
        self.assertFalse(valid)
        self.assertTrue(errors)

    def test_preflight_must_match_task_manifest(self):
        valid, errors = validate_preflight_evidence(
            status="READY",
            capabilities={"python": "AVAILABLE"},
            permission_scopes={"workspace.read": "AVAILABLE"},
            domain_permissions={"backend.api": "AVAILABLE"},
            host_tools={"python": "AVAILABLE"},
            expected={
                "capabilities": ["python", "database"],
                "permission_scopes": ["workspace.read"],
                "domain_permissions": ["backend.api"],
                "host_tools": ["python"],
            },
        )
        self.assertFalse(valid)
        self.assertTrue(any("manifest" in error for error in errors))

    def test_caller_supplied_worker_ids_are_not_attestation(self):
        receipt = {"worker_id": "fake-worker", "execution_id": "fake-exec"}
        valid, reason = validate_dispatch_attestation(receipt)
        self.assertFalse(valid)
        self.assertIn("trusted", reason.lower())

    def test_attestation_requires_trusted_verifier(self):
        receipt = {"provider": "test", "signature": "signed"}
        self.assertTrue(validate_dispatch_attestation(receipt, lambda _: True)[0])
        self.assertFalse(validate_dispatch_attestation(receipt, lambda _: False)[0])

    def test_package_requires_exact_version_and_sha256(self):
        self.assertTrue(validate_package_lock({
            "name": "pytest", "version": "8.3.4",
            "sha256": "a" * 64, "index_url": "https://pypi.org/simple",
        }) == [])
        self.assertTrue(validate_package_lock({
            "name": "pytest", "version": "latest",
            "sha256": "", "index_url": "http://example.invalid",
        }))

    def test_task_journal_is_idempotent_and_enforces_transitions(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = TaskJournal(Path(directory) / "task.events.jsonl")
            first = journal.append(
                task_id="task-1", state="RECEIVED", summary="Task received",
                evidence_ref="evidence:1", idempotency_key="checkpoint-1",
            )
            duplicate = journal.append(
                task_id="task-1", state="RECEIVED", summary="Task received",
                evidence_ref="evidence:1", idempotency_key="checkpoint-1",
            )
            self.assertEqual(first["status"], "RECORDED")
            self.assertEqual(duplicate["status"], "DUPLICATE")
            with self.assertRaises(ValueError):
                journal.append(
                    task_id="task-1", state="COMPLETED", summary="Skip gates",
                    evidence_ref="evidence:2", idempotency_key="checkpoint-2",
                )

    def test_experience_store_concurrent_writes_do_not_lose_lessons(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Path(directory) / "lessons.json"
            def write(index):
                return record_lesson(
                    task_id=f"task-{index}", engineer="Backend Engineer",
                    domain="Backend", lesson=f"lesson-{index}",
                    evidence_ref=f"evidence:{index}", store_path=store,
                )
            with ThreadPoolExecutor(max_workers=8) as pool:
                list(pool.map(write, range(32)))
            self.assertEqual(validate_store(store)["lesson_count"], 32)

    def test_task_journal_serializes_concurrent_checkpoint_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = TaskJournal(Path(directory) / "shared.events.jsonl")
            def write(index):
                return journal.append(
                    task_id=f"task-{index}", state="RECEIVED",
                    summary="Task accepted", evidence_ref=f"evidence:{index}",
                    idempotency_key=f"initial-{index}",
                )
            with ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(write, range(24)))
            self.assertTrue(all(result["status"] == "RECORDED" for result in results))
            all_events = [
                json.loads(line)
                for line in journal.path.read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(len(all_events), 24)

    def test_atomic_json_writes_never_leave_partial_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            def write(index):
                atomic_write_json(path, {"writer": index, "payload": "x" * 1000})
            with ThreadPoolExecutor(max_workers=8) as pool:
                list(pool.map(write, range(40)))
            result = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn(result["writer"], range(40))
            self.assertEqual(len(result["payload"]), 1000)


if __name__ == "__main__":
    unittest.main()
