"""Guard: the Libre Science rules live on the wiki, not in repo fragments.

The shared style fragments are live-fetch pointers to the canonical
`LibreScience/editorial/live-rules` fragment, which carries the two LLM-context
URLs (``?action=raw&templates=expand``); no rule text is duplicated in the
repo. The reviewer hard-stops when the rubric fetch fails.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUND = ROOT / "src" / "fundamentals"
DIST_SYSTEM = ROOT / "dist" / "system-prompt"

RUBRIC_URL = (
    "https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric"
    "?action=raw&templates=expand"
)
STYLE_URL = (
    "https://librescience.org/wiki/Help:Contributing/styleGuide"
    "?action=raw&templates=expand"
)

LIVE_RULES = FUND / "LibreScience" / "editorial" / "live-rules.md"
LIVE_RULES_INCLUDE = "{{include:LibreScience/editorial/live-rules}}"

POINTER_FRAGMENTS = [
    FUND / "wikitext" / "wikitext-conventions.md",
    FUND / "LibreScience" / "writing" / "librescience-style-convention.md",
    FUND / "LibreScience" / "writing" / "writing-style-guide.md",
]


class LiveStyleRules(unittest.TestCase):
    def test_live_rules_carry_the_live_urls(self) -> None:
        text = LIVE_RULES.read_text(encoding="utf-8")
        self.assertIn(RUBRIC_URL, text, "live-rules: rubric URL missing")
        self.assertIn(STYLE_URL, text, "live-rules: style guide URL missing")
        for path in POINTER_FRAGMENTS:
            pointer = path.read_text(encoding="utf-8")
            self.assertIn(LIVE_RULES_INCLUDE, pointer, f"{path}: live-rules include missing")
            self.assertNotIn(RUBRIC_URL, pointer, f"{path}: duplicated rubric URL")

    def test_pointer_fragments_do_not_duplicate_rule_text(self) -> None:
        banned = ("[[Category:", "Oxford comma", "<syntaxhighlight", "scientific notation")
        paths = [LIVE_RULES, *POINTER_FRAGMENTS]
        for path in paths:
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
            FUND / "system-prompt-mega-fragments" / "veramiko-reviewer.md"
        ).read_text(encoding="utf-8")
        self.assertIn("{{include:LibreScience/review/content-criteria}}", reviewer)
        self.assertIn("{{include:LibreScience/review/content-scope}}", reviewer)
        scope = (FUND / "LibreScience" / "review" / "content-scope.md").read_text(encoding="utf-8")
        # The reviewer reviews content, not code repositories/checkouts.
        self.assertIn("RonzzIT:Deployment/*", scope)
        built = DIST_SYSTEM / "veramiko-reviewer.prompt.md"
        self.assertTrue(built.is_file(), f"missing built reviewer prompt: {built}")
        built_text = built.read_text(encoding="utf-8")
        self.assertIn("HARD STOP: rubric fetch failed", built_text)
        self.assertIn("Help:Contributing/styleGuide/reviewRubric", built_text)
        self.assertIn("RonzzIT:Deployment/*", built_text)

    def test_review_protocol_cites_rubric_criterion_ids(self) -> None:
        finding = (FUND / "LibreScience" / "review" / "finding-format.md").read_text(encoding="utf-8")
        self.assertIn("**criterion**", finding)
        self.assertIn("P1", finding)
        self.assertIn("M1", finding)
        protocol = (FUND / "LibreScience" / "review" / "review-protocol.md").read_text(encoding="utf-8")
        self.assertIn("{{include:LibreScience/review/finding-format}}", protocol)

    def test_cowriter_fetches_the_rubric(self) -> None:
        text = (
            FUND / "system-prompt-mega-fragments" / "ronzzwikicowriter.md"
        ).read_text(encoding="utf-8")
        self.assertIn("{{include:LibreScience/editorial/live-rules}}", text)
        self.assertNotIn("prose-contract", text)
        built = DIST_SYSTEM / "ronzzwikicowriter.prompt.md"
        self.assertTrue(built.is_file(), f"missing built cowriter prompt: {built}")
        built_text = built.read_text(encoding="utf-8")
        self.assertIn("Help:Contributing/styleGuide/reviewRubric", built_text)


if __name__ == "__main__":
    unittest.main()
