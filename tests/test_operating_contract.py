import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CourseOperatingContractTests(unittest.TestCase):
    def test_playbook_requires_evidence_and_independent_closure(self):
        text = (ROOT / "docs/OPERATING_PLAYBOOK.md").read_text(encoding="utf-8").casefold()
        for term in ("one accountable owner", "rights status", "independent reviewer", "not tested", "rejected"):
            self.assertIn(term, text)

    def test_readme_keeps_no_publish_and_no_unsupported_claims(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8").casefold()
        for term in ("no publishing", "do not claim", "explicit founder approval"):
            self.assertIn(term, text)


if __name__ == "__main__":
    unittest.main()
