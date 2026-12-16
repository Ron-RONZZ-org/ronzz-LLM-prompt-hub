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


def inline_list(value: str | None) -> list[str]:
    if not value:
        return []
    match = re.match(r"^\[(.*)\]$", value.strip())
    if match is None:
        return []
    return [item.strip().strip("'\"") for item in match.group(1).split(",") if item.strip()]


def frontmatter_fields(frontmatter: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for line in frontmatter.splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def parse_permissions(frontmatter: str) -> list[tuple[str, str, str]]:
    rules: list[tuple[str, str, str]] = []
    lines = frontmatter.splitlines()
    in_permissions = False
    current: dict[str, str] = {}
    for line in lines:
        if line.strip() == "permissions:":
            in_permissions = True
            continue
        if not in_permissions:
            continue
        if line.startswith("---"):
            break
        if line.startswith("  - action:"):
            if current:
                rules.append((current.get("action", ""), current.get("resource", ""), current.get("effect", "")))
            current = {"action": line.split(":", 1)[1].strip().strip("'\"")}
        elif line.startswith("    ") and ":" in line and current:
            key, _, value = line.strip().partition(":")
            current[key.strip()] = value.strip().strip("'\"")
    if current:
        rules.append((current.get("action", ""), current.get("resource", ""), current.get("effect", "")))
    return rules


def mcp_servers_from_config() -> list[str]:
    text = (SRC / "opencode" / "opencode.jsonc").read_text(encoding="utf-8")
    names: list[str] = []
    in_mcp = False
    for line in text.splitlines():
        if not in_mcp:
            if re.match(r'^\s*"mcp"\s*:\s*\{\s*$', line):
                in_mcp = True
            continue
        if re.match(r"^  \}[,]?\s*$", line):
            break
        match = re.match(r'^\s{4}"([A-Za-z0-9_-]+)"\s*:\s*\{', line)
        if match:
            names.append(match.group(1))
    return names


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
            if "{{opencode_mcp_permissions" in frontmatter:
                problems.append(f"{path.name}: unexpanded permission directive")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_opencode_agents_filter_mcp_tools_like_owui(self):
        problems: list[str] = []
        known_servers = set(mcp_servers_from_config())
        for model in MODELS:
            owui_path = SRC / "system-prompt" / f"veramiko-{model}.md"
            owui_fm, _ = split_frontmatter(owui_path.read_text(encoding="utf-8"))
            fields = frontmatter_fields(owui_fm)
            server_ids = [
                item[len("server:mcp:"):]
                for item in inline_list(fields.get("tool_ids"))
                if item.startswith("server:mcp:")
            ]
            allowed_raw = set(inline_list(fields.get("tool_filter")))
            agent_path = DIST / "opencode" / "agents" / f"{model}.md"
            agent_fm, _ = split_frontmatter(agent_path.read_text(encoding="utf-8"))
            rules = parse_permissions(agent_fm)
            actions = [(a, e) for a, _r, e in rules]
            for server in known_servers | set(server_ids):
                deny_index = next(
                    (i for i, (a, e) in enumerate(actions) if a == f"{server}_*" and e == "deny"),
                    None,
                )
                if deny_index is None:
                    problems.append(f"{model}: missing deny rule for {server}_*")
                    continue
                if server not in server_ids:
                    continue
                for tool in sorted(allowed_raw):
                    name = f"{server}_{tool}"
                    allow_index = next(
                        (i for i, (a, e) in enumerate(actions) if a == name and e == "allow"),
                        None,
                    )
                    if allow_index is None:
                        problems.append(f"{model}: missing allow rule for {name}")
                    elif allow_index < deny_index:
                        problems.append(f"{model}: allow rule for {name} appears before its server deny")
                for action, effect in actions:
                    if effect != "allow":
                        continue
                    if action.startswith(f"{server}_") and action != f"{server}_*":
                        raw = action[len(server) + 1:]
                        if raw not in allowed_raw:
                            problems.append(f"{model}: allows {action} not in OWUI tool_filter")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
