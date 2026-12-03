"""Tests for tools/owui-chat.py (stdlib only)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import stat
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HELPER = Path(__file__).resolve().parents[1] / 'tools' / 'owui-chat.py'
SPEC = importlib.util.spec_from_file_location('owui_chat', HELPER)
owui_chat = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(owui_chat)

API_KEY = 'test-key-not-for-output'


class StubHandler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *_args):
        pass

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length))
        self.server.body = body
        trace = body.get('tool_trace', 'none')
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()

        def send(event):
            self.wfile.write(b'data: ' + json.dumps(event).encode() + b'\n\n')

        if trace != 'none':
            send(
                {
                    'tool_trace': [
                        {
                            'name': 'lookup',
                            'status': 'completed',
                            'duration_ms': 4,
                            **({'arguments': {'q': 'x'}, 'result': 'secret tool output'} if trace == 'full' else {}),
                        }
                    ],
                    'tool_trace_truncated': False,
                }
            )
        send({'choices': [{'delta': {'role': 'assistant'}, 'finish_reason': None}]})
        send({'choices': [{'delta': {'content': 'final answer'}, 'finish_reason': None}]})
        send({'choices': [{'delta': {}, 'finish_reason': 'stop'}]})
        self.wfile.write(b'data: [DONE]\n\n')


class OwuiChatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), StubHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f'http://127.0.0.1:{cls.server.server_port}'
        cls.key_file = tempfile.NamedTemporaryFile('w', delete=False)
        cls.key_file.write(API_KEY)
        cls.key_file.close()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        os.unlink(cls.key_file.name)

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = owui_chat.main(
                [
                    '--base-url',
                    self.base_url,
                    '--api-key-file',
                    self.key_file.name,
                    '--model',
                    'mock',
                    '--prompt',
                    'hello',
                    *args,
                ]
            )
        return code, out.getvalue(), err.getvalue()

    def test_stdout_is_only_the_final_answer(self):
        code, out, err = self.run_cli('--tool-trace', 'summary')
        self.assertEqual(code, 0)
        self.assertEqual(out, 'final answer\n')
        self.assertIn('lookup completed', err)
        self.assertNotIn('secret tool output', out)
        self.assertNotIn(API_KEY, out + err)
        self.assertEqual(self.server.body['tool_loop'], 'server')
        self.assertTrue(self.server.body['stream'])
        self.assertNotIn('tool_ids', self.server.body)

    def test_full_trace_goes_to_a_private_file_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            trace = Path(tmp) / 'trace.json'
            code, out, err = self.run_cli(
                '--tool-trace', 'full', '--tool-trace-file', str(trace)
            )
            self.assertEqual(code, 0)
            self.assertEqual(out, 'final answer\n')
            self.assertNotIn('secret tool output', out)
            self.assertEqual(stat.S_IMODE(trace.stat().st_mode), 0o600)
            saved = json.loads(trace.read_text())
            self.assertEqual(saved['tool_trace'][0]['result'], 'secret tool output')
            self.assertIn('lookup completed', err)

    def test_dry_run_does_not_call_or_print_the_key(self):
        code, out, err = self.run_cli('--dry-run')
        self.assertEqual(code, 0)
        self.assertEqual(out, '')
        self.assertIn('"model": "mock"', err)
        self.assertNotIn(API_KEY, out + err)

    def test_json_mode_is_compact(self):
        code, out, err = self.run_cli('--json')
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(result['content'], 'final answer')
        self.assertNotIn('tool_trace', result)
        self.assertNotIn(API_KEY, out + err)

    def test_json_full_trace_stays_compact(self):
        code, out, err = self.run_cli('--json', '--tool-trace', 'full')
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertNotIn('result', result['tool_trace'][0])
        self.assertNotIn('secret tool output', out)
        self.assertNotIn(API_KEY, out + err)

    def test_tool_ids_override_is_forwarded(self):
        code, out, err = self.run_cli('--tool-id', 'server:mcp:test')
        self.assertEqual(code, 0)
        self.assertEqual(self.server.body['tool_ids'], ['server:mcp:test'])
        self.assertEqual(out, 'final answer\n')


if __name__ == '__main__':
    unittest.main()
