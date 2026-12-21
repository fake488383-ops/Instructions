"""Tests for the Meta-Intelligence root domain and explicit child-domain policy."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from MetaIntelligenceDomain import MetaIntelligenceDomain


class MetaIntelligenceDomainTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "Meta-Intelligence Domain"
        self.root.mkdir()
        self.registry = Path(self.temp.name) / "domain_registry.json"
        self.domain = MetaIntelligenceDomain(self.root, self.registry)

    def tearDown(self):
        self.temp.cleanup()

    def test_initial_state_has_no_child_domains(self):
        result = self.domain.status()
        self.assertEqual(result["architecture"], "Meta-Intelligence Domain")
        self.assertEqual(result["child_domains_created"], 0)
        self.assertEqual(result["child_domains"], [])
        self.assertEqual(result["initial_child_domains"], "NONE_BY_USER_DIRECTION")

    def test_domain_proposal_does_not_create_a_folder(self):
        result = self.domain.propose_child_domain(
            "Meta-Learning Domain",
            "Own learning-related intelligence capabilities.",
            ["User requested that domain folders be deferred until explicitly instructed."],
        )
        self.assertEqual(result["status"], "PROPOSED_REQUIRES_USER_INSTRUCTION")
        self.assertFalse((self.root / "Meta-Learning Domain").exists())

    def test_child_domain_creation_requires_explicit_user_authorization(self):
        with self.assertRaises(PermissionError):
            self.domain.create_child_domain(
                "Meta-Learning Domain", "Learning domain.", "missing-user-authorization"
            )
        self.assertFalse((self.root / "Meta-Learning Domain").exists())

    def test_explicit_authorization_creates_one_child_domain(self):
        result = self.domain.create_child_domain(
            "Meta-Learning Domain", "Learning domain.", "user-instruction-001",
            explicit_user_authorization=True,
        )
        child = self.root / "Meta-Learning Domain"
        self.assertEqual(result["status"], "DOMAIN_CREATED")
        self.assertTrue((child / "Domain.json").is_file())
        self.assertTrue((child / "README.md").is_file())
        self.assertEqual(self.domain.status()["child_domains_created"], 1)

    def test_child_domain_name_cannot_escape_root(self):
        with self.assertRaises(ValueError):
            self.domain.create_child_domain(
                "../Outside", "Invalid path.", "user-instruction-002",
                explicit_user_authorization=True,
            )


if __name__ == "__main__":
    unittest.main()
