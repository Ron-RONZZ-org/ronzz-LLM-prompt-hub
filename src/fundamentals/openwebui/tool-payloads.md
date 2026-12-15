## Long tool arguments — save once, reference, retry

When a tool argument would carry a long block of text — a page edit, a long
script, a delegation brief — save it once with `save_payload(content, name?)`.
Use the returned `ref` (`@payload:<id>`) as the exact string value of the tool
argument instead of pasting the text again. The server substitutes the saved
text before the tool runs, and the payload is also stored as a visible chat
file.

- Keep the `@payload:<id>` reference in context; pass it again on retries.
- If a tool call fails transiently, do not rewrite its arguments: retry the same
  call with the same reference, or call `retry_tool_call(call_id?)` to re-run a
  previous call (failed or successful) from its saved arguments; omit `call_id`
  for the most recent call.
- `retry_tool_call` blocks a call after 3 consecutive failed executions (the
  original failure counts). Fix the cause or proceed without it instead of
  retrying again.
- Do not retry deterministic validation errors unchanged; fix the argument.
