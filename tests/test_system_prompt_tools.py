"""Guard: system prompts carry the file tools and only reference enabled tools.

Every Open WebUI system prompt must enable the ``files`` builtin tools and
include ``chat-file-tools`` once at top level; every prefixed MCP tool its
expanded prompt mentions must be allowed by its ``tool_filter``; every builtin
tool it mentions must have its category enabled in ``builtin_tools``.

Run after ``python3 build-prompts.py`` (the pre-commit hook and sync CI both
build first).
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "system-prompt"

GENERATED_HEADER_RE = re.compile(r"\A(?:<!--[^\n]*-->\n)*\n?")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
CHAT_FILE_TOOLS_HEADING = "## Attached files — read them, do not assume"

# Builtin tool names referenced in prompts, mapped to their builtin_tools category.
BUILTIN_TOOL_CATEGORIES = {
    "list_chat_files": "files",
    "query_chat_files": "files",
    "grep_chat_files": "files",
    "view_file": "files",
    "display_file": "files",
    "ask_user": "user_input",
    "get_current_timestamp": "time",
    "calculate_timestamp": "time",
    "delegate_task": "subagents",
    "message_subagent": "subagents",
    "search_web": "web_search",
    "fetch_url": "web_search",
    "execute_code": "code_interpreter",
    "search_memories": "memory",
    "update_memory": "memory",
    "add_memory": "memory",
    "replace_memory_content": "memory",
    "delete_memory": "memory",
    "view_skill": "skills",
    "read_skill_file": "skills",
    "grep_skill_files": "skills",
    "update_skill_files": "skills",
    "create_skill": "skills",
    "save_payload": "payloads",
    "retry_tool_call": "payloads",
}

# Tools injected for subagent sessions regardless of the subagents category.
SUBAGENT_SESSION_TOOLS = frozenset({"contact_parent", "signal_completion_to_parent"})


def load_prompt(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    text = GENERATED_HEADER_RE.sub("", text, count=1)
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise AssertionError(f"{path}: missing frontmatter")
    frontmatter: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            frontmatter[key.strip()] = value.strip()
    return frontmatter, text[match.end():]


def inline_list(value: str | None) -> list[str]:
    if not value:
        return []
    match = re.match(r"^\[(.*)\]$", value.strip())
    if match is None:
        raise AssertionError(f"expected an inline list, got {value!r}")
    return [item.strip() for item in match.group(1).split(",") if item.strip()]


def is_opencode_only(fields: dict[str, str]) -> bool:
    """``owui_compatible: false`` marks a model that never reaches Open WebUI.

    Such a model carries no Open WebUI chat-file section and no payload
    guidance: it is read by opencode, where the file tools and the preview
    workflow come from the opencode fragments instead.
    """
    return str(fields.get("owui_compatible", "true")).strip().lower() in ("false", "no", "0")


def server_prefixes(tool_ids: list[str]) -> list[str]:
    prefixes = [tool_id[len("server:mcp:"):] for tool_id in tool_ids if tool_id.startswith("server:mcp:")]
    return sorted(prefixes, key=len, reverse=True)


def referenced_mcp_tools(body: str, prefixes: list[str]) -> set[tuple[str, str]]:
    if not prefixes:
        return set()
    pattern = re.compile(
        r"(?<![\w-])("
        + "|".join(re.escape(prefix) for prefix in prefixes)
        + r")_([A-Za-z0-9][A-Za-z0-9_-]*)"
    )
    return {(match.group(1), match.group(2)) for match in pattern.finditer(body)}


class SystemPromptTools(unittest.TestCase):
    def test_every_model_has_file_capacity_and_chat_file_tools(self):
        problems: list[str] = []
        paths = sorted(DIST.glob("*.prompt.md"))
        self.assertTrue(paths, f"no built system prompts in {DIST}")
        for path in paths:
            frontmatter, body = load_prompt(path)
            if is_opencode_only(frontmatter):
                continue
            builtin_tools = inline_list(frontmatter.get("builtin_tools"))
            capabilities_off = inline_list(frontmatter.get("capabilities_off"))
            if "files" not in builtin_tools:
                problems.append(f"{path.name}: 'files' missing from builtin_tools")
            for capability in ("file_upload", "file_context"):
                if capability in capabilities_off:
                    problems.append(f"{path.name}: {capability} disabled in capabilities_off")
            count = body.count(CHAT_FILE_TOOLS_HEADING)
            if count != 1:
                problems.append(f"{path.name}: expected 1 chat-file-tools section, found {count}")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_every_model_can_save_and_retry_tool_payloads(self):
        problems: list[str] = []
        for path in sorted(DIST.glob("*.prompt.md")):
            frontmatter, body = load_prompt(path)
            if is_opencode_only(frontmatter):
                continue
            builtin_tools = inline_list(frontmatter.get("builtin_tools"))
            if "payloads" not in builtin_tools:
                problems.append(f"{path.name}: 'payloads' missing from builtin_tools")
            if "Long tool arguments — save once, reference, retry" not in body:
                problems.append(f"{path.name}: missing long tool arguments guidance")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_referenced_mcp_tools_are_in_tool_filter(self):
        problems: list[str] = []
        for path in sorted(DIST.glob("*.prompt.md")):
            frontmatter, body = load_prompt(path)
            if "tool_filter" not in frontmatter:
                continue
            allowed = set(inline_list(frontmatter["tool_filter"]))
            prefixes = server_prefixes(inline_list(frontmatter.get("tool_ids")))
            for prefix, raw_name in sorted(referenced_mcp_tools(body, prefixes)):
                if raw_name not in allowed:
                    problems.append(f"{path.name}: {prefix}_{raw_name} not in tool_filter")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_referenced_builtin_tools_have_enabled_category(self):
        problems: list[str] = []
        for path in sorted(DIST.glob("*.prompt.md")):
            frontmatter, body = load_prompt(path)
            enabled = set(inline_list(frontmatter.get("builtin_tools")))
            for tool_name, category in BUILTIN_TOOL_CATEGORIES.items():
                if tool_name in SUBAGENT_SESSION_TOOLS:
                    continue
                if re.search(rf"(?<![\w-]){re.escape(tool_name)}(?![\w-])", body) and category not in enabled:
                    problems.append(f"{path.name}: {tool_name} used but {category!r} not in builtin_tools")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
