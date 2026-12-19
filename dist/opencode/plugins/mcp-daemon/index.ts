/**
 * mcp-daemon — Start shared MCP daemons for stateless servers (opencode v2 plugin).
 *
 * Stateless MCP servers (brave-search) don't need per-session instances — they
 * serve all sessions equally. This plugin starts them as shared HTTP daemons
 * when the OpenCode server starts. The daemon is deliberately left running when
 * the plugin unloads/reloads: killing it would break live sessions' SSE streams
 * (and a reloaded plugin reuses the running daemon via the port check).
 *
 * API keys are read from files under ~/.local/share/opencode/.secrets/ — never
 * from this config or from the environment.
 */
import { Plugin } from "@opencode/plugin"
import { spawn } from "node:child_process"
import { existsSync, readFileSync } from "node:fs"
import { homedir } from "node:os"
import { join } from "node:path"
import * as net from "node:net"

/**
 * Locate the brave-search MCP server binary: the desktop install uses the
 * default npm prefix (~/.npm-global), while the server container installs it
 * under /opt/npm-global. Fall back to the bare command name so PATH lookup
 * covers any other layout.
 */
function findBraveSearchBin(): string {
	const candidates = [
		join(homedir(), ".npm-global", "bin", "brave-search-mcp-server"),
		"/opt/npm-global/bin/brave-search-mcp-server",
	]
	return candidates.find((path) => existsSync(path)) ?? "brave-search-mcp-server"
}

/**
 * API keys live outside every repository, next to opencode's own data.
 */
const SECRETS_DIR = join(homedir(), ".local", "share", "opencode", ".secrets")

const DAEMONS: {
	name: string
	port: number
	command: string
	args: string[]
	env?: Record<string, string>
}[] = [
	{
		name: "brave-search",
		port: 8124,
		command: findBraveSearchBin(),
		args: [
			"--transport", "http",
			"--port", "8124",
			"--host", "127.0.0.1",
		],
		env: {
			BRAVE_API_KEY_FILE: join(SECRETS_DIR, "brave-api-key"),
		},
	},
]

function log(level: "info" | "warn" | "error", message: string) {
	const line = `[mcp-daemon] ${message}`
	if (level === "error") console.error(line)
	else if (level === "warn") console.warn(line)
	else console.log(line)
}

/** Check if a TCP port is in use (indicating the daemon is already running). */
function portInUse(port: number): Promise<boolean> {
	return new Promise((resolve) => {
		const server = net.createServer()
		server.once("error", () => resolve(true))
		server.once("listening", () => {
			server.close()
			resolve(false)
		})
		server.listen(port, "127.0.0.1")
	})
}

/** Wait for a daemon to bind its port, up to timeoutMs. */
function waitForPort(port: number, host: string, timeoutMs: number): Promise<boolean> {
	return new Promise((resolve) => {
		const start = Date.now()
		const poll = () => {
			const socket = new net.Socket()
			const onDone = (result: boolean) => {
				socket.destroy()
				resolve(result)
			}
			socket.once("connect", () => onDone(true))
			socket.once("error", () => {
				if (Date.now() - start >= timeoutMs) onDone(false)
				else {
					socket.destroy()
					setTimeout(poll, 200)
				}
			})
			socket.connect(port, host)
		}
		poll()
	})
}

export default Plugin.define({
	id: "ronzz.mcp-daemon",
	async setup() {
		for (const daemon of DAEMONS) {
			if (await portInUse(daemon.port)) {
				log("info", `${daemon.name} already running on port ${daemon.port} — skipping`)
				continue
			}

			const env: Record<string, string> = { ...(daemon.env ?? {}) }
			if (env.BRAVE_API_KEY_FILE) {
				try {
					const key = readFileSync(env.BRAVE_API_KEY_FILE, "utf-8").trim()
					if (key) env.BRAVE_API_KEY = key
					delete env.BRAVE_API_KEY_FILE
				} catch (err) {
					log("error", `${daemon.name}: failed to read API key: ${String(err)}`)
					continue
				}
			}

			const proc = spawn(daemon.command, daemon.args, {
				env: { ...process.env, ...env },
				stdio: ["ignore", "inherit", "inherit"],
				detached: false,
			})

			proc.on("error", (err) => {
				log("error", `${daemon.name} failed: ${err.message}`)
			})
			proc.on("exit", (code, signal) => {
				log("warn", `${daemon.name} exited (code=${code}, signal=${signal})`)
			})

			const ready = await waitForPort(daemon.port, "127.0.0.1", 5000)
			if (ready) log("info", `${daemon.name} ready on port ${daemon.port} (PID ${proc.pid})`)
			else log("error", `${daemon.name} started (PID ${proc.pid}) but did not bind port ${daemon.port} within 5s — check PATH and binary`)
		}
	},
})
