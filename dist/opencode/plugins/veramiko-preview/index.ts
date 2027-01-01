/**
 * veramiko-preview — opencode v2 plugin providing `send_to_user` and the
 * shared read-only preview HTTP server for Veramiko draft artifacts.
 *
 * One singleton HTTP server serves `/veramiko` (the same path in the
 * opencode, svg-mcp, pdf-figures, mediawiki-mcp-writer and playwright-mcp
 * containers). `send_to_user` validates/copies a draft into the session
 * directory and returns a signed public URL (https://tmp.ronzz.org) valid for
 * 24 hours, plus an internal URL for Playwright.
 *
 * The server is owned by the opencode server process: starting it in setup
 * makes it shared by every session and agent; plugin unload closes it.
 * A second plugin instance/location reuses the port if it is already bound.
 */
import { Plugin } from "@opencode/plugin"
import { createServer } from "node:http"
import type { Server } from "node:http"
import { createHmac, randomBytes, timingSafeEqual } from "node:crypto"
import {
	chmodSync,
	copyFileSync,
	existsSync,
	mkdirSync,
	readdirSync,
	readFileSync,
	realpathSync,
	rmdirSync,
	statSync,
	unlinkSync,
	writeFileSync,
} from "node:fs"
import { homedir } from "node:os"
import { basename, dirname, extname, join, relative, resolve, sep } from "node:path"
import { deflateRawSync } from "node:zlib"
import {
	emptyState,
	findSimilarTitle,
	latestRows,
	nextRevision,
	normalizeTitle,
	renderPreviewTable,
	type PreviewState,
	type PreviewRow,
} from "./revisions.ts"

const PREVIEW_ROOT = process.env.VERAMIKO_PREVIEW_ROOT || "/veramiko"
const DATA_DIR = join(homedir(), ".local", "share", "opencode")
const SECRET_FILE = join(DATA_DIR, "veramiko-preview-secret")
const STATE_DIR = join(DATA_DIR, "veramiko-preview-state")
const STATE_TTL_MS = 7 * 24 * 60 * 60 * 1000
const PREVIEW_PORT = Number(process.env.VERAMIKO_PREVIEW_PORT || 4097)
const PUBLIC_BASE = (process.env.VERAMIKO_PREVIEW_PUBLIC_URL || "https://tmp.ronzz.org").replace(/\/+$/, "")
const INTERNAL_BASE = (
	process.env.VERAMIKO_PREVIEW_INTERNAL_URL || `http://opencode:${PREVIEW_PORT}`
).replace(/\/+$/, "")
const TTL_MS = 24 * 60 * 60 * 1000

const MIME: Record<string, string> = {
	".html": "text/html; charset=utf-8",
	".htm": "text/html; charset=utf-8",
	".css": "text/css; charset=utf-8",
	".js": "text/javascript; charset=utf-8",
	".mjs": "text/javascript; charset=utf-8",
	".json": "application/json; charset=utf-8",
	".svg": "image/svg+xml",
	".png": "image/png",
	".jpg": "image/jpeg",
	".jpeg": "image/jpeg",
	".gif": "image/gif",
	".webp": "image/webp",
	".avif": "image/avif",
	".pdf": "application/pdf",
	".txt": "text/plain; charset=utf-8",
	".md": "text/markdown; charset=utf-8",
	".wiki": "text/plain; charset=utf-8",
	".xml": "application/xml; charset=utf-8",
}

// Keep in step with Special:AnimationFrame's production CSP for HTML previews.
const HTML_CSP =
	"default-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none'; " +
	"img-src 'self' data: https://tmp.ronzz.org https://librescience.org; " +
	"font-src 'self' data:; media-src 'self' data:; " +
	"script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com; " +
	"style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com"

function log(level: "info" | "warn" | "error", message: string) {
	const line = `[veramiko-preview] ${message}`
	if (level === "error") console.error(line)
	else if (level === "warn") console.warn(line)
	else console.log(line)
}

function loadSecret(): Buffer {
	if (existsSync(SECRET_FILE)) {
		const value = readFileSync(SECRET_FILE, "utf-8").trim()
		if (value) return Buffer.from(value, "base64url")
	}
	mkdirSync(DATA_DIR, { recursive: true })
	const secret = randomBytes(32)
	writeFileSync(SECRET_FILE, secret.toString("base64url") + "\n", { mode: 0o600 })
	return secret
}

