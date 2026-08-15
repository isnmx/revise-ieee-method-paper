from __future__ import annotations

import importlib.util
import re
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill" / "revise-ieee-method-paper"
INSTALLER = ROOT / "tools" / "install.py"


def load_installer():
    spec = importlib.util.spec_from_file_location("skill_installer", INSTALLER)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class SkillPackageTests(unittest.TestCase):
    def test_required_metadata_and_links(self):
        skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill_text, r"(?m)^name:\s*revise-ieee-method-paper\s*$")
        self.assertRegex(skill_text, r"(?m)^description:\s*.+$")
        for target in re.findall(r"\[[^\]]+\]\((references/[^)]+)\)", skill_text):
            self.assertTrue((SKILL / target).is_file(), target)

        metadata = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$revise-ieee-method-paper", metadata)

    def test_installer_copies_only_skill_package(self):
        installer = load_installer()
        with tempfile.TemporaryDirectory() as temp_dir:
            target = installer.install(Path(temp_dir))
            self.assertTrue((target / "SKILL.md").is_file())
            self.assertFalse((target / "README.md").exists())


if __name__ == "__main__":
    unittest.main()
