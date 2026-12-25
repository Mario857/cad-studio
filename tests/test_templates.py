"""Scaffolds and instructions must not trip the checks they teach. Run: python -m unittest discover tests"""

import re
import unittest
from pathlib import Path

from cadstudio.probe import FASTENER

REPO = Path(__file__).resolve().parent.parent
TEMPLATES = sorted((REPO / "templates").glob("*.py"))
INSTRUCTIONS = [REPO / "CLAUDE.md", REPO / "README.md", *(REPO / "docs").glob("*.md"), *(REPO / ".claude/skills").glob("*/SKILL.md")]


class TemplateTest(unittest.TestCase):
    def test_fresh_scaffold_has_no_tag_warning(self):
        """Instruction text used to count as one UNVERIFIED dimension in every new model."""
        for path in TEMPLATES:
            doc = path.read_text().split('"""')[1]
            with self.subTest(path.name):
                self.assertNotIn("UNVERIFIED", doc)
                self.assertNotRegex(doc, r"\bMEASURED\b")
                for line in ("Assumptions:", "Loads:", "Risks:", "Accept:"):
                    self.assertIn(line, doc)

    def test_empty_scaffold_does_not_claim_screws(self):
        """A comment that shows the helpers must not make the audit ask for probes."""
        self.assertIsNone(FASTENER.search((REPO / "templates" / "model.py").read_text()))

    def test_claude_md_stays_small(self):
        self.assertLessEqual((REPO / "CLAUDE.md").stat().st_size, 9500)

    def test_instructions_name_existing_files(self):
        """A pointer to a deleted model or file costs an agent several useless calls."""
        pattern = re.compile(r"\b(?:docs|models|scripts|templates|cadlib|cadstudio)/[\w./-]+\w")
        for path in INSTRUCTIONS:
            for ref in pattern.findall(path.read_text()):
                with self.subTest(file=path.name, ref=ref):
                    self.assertTrue((REPO / ref).exists())


if __name__ == "__main__":
    unittest.main()
