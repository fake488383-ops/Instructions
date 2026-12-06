import sys,tempfile,unittest
from pathlib import Path
ENGINEERS_ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ENGINEERS_ROOT))
from project_technology_detector import detect_project

class TechnologyDetectorTests(unittest.TestCase):
    def test_detects_python_and_node_markers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"pyproject.toml").write_text("[project]\nname='demo'\n",encoding="utf-8")
            (root/"package.json").write_text('{"name":"demo"}',encoding="utf-8")
            (root/"main.py").write_text("print('ok')\n",encoding="utf-8")
            result=detect_project(root)
            names={item["name"] for item in result["detected_technologies"]}
            self.assertIn("Python",names)
            self.assertIn("JavaScript/TypeScript",names)
            self.assertEqual(result["language_file_counts"]["Python"],1)

    def test_ignores_generated_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"node_modules").mkdir()
            (root/"node_modules"/"hidden.py").write_text("x=1",encoding="utf-8")
            (root/"app.py").write_text("x=1",encoding="utf-8")
            self.assertEqual(detect_project(root)["language_file_counts"]["Python"],1)

if __name__=="__main__":
    unittest.main()
