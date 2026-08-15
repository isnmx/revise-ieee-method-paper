from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skill" / "revise-ieee-method-paper" / "scripts" / "extract_structure.py"
FIXTURE = ROOT / "tests" / "fixtures" / "clean" / "main.tex"


def load_module():
    spec = importlib.util.spec_from_file_location("extract_structure", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


extract_structure = load_module()


class ExtractStructureTests(unittest.TestCase):
    def test_recursive_collection_and_counts(self):
        files = extract_structure.collect(FIXTURE)
        self.assertEqual(2, len(files))
        records = [extract_structure.parse_file(path) for path in files]
        totals = {
            key: sum(record["counts"][key] for record in records)
            for key in records[0]["counts"]
        }
        self.assertEqual(1, totals["equations"])
        self.assertEqual(1, totals["algorithms"])
        self.assertGreaterEqual(totals["labels"], 3)

    def test_only_immediate_heading_label_is_structural(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "sample.tex"
            path.write_text(
                "\\section{One}\n\\label{sec:one}\nText.\n"
                "\\subsection{Two}\nText without a blank line.\\label{eq:not-structural}\n",
                encoding="utf-8",
            )
            sections = extract_structure.parse_file(path)["sections"]
            self.assertEqual("sec:one", sections[0]["label"])
            self.assertIsNone(sections[1]["label"])

    def test_cycle_is_suppressed(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            first = root / "first.tex"
            second = root / "second.tex"
            first.write_text("\\input{second}", encoding="utf-8")
            second.write_text("\\input{first}", encoding="utf-8")
            self.assertEqual(2, len(extract_structure.collect(first)))


if __name__ == "__main__":
    unittest.main()
