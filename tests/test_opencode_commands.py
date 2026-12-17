"""Guard: Open WebUI prompt sources also generate opencode slash commands.

Run after ``python3 build-prompts.py``.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"
COMMANDS = DIST / "opencode" / "commands"

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
SLUG_RE = re.compile(r"[^A-Za-z0-9_-]+")


def slugify(stem: str) -> str:
    return SLUG_RE.sub("-", stem).strip("-").lower()


def frontmatter_fields(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise AssertionError(f"missing frontmatter in {text[:40]!r}")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def prompt_sources() -> list[Path]:
    fundamentals = SRC / "fundamentals"
    config = SRC / "opencode"
    system_prompt = SRC / "system-prompt"
    return sorted(
        p for p in SRC.rglob("*.md")
        if fundamentals not in p.parents
        and config not in p.parents
        and system_prompt not in p.parents
    )


class OpencodeCommands(unittest.TestCase):
    def test_every_prompt_source_generates_a_command_unless_opted_out(self):
        problems: list[str] = []
        generated = 0
        for source in prompt_sources():
            text = source.read_text(encoding="utf-8")
            match = FRONTMATTER_RE.match(text)
            if match and re.search(r"^opencode_command:\s*false\s*$", match.group(1), re.M):
                continue
            out = COMMANDS / f"{slugify(source.stem)}.md"
            if not out.is_file():
                problems.append(f"missing generated command {out} for {source}")
                continue
            generated += 1
            body = out.read_text(encoding="utf-8")
            if "{{include:" in body:
                problems.append(f"{out.name}: unexpanded include")
            fields = frontmatter_fields(body)
            if not fields.get("description"):
                problems.append(f"{out.name}: missing description")
            if not fields.get("agent"):
                problems.append(f"{out.name}: missing agent")
            if "Open WebUI" in body or "list_chat_files" in body:
                problems.append(f"{out.name}: Open WebUI-only text leaked")
        self.assertGreater(generated, 50)
        self.assertEqual(problems, [], "\n".join(problems))

    def test_specialist_agent_mapping(self):
        cases = {
            "illustrate-data.md": "plotter",
            "svg-ronzzwikibase.md": "illustrator",
            "illustrate-load-analysis-scenario.md": "illustrator",
            "make-mediawiki-plantuml-diagram.md": "plantuml",
            "create-interactive.md": "interactive",
            "wikipage-geogebra.md": "geogebra",
            "curate-data.md": "statistician",
            "proofread.md": "copilot",
        }
        for name, expected in cases.items():
            fields = frontmatter_fields((COMMANDS / name).read_text(encoding="utf-8"))
            self.assertEqual(fields.get("agent"), expected, name)

    def test_cowriter_permissions_use_additional_tool_and_override_filter(self):
        agent = (DIST / "opencode" / "agents" / "ronzzwikicowriter.md").read_text(encoding="utf-8")
        self.assertIn('- action: "uml-mcp_validate_uml"', agent)
        self.assertIn('- action: "uml-mcp_list_diagram_types"', agent)
        self.assertNotIn("uml-mcp-validate_", agent)


if __name__ == "__main__":
    unittest.main()
