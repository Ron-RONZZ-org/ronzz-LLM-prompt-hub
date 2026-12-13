"""Guard the ``builtin_tools`` allow-list parsing in ``sync-owui.py``.

``sync-owui.py`` imports only the standard library, so it can be loaded by
path from the pure-stdlib test suite.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_sync():
    spec = importlib.util.spec_from_file_location("sync_owui", ROOT / "sync-owui.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = _load_sync()


class BuiltinToolsTest(unittest.TestCase):
    def test_absent_keeps_owui_defaults(self):
        self.assertEqual(sync.parse_builtin_tools(Path("x.md"), {}), {})

    def test_allow_list_disables_every_unlisted_category(self):
        result = sync.parse_builtin_tools(
            Path("x.md"), {"builtin_tools": ["subagents", "files"]}
        )
        self.assertEqual(set(result), set(sync.KNOWN_BUILTIN_TOOLS))
        self.assertTrue(result["subagents"])
        self.assertTrue(result["files"])
        self.assertFalse(result["web_search"])
        self.assertFalse(result["code_interpreter"])

    def test_unknown_name_is_a_hard_error(self):
        with self.assertRaises(sync.SyncError):
            sync.parse_builtin_tools(Path("x.md"), {"builtin_tools": ["subagents", "nope"]})

    def test_non_list_is_a_hard_error(self):
        with self.assertRaises(sync.SyncError):
            sync.parse_builtin_tools(Path("x.md"), {"builtin_tools": "subagents"})


if __name__ == "__main__":
    unittest.main()
