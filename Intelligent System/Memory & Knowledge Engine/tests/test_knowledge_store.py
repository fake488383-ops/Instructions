import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from knowledge_store import remember_fact, search_facts


class KnowledgeStoreTests(unittest.TestCase):
    def test_evidence_backed_fact_persists_and_is_searchable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "knowledge.json"
            saved = remember_fact(path, "architecture", "Qt WebEngine is the rendering layer", "docs/architecture.md")
            self.assertEqual(saved["status"], "PASS")
            result = search_facts(path, "Qt WebEngine rendering")
            self.assertEqual(result["total_matches"], 1)
            self.assertEqual(result["results"][0]["evidence"], "docs/architecture.md")

    def test_secret_like_fact_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = remember_fact(Path(tmp) / "knowledge.json", "integration",
                                   "api_key=do-not-store", "test evidence")
            self.assertEqual(result["status"], "FAIL")

    def test_missing_evidence_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = remember_fact(Path(tmp) / "knowledge.json", "decision", "Use MCP", "")
            self.assertEqual(result["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
