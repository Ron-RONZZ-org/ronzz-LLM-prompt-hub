#!/usr/bin/env node
/**
 * render-serve-config.mjs — derive the server (opencode serve) config from the
 * shared opencode.jsonc not by hand-editing a duplicate.
 *
 * Server delta (everything else identical to the desktop config):
 *   - mediawiki-mcp-server: remote HTTP MCP → OWUI's shared `mediawiki-mcp-writer`
 *     container on the openwebui_default network (no local clone/process).
 *   - context7, gortex: disabled on the server (held).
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
const source = resolve(here, "..", "opencode.jsonc")

const cfg = parse(readFileSync(source, "utf-8"))
if (!cfg || typeof cfg !== "object" || !cfg.mcp) {
  console.error(`render-serve-config: failed to parse ${source}`)
  process.exit(1)
}

for (const held of ["context7", "gortex"]) {
  if (cfg.mcp[held]) cfg.mcp[held].enabled = false
}

if (cfg.mcp["mediawiki-mcp-server"]) {
  cfg.mcp["mediawiki-mcp-server"] = {
    type: "remote",
    url: "http://mediawiki-mcp-writer:8080/mcp",
    enabled: true,
    timeout: 30000,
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