function signToken(secret: Buffer, relDir: string, expMs: number): string {
	const payload = Buffer.from(JSON.stringify({ d: relDir, e: expMs }), "utf-8").toString("base64url")
	const sig = createHmac("sha256", secret).update(payload).digest("base64url")
	return `${payload}.${sig}`
}

function verifyToken(secret: Buffer, token: string): { relDir: string; expMs: number } | null {
	const dot = token.indexOf(".")
	if (dot <= 0) return null
	const payload = token.slice(0, dot)
	const sig = token.slice(dot + 1)
	const expected = createHmac("sha256", secret).update(payload).digest("base64url")
	const a = Buffer.from(sig)
	const b = Buffer.from(expected)
	if (a.length !== b.length || !timingSafeEqual(a, b)) return null
	try {
		const data = JSON.parse(Buffer.from(payload, "base64url").toString("utf-8"))
		if (typeof data?.d !== "string" || typeof data?.e !== "number") return null
		if (data.e < Date.now()) return null
		return { relDir: data.d, expMs: data.e }
	} catch {
		return null
	}
}

function safeSegment(value: string): string {
	return value.replace(/[^A-Za-z0-9._-]+/g, "_") || "default"
}

function isWithin(root: string, candidate: string): boolean {
	return candidate === root || candidate.startsWith(root + sep)
}


/**
 * Creates the per-session preview directory and makes it world-writable: the
 * playwright-mcp container runs as uid 1000 while the shell runs as uid 1001,
 * so a 0755 session directory created by the shell refuses its screenshots
 * (`EACCES` on `/veramiko/<session>/shot.png`).
 */
function ensureSharedPreviewDir(dir: string): void {
	try {
		mkdirSync(dir, { recursive: true })
		chmodSync(dir, 0o777)
	} catch (error) {
		log("warn", `veramiko-preview could not make ${dir} world-writable: ${String(error)}`)
	}
}

function expandUser(input: string): string {
	if (input === "~") return homedir()
	if (input.startsWith("~/")) return join(homedir(), input.slice(2))
	return input
}

function resolvePreviewInput(input: string): string {
	let p = expandUser(input)
	let external = false
	if (p === "/veramiko" || p.startsWith("/veramiko/")) {
		p = join(PREVIEW_ROOT, p.slice("/veramiko".length).replace(/^\/+/, ""))
	} else if (!p.startsWith("/") && !p.startsWith("~")) {
		p = resolve(process.cwd(), p)
		external = true
	} else {
		p = resolve(p)
	}
	if (!existsSync(p)) throw new Error(`send_to_user: path not found: ${input}`)
	const real = realpathSync(p)
	const rootReal = existsSync(PREVIEW_ROOT) ? realpathSync(PREVIEW_ROOT) : PREVIEW_ROOT
	if (real === rootReal) throw new Error("send_to_user: point at a file or a subdirectory, not the preview root")
	if (!isWithin(rootReal, real)) {
		external = true
	}
	if (external) {
		// Copy into the preview root (outside files are persisted for the user).
		const stamp = Date.now().toString(36)
		const target = join(PREVIEW_ROOT, "incoming", stamp + "-" + basename(real))
		mkdirSync(dirname(target), { recursive: true })
		const st = statSync(real)
		if (st.isDirectory()) copyTree(real, target)
		else copyFileSync(real, target)
		return target
	}
	return real
}

function copyTree(src: string, dst: string) {
	mkdirSync(dst, { recursive: true })
	for (const entry of readdirSync(src, { withFileTypes: true })) {
		if (entry.name === ".git" || entry.name === "node_modules") continue
		const s = join(src, entry.name)
		const d = join(dst, entry.name)
		if (entry.isDirectory()) copyTree(s, d)
		else if (entry.isFile()) copyFileSync(s, d)
	}
}

const CRC_TABLE = (() => {
	const table = new Uint32Array(256)
	for (let n = 0; n < 256; n++) {
		let c = n
		for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1
		table[n] = c >>> 0
	}
	return table
})()

