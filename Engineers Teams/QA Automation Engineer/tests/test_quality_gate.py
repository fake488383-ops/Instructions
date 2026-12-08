import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import unittest
from test_runner import discover_framework


class QualityGateTests(unittest.TestCase):
    def test_framework_inventory_is_exactly_14(self):
        result = discover_framework()
        self.assertEqual(result["engineer_count"], 14)
        self.assertEqual(result["expected_engineer_count"], 14)
        self.assertEqual(result["missing_charters"], [])
        self.assertEqual(result["missing_profiles"], [])
        self.assertEqual(result["missing_governance_files"], [])


if __name__ == "__main__":
    unittest.main()
