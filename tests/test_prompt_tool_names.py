"""Guard: the tool-using prompts name every MCP tool by its full prefixed name.

The connection prefix (``mediawiki-mcp_``, ``pdf-figures_``, ``paper-search_``,
``paper-search-scihub_``, …) is part of an MCP tool's registered name. A model
that calls a bare name (``embeddable-describe-entity-type``) gets
``Tool "…" not found`` from Open WebUI, which it then reports as "disabled".

The ``tool_filter`` frontmatter intentionally keeps the bare names: it is
matched against the server's ``raw_name`` by ``apply_tool_filter``. Only the
prompt body is checked.

Run after ``python3 build-prompts.py`` (the sync workflow builds first).
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "system-prompt"

PROMPTS = [
    "veramiko-librarian.prompt.md",
    "veramiko-bibliographer.prompt.md",
    "veramiko-statistician.prompt.md",
    "ronzzwikicowriter.prompt.md",
    "veramiko-interactive.prompt.md",
    "veramiko-geogebra.prompt.md",
    "veramiko-illustrator.prompt.md",
    "veramiko-animator.prompt.md",
    "veramiko-plotter.prompt.md",
    "veramiko-plantuml.prompt.md",
    "veramiko-semantics.prompt.md",
]

# Every MCP tool these prompts may mention, by its bare server-side name.
BARE_TOOL_NAMES = frozenset(
    """
    wikibase-search-entities wikibase-get-entity wikibase-query
    wikibase-add-statement wikibase-edit-entity wikibase-remove-statement wikibase-setsitelink
    embeddable-authority-search embeddable-resolve-authors
    embeddable-describe-entity-type embeddable-add-semantic-entity
    embeddable-add-citation-source embeddable-add-special-content
    embeddable-get-embed-content embeddable-dataset-upsert
    embeddable-dataset-status embeddable-dataset-query
    citation-get-citation
    get-page get-pages search-page search-page-by-prefix parse-wikitext
    get-file-info get-file-content get-file-text get-file get-file-data
    upload-file update-file upload-file-from-url update-file-from-url
    create-page update-page delete-page move-page protect-page undelete-page
    get-links-here get-category-members get-page-history get-recent-changes
    get-revision compare-pages get-site-info image-search render-svg whoami
    add-wiki animation-create animation-update geogebra-create geogebra-update
    law-cite law-get law-search
    list_pdf_figures extract_pdf_figure render_pdf_region extract_pdf_table
    search_papers get_crossref_paper_by_doi search_unpaywall get_citing_papers
    get_referenced_papers read_arxiv_paper read_biorxiv_paper
    read_medrxiv_paper read_iacr_paper read_semantic_paper
    download_with_fallback download_scihub extract_sections
    validate_uml list_diagram_types
    """.split()
)

GENERATED_HEADER_RE = re.compile(r"\A(?:<!--[^\n]*-->\n)*\n?")
FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)


def body(text: str) -> str:
    text = GENERATED_HEADER_RE.sub("", text, count=1)
    return FRONTMATTER_RE.sub("", text, count=1)


class PromptToolNames(unittest.TestCase):
    def test_no_bare_mcp_tool_names_in_body(self):
        offenders: list[str] = []
        for name in PROMPTS:
            path = DIST / name
            self.assertTrue(path.is_file(), f"missing built prompt: {path}")
            text = body(path.read_text(encoding="utf-8"))
            for tool in BARE_TOOL_NAMES:
                if re.search(rf"(?<![\w-]){re.escape(tool)}(?![\w-])", text):
                    offenders.append(f"{name}: {tool}")
        self.assertEqual(
            offenders,
            [],
            "bare MCP tool names in a prompt body (use the prefixed name, e.g. "
            "mediawiki-mcp_<tool>):\n  " + "\n  ".join(offenders),
        )


if __name__ == "__main__":
    unittest.main()
