import unittest

from Coordination.coordinator import Coordinator, DOMAIN_ENGINEERS, QA_ENGINEERS


def assessments():
    rows = []
    for name in DOMAIN_ENGINEERS:
        rows.append({
            "engineer": name,
            "status": "NO CHANGE REQUIRED",
            "rationale": "No domain change is needed for this test task.",
            "evidence": f"assessment:{name}",
        })
    return rows


class CoordinatorPlannerTests(unittest.TestCase):
    def test_requires_all_23_domain_assessments(self):
        with self.assertRaisesRegex(ValueError, "Missing mandatory"):
            Coordinator().validate_assessments(assessments()[:-1])

    def test_rejects_qa_roles_in_domain_assessment_pass(self):
        rows = assessments() + [{
            "engineer": QA_ENGINEERS[0], "status": "NO CHANGE REQUIRED",
            "rationale": "QA is a later phase.", "evidence": "qa-later",
        }]
        with self.assertRaisesRegex(ValueError, "Unexpected Domain Engineer"):
            Coordinator().validate_assessments(rows)

    def test_builds_packages_only_for_work_required(self):
        rows = assessments()
        rows[0].update({
            "status": "WORK REQUIRED",
            "rationale": "Implement the isolated capability.",
            "package_id": "pkg-a",
            "resources": ["src/a.py"],
        })
        packages = Coordinator().build_work_packages(rows)
        self.assertEqual(len(packages), 1)
        self.assertEqual(packages[0]["owner"], DOMAIN_ENGINEERS[0])
        self.assertEqual(packages[0]["status"], "PENDING")

    def test_parallel_batch_respects_limit_dependencies_and_shared_resources(self):
        planner = Coordinator(max_parallel=3)
        packages = [
            {"package_id": "a", "status": "PENDING", "dependencies": [], "resources": ["shared.py"]},
            {"package_id": "b", "status": "PENDING", "dependencies": [], "resources": ["shared.py"]},
            {"package_id": "c", "status": "PENDING", "dependencies": [], "resources": ["other.py"]},
            {"package_id": "d", "status": "PENDING", "dependencies": ["a"], "resources": ["d.py"]},
        ]
        batch = planner.next_execution_batch(packages)
        self.assertEqual([p["package_id"] for p in batch], ["a", "c"])
        after_a = planner.next_execution_batch(packages, completed={"a"})
        self.assertEqual([p["package_id"] for p in after_a], ["b", "c", "d"])

    def test_qa_order_is_automation_then_manual(self):
        self.assertEqual(Coordinator.qa_sequence(), QA_ENGINEERS)


if __name__ == "__main__":
    unittest.main()
