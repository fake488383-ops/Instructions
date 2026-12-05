import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import unittest
from test_runner import discover_framework

class QualityGateTests(unittest.TestCase):
    def test_framework_inventory_is_exactly_35(self):
        result = discover_framework()
        self.assertEqual(result["engineer_count"], 35)
        self.assertEqual(result["expected_engineer_count"], 35)
        self.assertEqual(result["missing_charters"], [])
        self.assertTrue(result["governance_present"])

if __name__ == "__main__":
    unittest.main()