function crc32(buf: Buffer): number {
	let c = 0xffffffff
	for (let i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8)
	return (c ^ 0xffffffff) >>> 0
}

function dosDateTime(mtimeMs: number): { time: number; date: number } {
	const d = new Date(mtimeMs)
	const year = Math.max(1980, d.getFullYear())
	const date = ((year - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate()
	const time = (d.getHours() << 11) | (d.getMinutes() << 5) | (d.getSeconds() >> 1)
	return { time, date }
}

/** Pack a directory into a standard ZIP (deflated entries, stored when smaller). */
function zipDirectory(srcDir: string, zipPath: string) {
	const entries: { name: string; data: Buffer; mtimeMs: number }[] = []
	const walk = (dir: string, prefix: string) => {
		const children = readdirSync(dir, { withFileTypes: true }).sort((a, b) =>
			a.name < b.name ? -1 : a.name > b.name ? 1 : 0,
		)
		for (const entry of children) {
			if (entry.name === ".git" || entry.name === "node_modules") continue
			const s = join(dir, entry.name)
			const name = prefix ? `${prefix}/${entry.name}` : entry.name
			if (entry.isDirectory()) walk(s, name)
			else if (entry.isFile()) entries.push({ name, data: readFileSync(s), mtimeMs: statSync(s).mtimeMs })
		}
	}
	walk(srcDir, "")

	const parts: Buffer[] = []
	const central: Buffer[] = []
	let offset = 0
	for (const entry of entries) {
		const nameBytes = Buffer.from(entry.name, "utf-8")
		const raw = entry.data
		const deflated = deflateRawSync(raw)
		const useDeflate = deflated.length < raw.length
		const body = useDeflate ? deflated : raw
		const method = useDeflate ? 8 : 0
		const checksum = crc32(raw)
		const { time, date } = dosDateTime(entry.mtimeMs)

		const local = Buffer.alloc(30)
		local.writeUInt32LE(0x04034b50, 0)
		local.writeUInt16LE(20, 4)
		local.writeUInt16LE(0x0800, 6)
		local.writeUInt16LE(method, 8)
		local.writeUInt16LE(time, 10)
		local.writeUInt16LE(date, 12)
		local.writeUInt32LE(checksum, 14)
		local.writeUInt32LE(body.length, 18)
		local.writeUInt32LE(raw.length, 22)
		local.writeUInt16LE(nameBytes.length, 26)
		local.writeUInt16LE(0, 28)
		parts.push(local, nameBytes, body)

		const centralHeader = Buffer.alloc(46)
		centralHeader.writeUInt32LE(0x02014b50, 0)
		centralHeader.writeUInt16LE(20, 4)
		centralHeader.writeUInt16LE(20, 6)
		centralHeader.writeUInt16LE(0x0800, 8)
		centralHeader.writeUInt16LE(method, 10)
		centralHeader.writeUInt16LE(time, 12)
		centralHeader.writeUInt16LE(date, 14)
		centralHeader.writeUInt32LE(checksum, 16)
		centralHeader.writeUInt32LE(body.length, 20)
		centralHeader.writeUInt32LE(raw.length, 24)
		centralHeader.writeUInt16LE(nameBytes.length, 28)
		centralHeader.writeUInt16LE(0, 30)
		centralHeader.writeUInt16LE(0, 32)
		centralHeader.writeUInt16LE(0, 34)
		centralHeader.writeUInt16LE(0, 36)
		centralHeader.writeUInt32LE((0o100644 << 16) >>> 0, 38)
		centralHeader.writeUInt32LE(offset, 42)
		central.push(centralHeader, nameBytes)

		offset += local.length + nameBytes.length + body.length
	}

	const centralBuf = Buffer.concat(central)
	const end = Buffer.alloc(22)
	end.writeUInt32LE(0x06054b50, 0)
	end.writeUInt16LE(0, 4)
	end.writeUInt16LE(0, 6)
	end.writeUInt16LE(entries.length, 8)
	end.writeUInt16LE(entries.length, 10)
	end.writeUInt32LE(centralBuf.length, 12)
	end.writeUInt32LE(offset, 16)
	end.writeUInt16LE(0, 20)
	writeFileSync(zipPath, Buffer.concat([...parts, centralBuf, end]))
}

function cleanupOld() {
	const now = Date.now()
	if (existsSync(STATE_DIR)) {
		for (const name of readdirSync(STATE_DIR)) {
			const file = join(STATE_DIR, name)
			try {
				if (now - statSync(file).mtimeMs > STATE_TTL_MS) unlinkSync(file)
			} catch (e) {
				log("warn", `state cleanup failed file=${file}: ${String(e)}`)
			}
		}
	}
	if (!existsSync(PREVIEW_ROOT)) return
	const walk = (dir: string) => {
		let entries
		try {
			entries = readdirSync(dir, { withFileTypes: true })
		} catch {
			return
		}
		for (const entry of entries) {
			const p = join(dir, entry.name)
			try {
				if (entry.isDirectory()) {
					walk(p)
					// best-effort remove empty directories
					try {
						if (readdirSync(p).length === 0 && p !== PREVIEW_ROOT) rmdirSync(p)
					} catch {
						// ignore
					}
				} else if (entry.isFile()) {
					if (now - statSync(p).mtimeMs > TTL_MS) unlinkSync(p)
				}
			} catch {
				// ignore individual entry errors
			}
		}
	}
	walk(PREVIEW_ROOT)
}

function mimeFor(file: string): string {
	return MIME[extname(file).toLowerCase()] || "application/octet-stream"
}

function rawSessionIDOf(context: unknown): string {
	const value = (context as { sessionID?: unknown } | undefined)?.sessionID
	return typeof value === "string" && value ? value : "default"
}

function sessionIDOf(context: unknown): string {
	return safeSegment(rawSessionIDOf(context))
}

function stateFile(sessionID: string): string {
	return join(STATE_DIR, safeSegment(sessionID) + ".json")
}

function loadState(sessionID: string): PreviewState {
	const file = stateFile(sessionID)
	if (!existsSync(file)) return emptyState()
	try {
		const parsed = JSON.parse(readFileSync(file, "utf-8")) as Partial<PreviewState>
		if (!parsed || typeof parsed !== "object" || !parsed.titles || typeof parsed.titles !== "object") {
			throw new Error("invalid state shape")
		}
		return {
			titles: parsed.titles,
			nextOrder: typeof parsed.nextOrder === "number" ? parsed.nextOrder : Object.keys(parsed.titles).length,
		}
	} catch (e) {
		log("warn", `state read failed session=${sessionID}: ${String(e)}`)
		return emptyState()
	}
}

function saveState(sessionID: string, state: PreviewState) {
	mkdirSync(STATE_DIR, { recursive: true })
	writeFileSync(stateFile(sessionID), JSON.stringify(state, null, 2) + "\n")
}

/** Preview titles are tracked on the top-level session so subagent previews join the parent table. */
async function rootSessionOf(ctx: any, sessionID: string): Promise<string> {
	if (!sessionID || sessionID === "default") return "default"
	let current = sessionID
	const seen = new Set<string>()
	for (let depth = 0; depth < 10; depth++) {
		if (seen.has(current)) break
		seen.add(current)
		try {
			const info = await ctx.session.get({ sessionID: current })
			const parent = (info as { parentID?: unknown } | undefined)?.parentID
			if (typeof parent === "string" && parent) {
				current = parent
				continue
			}
		} catch (e) {
			log("warn", `root session lookup failed session=${current}: ${String(e)}`)
		}
		break
	}
	return current
}

export default Plugin.define({
	id: "ronzz.veramiko-preview",
	async setup(ctx) {
		mkdirSync(PREVIEW_ROOT, { recursive: true })
		const secret = loadSecret()

		const resolveServed = (baseDir: string, relPath: string): string | null => {
			const cleaned = decodeURIComponent(relPath || "")
			if (cleaned.includes("\0")) return null
			let candidate = resolve(baseDir, cleaned)
			let rootReal: string
			let baseReal: string
			try {
				rootReal = realpathSync(PREVIEW_ROOT)
				baseReal = realpathSync(baseDir)
			} catch {
				return null
			}
			if (!isWithin(rootReal, candidate) || !isWithin(baseReal, candidate)) return null
			if (!existsSync(candidate)) return null
			let real: string
			try {
				real = realpathSync(candidate)
			} catch {
				return null
			}
			if (!isWithin(rootReal, real) || !isWithin(baseReal, real)) return null
			try {
				if (statSync(real).isDirectory()) {
					const index = join(real, "index.html")
					if (!existsSync(index)) return null
					const realIndex = realpathSync(index)
					if (!isWithin(rootReal, realIndex)) return null
					return realIndex
				}
			} catch {
				return null
			}
			return real
		}

		const serve = (req: any, res: any, file: string | null) => {
			if (req.method !== "GET" && req.method !== "HEAD") {
				res.writeHead(405, { Allow: "GET, HEAD" })
				res.end()
				return
			}
			if (!file) {
				res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" })
				res.end("Not found\n")
				return
			}
			try {
				const data = readFileSync(file)
				const mime = mimeFor(file)
				const headers: Record<string, string> = {
					"Content-Type": mime,
					"Content-Length": String(data.length),
					"Cache-Control": "no-store",
					"X-Content-Type-Options": "nosniff",
					"Referrer-Policy": "no-referrer",
					"X-Robots-Tag": "noindex, nofollow",
				}
				if (mime.startsWith("text/html")) headers["Content-Security-Policy"] = HTML_CSP
				res.writeHead(200, headers)
				if (req.method === "HEAD") res.end()
				else res.end(data)
			} catch {
				res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" })
				res.end("Not found\n")
			}
		}

		const server: Server = createServer((req, res) => {
			const url = new URL(req.url || "/", `http://127.0.0.1:${PREVIEW_PORT}`)
			const pathname = url.pathname
			if (pathname === "/__health") {
				res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" })
				res.end(JSON.stringify({ ok: true, service: "veramiko-preview", pid: process.pid }))
				return
			}
			if (pathname.startsWith("/p/")) {
				const rest = pathname.slice(3)
				const slash = rest.indexOf("/")
				if (slash <= 0) return serve(req, res, null)
				const token = rest.slice(0, slash)
				const relPath = rest.slice(slash + 1)
				const verified = verifyToken(secret, token)
				if (!verified) return serve(req, res, null)
				const baseDir = resolve(PREVIEW_ROOT, verified.relDir)
				if (!isWithin(resolve(PREVIEW_ROOT), baseDir)) return serve(req, res, null)
				const file = resolveServed(baseDir, relPath)
				if (file && Date.now() - statSync(file).mtimeMs > TTL_MS) return serve(req, res, null)
				return serve(req, res, file)
			}
			if (pathname.startsWith("/raw/")) {
				const rest = pathname.slice(5)
				const slash = rest.indexOf("/")
				if (slash <= 0) return serve(req, res, null)
				const sessionDir = resolve(PREVIEW_ROOT, safeSegment(rest.slice(0, slash)))
				const relPath = rest.slice(slash + 1)
				return serve(req, res, resolveServed(sessionDir, relPath))
			}
			serve(req, res, null)
		})

		let ownsServer = false
		await new Promise<void>((done) => {
			server.once("error", (err: any) => {
				if (err?.code === "EADDRINUSE") {
					log("info", `port ${PREVIEW_PORT} already in use — reusing the existing preview server`)
					done()
					return
				}
				log("error", `preview server failed: ${String(err)}`)
				done()
			})
			server.listen(PREVIEW_PORT, "0.0.0.0", () => {
				ownsServer = true
				log("info", `preview server listening on 0.0.0.0:${PREVIEW_PORT}`)
				done()
			})
		})

		const cleanupTimer = setInterval(cleanupOld, 10 * 60 * 1000)
		if (typeof (cleanupTimer as any).unref === "function") (cleanupTimer as any).unref()
		cleanupOld()

		const registration = await ctx.tool.transform((editor) => {
			// env namespace: the Code Mode sandbox exposes no process/env object. Read-only
			// session facts and a small whitelist of non-secret variables fill that gap.
			editor.namespace({
				name: "env",
				description:
					"Read-only runtime facts for this session. The Code Mode sandbox has no process or env " +
					"object: use env.session() for { sessionID, cwd, home, previewRoot } and env.get(name) for " +
					"one whitelisted, non-secret variable (OPENCODE_SESSION_ID, HOME, PWD).",
			})
			editor.add({
				name: "session",
				description:
					"Return this session's runtime facts { sessionID, cwd, home, previewRoot } — use sessionID " +
					"where an environment variable like OPENCODE_SESSION_ID would have been read.",
				input: { type: "object", properties: {}, additionalProperties: false },
				options: { namespace: "env", codemode: true },
				execute: async (_input: unknown, context: unknown) => {
					const raw = rawSessionIDOf(context)
					return {
						content: JSON.stringify({
							sessionID: raw === "default" ? "" : raw,
							cwd: process.cwd(),
							home: homedir(),
							previewRoot: PREVIEW_ROOT,
						}),
					}
				},
			})
			editor.add({
				name: "get",
				description:
					"Read one whitelisted, non-secret environment variable of the opencode process " +
					"(OPENCODE_SESSION_ID, HOME, PWD). Returns { name, value }.",
				input: {
					type: "object",
					properties: {
						name: {
							type: "string",
							description: "Variable name (whitelist: OPENCODE_SESSION_ID, HOME, PWD)",
						},
					},
					required: ["name"],
					additionalProperties: false,
				},
				options: { namespace: "env", codemode: true },
				execute: async (input: unknown, context: unknown) => {
					const name = String((input as { name?: unknown } | undefined)?.name ?? "").trim()
					const allowed = new Set(["OPENCODE_SESSION_ID", "HOME", "PWD"])
					if (!allowed.has(name)) {
						throw new Error(`env.get: ${name} is not in the whitelist (${[...allowed].join(", ")})`)
					}
					let value = process.env[name] ?? ""
					if (name === "OPENCODE_SESSION_ID") {
						const fromContext = rawSessionIDOf(context)
						if (fromContext && fromContext !== "default") value = fromContext
					}
					return { content: JSON.stringify({ name, value }) }
				},
			})
			editor.add({
				name: "send_to_user",
				description:
					"Show the user a preview of a finished draft artifact (rendered image, HTML page, document, table, or a " +
					"small zip of a preview package) after programmatic validation. The plugin persists it under /veramiko, " +
					"serves it on a temporary signed preview link (https://tmp.ronzz.org/..., valid 24 h) and returns the " +
					"Title | URL | Revision number | Revision note markdown table (latest revision per title). End your final " +
					"reply with that table verbatim and do not re-describe it elsewhere. Give each deliverable a short stable " +
					"title; later revisions of an existing title need force: true (revision_type defaults to minor). Never pass " +
					"source repositories or working trees: never ~/repo, a project root, or a path containing .git, " +
					"node_modules, or credentials.",
				input: {
					type: "object",
					properties: {
						path: {
							type: "string",
							description:
								"Preview artifact to show, or a small directory: a directory with an index.html at its root is served " +
								"as a site, any other directory is zipped automatically (under /veramiko; other " +
								"paths are copied under /veramiko/incoming/)",
						},
						title: {
							type: "string",
							description: "Short, stable human-readable name of the deliverable (reuse it for revisions)",
						},
						revision_note: {
							type: "string",
							description: "Concise note: what this version is, or what changed since the previous revision",
						},
						revision_type: {
							type: "string",
							enum: ["major", "minor"],
							description:
								"Revision kind on updates: major for a substantial redesign, minor for a small fix (default minor). " +
								"Ignored on the first send.",
						},
						force: {
							type: "boolean",
							description:
								"Required to send a newer revision under an existing title; replaces the tracked path and " +
								"continues the revision chain",
						},
						message: {
							type: "string",
							description: "Deprecated alias for revision_note",
						},
					},
					required: ["path", "title"],
					additionalProperties: false,
				},
				options: { codemode: false },
				execute: async (input: any, context: any) => {
					const rawPath = String(input?.path || "").trim()
					if (!rawPath) throw new Error("send_to_user: path is required")
					const title = String(input?.title || "").trim()
					if (!title) throw new Error("send_to_user: title is required — use a short, stable deliverable name")
					const revisionNote = String(input?.revision_note ?? input?.message ?? "").trim()
					if (!revisionNote) throw new Error("send_to_user: revision_note is required — describe this version or what changed")
					const revisionType =
						input?.revision_type === undefined || input?.revision_type === null
							? undefined
							: String(input.revision_type)
					if (revisionType !== undefined && revisionType !== "major" && revisionType !== "minor") {
						throw new Error('send_to_user: revision_type must be "major" or "minor"')
					}

					const rawSession = rawSessionIDOf(context)
					const session = safeSegment(rawSession)
					const rootSession = await rootSessionOf(ctx, rawSession)
					const state = loadState(rootSession)
					const key = normalizeTitle(title)
					const existing = state.titles[key]
					if (existing && !input?.force) {
						throw new Error(
							`send_to_user: title "${title}" is already tracked for ${existing.latest.path} (revision ${existing.latest.revision}). ` +
								"If this is a newer revision of the same file, pass force: true (replaces the tracked path and continues " +
								"the revision chain) or choose a different title.",
						)
					}
					if (!existing) {
						const similar = findSimilarTitle(title, Object.values(state.titles))
						if (similar) {
							throw new Error(
								`send_to_user: title "${title}" is similar to existing title "${similar.title}" (revision ${similar.latest.revision}). ` +
									`If this is the same deliverable, call send_to_user with title="${similar.title}" with force: true. ` +
									"Elsewise choose a different title to avoid confusion.",
							)
						}
					}
					const revision = nextRevision(existing, revisionType)

					const target = resolvePreviewInput(rawPath)
					// Prefer the caller's session directory when the file is elsewhere in the preview root.
					const rootReal = realpathSync(PREVIEW_ROOT)
					let rel = relative(rootReal, target)
					if (rel.startsWith("..")) throw new Error("send_to_user: path escapes the preview root")
					const st = statSync(target)
					// Copy/session-scope incoming files or files outside this session dir.
					const sessionDir = join(PREVIEW_ROOT, session)
					ensureSharedPreviewDir(sessionDir)
					if (!isWithin(sessionDir, target)) {
						const dest = join(sessionDir, basename(target))
						if (st.isDirectory()) copyTree(target, dest)
						else copyFileSync(target, dest)
						rel = relative(rootReal, dest)
					}
					let served = join(rootReal, rel)
					let isDir = statSync(served).isDirectory()
					// A directory is served as a site only when it has a root index.html;
					// any other directory is packed as a ZIP so the preview link works.
					if (isDir && !existsSync(join(served, "index.html"))) {
						const zipPath = join(dirname(served), basename(served) + ".zip")
						zipDirectory(served, zipPath)
						rel = relative(rootReal, zipPath)
						served = zipPath
						isDir = false
					}
					const relDir = isDir ? rel : dirname(rel)
					const name = isDir ? "" : basename(rel)
					const expMs = Date.now() + TTL_MS
					const token = signToken(secret, relDir === "." ? "" : relDir, expMs)
					const urlPath = `/p/${token}/${isDir ? "" : encodeURIComponent(name)}`
					const publicUrl = `${PUBLIC_BASE}${urlPath}`
					const internalDir = relDir === "." ? "" : relDir.split(sep).map(encodeURIComponent).join("/")
					const internalUrl = `${INTERNAL_BASE}/raw/${internalDir}${internalDir ? "/" : ""}${
						isDir ? "" : encodeURIComponent(name)
					}`
					const row: PreviewRow = {
						title,
						url: publicUrl,
						revision: revision.revision,
						revisionNote,
						path: `/veramiko/${rel}`,
						time: new Date().toISOString(),
					}
					state.titles[key] = {
						title,
						major: revision.major,
						minor: revision.minor,
						order: existing?.order ?? state.nextOrder++,
						latest: row,
					}
					saveState(rootSession, state)
					log(
						"info",
						`send_to_user session=${rootSession} title="${title}" revision=${revision.revision} file=${rel} internal=${internalUrl}`,
					)
					return { content: renderPreviewTable(latestRows(state)) }
				},
			})
		})

		return () => {
			clearInterval(cleanupTimer)
			void registration?.dispose?.()
			if (ownsServer) {
				try {
					server.close()
				} catch {
					// ignore
				}
			}
		}
	},
})
