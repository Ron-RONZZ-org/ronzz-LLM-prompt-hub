"""Guard: the opencode config is split into client and server variants.

Both variants are built from the same fragments under
``src/fundamentals/opencode/config/`` and must stay identical except for the
git permission fragment: the client is strict (destructive git commands ask),
the server is loose (they are allowed), and force pushes to shared remotes ask
in both.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "opencode"
CLIENT = DIST / "opencode-client.jsonc"
SERVER = DIST / "opencode-server.jsonc"

LOOSENED_GIT_RULES = [
    "git reset --hard*",
    "git clean -f*",
    "git checkout -- *",
    "git checkout -B*",
    "git stash drop*",
    "git stash clear*",
    "git stash pop*",
    "git stash apply*",
    "git rm -r*",
    "git filter-branch*",
    "git branch -D*",
]
FORCE_PUSH_RULES = ["git push --force*", "git push -f*"]


def strip_jsonc(text: str) -> str:
    """Convert JSONC to JSON: drop // and /* */ comments, trailing commas."""
    out: list[str] = []
    i = 0
    in_string = False
    while i < len(text):
        ch = text[i]
        if in_string:
            out.append(ch)
            if ch == "\\" and i + 1 < len(text):
                out.append(text[i + 1])
                i += 2
                continue
            if ch == '"':
                in_string = False
            i += 1
            continue
        if ch == '"':
            in_string = True
            out.append(ch)
            i += 1
            continue
        if text.startswith("//", i):
            end = text.find("\n", i)
            i = len(text) if end == -1 else end
            continue
        if text.startswith("/*", i):
            end = text.find("*/", i + 2)
            if end == -1:
                raise AssertionError("unterminated block comment")
            i = end + 2
            continue
        out.append(ch)
        i += 1
    without_comments = "".join(out)
    return re.sub(r",(\s*[}\]])", r"\1", without_comments)


def load(path: Path) -> dict:
    return json.loads(strip_jsonc(path.read_text(encoding="utf-8")))


class OpencodeConfigVariantsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not CLIENT.is_file() or not SERVER.is_file():
            raise AssertionError(
                "run `python3 build-prompts.py` before the tests "
                f"(missing {CLIENT} or {SERVER})"
            )
        cls.client_text = CLIENT.read_text(encoding="utf-8")
        cls.server_text = SERVER.read_text(encoding="utf-8")
        cls.client = load(CLIENT)
        cls.server = load(SERVER)

    def test_both_variants_parse_and_expand(self) -> None:
        for name, path in (("client", CLIENT), ("server", SERVER)):
            self.assertNotIn("{{include_jsonc", path.read_text(encoding="utf-8"), name)
        self.assertIn("$schema", self.client)
        self.assertIn("$schema", self.server)

    def test_header_comments_document_the_posture(self) -> None:
        self.assertIn("CLIENT variant", self.client_text)
        self.assertIn("STRICT", self.client_text)
        self.assertIn("opencode-server.jsonc", self.client_text)
        self.assertIn("SERVER variant", self.server_text)
        self.assertIn("LOOSE", self.server_text)
        self.assertIn("RISK", self.server_text)
        self.assertIn("opencode-client.jsonc", self.server_text)

    def test_shared_sections_identical(self) -> None:
        for key in ("plugins", "mcp", "provider", "experimental",
                    "default_agent", "model", "agents"):
            with self.subTest(key=key):
                self.assertEqual(self.client[key], self.server[key])
        for key in ("external_directory", "edit"):
            with self.subTest(key=key):
                self.assertEqual(
                    self.client["permission"][key], self.server["permission"][key]
                )

    def test_git_permission_delta_is_exactly_the_planned_set(self) -> None:
        c = self.client["permission"]["bash"]
        s = self.server["permission"]["bash"]
        self.assertEqual(set(c), set(s))
        changed = {k for k in c if c[k] != s[k]}
        self.assertEqual(changed, set(LOOSENED_GIT_RULES))
        for rule in LOOSENED_GIT_RULES:
            self.assertEqual(c[rule], "ask", rule)
            self.assertEqual(s[rule], "allow", rule)
        self.assertEqual(c["git worktree add*"], "allow")
        self.assertEqual(s["git worktree add*"], "allow")

    def test_force_push_asks_in_both_variants(self) -> None:
        for variant in (self.client, self.server):
            for rule in FORCE_PUSH_RULES:
                self.assertEqual(variant["permission"]["bash"][rule], "ask", rule)

    def test_non_git_destructive_commands_stay_gated_in_both(self) -> None:
        for rule in ("sudo *", "rm -*f*", "docker system prune -af*",
                     "chmod -R 0*", "kill -9*"):
            with self.subTest(rule=rule):
                self.assertEqual(self.client["permission"]["bash"][rule], "ask")
                self.assertEqual(self.server["permission"]["bash"][rule], "ask")


if __name__ == "__main__":
    unittest.main()
