"""Regression tests for include expansion in ``build-prompts.py``.

Covers the escape hatch (``{{!include:...}}``) when it appears inside an
included fragment: the literal it restores must survive the outer expansion
without being flagged as a malformed directive.
"""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_build_prompts():
    spec = importlib.util.spec_from_file_location("build_prompts", ROOT / "build-prompts.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bp = _load_build_prompts()


class ExpandTextTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        tmp = Path(self._tmp.name)
        self._old_root = bp.ROOT
        self._old_fundamentals = bp.FUNDAMENTALS
        bp.ROOT = tmp
        bp.FUNDAMENTALS = tmp / "fundamentals"
        bp.FUNDAMENTALS.mkdir()
        self.rel = Path("test.md")

    def tearDown(self) -> None:
        bp.ROOT = self._old_root
        bp.FUNDAMENTALS = self._old_fundamentals
        self._tmp.cleanup()

    def _expand(self, text: str) -> str:
        return bp.expand_text(text, self.rel, (self.rel.resolve(),))

    def test_literal_directive_expands_to_include_text(self):
        self.assertEqual(self._expand("A {{!include:x}} B"), "A {{include:x}} B")

    def test_literal_directive_inside_included_fragment(self):
        (bp.FUNDAMENTALS / "inner.md").write_text("outer literal: {{!include:x}}\n", encoding="utf-8")
        (bp.FUNDAMENTALS / "outer.md").write_text("{{include:inner}}\n", encoding="utf-8")
        out = self._expand("{{include:outer}}\n")
        self.assertIn("outer literal: {{include:x}}", out)
        self.assertNotIn("{{!include:", out)

    def test_malformed_directives_still_raise(self):
        for bad in ("{{ include:x }}", "{{! include:x}}", "{{include:"):
            with self.subTest(bad=bad), self.assertRaises(bp.BuildError):
                self._expand(bad + "\n")


class OpencodeCommandAgentTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        tmp = Path(self._tmp.name)
        self._old_root = bp.ROOT
        self._old_fundamentals = bp.FUNDAMENTALS
        self._old_config = bp.CONFIG_SRC
        bp.ROOT = tmp
        bp.FUNDAMENTALS = tmp / "src" / "fundamentals"
        bp.CONFIG_SRC = tmp / "src" / "opencode"
        bp.FUNDAMENTALS.mkdir(parents=True)
        (bp.CONFIG_SRC / "agents").mkdir(parents=True)
        (bp.CONFIG_SRC / "agents" / "bibliographer.md").write_text("---\ndescription: x\n---\n", encoding="utf-8")

    def tearDown(self) -> None:
        bp.ROOT = self._old_root
        bp.FUNDAMENTALS = self._old_fundamentals
        bp.CONFIG_SRC = self._old_config
        self._tmp.cleanup()

    def _build(self, body: str) -> str:
        source = bp.ROOT / "src" / "some-prompt.md"
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text(body, encoding="utf-8")
        result = bp.build_opencode_command(source)
        self.assertIsNotNone(result)
        return result[1]

    def test_agent_line_omitted_when_source_declares_none(self):
        out = self._build("Do the thing.\n")
        self.assertTrue(out.startswith("---\ndescription: some prompt\n---\n\n"))
        self.assertNotIn("\nagent:", out)

    def test_declared_agent_is_emitted(self):
        out = self._build("---\nagent: bibliographer\ndescription: cite it\n---\n\nCite it.\n")
        self.assertIn("\nagent: bibliographer\n", out)

    def test_unknown_agent_fails_the_build(self):
        with self.assertRaises(bp.BuildError) as ctx:
            self._build("---\nagent: does-not-exist\n---\n\nBody.\n")
        self.assertIn("does-not-exist", str(ctx.exception))


class ExpandJsoncTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        tmp = Path(self._tmp.name)
        self._old_root = bp.ROOT
        self._old_fundamentals = bp.FUNDAMENTALS
        bp.ROOT = tmp
        bp.FUNDAMENTALS = tmp / "fundamentals"
        (bp.FUNDAMENTALS / "opencode" / "config").mkdir(parents=True)
        self.rel = Path("src/opencode/opencode-client.jsonc")

    def tearDown(self) -> None:
        bp.ROOT = self._old_root
        bp.FUNDAMENTALS = self._old_fundamentals
        self._tmp.cleanup()

    def _expand(self, text: str) -> str:
        return bp.expand_jsonc(text, self.rel, (self.rel.resolve(),))

    def test_includes_fragment_verbatim(self):
        (bp.FUNDAMENTALS / "opencode" / "config" / "x.jsonc").write_text(
            '  // keep this comment\n  "a": "b"', encoding="utf-8")
        self.assertEqual(self._expand('{\n{{include_jsonc:opencode/config/x}}\n}\n'),
                         '{\n  // keep this comment\n  "a": "b"\n}\n')

    def test_missing_fragment_fails(self):
        with self.assertRaises(bp.BuildError):
            self._expand("{{include_jsonc:opencode/config/nope}}\n")

    def test_include_cycle_fails(self):
        (bp.FUNDAMENTALS / "opencode" / "config" / "self.jsonc").write_text(
            "{{include_jsonc:opencode/config/self}}", encoding="utf-8")
        with self.assertRaises(bp.BuildError):
            self._expand("{{include_jsonc:opencode/config/self}}\n")

    def test_malformed_directive_fails(self):
        with self.assertRaises(bp.BuildError):
            self._expand("{{ include_jsonc:opencode/config/x }}\n")


if __name__ == "__main__":
    unittest.main()
