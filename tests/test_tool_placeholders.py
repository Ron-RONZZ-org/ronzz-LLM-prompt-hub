"""Guard: tool references in prompt sources expand per client.

Shared prompt sources name MCP tools via ``{{tool:<server>:<raw-tool>}}``.
The build expands them to the Open WebUI prefixed name (``<server>_<tool>``)
and to the opencode Code Mode path (``tools["<server>"]["<tool>"]``).

Run after ``python3 build-prompts.py``.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SRC = ROOT / "src"

FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)
PREFIXED_TOOL_RE = re.compile(
    r"\b(?:mediawiki-mcp|svg-mcp|pdf-figures|paper-search-scihub|uml-mcp|playwright)"
    r"_[A-Za-z0-9_-]+"
)


class ToolPlaceholders(unittest.TestCase):
    def test_no_unexpanded_placeholders_in_built_markdown(self):
        offenders = [
            str(path.relative_to(DIST))
            for path in sorted(DIST.rglob("*.md"))
            if "{{tool:" in path.read_text(encoding="utf-8")
        ]
        self.assertEqual(offenders, [], "unexpanded tool placeholders in dist/")

    def test_opencode_agent_bodies_use_code_mode_paths(self):
        offenders: list[str] = []
        for path in sorted((DIST / "opencode" / "agents").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            match = FRONTMATTER_RE.match(text)
            body = text[match.end():] if match else text
            for hit in PREFIXED_TOOL_RE.findall(body):
                offenders.append(f"{path.name}: {hit}")
        self.assertEqual(offenders, [], "OWUI-style tool names in opencode agent body")

    def test_owui_prompt_keeps_prefixed_tool_names(self):
        text = (DIST / "system-prompt" / "veramiko-illustrator.prompt.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("svg-mcp_add_rect", text)
        self.assertNotIn('tools["', text)

    def test_sources_use_placeholders(self):
        count = sum(
            path.read_text(encoding="utf-8").count("{{tool:")
            for path in SRC.rglob("*.md")
        )
        self.assertGreater(count, 0)


if __name__ == "__main__":
    unittest.main()
