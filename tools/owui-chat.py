#!/usr/bin/env python3
"""Call a tool-enabled Open WebUI model through the stateless REST API.

The server runs native tool calls itself for requests without a chat or session
(``tool_loop: "server"`` is the default).  This client keeps the caller's
context clean:

* stdout is the final assistant answer only;
* tool summaries go to stderr;
* full tool arguments/results are written only to an explicit ``--tool-trace-file``.

No chat is created, polled or deleted.  The API key defaults to the prompt-hub
``.secrets/owui-api-key`` (or ``$OWUI_API_KEY`` / ``--api-key-file``).
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_BASE_URL = 'https://llm.ronzz.org'
DEFAULT_KEY_FILE = Path(__file__).resolve().parents[1] / '.secrets' / 'owui-api-key'
MAX_ERROR_CHARS = 2000


class OwuiError(RuntimeError):
    """A request or response failure the caller must see."""


def _read_key(path: str | None) -> str:
    if os.environ.get('OWUI_API_KEY'):
        return os.environ['OWUI_API_KEY'].strip()
    key_file = Path(path) if path else DEFAULT_KEY_FILE
    try:
        key = key_file.read_text(encoding='utf-8').strip()
    except OSError as error:
        raise OwuiError(f'cannot read the API key from {key_file}: {error}') from error
    if not key:
        raise OwuiError(f'the API key file {key_file} is empty')
    return key


def _read_prompt(args: argparse.Namespace) -> str:
    if args.prompt is not None:
        return args.prompt
    path = Path(args.prompt_file)
    try:
        return path.read_text(encoding='utf-8')
    except OSError as error:
        raise OwuiError(f'cannot read the prompt file {path}: {error}') from error


def _payload(args: argparse.Namespace, prompt: str) -> dict:
    payload = {
        'model': args.model,
        'messages': [{'role': 'user', 'content': prompt}],
        'stream': True,
        'tool_loop': args.tool_loop,
        'tool_trace': args.tool_trace,
        'tool_trace_max_bytes': args.tool_trace_max_bytes,
    }
    if args.no_tools:
        payload['tool_ids'] = []
    elif args.tool_id:
        payload['tool_ids'] = args.tool_id
    if args.max_tokens:
        payload['max_tokens'] = args.max_tokens
    return payload


def _sse_event(line: str) -> str | None:
    line = line.strip()
    if not line.startswith('data:'):
        return None
    return line[5:].strip()


def _literal_delta(value) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return ''.join(
            part.get('text', '')
            for part in value
            if isinstance(part, dict) and part.get('type') in ('text', 'output_text')
        )
    return ''


def _read_stream(response, trace_mode: str) -> tuple[str, list[dict], dict | None, dict | None]:
    content: list[str] = []
    trace: list[dict] = []
    trace_truncated = None
    usage = None

    for raw_line in response:
        line = raw_line.decode('utf-8', 'replace')
        payload = _sse_event(line)
        if payload is None:
            continue
        if payload == '[DONE]':
            break
        try:
            event = json.loads(payload)
        except json.JSONDecodeError:
            continue

        if isinstance(event, dict) and event.get('error'):
            raise OwuiError(str(event['error']))
        if isinstance(event, dict) and event.get('detail'):
            raise OwuiError(str(event['detail']))
        if isinstance(event, dict) and 'tool_trace' in event:
            trace = event.get('tool_trace') or []
            trace_truncated = event.get('tool_trace_truncated')
        if not isinstance(event, dict):
            continue
        if event.get('usage'):
            usage = event['usage']

        for choice in event.get('choices') or []:
            delta = choice.get('delta') or {}
            text = _literal_delta(delta.get('content'))
            if text:
                content.append(text)

    if trace_mode != 'none' and not trace:
        print('warning: the server returned no tool trace', file=sys.stderr)
    if trace_truncated:
        print('warning: the server truncated the tool trace', file=sys.stderr)
    return ''.join(content), trace, usage, {'truncated': trace_truncated} if trace_truncated else None


def _write_trace(path: str, trace: list[dict], truncated: bool) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as stream:
        json.dump({'tool_trace': trace, 'tool_trace_truncated': truncated}, stream, indent=2)
        stream.write('\n')


def _compact_trace(trace: list[dict]) -> list[dict]:
    return [
        {
            key: entry[key]
            for key in ('call_id', 'name', 'status', 'duration_ms', 'truncated')
            if key in entry
        }
        for entry in trace
    ]


def _print_trace_summary(trace: list[dict]) -> None:
    for entry in trace:
        name = entry.get('name', '?')
        status = entry.get('status', '?')
        duration = entry.get('duration_ms')
        suffix = f' {duration}ms' if duration is not None else ''
        print(f'{name} {status}{suffix}', file=sys.stderr)


def _request(url: str, key: str, payload: dict, timeout: float):
    body = json.dumps(payload).encode('utf-8')
    request = urllib.request.Request(
        url,
        data=body,
        headers={
            'Authorization': f'Bearer {key}',
            'Content-Type': 'application/json',
            'Accept': 'text/event-stream',
        },
        method='POST',
    )
    try:
        return urllib.request.urlopen(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        detail = error.read(MAX_ERROR_CHARS).decode('utf-8', 'replace')
        raise OwuiError(f'HTTP {error.code}: {detail}') from error
    except urllib.error.URLError as error:
        raise OwuiError(f'cannot reach {url}: {error.reason}') from error


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Call a tool-enabled Open WebUI model without polluting stdout with tool results.'
    )
    parser.add_argument('--model', required=True, help='model id (e.g. veramiko-geogebra)')
    prompt = parser.add_mutually_exclusive_group(required=True)
    prompt.add_argument('--prompt', help='user prompt')
    prompt.add_argument('--prompt-file', help='file containing the user prompt')
    parser.add_argument('--base-url', default=DEFAULT_BASE_URL, help='Open WebUI base URL')
    parser.add_argument('--api-key-file', help='file holding the API key (default: prompt-hub .secrets/owui-api-key)')
    parser.add_argument('--tool-id', action='append', default=[], help='override tool_ids (repeatable)')
    parser.add_argument('--no-tools', action='store_true', help='send tool_ids: [] (disable the model tools)')
    parser.add_argument('--tool-loop', choices=['server', 'client'], default='server')
    parser.add_argument('--tool-trace', choices=['none', 'summary', 'full'], default='none')
    parser.add_argument('--tool-trace-file', help='write the full tool trace to this 0600 file')
    parser.add_argument('--tool-trace-max-bytes', type=int, default=4096)
    parser.add_argument('--max-tokens', type=int)
    parser.add_argument('--timeout', type=float, default=900.0)
    parser.add_argument('--output-file', help='write the final answer to this file instead of stdout')
    parser.add_argument('--json', action='store_true', help='print a compact JSON result instead of the answer')
    parser.add_argument('--quiet', action='store_true', help='do not print the tool summary to stderr')
    parser.add_argument('--dry-run', action='store_true', help='print the request body to stderr and exit')
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.tool_trace_file and args.tool_trace == 'none':
        args.tool_trace = 'full'

    prompt = _read_prompt(args)
    payload = _payload(args, prompt)

    if args.dry_run:
        print(json.dumps(payload, indent=2), file=sys.stderr)
        return 0

    key = _read_key(args.api_key_file)
    url = args.base_url.rstrip('/') + '/api/chat/completions'

    try:
        with _request(url, key, payload, args.timeout) as response:
            content_type = response.headers.get('Content-Type', '')
            if 'text/event-stream' not in content_type:
                detail = response.read(MAX_ERROR_CHARS).decode('utf-8', 'replace')
                raise OwuiError(f'unexpected response ({content_type}): {detail}')
            content, trace, usage, trace_meta = _read_stream(response, args.tool_trace)
    except (OwuiError, TimeoutError) as error:
        print(f'owui-chat: {error}', file=sys.stderr)
        return 3 if isinstance(error, TimeoutError) else 1

    if args.tool_trace_file:
        _write_trace(args.tool_trace_file, trace, bool(trace_meta and trace_meta.get('truncated')))

    if not args.quiet and args.tool_trace != 'none':
        _print_trace_summary(trace)

    if args.output_file:
        target = Path(args.output_file)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
        if not args.quiet:
            print(f'answer written to {target}', file=sys.stderr)
        return 0

    if args.json:
        print(
            json.dumps(
                {
                    'content': content,
                    **({'usage': usage} if usage else {}),
                    **({'tool_trace': _compact_trace(trace)} if args.tool_trace != 'none' else {}),
                },
                ensure_ascii=False,
            )
        )
    else:
        sys.stdout.write(content)
        if not content.endswith('\n'):
            sys.stdout.write('\n')

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
