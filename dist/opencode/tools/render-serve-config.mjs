#!/usr/bin/env node
/**
 * render-serve-config.mjs — derive the server (opencode serve) override from
 * src/opencode/opencode-server.jsonc not by hand-editing a duplicate.
 *
 * Server delta (everything else identical to the server config variant):
 *   - mediawiki-mcp: remote HTTP MCP → the neutral `mediawiki-mcp-writer`
 *     container in the "mcp" compose project (/opt/mcp, network "mcp";
 *     moved out of the Open WebUI project on 2026-12-30).
 *   - svg-mcp, pdf-figures, uml-mcp, playwright, tika, legal-*: the shared
 *     MCP containers in the same "mcp" project, through Code Mode (default),
 *     no duplicate processes.
 *   - context7: disabled on the server (held).
 *
 * `plugins` is omitted from the override: the shared config in
 * OPENCODE_CONFIG_DIR already declares it, and relative plugin paths resolve
 * against the override's own directory (/etc/opencode-serve/), not the base
 * config's.
 *
 * Usage:
 *   node tools/render-serve-config.mjs [output.json]
 * Without an argument it prints the JSON to stdout.
 */
import { readFileSync, writeFileSync } from "node:fs"
import { dirname, resolve } from "node:path"
import { fileURLToPath } from "node:url"
import { parse } from "jsonc-parser"

const here = dirname(fileURLToPath(import.meta.url))
const source = resolve(here, "..", "opencode-server.jsonc")

const cfg = parse(readFileSync(source, "utf-8"))
if (!cfg || typeof cfg !== "object" || !cfg.mcp) {
  console.error(`render-serve-config: failed to parse ${source}`)
  process.exit(1)
}

// Plugin paths are relative to the config file that declares them. The serve
// override lives in /etc/opencode-serve/, so copying "./plugins/..." here would
// resolve to /etc/opencode-serve/plugins/... (ENOENT: "failed to load plugin").
// The shared config in OPENCODE_CONFIG_DIR (the dist/opencode/opencode.jsonc
// selector symlink) already loads the plugins from the real dist/opencode
// directory; drop the key from the override.
delete cfg.plugins

for (const held of ["context7"]) {
  if (cfg.mcp[held]) cfg.mcp[held].enabled = false
}

const sharedMcp = {
  "mediawiki-mcp": {
    url: process.env.MEDIAWIKI_MCP_URL || "http://mediawiki-mcp-writer:8080/mcp",
    timeout: 30000,
  },
  "librescience-simulate-mcp": {
    url: process.env.LSSIM_MCP_URL || "http://librescience-simulate-mcp:8000/mcp",
    timeout: 60000,
  },
  "svg-mcp": {
    url: process.env.SVG_MCP_URL || "http://svg-mcp:8000/mcp",
    timeout: 30000,
  },
  "pdf-figures": {
    url: process.env.PDF_FIGURES_MCP_URL || "http://pdf-figures:8000/mcp",
    timeout: 30000,
  },
  // 300 s like book-search: download_with_fallback runs an OA chain that can
  // take minutes; 60 s cancelled the call mid-chain.
  "paper-search-scihub": {
    url: process.env.PAPER_SEARCH_MCP_URL || "http://paper-search:8000/mcp",
    timeout: 300000,
  },
  "book-search": {
    url: process.env.BOOK_SEARCH_MCP_URL || "http://book-search:8080/mcp",
    timeout: 300000,
  },
  "uml-mcp": {
    url: process.env.UML_MCP_URL || "http://uml-mcp:8000/mcp/",
    timeout: 30000,
  },
  playwright: {
    url: process.env.PLAYWRIGHT_MCP_URL || "http://playwright-mcp:8931/mcp",
    timeout: 60000,
  },
  // tika-mcp (neutral mcp project): Tika text + metadata for non-PDF formats.
  // 300 s aligns with Tika's own 5-minute task limit (tika-config.json).
  tika: {
    url: process.env.TIKA_MCP_URL || "http://tika-mcp:8000/mcp",
    timeout: 300000,
  },
  // Legal MCPs for the Veramiko Jurist agents (legal-net).
  "legal-fr-legifrance": {
    url: process.env.LEGAL_LEGIFRANCE_MCP_URL || "http://legal-fr-legifrance:6503/mcp",
    timeout: 60000,
  },
  "legal-fr-judilibre": {
    url: process.env.LEGAL_JUDILIBRE_MCP_URL || "http://legal-fr-judilibre:6501/mcp",
    timeout: 60000,
  },
  "legal-eu-eurlex": {
    url: process.env.LEGAL_EURLEX_MCP_URL || "http://legal-eu-eurlex:3010/mcp",
    timeout: 60000,
  },
}
cfg.mcp = cfg.mcp || {}
for (const [name, spec] of Object.entries(sharedMcp)) {
  cfg.mcp[name] = {
    type: "remote",
    url: spec.url,
    oauth: false,
    enabled: true,
    timeout: spec.timeout,
  }
}

const freecadToken = (process.env.FREECAD_MCP_TOKEN || "").trim()
if (!freecadToken) {
  console.error("render-serve-config: FREECAD_MCP_TOKEN is required for the freecad-ai MCP entry")
  process.exit(1)
}
cfg.mcp["freecad-ai"] = {
  type: "remote",
  url: process.env.FREECAD_MCP_URL || "http://ronzz-linux-server-2:3000/mcp",
  headers: { Authorization: `Bearer ${freecadToken}` },
  enabled: true,
  timeout: 60000,
}

const out = JSON.stringify(cfg, null, 2) + "\n"
const target = process.argv[2]
if (target) {
  writeFileSync(target, out, "utf-8")
  console.error(`render-serve-config: wrote ${target}`)
} else {
  process.stdout.write(out)
}
