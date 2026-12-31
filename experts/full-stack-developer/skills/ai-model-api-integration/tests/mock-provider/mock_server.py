#!/usr/bin/env python3
"""Local HTTP mock provider server for S015 unit and contract tests (pure stdlib).

Supports:
- OpenAI-compatible sync chat completions (200, 401, 429 rate-limit vs quota, 500 recovery, timeout, corrupted JSON)
- Native Gemini REST generateContent & streamGenerateContent SSE
- SSE streaming (OpenAI-compatible complete, truncated, Anthropic-native without [DONE], slow cancelable stream)
- Async generation jobs with Idempotency-Key deduplication, polling states (queued/running/succeeded/failed/expired/hang),
  and custom auth header inspection.
"""

from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any


class MockProviderState:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.counters: dict[str, int] = {}
        self.jobs_by_idem: dict[str, str] = {}
        self.jobs: dict[str, dict[str, Any]] = {}

    def bump(self, key: str) -> int:
        with self.lock:
            self.counters[key] = self.counters.get(key, 0) + 1
            return self.counters[key]


def make_handler(state: MockProviderState) -> type[BaseHTTPRequestHandler]:
    class MockHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _send_json(self, code: int, payload: Any, extra_headers: dict[str, str] | None = None) -> None:
            raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            try:
                self.send_response(code)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                for k, v in (extra_headers or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(raw)
            except OSError:
                return

        def _send_bytes(self, code: int, raw: bytes, content_type: str) -> None:
            try:
                self.send_response(code)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
            except OSError:
                return

        def _read_json(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            return json.loads(raw.decode("utf-8"))

        def do_POST(self) -> None:  # noqa: N802
            if self.path == "/v1/audio/transcriptions":
                self.rfile.read(int(self.headers.get("Content-Length", "0") or 0))
                self._send_json(200, {"text": "Mock transcription result", "language": "zh", "duration": 1.0})
                return

            if self.path == "/v1/audio/speech":
                self._read_json()
                self._send_bytes(200, b"RIFF\x00\x00\x00\x00WAVEfmt ", "audio/wav")
                return

            if self.path == "/v1/chat/completions":
                auth = self.headers.get("Authorization", "")
                if auth == "Bearer bad-key":
                    self._send_json(401, {"error": {"message": "Invalid API key", "type": "authentication_error"}})
                    return

                body = self._read_json()
                mode = body.get("mock_mode", "ok")

                if mode == "rate_limit_once":
                    hit = state.bump("rate_limit_once")
                    if hit == 1:
                        self._send_json(
                            429,
                            {"error": {"message": "Rate limit reached", "type": "rate_limit_error"}},
                            extra_headers={"Retry-After": "0.02"},
                        )
                        return

                if mode == "quota_exhausted":
                    self._send_json(
                        429,
                        {"error": {"message": "You exceeded your current quota", "code": "insufficient_quota"}},
                    )
                    return

                if mode == "server_500_once":
                    hit = state.bump("server_500_once")
                    if hit == 1:
                        self._send_json(500, {"error": {"message": "Temporary upstream error"}})
                        return

                if mode == "slow_timeout":
                    state.bump("slow_timeout")
                    time.sleep(0.35)

                if mode == "corrupted_json":
                    raw = b"{broken-json"
                    try:
                        self.send_response(200)
                        self.send_header("Content-Type", "application/json")
                        self.send_header("Content-Length", str(len(raw)))
                        self.end_headers()
                        self.wfile.write(raw)
                    except OSError:
                        return
                    return

                self._send_json(
                    200,
                    {
                        "id": "chatcmpl-mock-001",
                        "model": body.get("model", "demo-model"),
                        "choices": [
                            {
                                "index": 0,
                                "message": {"role": "assistant", "content": "Mock OpenAI-compatible reply"},
                                "finish_reason": "stop",
                            }
                        ],
                        "usage": {"prompt_tokens": 12, "completion_tokens": 8, "total_tokens": 20},
                    },
                )
                return

            if self.path.startswith("/v1beta/models/") and self.path.endswith(":generateContent"):
                if not self.headers.get("x-goog-api-key"):
                    self._send_json(403, {"error": {"message": "Missing x-goog-api-key"}})
                    return
                self._read_json()
                self._send_json(
                    200,
                    {
                        "candidates": [
                            {
                                "content": {
                                    "role": "model",
                                    "parts": [{"text": "Mock Gemini native REST reply"}],
                                },
                                "finishReason": "STOP",
                            }
                        ],
                        "usageMetadata": {
                            "promptTokenCount": 10,
                            "candidatesTokenCount": 7,
                            "totalTokenCount": 17,
                        },
                    },
                )
                return

            if self.path == "/v1/stream/complete":
                self._read_json()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                frames = [
                    'data: {"choices":[{"delta":{"content":"Hello "},"finish_reason":null}]}\n\n',
                    'data: {"choices":[{"delta":{"content":"world!"},"finish_reason":"stop"}]}\n\n',
                    "data: [DONE]\n\n",
                ]
                for frame in frames:
                    self.wfile.write(frame.encode("utf-8"))
                    self.wfile.flush()
                return

            if self.path == "/v1/stream/truncated":
                self._read_json()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                self.wfile.write(
                    b'data: {"choices":[{"delta":{"content":"Partial answer..."},"finish_reason":null}]}\n\n'
                )
                self.wfile.flush()
                return

            if self.path == "/v1/stream/anthropic":
                self._read_json()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                frames = [
                    'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"text":"Claude "}}\n\n',
                    'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"text":"stream ok"}}\n\n',
                    'event: message_delta\ndata: {"type":"message_delta","delta":{"stop_reason":"end_turn"}}\n\n',
                    'event: message_stop\ndata: {"type":"message_stop"}\n\n',
                ]
                for frame in frames:
                    self.wfile.write(frame.encode("utf-8"))
                    self.wfile.flush()
                return

            if self.path == "/v1/stream/gemini":
                self._read_json()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                frames = [
                    'data: {"candidates":[{"content":{"parts":[{"text":"Gemini "}]}}]}\n\n',
                    'data: {"candidates":[{"content":{"parts":[{"text":"native stream"}]},"finishReason":"STOP"}]}\n\n',
                ]
                for frame in frames:
                    self.wfile.write(frame.encode("utf-8"))
                    self.wfile.flush()
                return

            if self.path == "/v1/stream/slow":
                self._read_json()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                for idx in range(10):
                    try:
                        chunk = f'data: {{"choices":[{{"delta":{{"content":"chunk{idx} "}},"finish_reason":null}}]}}\n\n'
                        self.wfile.write(chunk.encode("utf-8"))
                        self.wfile.flush()
                        time.sleep(0.05)
                    except OSError:
                        return
                try:
                    self.wfile.write(b"data: [DONE]\n\n")
                    self.wfile.flush()
                except OSError:
                    return
                return

            if self.path == "/v1/async/videos":
                body = self._read_json()
                idem = self.headers.get("Idempotency-Key") or f"auto-{state.bump('auto_job')}"
                with state.lock:
                    if idem in state.jobs_by_idem:
                        task_id = state.jobs_by_idem[idem]
                    else:
                        seq = len(state.jobs) + 1
                        task_id = f"vid-task-{seq:03d}"
                        state.jobs_by_idem[idem] = task_id
                        state.jobs[task_id] = {
                            "mode": body.get("mock_mode", "succeed"),
                            "polls": 0,
                        }
                self._send_json(202, {"task_id": task_id, "status": "queued"})
                return

            self._send_json(404, {"error": {"message": f"Unknown path: {self.path}"}})

        def do_GET(self) -> None:  # noqa: N802
            if self.path.startswith("/v1/async/videos/"):
                task_id = self.path.split("/")[-1]
                with state.lock:
                    job = state.jobs.get(task_id)
                    if not job:
                        self._send_json(404, {"error": "Task not found"})
                        return
                    job["polls"] += 1
                    polls = job["polls"]
                    mode = job["mode"]

                if mode == "hang":
                    self._send_json(200, {"task_id": task_id, "status": "running"})
                    return
                if mode == "expired":
                    self._send_json(200, {"task_id": task_id, "status": "expired", "error": "Task expired"})
                    return
                if mode == "flaky_poll" and polls == 1:
                    self._send_json(503, {"error": "Temporary polling error"})
                    return
                if mode == "fail" and polls >= 2:
                    self._send_json(200, {"task_id": task_id, "status": "failed", "error": "Safety filter triggered"})
                    return
                if polls == 1:
                    self._send_json(200, {"task_id": task_id, "status": "queued"})
                elif polls == 2:
                    self._send_json(200, {"task_id": task_id, "status": "running"})
                else:
                    self._send_json(
                        200,
                        {
                            "task_id": task_id,
                            "status": "succeeded",
                            "output_url": f"https://cdn.example.com/videos/{task_id}.mp4",
                        },
                    )
                return

            self._send_json(404, {"error": {"message": f"Unknown path: {self.path}"}})

    return MockHandler


def start_mock_server() -> tuple[ThreadingHTTPServer, MockProviderState, str]:
    state = MockProviderState()
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(state))
    host, port = server.server_address
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, state, f"http://{host}:{port}"
