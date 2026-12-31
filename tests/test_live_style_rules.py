"""Guard: the Libre Science rules live on the wiki, not in repo fragments.

The shared style fragments are live-fetch pointers to the two LLM-context
URLs (``?action=raw&templates=expand``); no rule text is duplicated in the
repo. The reviewer hard-stops when the rubric fetch fails.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUND = ROOT / "src" / "fundamentals"

RUBRIC_URL = (
    "https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric"
    "?action=raw&templates=expand"
)
STYLE_URL = (
    "https://librescience.org/wiki/Help:Contributing/styleGuide"
    "?action=raw&templates=expand"
)

POINTER_FRAGMENTS = [
    FUND / "wikitext" / "wikitext-conventions.md",
    FUND / "LibreScience" / "writing" / "librescience-style-convention.md",
    FUND / "LibreScience" / "writing" / "writing-style-guide.md",
]


class LiveStyleRules(unittest.TestCase):
    def test_pointer_fragments_carry_the_live_urls(self) -> None:
        for path in POINTER_FRAGMENTS:
            text = path.read_text(encoding="utf-8")
            self.assertIn(RUBRIC_URL, text, f"{path}: rubric URL missing")
            self.assertIn(STYLE_URL, text, f"{path}: style guide URL missing")

    def test_pointer_fragments_do_not_duplicate_rule_text(self) -> None:
        banned = ("[[Category:", "Oxford comma", "<syntaxhighlight", "scientific notation")
        for path in POINTER_FRAGMENTS:
            text = path.read_text(encoding="utf-8")
            for needle in banned:
                self.assertNotIn(needle, text, f"{path}: rule text duplicated ({needle})")

    def test_prose_contract_retired(self) -> None:
        self.assertFalse((FUND / "LibreScience" / "writing" / "prose-contract.md").exists())

    def test_reviewer_hard_stops_without_the_rubric(self) -> None:
        text = (FUND / "LibreScience" / "review" / "content-criteria.md").read_text(encoding="utf-8")
        self.assertIn("Help:Contributing/styleGuide/reviewRubric", text)
        self.assertIn("HARD STOP: rubric fetch failed", text)
        for section in ("Prose", "Organisation", "Sourcing and accuracy", "Mathematics"):
            self.assertIn(section, text)
        reviewer = (
            FUND / "system-prompt-mega-fragments" / "ronzzwikireviewer.md"
        ).read_text(encoding="utf-8")
        self.assertIn("HARD STOP: rubric fetch failed", reviewer)
        self.assertIn("Help:Contributing/styleGuide/reviewRubric", reviewer)
        # The reviewer reviews wiki content, not code repositories/checkouts.
        self.assertIn("RonzzIT:Deployment/*", reviewer)

    def test_review_protocol_cites_rubric_criterion_ids(self) -> None:
        text = (FUND / "LibreScience" / "review" / "review-protocol.md").read_text(encoding="utf-8")
        self.assertIn("**criterion**", text)
        self.assertIn("P1", text)
        self.assertIn("M1", text)

    def test_cowriter_fetches_the_rubric(self) -> None:
        text = (
            FUND / "system-prompt-mega-fragments" / "ronzzwikicowriter.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Help:Contributing/styleGuide/reviewRubric", text)
        self.assertNotIn("prose-contract", text)


if __name__ == "__main__":
    unittest.main()
