from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skill" / "revise-ieee-method-paper" / "scripts" / "audit_latex.py"
FIXTURE = ROOT / "tests" / "fixtures" / "clean" / "main.tex"


def load_module():
    spec = importlib.util.spec_from_file_location("audit_latex", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


audit_latex = load_module()


class AuditLatexTests(unittest.TestCase):
    def test_clean_multifile_fixture(self):
        issues, files = audit_latex.audit(FIXTURE, [])
        self.assertFalse([item for item in issues if item["severity"] == "error"])
        self.assertEqual(2, len(files))

    def test_common_diagnostics(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            main = Path(temp_dir) / "main.tex"
            main.write_text(
                r"""\documentclass{IEEEtran}
\usepackage{caption}
\usepackage{algpseudocode}
\section{Repeated}\label{dup}
\section{Repeated}\label{dup}
See \ref{missing} and \cite{unknown}.
\includegraphics{missing-figure}
\bibliography{missing}
\begin{algorithmic}\STATE x\end{algorithmic}
""",
                encoding="utf-8",
            )
            issues, _ = audit_latex.audit(main, [])
            codes = {item["code"] for item in issues}
            self.assertTrue(
                {
                    "duplicate-label",
                    "undefined-reference",
                    "duplicate-section-title",
                    "missing-graphic",
                    "missing-bibliography",
                    "ieeetran-caption-package",
                    "algpseudocode-command-case",
                }.issubset(codes)
            )

    def test_json_cli_and_exit_status(self):
        completed = subprocess.run(
            [sys.executable, str(SCRIPT), str(FIXTURE), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertIn("files", payload)
        self.assertIn("issues", payload)

    def test_compile_paths_are_mocked(self):
        with mock.patch.object(audit_latex.shutil, "which", return_value=None):
            self.assertEqual("latexmk-missing", audit_latex.run_compile(FIXTURE)["code"])
        process = subprocess.CompletedProcess([], 0, stdout="ok", stderr="")
        with mock.patch.object(audit_latex.shutil, "which", return_value="latexmk"), mock.patch.object(
            audit_latex.subprocess, "run", return_value=process
        ):
            self.assertEqual("compile-success", audit_latex.run_compile(FIXTURE)["code"])


if __name__ == "__main__":
    unittest.main()
