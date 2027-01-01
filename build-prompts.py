#!/usr/bin/env python3
"""build-prompts.py — expand {{include:...}} directives into flat prompt files.

Single source of truth for ronzz.ORG prompts lives in `src/` (scenario prompts)
and `src/fundamentals/` (shared behaviour fragments). Scenario prompts pull in
fragments via include directives, so a rule is written once and updated in
exactly one place.

Include paths are relative to `src/fundamentals/` and the `.md` extension is
added automatically:

    {{include:do-not-guess}}        # -> src/fundamentals/do-not-guess.md
    {{include:wikibase/wikirules}}  # -> src/fundamentals/wikibase/wikirules.md

The build expands those directives and writes a flat, self-contained prompt
into `dist/`, mirroring `src/` with a `.prompt.md` suffix.

`src/opencode/` is a second tree: it is built into `dist/opencode/` with exact
filenames (AGENTS.md, agents/*.md, opencode-client.jsonc, opencode-server.jsonc,
plugins/…) so the output can be symlinked as `~/.config/opencode`. Markdown there
is include-expanded (no generated header — agent files must start with
frontmatter); `.jsonc` config files expand `{{include_jsonc:...}}` fragments
from `src/fundamentals/opencode/config/`; other files are copied verbatim.

HTML comments (<!-- … -->) in any source file are for contributors only: they
are stripped pre-expansion from every tree and never reach dist/ (fenced
`<!-- -->` examples are preserved). The only comment in dist/ is the generated
prompt-tree header — a no-edit-here reminder for humans browsing the outputs.

Markdown is auto-formatted when a source file is read, before include
expansion: trailing whitespace is stripped, blank-line runs collapse to a
single blank line, and (prompt tree only) list nesting is normalized to
2-space steps while stray leading whitespace on non-structural lines is
dedented. Fenced code blocks and YAML frontmatter are preserved verbatim.
`src/opencode/` markdown keeps its indentation byte-for-byte: YAML
frontmatter and minified lines there are semantically meaningful.

Usage:
    python3 build-prompts.py            rebuild all prompts into dist/
    python3 build-prompts.py --check    exit 1 if any dist/ file is stale
    python3 build-prompts.py -f Help    rebuild only matching source files
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
FUNDAMENTALS = SRC / "fundamentals"
DIST = ROOT / "dist"
# Config tree: src/opencode/ is built into dist/opencode/ with exact filenames
# (no .prompt.md suffix, no generated header) so the output can be symlinked
# directly as ~/.config/opencode. Markdown files are include-expanded;
# everything else (jsonc, ts, mjs, json, patches) is copied verbatim.
CONFIG_SRC = SRC / "opencode"

# dist/opencode/ is a LIVE config directory once symlinked as ~/.config/opencode:
# users install node_modules there and keep API keys in .secrets/. Those are
# runtime state, not build output — the orphan pruner must never delete or
# report them. Extend this set when a new runtime artifact appears; entries are
# top-level names, or shell glob patterns matched against the top-level name.
CONFIG_RUNTIME_ENTRIES = {
    "node_modules", ".secrets", "package-lock.json", "bun.lock", ".DS_Store",
    # opencode writes its own .gitignore into the config directory on startup
    ".gitignore",
    # v2 terminal client settings (attention/notifications, keybinds) live per machine
    "cli.json",
    # v2 managed-service state (password) written into the config dir at runtime;
    # some builds suffix the name with a release/variant tag (e.g. service-*.json)
    "service.json",
    "service-*.json",
    # v2 notifier per-machine turn state written into the config dir at runtime
    "opencode-notifier-state.json",
    # per-machine selector symlink pointing at opencode-client.jsonc or
    # opencode-server.jsonc (the only filenames opencode's config discovery
    # reads from the config dir)
    "opencode.jsonc",
}

# {{include:path/without/extension}} — expanded
INCLUDE_DIRECTIVE_RE = re.compile(r"\{\{include:([^{}]*)\}\}")
# {{opencode_mcp_permissions:veramiko-animator}} — generated opencode permission list
OPENCODE_PERMISSIONS_RE = re.compile(r"\{\{opencode_mcp_permissions:([A-Za-z0-9_.-]+)\}\}")
# {{include_jsonc:opencode/config/mcp}} — compose a JSONC config from partial fragments
INCLUDE_JSONC_DIRECTIVE_RE = re.compile(r"\{\{include_jsonc:([^{}]*)\}\}")
# {{tool:<server>:<raw-tool>}} — MCP tool reference expanded per target client
TOOL_REF_RE = re.compile(r"\{\{tool:([A-Za-z0-9_.-]+):([A-Za-z0-9_.-]+)\}\}")
# {{!include:path/without/extension}} — literal text (escape hatch, rendered as-is)
LITERAL_DIRECTIVE_RE = re.compile(r"\{\{!include:[^{}]*\}\}")

# HTML comments in source files are for contributors; they never reach dist/.
# Stripped pre-expansion (text segments only — fenced examples stay intact).
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)

# YAML frontmatter block (--- ... ---) — preserved verbatim, never formatted.
FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)
# Markdown list item: optional leading whitespace, bullet (-, *, +) or ordered
# marker (1., 1)), then whitespace. `\d+[.)]` mirrors CommonMark, so e.g. a
# paragraph starting "2026. ..." is treated as an ordered item, as it renders.
LIST_ITEM_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])(\s+)")

MASK = "\x00INCL-LIT-{}\x00"

GENERATED_HEADER = (
    "<!-- GENERATED by build-prompts.py — edit the source files, never this file. -->\n"
    "<!-- source: {source} -->\n\n"
)


class BuildError(Exception):
    """Fatal build error: a directive could not be expanded."""


def fmt_path(p: Path) -> str:
    """Path relative to the prompt root, absolute otherwise."""
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def fence_char(line: str) -> str | None:
    """Return the fence character if the line opens/closes a code fence."""
    s = line.strip()
    if len(s) >= 3 and s[0] in "`~" and all(c == s[0] for c in s[:3]):
        return s[0]
    return None


def split_segments(text: str) -> list[tuple[str, str]]:
    """Split text into ('text', ...) and ('code', ...) segments.

    Directives inside fenced code blocks are never expanded, so expansion
    only ever touches 'text' segments.
    """
    segments: list[tuple[str, str]] = []
    buf: list[str] = []
    kind = "text"
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        fc = fence_char(line)
        if kind == "text":
            if fc is not None:
                segments.append(("text", "".join(buf)))
                buf = [line]
                kind = "code"
                fence = fc
            else:
                buf.append(line)
        else:  # code
            if fc == fence:
                buf.append(line)
                segments.append(("code", "".join(buf)))
                buf = []
                kind = "text"
                fence = None
            else:
                buf.append(line)
    if buf:
        segments.append((kind, "".join(buf)))
    return segments


def _normalize_text_segment(seg: str, fix_indent: bool) -> str:
    """Normalize one text segment (contains no code fences).

    - strips trailing whitespace on every line
    - drops blank lines at the segment start/end and collapses runs of
      consecutive blank lines to a single blank line
    - with fix_indent, normalizes indentation:
        * nested list items are re-indented to 2-space steps (dedenting a
          uniformly indented top-level list to column 0)
        * wrapped content of a list item is re-indented to the item's
          content column (item indent + 2)
        * blockquotes keep their '>' nesting but are dedented to column 0
        * any other line with stray leading whitespace (plain paragraphs,
          headings) is dedented — e.g. 4-space-indented paragraphs that
          CommonMark would render as indented code blocks
    """
    out: list[str] = []
    indent_stack: list[tuple[int, int]] = []  # (item indent, content column) per open level
    in_content = False            # inside a list item's wrapped content
    content_indent = 0            # indent of that content (item indent + 2)
    prev_blank = True
    for raw in seg.splitlines():
        line = raw.rstrip()
        if not line.strip():
            if prev_blank:
                continue
            prev_blank = True
            out.append("")
            continue
        prev_blank = False
        if fix_indent:
            if line.lstrip().startswith(">"):      # blockquote (incl. '> >')
                line = line.lstrip()
            else:
                m = LIST_ITEM_RE.match(line)
                if m:
                    indent = len(m.group(1))
                    # A new item is a CHILD of the current level only when
                    # indented at or past its content column (CommonMark
                    # rule); anything between parent indent and content
                    # column is a sibling, not a child.
                    while indent_stack and indent < indent_stack[-1][0]:
                        indent_stack.pop()
                    if not indent_stack:
                        indent_stack.append((indent, indent + 2))
                    elif indent == indent_stack[-1][0]:
                        pass  # sibling of the top level
                    elif indent >= indent_stack[-1][1]:
                        indent_stack.append((indent, indent + 2))
                    level = len(indent_stack) - 1
                    new_indent = level * 2
                    line = " " * new_indent + line[indent:]
                    in_content = True
                    content_indent = new_indent + 2
                elif in_content and line[:1].isspace():
                    # wrapped content of the current list item
                    line = " " * content_indent + line.lstrip()
                else:
                    # plain structural line: drop stray leading whitespace
                    line = line.lstrip()
                    in_content = False
        out.append(line)
    return "".join(l + "\n" for l in out)


def normalize_markdown(text: str, fix_indent: bool = True) -> str:
    """Auto-format markdown source before include expansion.

    Runs on the raw content of every markdown file when it is read, so prompt
    files, include fragments and config-tree markdown are all cleaned before
    compilation. See _normalize_text_segment for the per-segment rules;
    additionally:

    - fenced code blocks keep their content byte-for-byte except trailing
      whitespace stripping
    - a YAML frontmatter block (--- ... ---) is preserved verbatim
    - a blank line is kept between a text segment and a following code fence
    - the result always ends with exactly one newline

    Config-tree markdown (src/opencode/) is built with fix_indent=False:
    its indentation is semantically meaningful (YAML frontmatter, minified
    lines) and must not be touched.
    """
    frontmatter = ""
    fm = FRONTMATTER_RE.match(text)
    if fm:
        frontmatter = fm.group(0)
        text = text[fm.end():]
    parts: list[str] = []
    segments = split_segments(text)
    for i, (kind, seg) in enumerate(segments):
        if kind == "code":
            parts.append("".join(l.rstrip() + "\n" for l in seg.splitlines()))
            continue
        normalized = _normalize_text_segment(seg, fix_indent)
        next_is_code = i + 1 < len(segments) and segments[i + 1][0] == "code"
        if next_is_code and normalized and not normalized.endswith("\n\n"):
            normalized += "\n"  # keep a blank line before the code fence
        parts.append(normalized)
    return (frontmatter + "".join(parts)).rstrip("\n") + "\n"


def normalize_include_path(path: str, from_rel: Path, from_line: int) -> str:
    """Validate an include path and return it as '<dirs>/<name>' (no .md)."""
    path = path.strip()
    if path.endswith(".md"):
        path = path[:-3]
    path = path.strip()
    if not path:
        raise BuildError(f"{from_rel}:{from_line}: empty include directive")
    p = Path(path)
    if p.is_absolute():
        raise BuildError(
            f"{from_rel}:{from_line}: include path must be relative to "
            f"fundamentals/ (got absolute path {path!r})"
        )
    if ".." in p.parts:
        raise BuildError(
            f"{from_rel}:{from_line}: include path must be relative to "
            f"fundamentals/ and must not contain '..' (got {path!r})"
        )
    return path


def expand_include(path: str, from_rel: Path, from_line: int,
                   stack: tuple[Path, ...]) -> str:
    """Expand one include directive, resolving `path` under fundamentals/."""
    path = normalize_include_path(path, from_rel, from_line)
    target = (FUNDAMENTALS / f"{path}.md").resolve()
    if not target.is_relative_to(FUNDAMENTALS):
        raise BuildError(
            f"{from_rel}:{from_line}: include target escaped fundamentals/ "
            f"({fmt_path(target)})"
        )
    if not target.is_file():
        chain = " -> ".join(fmt_path(p) for p in stack)
        raise BuildError(
            f"{from_rel}:{from_line}: include not found: {path!r} "
            f"(expected at {fmt_path(target)}) [chain: {chain}]"
        )
    if target in stack:
        cycle = " -> ".join(fmt_path(p) for p in (*stack, target))
        raise BuildError(f"{from_rel}:{from_line}: include cycle: {cycle}")
    # Fragments are normalized for whitespace only (fix_indent=False): their
    # indentation is often relative to the include site — e.g. included inside
    # a list item (`- {{include:...}}`) — so it carries nesting semantics and
    # must be preserved byte-for-byte.
    text = normalize_markdown(target.read_text(encoding="utf-8"), fix_indent=False)
    return expand_text(text, target.relative_to(ROOT), (*stack, target))


def expand_text(text: str, rel: Path, stack: tuple[Path, ...]) -> str:
    """Expand directives in a text segment (no code fences inside)."""
    literals: list[str] = []

    def mask(m: re.Match[str]) -> str:
        # {{!include:x}} -> literal {{include:x}}, temporarily masked away
        literals.append(m.group(0).replace("{{!", "{{", 1))
        return MASK.format(len(literals) - 1)

    masked = LITERAL_DIRECTIVE_RE.sub(mask, text)
    # Anything still looking like a directive (incl. whitespace variants like
    # "{{ include:... }}") was either malformed or forgot the escape hatch.
    # Probe this fragment's own text only: valid includes are removed and
    # literal directives are already masked. Included fragments are validated
    # by their own expand_text call — restored {{!include:...}} literals from a
    # nested include must not be flagged again here.
    probe = INCLUDE_DIRECTIVE_RE.sub("", masked)
    dangling = re.search(r"\{\{\s*!?\s*include:", probe)
    if dangling:
        raise BuildError(
            f"{rel}: malformed include directive near "
            f"{probe[max(0, dangling.start() - 20):dangling.end() + 20]!r}; "
            f"syntax is {{{{include:do-not-guess}}}} — use "
            f"{{{{!include:...}}}} for literal text"
        )
    out: list[str] = []
    for lineno, line in enumerate(masked.splitlines(keepends=True), start=1):
        out.append(INCLUDE_DIRECTIVE_RE.sub(
            lambda m: expand_include(m.group(1), rel, lineno, stack),
            line,
        ))
    joined = "".join(out)
    collapsed = re.sub(r"(?:\r?\n){3,}", "\n\n", joined)
    for i, literal in enumerate(literals):
        collapsed = collapsed.replace(MASK.format(i), literal)
    return collapsed


def strip_html_comments(text: str) -> str:
    """Remove HTML comments (<!-- ... -->) from a text segment.

    Comments in source files are for contributors; they must never reach the
    built output. Applied to text segments only, so `<!-- -->` examples inside
    fenced code blocks are preserved.
    """
    return HTML_COMMENT_RE.sub("", text)


def render_tool_refs(text: str, client: str) -> str:
    """Expand ``{{tool:<server>:<raw-tool>}}`` placeholders for the target client.

    Open WebUI keeps the registered prefixed tool name (<server>_<tool>).
    opencode runs MCP tools through Code Mode, so the same tool is addressed as
    ``tools["<server>"]["<tool>"]`` inside the execute tool.
    """
    known = set(collect_mcp_server_names())

    def substitute(match: re.Match[str]) -> str:
        server, tool = match.group(1), match.group(2)
        if server not in known:
            raise BuildError(
                f"tool placeholder {match.group(0)!r} names unknown MCP server "
                f"{server!r} (known: {', '.join(sorted(known))})"
            )
        if client == "owui":
            return f"{server}_{tool}"
        if client == "opencode":
            return f'tools["{server}"]["{tool}"]'
        raise BuildError(f"unknown tool-reference client: {client!r}")

    rendered = TOOL_REF_RE.sub(substitute, text)
    dangling = re.search(r"\{\{\s*tool:", rendered)
    if dangling:
        raise BuildError(
            f"malformed tool placeholder near "
            f"{rendered[max(0, dangling.start() - 20):dangling.end() + 20]!r}; "
            f"syntax is {{{{tool:<server>:<raw-tool>}}}}"
        )
    return rendered


def build_file(source: Path) -> str:
    """Expand a source file into its flat prompt content."""
    text = normalize_markdown(source.read_text(encoding="utf-8"))
    parts: list[str] = []
    for kind, seg in split_segments(text):
        if kind == "text":
            parts.append(expand_text(strip_html_comments(seg),
                                     source.relative_to(ROOT), (source.resolve(),)))
        else:
            parts.append(seg)
    body = render_tool_refs("".join(parts), "owui")
    return GENERATED_HEADER.format(source=source.relative_to(ROOT)) + body


def _frontmatter_flat_list(frontmatter: str, key: str) -> list[str]:
    """Read one flat ``key: [a, b]`` line from a system-prompt frontmatter block."""
    match = re.search(rf"^{re.escape(key)}:\s*\[(.*?)\]\s*$", frontmatter, re.M)
    if match is None:
        return []
    return [item.strip().strip("\"'") for item in match.group(1).split(",") if item.strip()]


def collect_mcp_server_names() -> list[str]:
    """MCP server keys from the shared config fragment (simple indentation scan).

    The MCP section lives in src/fundamentals/opencode/config/mcp.jsonc and is
    included by both opencode-client.jsonc and opencode-server.jsonc.
    """
    path = FUNDAMENTALS / "opencode" / "config" / "mcp.jsonc"
    if not path.is_file():
        return []
    names: list[str] = []
    in_mcp = False
    for line in path.read_text(encoding="utf-8").splitlines():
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


def opencode_mcp_permissions(model: str) -> str:
    """Render opencode permission rules from the model's prompt frontmatter.

    The Open WebUI model frontmatter is the base metadata: its ``tool_ids``
    select the MCP servers and ``tool_filter`` lists the bare tool names.
    opencode-specific overrides are optional flat keys:

    - ``opencode_additional_tools``: extra ``server:mcp:<name>`` entries
      appended to the opencode server list;
    - ``opencode_tool_filter``: replaces ``tool_filter`` for opencode.

    Open WebUI ``tool_ids`` naming a server that is not configured in the
    shared opencode MCP config (fundamentals/opencode/config/mcp.jsonc) are
    dropped (with a one-line notice) so a client-only connection
    (e.g. ``uml-mcp-validate``) does not leak into the opencode permission
    list. Opencode denies every known MCP server wildcard and then
    allows only the filtered tool names on the model's own servers; the last
    matching rule wins.
    """
    prompt = SRC / "system-prompt" / f"{model}.md"
    if not prompt.is_file():
        raise BuildError(
            f"opencode MCP permissions source not found: {fmt_path(prompt)} "
            f"(for {{{{opencode_mcp_permissions:{model}}}}})"
        )
    text = prompt.read_text(encoding="utf-8")
    fm_match = FRONTMATTER_RE.match(text)
    if fm_match is None:
        raise BuildError(f"{fmt_path(prompt)}: missing frontmatter for MCP permissions")
    frontmatter = "\n".join(fm_match.group(0).splitlines()[1:-1])
    known_servers = collect_mcp_server_names()
    tool_ids = _frontmatter_flat_list(frontmatter, "tool_ids")
    server_ids: list[str] = []
    for tool_id in tool_ids:
        if not tool_id.startswith("server:mcp:"):
            continue
        server = tool_id[len("server:mcp:"):]
        if server not in known_servers:
            print(f"opencode MCP permissions: dropping Open WebUI tool_id {tool_id!r} "
                  f"for {model} (not configured in the shared opencode MCP config)")
            continue
        if server not in server_ids:
            server_ids.append(server)
    for entry in _frontmatter_flat_list(frontmatter, "opencode_additional_tools"):
        server = entry[len("server:mcp:"):] if entry.startswith("server:mcp:") else entry
        if server not in known_servers:
            raise BuildError(
                f"{fmt_path(prompt)}: opencode_additional_tools names server "
                f"{server!r} which is not configured in the shared opencode MCP "
                f"config (known: {', '.join(known_servers)})"
            )
        if server not in server_ids:
            server_ids.append(server)
    tool_filter = _frontmatter_flat_list(frontmatter, "opencode_tool_filter")
    if not tool_filter:
        tool_filter = _frontmatter_flat_list(frontmatter, "tool_filter")
    if not tool_filter:
        raise BuildError(
            f"{fmt_path(prompt)}: missing tool_filter / opencode_tool_filter "
            f"for {{{{opencode_mcp_permissions:{model}}}}}"
        )
    lines: list[str] = []
    for server in known_servers:
        lines.extend([
            f'  - action: "{server}_*"',
            '    resource: "*"',
            "    effect: deny",
        ])
    for server in server_ids:
        for entry in tool_filter:
            if ":" in entry:
                # Scoped entry: "server:tool" allows the tool on that server
                # only, "server:*" allows every tool of that server.
                scope, _, name = entry.partition(":")
                if scope not in known_servers:
                    raise BuildError(
                        f"{fmt_path(prompt)}: tool filter entry {entry!r} names unknown MCP server "
                        f"{scope!r} (known: {', '.join(known_servers)})"
                    )
                if scope != server:
                    continue
            else:
                scope, name = server, entry
            lines.extend([
                f'  - action: "{scope}_{name}"',
                '    resource: "*"',
                "    effect: allow",
            ])
    return "\n".join(lines)


def expand_jsonc(text: str, rel: Path, stack: tuple[Path, ...]) -> str:
    """Expand ``{{include_jsonc:path}}`` directives in a JSONC config file.

    Targets are partial JSONC fragments under ``src/fundamentals/`` with the
    ``.jsonc`` extension. The substitution is byte-preserving: no markdown
    normalization, no HTML-comment stripping, no blank-line collapsing (JSONC
    layout and ``//`` comments are part of the output). Fragments are joined
    exactly as written, so the fragments and their include sites own the
    surrounding braces, commas and indentation.
    """
    probe = INCLUDE_JSONC_DIRECTIVE_RE.sub("", text)
    dangling = re.search(r"\{\{\s*!?\s*include_jsonc\s*:", probe)
    if dangling:
        raise BuildError(
            f"{rel}: malformed include_jsonc directive near "
            f"{probe[max(0, dangling.start() - 20):dangling.end() + 20]!r}; "
            f"syntax is {{{{include_jsonc:opencode/config/<name>}}}}"
        )

    def include_one(match: re.Match[str], lineno: int) -> str:
        path = normalize_include_path(match.group(1).strip(), rel, lineno)
        target = (FUNDAMENTALS / f"{path}.jsonc").resolve()
        if not target.is_relative_to(FUNDAMENTALS):
            raise BuildError(
                f"{rel}:{lineno}: include_jsonc target escaped fundamentals/ "
                f"({fmt_path(target)})"
            )
        if not target.is_file():
            chain = " -> ".join(fmt_path(p) for p in stack)
            raise BuildError(
                f"{rel}:{lineno}: include_jsonc not found: {path!r} "
                f"(expected at {fmt_path(target)}) [chain: {chain}]"
            )
        if target in stack:
            cycle = " -> ".join(fmt_path(p) for p in (*stack, target))
            raise BuildError(f"{rel}:{lineno}: include_jsonc cycle: {cycle}")
        body = target.read_text(encoding="utf-8").rstrip("\n")
        return expand_jsonc(body, target.relative_to(ROOT), (*stack, target))

    out: list[str] = []
    for lineno, line in enumerate(text.splitlines(keepends=True), start=1):
        out.append(INCLUDE_JSONC_DIRECTIVE_RE.sub(
            lambda match: include_one(match, lineno), line,
        ))
    return "".join(out)


def build_config_file(source: Path) -> str:
    """Expand a config-tree source file (src/opencode/*).

    Markdown files get include expansion but NO generated header (agents/*.md
    must start with their frontmatter; AGENTS.md feeds the system prompt).
    HTML comments are stripped pre-expansion, like every other tree — opencode
    injects AGENTS.md verbatim into the LLM context, so only instructions may
    reach it.
    JSONC config files expand ``{{include_jsonc:...}}`` directives from
    src/fundamentals/ (byte-preserving, comments kept); other non-markdown
    files (plugins, patches) are copied verbatim.
    """
    if source.suffix == ".md":
        text = normalize_markdown(source.read_text(encoding="utf-8"),
                                  fix_indent=False)
        parts: list[str] = []
        for kind, seg in split_segments(text):
            if kind == "text":
                parts.append(expand_text(strip_html_comments(seg),
                                         source.relative_to(ROOT), (source.resolve(),)))
            else:
                parts.append(seg)
        rendered = "".join(parts)
        rendered = OPENCODE_PERMISSIONS_RE.sub(
            lambda match: opencode_mcp_permissions(match.group(1)), rendered
        )
        return render_tool_refs(rendered, "opencode")
    if source.suffix == ".jsonc":
        return expand_jsonc(source.read_text(encoding="utf-8"),
                            source.relative_to(ROOT), (source.resolve(),))
    return source.read_text(encoding="utf-8")


def collect_prompt_sources() -> list[Path]:
    """All buildable prompt source files (scenario prompts under src/), sorted.

    Fundamentals fragments (`src/fundamentals/`) and the config tree
    (`src/opencode/`) are excluded — they exist to be pulled in via
    {{include:...}} / built as a config tree, never as standalone prompts.
    """
    if not SRC.is_dir():
        return []
    return sorted(
        p for p in SRC.rglob("*.md")
        if FUNDAMENTALS not in p.parents and CONFIG_SRC not in p.parents
    )


def collect_config_sources() -> list[Path]:
    """All config-tree source files under src/opencode/ (md + verbatim), sorted."""
    if not CONFIG_SRC.is_dir():
        return []
    return sorted(p for p in CONFIG_SRC.rglob("*") if p.is_file())


def output_for_prompt(source: Path) -> Path:
    """dist/ mirrors src/ (the 'src/' prefix is dropped, .prompt.md appended)."""
    return DIST / source.relative_to(SRC).with_suffix(".prompt.md")


def output_for_config(source: Path) -> Path:
    """dist/opencode/ mirrors src/opencode/ with exact filenames."""
    return DIST / source.relative_to(SRC)


SYSTEM_PROMPT_SRC = SRC / "system-prompt"
COMMAND_INCLUDE_MAP = {
    "chat-file-tools": "opencode/file-access",
    "openwebui/delegation": "opencode/delegation",
}
COMMAND_SLUG_RE = re.compile(r"[^A-Za-z0-9_-]+")
COMMAND_PLACEHOLDER_RE = re.compile(r"\{\{\s*([A-Za-z][A-Za-z0-9_ ()/-]*)\s*\}\}")


def slugify_command(stem: str) -> str:
    slug = COMMAND_SLUG_RE.sub("-", stem).strip("-").lower()
    if not slug:
        raise BuildError(f"cannot derive an opencode command slug from {stem!r}")
    return slug


def _source_frontmatter(text: str) -> tuple[dict, str]:
    """Parse flat frontmatter from a prompt source (same subset as sync-owui)."""
    match = FRONTMATTER_RE.match(text)
    if match is None:
        return {}, text
    meta: dict = {}
    for raw in match.group(0).splitlines()[1:-1]:
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            meta[key.strip()] = (
                [item.strip().strip("'\"") for item in inner.split(",") if item.strip()]
                if inner else []
            )
        else:
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                value = value[1:-1]
            meta[key.strip()] = value
    return meta, text[match.end():]


def _yaml_scalar(value: str) -> str:
    value = str(value)
    if (not value or any(c in value for c in ':#\n\"\'{}[]')
            or value[0] in "-?*&!|>@`" or value.strip() != value):
        return json.dumps(value, ensure_ascii=False)
    return value


# Hidden maintenance agents configured in the shared opencode config
# (`agents.title`, `agents.compaction`) are not valid command targets.
HIDDEN_OPENCODE_AGENTS = {"title", "compaction"}


def opencode_agent_names() -> set[str]:
    """Agent names available to commands (files in src/opencode/agents/)."""
    agent_dir = CONFIG_SRC / "agents"
    if not agent_dir.is_dir():
        return set()
    return {p.stem for p in agent_dir.glob("*.md")} - HIDDEN_OPENCODE_AGENTS


def _render_opencode_command_body(body: str, source: Path) -> str:
    parts: list[str] = []
    for kind, seg in split_segments(body):
        if kind == "code":
            parts.append(seg)
            continue
        seg = strip_html_comments(seg)
        for src_inc, dst_inc in COMMAND_INCLUDE_MAP.items():
            seg = seg.replace(
                "{{include:" + src_inc + "}}",
                "{{include:" + dst_inc + "}}",
            )
        parts.append(expand_text(seg, source.relative_to(ROOT), (source.resolve(),)))
    rendered = render_tool_refs("".join(parts), "opencode")
    segs = split_segments(rendered)
    names: list[str] = []
    for kind, seg in segs:
        if kind != "text":
            continue
        for match in COMMAND_PLACEHOLDER_RE.finditer(seg):
            name = match.group(1)
            if name not in names:
                names.append(name)
    if not names:
        return rendered
    if len(names) == 1:
        mapping = {names[0]: "$ARGUMENTS"}
    else:
        mapping = {name: f"${i + 1}" for i, name in enumerate(names)}
    out: list[str] = []
    for kind, seg in segs:
        if kind == "text":
            seg = COMMAND_PLACEHOLDER_RE.sub(lambda m: mapping[m.group(1)], seg)
        out.append(seg)
    return "".join(out)


def build_opencode_command(source: Path) -> tuple[str, str] | None:
    raw = source.read_text(encoding="utf-8")
    meta, _ = _source_frontmatter(raw)
    if str(meta.get("opencode_command", "")).strip().lower() == "false":
        return None
    normalized = normalize_markdown(raw)
    _, body = _source_frontmatter(normalized)
    rendered = _render_opencode_command_body(body, source).strip("\n") + "\n"
    slug = slugify_command(source.stem)
    description = meta.get("description") or source.stem.replace("-", " ").replace("_", " ")
    agent = str(meta.get("agent") or "").strip()
    frontmatter = [f"description: {_yaml_scalar(description)}"]
    if agent:
        if agent not in opencode_agent_names():
            raise BuildError(
                f"{fmt_path(source)}: unknown opencode agent {agent!r} "
                f"(no {fmt_path(CONFIG_SRC / 'agents')}/{agent}.md)"
            )
        frontmatter.append(f"agent: {_yaml_scalar(agent)}")
    content = (
        "---\n"
        + "\n".join(frontmatter)
        + "\n---\n\n"
        + rendered
    )
    return slug, content


def collect_opencode_command_outputs() -> dict[Path, str]:
    """Generated opencode commands, keyed by output path."""
    prompt_sources = [
        p for p in collect_prompt_sources() if SYSTEM_PROMPT_SRC not in p.parents
    ]
    hand_dir = CONFIG_SRC / "commands"
    handwritten = {p.stem: p for p in sorted(hand_dir.glob("*.md"))} if hand_dir.is_dir() else {}
    outputs: dict[Path, str] = {}
    by_slug: dict[str, Path] = {}
    for source in prompt_sources:
        result = build_opencode_command(source)
        if result is None:
            continue
        slug, content = result
        if slug in handwritten:
            raise BuildError(
                f"opencode command collision: {fmt_path(source)} and "
                f"{fmt_path(handwritten[slug])} both produce /{slug}"
            )
        if slug in by_slug:
            raise BuildError(
                f"opencode command collision: {fmt_path(by_slug[slug])} and "
                f"{fmt_path(source)} both produce /{slug}"
            )
        by_slug[slug] = source
        outputs[DIST / "opencode" / "commands" / f"{slug}.md"] = content
    return outputs


def is_config_runtime_path(rel: Path) -> bool:
    """True when `rel` (relative to dist/opencode/) is runtime state, not output."""
    if not rel.parts:
        return False
    top = rel.parts[0]
    return any(fnmatch.fnmatchcase(top, entry) for entry in CONFIG_RUNTIME_ENTRIES)


def config_orphan_candidates(out_dir: Path) -> set[Path]:
    """Files under `out_dir` that were not built — runtime state excluded."""
    if not out_dir.exists():
        return set()
    return {
        p for p in out_dir.rglob("*")
        if p.is_file() and not is_config_runtime_path(p.relative_to(out_dir))
    }


def remove_empty_parents(path: Path, stop: Path) -> None:
    """Remove now-empty directories from `path.parent` up to (not including) `stop`."""
    parent = path.parent
    while parent != stop and stop in parent.parents:
        try:
            parent.rmdir()  # only succeeds when empty
        except OSError:
            return
        parent = parent.parent


def build(sources: list[Path], config_sources: list[Path],
          only: str | None = None,
          prune: bool = False) -> tuple[list[Path], list[Path], list[Path]]:
    """Build into dist/.

    Returns (written, removed, orphans_left). Deletion is opt-in (`prune`):
    without it every orphan is reported in `orphans_left` and left untouched,
    so no user file can disappear silently.
    """
    written: list[Path] = []
    removed: list[Path] = []
    orphans_left: list[Path] = []
    built: dict[Path, str] = {}
    for source in sources:
        if only and only not in str(source.relative_to(ROOT)):
            continue
        built[source] = build_file(source)
    for source in config_sources:
        if only and only not in str(source.relative_to(ROOT)):
            continue
        built[source] = build_config_file(source)
    generated_commands = collect_opencode_command_outputs() if only is None else {}
    for source, content in built.items():
        out = output_for_config(source) if source in config_sources else output_for_prompt(source)
        needs_write = not out.exists() or out.read_text(encoding="utf-8") != content
        if needs_write:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(content, encoding="utf-8")
            written.append(out)
    for out, content in generated_commands.items():
        needs_write = not out.exists() or out.read_text(encoding="utf-8") != content
        if needs_write:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(content, encoding="utf-8")
            written.append(out)
    if not only:
        existing = set(DIST.rglob("*.prompt.md")) if DIST.exists() else set()
        expected = {output_for_prompt(s) for s in built if s in sources}
        for orphan in sorted(existing - expected):
            if not prune:
                orphans_left.append(orphan)
                continue
            orphan.unlink()
            removed.append(orphan)
            remove_empty_parents(orphan, DIST)
        config_out = DIST / CONFIG_SRC.relative_to(SRC)
        config_expected = {output_for_config(s) for s in built if s in config_sources} | set(generated_commands)
        for orphan in sorted(config_orphan_candidates(config_out) - config_expected):
            if not prune:
                orphans_left.append(orphan)
                continue
            orphan.unlink()
            removed.append(orphan)
            remove_empty_parents(orphan, config_out)
    return written, removed, orphans_left


def check(sources: list[Path], config_sources: list[Path],
          only: str | None = None) -> list[str]:
    """Report staleness as a list of problems (empty = up to date)."""
    problems: list[str] = []
    built: dict[Path, str] = {}
    for source in sources:
        if only and only not in str(source.relative_to(ROOT)):
            continue
        built[source] = build_file(source)
    for source in config_sources:
        if only and only not in str(source.relative_to(ROOT)):
            continue
        built[source] = build_config_file(source)
    for source, content in built.items():
        out = output_for_config(source) if source in config_sources else output_for_prompt(source)
        if not out.is_file():
            problems.append(f"missing: {fmt_path(out)}")
        elif out.read_text(encoding="utf-8") != content:
            problems.append(f"stale: {fmt_path(out)} (run python3 build-prompts.py)")
    generated_commands = collect_opencode_command_outputs() if only is None else {}
    for out, content in generated_commands.items():
        if not out.is_file():
            problems.append(f"missing: {fmt_path(out)}")
        elif out.read_text(encoding="utf-8") != content:
            problems.append(f"stale: {fmt_path(out)} (run python3 build-prompts.py)")
    if not only:
        existing = set(DIST.rglob("*.prompt.md")) if DIST.exists() else set()
        expected = {output_for_prompt(s) for s in built if s in sources}
        for orphan in sorted(existing - expected):
            problems.append(f"orphan: {fmt_path(orphan)} (source removed?)")
        config_out = DIST / CONFIG_SRC.relative_to(SRC)
        config_expected = {output_for_config(s) for s in built if s in config_sources} | set(generated_commands)
        for orphan in sorted(config_orphan_candidates(config_out) - config_expected):
            problems.append(f"orphan: {fmt_path(orphan)} (source removed?)")
    return problems


def self_test() -> int:
    """Exercise the orphan-pruning policy against a throwaway tree and the real dist/.

    Guards the invariant that matters most: a symlinked ~/.config/opencode keeps
    node_modules/ and .secrets/ inside dist/opencode/, and no build may eat them.
    """
    import tempfile

    failures: list[str] = []

    def expect(condition: bool, label: str) -> None:
        if not condition:
            failures.append(label)

    # 1. Path classification.
    expect(is_config_runtime_path(Path("node_modules/pkg/index.js")),
           "nested node_modules recognised as runtime state")
    expect(is_config_runtime_path(Path(".secrets/key")),
           ".secrets recognised as runtime state")
    expect(is_config_runtime_path(Path("package-lock.json")),
           "lockfile recognised as runtime state")
    expect(is_config_runtime_path(Path(".gitignore")),
           "opencode's own .gitignore recognised as runtime state")
    expect(is_config_runtime_path(Path("opencode.jsonc")),
           "per-machine opencode.jsonc selector symlink recognised as runtime state")
    expect(is_config_runtime_path(Path("service-fix-stale-jobs-restart-v2.7.json")),
           "versioned service state matched by the service-*.json pattern")
    expect(not is_config_runtime_path(Path("agents/copilot.md")),
           "built output not mistaken for runtime state")

    # 2. Pruning on a throwaway tree: only orphans are candidates, and they go
    #    only when the caller prunes.
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "opencode"
        (out / "node_modules" / "pkg").mkdir(parents=True)
        (out / "node_modules" / "pkg" / "index.js").write_text("x")
        (out / ".secrets").mkdir()
        (out / ".secrets" / "key").write_text("k")
        (out / "package-lock.json").write_text("{}")
        (out / "agents").mkdir()
        (out / "agents" / "kept.md").write_text("kept")
        (out / "stale.md").write_text("stale")
        (out / "olddir").mkdir()
        (out / "olddir" / "orphan.md").write_text("orphan")

        expected = {out / "agents" / "kept.md"}
        candidates = sorted(config_orphan_candidates(out) - expected)
        expect(candidates == [out / "olddir" / "orphan.md", out / "stale.md"],
               f"candidates are exactly the built orphans (got {candidates})")

        for orphan in candidates:
            orphan.unlink()
            remove_empty_parents(orphan, out)
        expect(not (out / "stale.md").exists(), "prune removes the orphan")
        expect(not (out / "olddir").exists(), "prune removes the emptied directory")
        expect((out / "node_modules" / "pkg" / "index.js").exists(),
               "prune keeps node_modules")
        expect((out / ".secrets" / "key").exists(), "prune keeps .secrets")
        expect((out / "package-lock.json").exists(), "prune keeps the lockfile")
        expect((out / "agents" / "kept.md").exists(), "prune keeps expected output")

    # 3. Integration: a real non-pruning build neither deletes nor reports the
    #    runtime probes it finds in dist/opencode/.
    config_out = DIST / CONFIG_SRC.relative_to(SRC)
    probes = [config_out / "node_modules" / ".self-test" / "probe.js",
              config_out / ".secrets" / ".self-test-key"]
    try:
        for probe in probes:
            probe.parent.mkdir(parents=True, exist_ok=True)
            probe.write_text("probe")
        _, removed, orphans_left = build(collect_prompt_sources(),
                                         collect_config_sources(), prune=False)
        expect(all(probe.exists() for probe in probes),
               "build left the runtime probes in place")
        expect(not any(p in probes for p in removed), "build removed no probe")
        expect(not any(p in probes for p in orphans_left),
               "build reported no runtime probe as an orphan")
    finally:
        for probe in probes:
            probe.unlink(missing_ok=True)
        # rmdir (never rmtree) from the deepest level up, so a real .secrets/
        # directory can never be lost and a pre-existing node_modules stays.
        for parent in [config_out / "node_modules" / ".self-test",
                       config_out / "node_modules",
                       config_out / ".secrets"]:
            try:
                parent.rmdir()
            except OSError:
                pass  # not empty — it holds the user's own files

    if failures:
        print("self-test FAILED:", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1
    print("self-test OK — runtime state is never pruned.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Expand {{include:...}} directives into flat prompts in dist/. "
            "Include paths are relative to fundamentals/."
        ),
        epilog=(
            "Examples:\n"
            "  python3 build-prompts.py                rebuild all prompts\n"
            "  python3 build-prompts.py --check        verify dist/ is up to date\n"
            "  python3 build-prompts.py --prune        also delete orphaned dist/ files\n"
            "  python3 build-prompts.py --self-test    check the pruning policy\n"
            "  python3 build-prompts.py -f Help        rebuild only matching files\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--check", action="store_true",
                        help="verify dist/ is up to date; exit 1 if not")
    parser.add_argument("--prune", action="store_true",
                        help="delete dist/ files whose source is gone (default: warn only)")
    parser.add_argument("--self-test", action="store_true",
                        help="verify that runtime state in dist/opencode/ is never pruned")
    parser.add_argument("-f", "--file", metavar="SUBSTR", default=None,
                        help="only build source files whose relative path contains SUBSTR")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    try:
        sources = collect_prompt_sources()
        config_sources = collect_config_sources()
        if args.check:
            problems = check(sources, config_sources, only=args.file)
            if problems:
                print("dist/ is OUT OF DATE:", file=sys.stderr)
                for p in problems:
                    print(f"  - {p}", file=sys.stderr)
                return 1
            print("dist/ is up to date.")
            return 0
        written, removed, orphans_left = build(sources, config_sources,
                                               only=args.file, prune=args.prune)
        for w in written:
            print(f"wrote {fmt_path(w)}")
        for r in removed:
            print(f"removed {fmt_path(r)}")
        if orphans_left:
            print("warning: orphaned files left in dist/ (source removed?):",
                  file=sys.stderr)
            for orphan in orphans_left:
                print(f"  - {fmt_path(orphan)}  (run with --prune to delete)",
                      file=sys.stderr)
        if not written and not removed and not orphans_left:
            print("nothing to do — dist/ is up to date.")
        return 0
    except BuildError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
