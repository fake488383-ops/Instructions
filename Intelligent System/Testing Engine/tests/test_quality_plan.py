import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quality_plan import build_quality_plan


class QualityPlanTests(unittest.TestCase):
    def test_build_and_runtime_gates_are_conditional(self):
        plan = build_quality_plan(requires_build=True, requires_runtime=True)
        ids = {gate["id"] for gate in plan["gates"]}
        self.assertTrue({"tests", "manual_qa", "automated_qa", "acceptance", "build", "runtime"} <= ids)

    def test_default_plan_has_baseline_qa(self):
        ids = {gate["id"] for gate in build_quality_plan()["gates"]}
        self.assertTrue({"tests", "manual_qa", "automated_qa", "acceptance"} <= ids)


if __name__ == "__main__":
    unittest.main()
