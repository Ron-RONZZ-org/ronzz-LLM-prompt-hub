"""Guard: Open WebUI models and opencode agents share one mega fragment.

Each Veramiko system prompt (Open WebUI) and its opencode agent wrapper must
include the same ``system-prompt-mega-fragments/veramiko-<name>`` fragment,
declare their own export root, and keep client-only sections in their own
wrapper. Run after ``python3 build-prompts.py``.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"

MODELS = ["interactive", "illustrator", "plotter", "animator", "geogebra", "plantuml"]

GENERATED_HEADER_RE = re.compile(r"\A(?:<!--[^\n]*-->\n)*\n?")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def split_frontmatter(text: str) -> tuple[str, str]:
    text = GENERATED_HEADER_RE.sub("", text, count=1)
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise AssertionError("missing frontmatter")
    return match.group(1), text[match.end():]


class SharedPrompts(unittest.TestCase):
    def test_each_model_pair_includes_same_mega_fragment(self):
        problems: list[str] = []
        for model in MODELS:
            include = f"{{{{include:system-prompt-mega-fragments/veramiko-{model}}}}}"
            owui_src = SRC / "system-prompt" / f"veramiko-{model}.md"
            op_src = SRC / "opencode" / "agents" / f"{model}.md"
            for path in (owui_src, op_src):
                if not path.is_file():
                    problems.append(f"{path}: missing")
                    continue
                text = path.read_text(encoding="utf-8")
                if include not in text:
                    problems.append(f"{path}: missing {include}")
                if not (SRC / "fundamentals" / "system-prompt-mega-fragments" / f"veramiko-{model}.md").is_file():
                    problems.append(f"mega fragment missing for {model}")
            if "Export root: `/exports`" not in owui_src.read_text(encoding="utf-8"):
                problems.append(f"{owui_src}: missing Open WebUI export root")
            if "Export root: `/veramiko`" not in op_src.read_text(encoding="utf-8"):
                problems.append(f"{op_src}: missing opencode export root")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_built_opencode_agents_are_expanded_and_client_specific(self):
        problems: list[str] = []
        for model in MODELS:
            path = DIST / "opencode" / "agents" / f"{model}.md"
            if not path.is_file():
                problems.append(f"missing built agent: {path}")
                continue
            text = path.read_text(encoding="utf-8")
            frontmatter, body = split_frontmatter(text)
            if "mode: all" not in frontmatter:
                problems.append(f"{path.name}: mode: all missing")
            if "{{include:" in body:
                problems.append(f"{path.name}: unexpanded include remains")
            if f'You are "Veramiko' not in body:
                problems.append(f"{path.name}: shared prompt body missing")
            if "send_to_user" not in body:
                problems.append(f"{path.name}: preview workflow missing send_to_user")
            for forbidden in (
                "## Subagent protocol",
                "## Attached files — read them, do not assume",
                "## Long tool arguments — save once, reference, retry",
            ):
                if forbidden in body:
                    problems.append(f"{path.name}: Open WebUI-only section leaked: {forbidden}")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
