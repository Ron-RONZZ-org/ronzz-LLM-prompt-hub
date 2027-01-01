"""Guard: Open WebUI models and opencode agents share one mega fragment.

Each Veramiko / Cowriter system prompt (Open WebUI) and its opencode agent
wrapper must include the same ``system-prompt-mega-fragments/<name>`` fragment,
keep client-only sections in their own wrapper, and generate opencode
permissions from the model frontmatter (with opencode-specific overrides).
Run after ``python3 build-prompts.py``.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"

# (mega name, OWUI system-prompt stem, opencode agent stem)
MODELS = [
    ("veramiko-interactive", "veramiko-interactive", "interactive"),
    ("veramiko-illustrator", "veramiko-illustrator", "illustrator"),
    ("veramiko-plotter", "veramiko-plotter", "plotter"),
    ("veramiko-animator", "veramiko-animator", "animator"),
    ("veramiko-geogebra", "veramiko-geogebra", "geogebra"),
    ("veramiko-plantuml", "veramiko-plantuml", "plantuml"),
    ("veramiko-bibliographer", "veramiko-bibliographer", "bibliographer"),
    ("veramiko-librarian", "veramiko-librarian", "librarian"),
    ("veramiko-statistician", "veramiko-statistician", "statistician"),
    ("ronzzwikicowriter", "ronzzwikicowriter", "ronzzwikicowriter"),
    ("veramiko-reviewer", "veramiko-reviewer", "veramiko-reviewer"),
    ("veramiko-editor", "veramiko-editor", "veramiko-editor"),
]
# Models whose Open WebUI wrapper declares the /exports export root.
GRAPHIC_MODELS = {
    "veramiko-interactive", "veramiko-illustrator", "veramiko-plotter",
    "veramiko-animator", "veramiko-geogebra", "veramiko-plantuml",
}
# Models whose opencode agent hands deliverables to the user through send_to_user.
PREVIEW_MODELS = {
    "veramiko-illustrator", "veramiko-plotter", "veramiko-animator",
    "veramiko-plantuml", "veramiko-bibliographer", "veramiko-librarian",
    "veramiko-statistician", "ronzzwikicowriter",
}
# Models that preview a wiki sandbox link instead of using send_to_user.
SANDBOX_APPROVAL_MODELS = {"veramiko-interactive", "veramiko-geogebra"}
# Opencode-only models: (mega name, system-prompt stem, opencode agent stem).
# They live in src/system-prompt/ like the others but carry
# ``owui_compatible: false``, so the Open WebUI sync never publishes them.
OPENCODE_ONLY_MODELS = [
    ("veramiko-lego-builder", "veramiko-lego-builder", "lego-builder"),
]
ALL_MODELS = MODELS + OPENCODE_ONLY_MODELS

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
    text = (SRC / "fundamentals" / "opencode" / "config" / "mcp.jsonc").read_text(encoding="utf-8")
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


def effective_servers(fields: dict[str, str], known: list[str]) -> list[str]:
    servers: list[str] = []
    for tool_id in inline_list(fields.get("tool_ids")):
        if not tool_id.startswith("server:mcp:"):
            continue
        server = tool_id[len("server:mcp:"):]
        if server in known and server not in servers:
            servers.append(server)
    for entry in inline_list(fields.get("opencode_additional_tools")):
        server = entry[len("server:mcp:"):] if entry.startswith("server:mcp:") else entry
        if server not in servers:
            servers.append(server)
    return servers


def effective_tools(fields: dict[str, str]) -> list[str]:
    tools = inline_list(fields.get("opencode_tool_filter"))
    if not tools:
        tools = inline_list(fields.get("tool_filter"))
    return tools


def expected_actions(fields: dict[str, str], server_ids: list[str]) -> set[str]:
    """Permission actions the tool filter asks for.

    A bare entry applies to every server of the model; a scoped entry
    ``server:tool`` (or ``server:*``) applies to that server only.
    """
    actions: set[str] = set()
    for entry in effective_tools(fields):
        if ":" in entry:
            scope, _, name = entry.partition(":")
            actions.add(f"{scope}_{name}")
        else:
            for server in server_ids:
                actions.add(f"{server}_{entry}")
    return actions


class SharedPrompts(unittest.TestCase):
    def test_each_model_pair_includes_same_mega_fragment(self):
        problems: list[str] = []
        for mega, owui_stem, agent_stem in MODELS:
            include = f"{{{{include:system-prompt-mega-fragments/{mega}}}}}"
            owui_src = SRC / "system-prompt" / f"{owui_stem}.md"
            op_src = SRC / "opencode" / "agents" / f"{agent_stem}.md"
            for path in (owui_src, op_src):
                if not path.is_file():
                    problems.append(f"{path}: missing")
                    continue
                text = path.read_text(encoding="utf-8")
                if include not in text:
                    problems.append(f"{path}: missing {include}")
                if not (SRC / "fundamentals" / "system-prompt-mega-fragments" / f"{mega}.md").is_file():
                    problems.append(f"mega fragment missing for {mega}")
            if mega in GRAPHIC_MODELS:
                if "Export root: `/exports`" not in owui_src.read_text(encoding="utf-8"):
                    problems.append(f"{owui_src}: missing Open WebUI export root")
            if mega in PREVIEW_MODELS or mega in GRAPHIC_MODELS:
                if "Export root: `/veramiko`" not in op_src.read_text(encoding="utf-8"):
                    problems.append(f"{op_src}: missing opencode export root")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_built_opencode_agents_are_expanded_and_client_specific(self):
        problems: list[str] = []
        for mega, _owui_stem, agent_stem in MODELS:
            path = DIST / "opencode" / "agents" / f"{agent_stem}.md"
            if not path.is_file():
                problems.append(f"missing built agent: {path}")
                continue
            text = path.read_text(encoding="utf-8")
            frontmatter, body = split_frontmatter(text)
            if "mode: all" not in frontmatter:
                problems.append(f"{path.name}: mode: all missing")
            if "{{include:" in body:
                problems.append(f"{path.name}: unexpanded include remains")
            if 'You are "' not in body:
                problems.append(f"{path.name}: shared prompt body missing")
            if mega in PREVIEW_MODELS:
                if "send_to_user" not in body:
                    problems.append(f"{path.name}: preview workflow missing send_to_user")
                for required in ("Revision number", "revision_note", "revision_type", "force: true", "verbatim"):
                    if required not in body:
                        problems.append(f"{path.name}: preview workflow missing {required}")
            if mega in SANDBOX_APPROVAL_MODELS:
                if "send_to_user" in body:
                    problems.append(f"{path.name}: sandbox-approval agent must not instruct send_to_user")
                if "opencode/veramiko-preview" in body:
                    problems.append(f"{path.name}: unexpanded preview include remains")
                for required in ("Sandbox/<Name>", "sandbox link", "explicit user"):
                    if required not in body:
                        problems.append(f"{path.name}: sandbox approval flow missing {required}")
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
        for mega, owui_stem, agent_stem in ALL_MODELS:
            owui_path = SRC / "system-prompt" / f"{owui_stem}.md"
            owui_fm, _ = split_frontmatter(owui_path.read_text(encoding="utf-8"))
            fields = frontmatter_fields(owui_fm)
            server_ids = effective_servers(fields, list(known_servers))
            allowed_actions = expected_actions(fields, server_ids)
            agent_path = DIST / "opencode" / "agents" / f"{agent_stem}.md"
            agent_fm, _ = split_frontmatter(agent_path.read_text(encoding="utf-8"))
            rules = parse_permissions(agent_fm)
            actions = [(a, e) for a, _r, e in rules]
            for server in known_servers:
                deny_index = next(
                    (i for i, (a, e) in enumerate(actions) if a == f"{server}_*" and e == "deny"),
                    None,
                )
                if deny_index is None:
                    problems.append(f"{mega}: missing deny rule for {server}_*")
            for server in server_ids:
                if server not in known_servers:
                    problems.append(f"{mega}: effective server {server} not in the shared opencode MCP config")
            for name in sorted(allowed_actions):
                allow_index = next(
                    (i for i, (a, e) in enumerate(actions) if a == name and e == "allow"),
                    None,
                )
                if allow_index is None:
                    problems.append(f"{mega}: missing allow rule for {name}")
                    continue
                prefix = max((s for s in known_servers if name.startswith(f"{s}_")), key=len, default="")
                if not prefix:
                    problems.append(f"{mega}: allow rule {name} names no known server")
                    continue
                deny_index = next(
                    (i for i, (a, e) in enumerate(actions) if a == f"{prefix}_*" and e == "deny"),
                    None,
                )
                if deny_index is not None and allow_index < deny_index:
                    problems.append(f"{mega}: allow rule for {name} appears before its server deny")
            for action, effect in actions:
                if effect != "allow":
                    continue
                if not any(action.startswith(f"{s}_") for s in known_servers):
                    continue  # not an MCP tool action (the agent's own edit rule)
                if action not in allowed_actions:
                    problems.append(f"{mega}: allows {action} not in effective tool filter")
            # A dropped Open WebUI connection must not produce an allow rule.
            for dropped in ("uml-mcp-validate",):
                if dropped not in known_servers and any(
                    a.startswith(f"{dropped}_") and e == "allow" for a, e in actions
                ):
                    problems.append(f"{mega}: allows dropped server {dropped}")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_opencode_only_models_stay_out_of_open_web_ui(self):
        problems: list[str] = []
        for mega, stem, agent_stem in OPENCODE_ONLY_MODELS:
            src = SRC / "system-prompt" / f"{stem}.md"
            agent_src = SRC / "opencode" / "agents" / f"{agent_stem}.md"
            mega_path = SRC / "fundamentals" / "system-prompt-mega-fragments" / f"{mega}.md"
            for path in (src, agent_src, mega_path):
                if not path.is_file():
                    problems.append(f"{path}: missing")
            if not src.is_file():
                continue
            text = src.read_text(encoding="utf-8")
            fields = frontmatter_fields(split_frontmatter(text)[0])
            if str(fields.get("owui_compatible", "")).strip().lower() != "false":
                problems.append(f"{src}: owui_compatible: false missing")
            include = f"{{{{include:system-prompt-mega-fragments/{mega}}}}}"
            if include not in text:
                problems.append(f"{src}: missing {include}")
            agent_text = agent_src.read_text(encoding="utf-8") if agent_src.is_file() else ""
            if include not in agent_text:
                problems.append(f"{agent_src}: missing {include}")
            built = DIST / "opencode" / "agents" / f"{agent_stem}.md"
            if not built.is_file():
                problems.append(f"{built}: missing built agent")
                continue
            built_fm, built_body = split_frontmatter(built.read_text(encoding="utf-8"))
            if "{{include:" in built_body:
                problems.append(f"{built.name}: unexpanded include remains")
            if "{{opencode_mcp_permissions" in built_fm:
                problems.append(f"{built.name}: unexpanded permission directive")
            rules = parse_permissions(built_fm)
            allows = {a for a, _r, e in rules if e == "allow"}
            if mega == "veramiko-lego-builder":
                if "Export root: `/veramiko`" not in agent_text:
                    problems.append(f"{agent_src}: missing opencode export root")
                if "brickcad_*" not in allows:
                    problems.append(f"{built.name}: no wildcard allow for brickcad")
            for forbidden in ("mediawiki-mcp_delete-page", "mediawiki-mcp_undelete-page",
                              "mediawiki-mcp_move-page", "mediawiki-mcp_protect-page"):
                if forbidden in allows:
                    problems.append(f"{built.name}: allows destructive tool {forbidden}")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_page_writing_prompts_steer_disk_drafts_and_sourcepath(self):
        """Every prompt that can write a wiki page carries the sourcePath rule."""
        problems: list[str] = []
        page_tools = {"create-page", "update-page"}

        for path in sorted((DIST / "system-prompt").glob("*.prompt.md")):
            fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
            fields = frontmatter_fields(fm)
            if not page_tools.intersection(inline_list(fields.get("tool_filter"))):
                continue
            for required in ("sourcePath", "contentSha256", "contentBytes", "find-replace",
                             "export-page-to-file", "OUTLINE.wiki"):
                if required not in body:
                    problems.append(f"{path.name}: missing {required} guidance")
            if 'sourcePath="/veramiko/' in body:
                problems.append(f"{path.name}: hardcodes a /veramiko sourcePath for Open WebUI")

        for path in sorted((DIST / "opencode" / "agents").glob("*.md")):
            fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
            actions = {a for a, _r, e in parse_permissions(fm) if e == "allow"}
            if not {f"mediawiki-mcp_{t}" for t in page_tools} & actions:
                continue
            for required in ("sourcePath", "contentSha256", "/veramiko/<session-id>/",
                             "export-page-to-file", "OUTLINE.wiki"):
                if required not in body:
                    problems.append(f"{path.name}: missing {required} guidance")

        self.assertEqual(problems, [], "\n".join(problems))

    def test_preview_carries_file_copies_not_bibliographic_metadata(self):
        """send_to_user carries files the user cannot read on the wiki; metadata stays reply text."""
        problems: list[str] = []
        role_expectations = {
            "librarian": "Never send bibliographic metadata",
            "bibliographer": "Never send bibliographic metadata",
            "statistician": "inspect rows first",
            "ronzzwikicowriter": "preview it with `send_to_user` before uploading",
        }
        for agent, expected in role_expectations.items():
            path = DIST / "opencode" / "agents" / f"{agent}.md"
            if not path.is_file():
                problems.append(f"missing built agent: {path}")
                continue
            _, body = split_frontmatter(path.read_text(encoding="utf-8"))
            if expected not in body:
                problems.append(f"{path.name}: missing role preview rule {expected!r}")
        for rel in (
            "bibliography/workflow.md",
            "bibliography/do-not.md",
            "system-prompt-mega-fragments/veramiko-librarian.md",
        ):
            path = SRC / "fundamentals" / rel
            if "preview file" not in path.read_text(encoding="utf-8"):
                problems.append(f"{rel}: missing no-preview-metadata rule")
        generic = (SRC / "fundamentals" / "opencode" / "veramiko-preview.md").read_text(encoding="utf-8")
        if "a citation table the same way" in generic or "Fetched papers" in generic:
            problems.append("opencode/veramiko-preview.md: still carries the shared role bullet list")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_veramiko_reviewer_is_read_only_and_limited_shell(self):
        """The content reviewer reads the wiki and runs python3; it never edits."""
        src = SRC / "system-prompt" / "veramiko-reviewer.md"
        fields = frontmatter_fields(split_frontmatter(src.read_text(encoding="utf-8"))[0])
        tools = effective_tools(fields)
        expected = {
            "get-page-content", "export-page-to-file", "get-revision", "parse-wikitext", "search-page",
            "search-page-by-prefix", "wikibase-get-entity",
            "wikibase-search-entities", "llm-context-get", "get-file-content",
        }
        self.assertEqual(set(tools), expected)
        built = DIST / "opencode" / "agents" / "veramiko-reviewer.md"
        built_fm, body = split_frontmatter(built.read_text(encoding="utf-8"))
        rules = parse_permissions(built_fm)
        self.assertIn(("edit", "*", "deny"), rules)
        shell_rules = [(r, e) for a, r, e in rules if a == "shell"]
        self.assertEqual(shell_rules, [("sudo *", "deny")],
                         "shell is allowed except sudo")
        allowed = {a for a, _r, e in rules if e == "allow"}
        for action in allowed:
            if action.startswith("mediawiki-mcp_"):
                tool = action[len("mediawiki-mcp_"):]
                self.assertIn(tool, expected)
        for write_tool in ("create-page", "update-page", "delete-page", "upload-file",
                           "update-file", "wikibase-add-statement"):
            self.assertNotIn(f"mediawiki-mcp_{write_tool}", allowed)
        self.assertIn("mode: all", built_fm)


if __name__ == "__main__":
    unittest.main()
