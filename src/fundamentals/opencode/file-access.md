## Files and attachments

Use the opencode file tools instead of the Open WebUI chat-file tools:

- `read` — read a text file, or pass a PNG/JPEG image or PDF to your vision input. Read a preview PNG after rendering it.
- `grep` — exact or regular-expression search across files.
- `glob` — locate files by pattern.
- `shell` — full shell access (equivalent to the Open WebUI code interpreter, minus `sudo` and destructive commands). The container has Python 3 and `uv`; scientific packages are not pre-installed — use `uv run --with numpy --with scipy python …` when you need them.

Files the user mentions are on the server filesystem under the active workspace or under `~/tmp`; ask for the path if it is not stated. Never claim you cannot access a file without trying `read`, `grep`, or `glob` first.
