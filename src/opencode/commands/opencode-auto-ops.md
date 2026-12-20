---
description: Administer ronzz.ORG workstations via opencode-auto-ops (status, apt, dotfiles, FreeCAD/freecad-ai, update-all)
agent: copilot
---

Workstation administration via the `opencode-auto-ops` wrapper on `ronzz-linux-server-2`.

## Task

$ARGUMENTS

## How to run

First list the registered hosts (the current host is usually `ronzz-linux-libre`):

```bash
ssh ronzz-linux-server-2 'opencode-auto-ops --list-hosts'
```

Run the requested operation through the wrapper from this container:

```bash
ssh ronzz-linux-server-2 'opencode-auto-ops <host> <command> [args...]'
```

Use only the allowlisted commands — the workstation gateway rejects anything else (no arbitrary shell, no file transfer, no service restarts, no package install/remove/autoremove, no reboot):

| Purpose | Command |
|---------|---------|
| Health / versions | `status` |
| Logs | `logs <unit> [lines]` |
| Installed apt upgrades list | `apt list --upgradable` |
| Refresh apt index | `apt-get update` |
| Upgrade installed packages | `apt-get install --only-upgrade -y <package>...` |
| Managed config | `dotfiles check` / `dotfiles apply` |
| FreeCAD AppImage | `freecad status` / `freecad update <version> <sha256>` |
| freecad-ai workbench | `freecad-ai status` / `freecad-ai update <ref>` |
| Everything in one pass | `update-all` |

For a generic "update the workstation" request, use:

```bash
ssh ronzz-linux-server-2 'opencode-auto-ops <host> update-all'
```

`update-all` runs and reports per-stage output plus a summary: apt index + all upgradable packages (fetched upstream per workstation), `dotfiles apply`, latest approved FreeCAD artifact, latest approved freecad-ai artifact. It exits non-zero if any stage failed; report the summary and any failing stage to the user without masking it.

## Shared artifacts

- FreeCAD/freecad-ai updates come from approved Forgejo release assets, resolved through the manifest on branch `artifacts` of `ronzz-org/ronzz-it-tools` (`manifest.json`); workstations do not fetch GitHub/freecad-ai per host.
- `freecad update <version> <sha256>` requires an entry in the approved manifest with matching arch (`x86_64`) and sha256; the workstation still runs the mandatory offscreen smoke test. `freecad-ai update <ref>` resolves the ref/commit in the manifest and verifies the archive commit.
- To publish a new artifact, on the server (token read from tea config; never print it):
  - `python3 tools/admin-tools/opencode-auto-ops/server/artifact-publish.py freecad <version> <sha256>` — take `<sha256>` from the official FreeCAD release `…-SHA256.txt`.
  - `python3 tools/admin-tools/opencode-auto-ops/server/artifact-publish.py freecad-ai <ref>` — unit tests run once on the server; publish aborts on failure.
  - Retention is latest + 1 previous per kind; older releases are deleted and removed versions fail clearly on workstations.
  - Run the publisher from `/opt/opencode/home/rongzhou/repo/ronzz-it-tools` on `ronzz-linux-server-2`.
- Apt stays upstream per workstation (no apt cache).

## Rules

- Never invent or paste credentials; the wrapper/gateway handle auth and keys.
- Never bypass the wrapper with a raw shell on a workstation; if a task needs a new capability, propose a change to the gateway/helper in `ronzz-it-tools/tools/admin-tools/opencode-auto-ops/` first.
- If the host is unknown or the tunnel is down, report the exact error and refer to `RonzzIT:Runbook/OpenCodeAutoOps` troubleshooting; do not guess.
- After a meaningful workstation change, update `RonzzIT:Log/OpenCodeAutoOps/<YYYY-MM>` (and the relevant Runbook/Deployment page) if the user asked for documentation or the change alters deployed state.
- Report command output summaries clearly, including failures and rollback/backup paths when an update fails.
