import sys, tempfile, unittest, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.estate_architecture_mapper import classify_tool, count_test_defs, scan, render_markdown


class MapperTests(unittest.TestCase):
    def test_classify_and_test_counter(self):
        self.assertEqual(classify_tool("os_kernel_sim"), "kernel")
        self.assertEqual(classify_tool("mesh_network"), "networking_and_distributed_computing")
        self.assertEqual(classify_tool("ai_model_registry"), "aetherius_one_ai_intelligence")
        self.assertEqual(classify_tool("something_new"), "system_services")
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "t.py"
            p.write_text("def test_a():\n    pass\n\nclass X:\n    def test_b(self):\n        pass\n")
            self.assertEqual(count_test_defs(p), 2)
            self.assertEqual(count_test_defs(Path(td) / "missing.py"), 0)

    def test_scan_synthetic_estate_and_honest_uncovered(self):
        with tempfile.TemporaryDirectory() as td:
            r = Path(td)
            (r / "apps" / "aetherius-demo").mkdir(parents=True)
            (r / "apps" / "aetherius-demo" / "package.json").write_text('{"name":"@aetherius/demo"}')
            (r / "apps" / "aetherius-demo" / "tests").mkdir()
            (r / "apps" / "aetherius-demo" / "tests" / "x.test.ts").write_text('test("a", () => {});\n')
            (r / "tools").mkdir(); (r / "tools" / "os_kernel_sim.py").write_text("")
            (r / "tests").mkdir(); (r / "tests" / "test_os_kernel_sim.py").write_text("def test_x():\n    pass\n")
            data = scan(r)
            self.assertEqual(data["totals"]["apps"], 1)
            self.assertEqual(data["totals"]["tools"], 1)
            self.assertEqual(data["layers"]["kernel"]["test_cases"], 1)
            self.assertEqual(data["scope"], "STRUCTURAL_MAPPING_ONLY_NOT_FEATURE_COMPLETION")
            self.assertEqual(len(data["layers"]), 17)
            self.assertGreater(len(data["uncovered_layers"]), 0)
            md = render_markdown(data)
            self.assertIn("not completed capabilities", md)
            self.assertIn("not", md.lower())

    def test_scan_empty_root_is_safe(self):
        with tempfile.TemporaryDirectory() as td:
            data = scan(Path(td))
            self.assertEqual(data["totals"]["apps"], 0)
            self.assertEqual(len(data["uncovered_layers"]), 17)
            self.assertIn("STRUCTURAL_MAPPING_ONLY", data["scope"])


if __name__ == "__main__":
    unittest.main()
