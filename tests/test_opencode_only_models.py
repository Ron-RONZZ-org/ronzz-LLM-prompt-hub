"""Guard: ``owui_compatible: false`` keeps a model out of Open WebUI.

The flag sits in the model frontmatter, next to the other model metadata. The
Open WebUI sync skips such a model, so it is never created there (and a model
that flips from true to false is pruned on the next run). The prompt-hub build
still expands the model, and the opencode agent still takes its permissions
from its frontmatter.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SYSTEM_DIST = DIST / "system-prompt"

# opencode-only models (system-prompt stem).
OPENCODE_ONLY = ["veramiko-lego-builder"]


def load_sync_module():
    spec = importlib.util.spec_from_file_location("sync_owui_module", ROOT / "sync-owui.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class OpencodeOnlyModels(unittest.TestCase):
    def test_flag_semantics(self):
        module = load_sync_module()
        self.assertTrue(module.owui_compatible({}))
        self.assertTrue(module.owui_compatible({"owui_compatible": "true"}))
        self.assertFalse(module.owui_compatible({"owui_compatible": "false"}))
        self.assertFalse(module.owui_compatible({"owui_compatible": "False"}))

    def test_sync_does_not_publish_opencode_only_models(self):
        module = load_sync_module()
        models = module.collect_models()
        for stem in OPENCODE_ONLY:
            self.assertNotIn(stem, models, f"{stem} must not be published to Open WebUI")

    def test_opencode_only_models_are_built(self):
        for stem in OPENCODE_ONLY:
            built = SYSTEM_DIST / f"{stem}.prompt.md"
            self.assertTrue(built.is_file(), f"{built} was not built")
            text = built.read_text(encoding="utf-8")
            self.assertIn("owui_compatible: false", text, f"{built} lost its flag")

    def test_public_models_are_still_published(self):
        module = load_sync_module()
        models = module.collect_models()
        self.assertIn("veramiko-geogebra", models)
        self.assertIn("veramiko-plantuml", models)
        self.assertIn("veramiko-reviewer", models)
        self.assertIn("veramiko-editor", models)
        self.assertNotIn("ronzzwikireviewer", models)


if __name__ == "__main__":
    unittest.main()
