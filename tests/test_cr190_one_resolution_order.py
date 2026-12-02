"""CR-190: one name-resolution order, stated once.

    python3 -m unittest discover -s tests

The order lives in contact-meta-schema.md; /ops and /transcript point at it and do not restate it.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = (ROOT / "skills/ops-config/contact-meta-schema.md").read_text(encoding="utf-8")
ORDER = ["file name", "people[]", "aliases_within", "_meta.yaml", "team[]", "Folder name"]


def algorithm():
    start = SCHEMA.index("## Resolution Algorithm")
    return SCHEMA[start:SCHEMA.index("**Matching logic:**", start)]


class TestOneOrder(unittest.TestCase):
    def test_schema_states_the_six_steps_in_order(self):
        steps = re.findall(r"^\d\. (.*)$", algorithm(), re.M)
        self.assertEqual(len(steps), 6)
        for step, word in zip(steps, ORDER):
            self.assertIn(word, step)

    def test_skills_reference_the_schema(self):
        for skill in ("ops", "transcript"):
            text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("contact-meta-schema.md#resolution-algorithm", text, skill)
            self.assertNotIn("Match against config `team[]` (name, aliases)", text, skill)


if __name__ == "__main__":
    unittest.main()
