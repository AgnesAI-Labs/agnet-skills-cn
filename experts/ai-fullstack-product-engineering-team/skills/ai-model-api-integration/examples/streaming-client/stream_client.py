#!/usr/bin/env python3
"""Protocol-aware SSE streaming client with truncation detection and cancellation.

Pure Python stdlib implementation.
- Does NOT assume [DONE] is the universal stream terminator.
- Supports OpenAI-compatible (finish_reason / [DONE]), Anthropic-style
  (event: message_stop / stop_reason), Gemini native REST (finishReason),
  and custom terminal markers.
- Validates protocol explicitly instead of silently falling back.
- Detects mid-stream truncation and marks complete=False instead of returning
  partial text as a successful response.
- Supports user cancellation via threading.Event and closes the HTTP stream cleanly.
"""

from __future__ import annotations

import json
import threading
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable

SUPPORTED_STREAM_PROTOCOLS = {
    "openai_compatible",
    "anthropic_native",
    "gemini_native_rest",
    "custom",
}


@dataclass
class StreamResult:
    text: str
    complete: bool
    canceled: bool
    finish_reason: str | None
    terminal_signal: str | None
    chunks_received: int
    error_type: str | None = None
    error_message: str | None = None


def _open(req: urllib.request.Request, timeout: float):
    """Direct-connect local Mock endpoints; preserve proxy behavior for real hosts."""
    host = urllib.parse.urlsplit(req.full_url).hostname or ""
    if host in {"127.0.0.1", "localhost", "::1"}:
        return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=timeout)
    return urllib.request.urlopen(req, timeout=timeout)


def stream_sse(
    url: str,
    *,
    headers: dict[str, str],
    payload: dict[str, Any],
    protocol: str = "openai_compatible",
    custom_terminal_events: set[str] | None = None,
    timeout_s: float = 30.0,
    cancel_event: threading.Event | None = None,
    on_delta: Callable[[str], None] | None = None,
) -> StreamResult:
    if protocol not in SUPPORTED_STREAM_PROTOCOLS:
        raise ValueError(
            f"不支持的流式协议类型: {protocol}，支持范围: {sorted(SUPPORTED_STREAM_PROTOCOLS)}"
        )

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    parts: list[str] = []
    chunks_received = 0
    finish_reason: str | None = None
    terminal_signal: str | None = None
    current_event: str | None = None
    canceled = False
    terminal_events = custom_terminal_events or {"message_stop", "response.completed"}

    with _open(req, timeout=timeout_s) as resp:
        for raw_line in resp:
            if cancel_event is not None and cancel_event.is_set():
                canceled = True
                break

            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line:
                current_event = None
                continue
            if line.startswith(":"):
                continue

            if line.startswith("event:"):
                current_event = line[len("event:") :].strip()
                if protocol in ("anthropic_native", "custom") and current_event in terminal_events:
                    terminal_signal = f"event:{current_event}"
                continue

            if not line.startswith("data:"):
                continue

            data_str = line[len("data:") :].strip()
            if data_str == "[DONE]":
                if protocol in ("openai_compatible", "custom"):
                    terminal_signal = "data:[DONE]"
                break

            try:
                event_obj = json.loads(data_str)
            except json.JSONDecodeError:
                return StreamResult(
                    text="".join(parts),
                    complete=False,
                    canceled=False,
                    finish_reason=finish_reason,
                    terminal_signal=None,
                    chunks_received=chunks_received,
                    error_type="STREAM_CORRUPTED_JSON",
                    error_message=f"流式帧 JSON 解析失败: {data_str[:120]}",
                )

            if protocol == "openai_compatible":
                choices = event_obj.get("choices") or []
                if choices:
                    first = choices[0]
                    delta = first.get("delta") or {}
                    token = delta.get("content")
                    if isinstance(token, str) and token:
                        parts.append(token)
                        chunks_received += 1
                        if on_delta:
                            on_delta(token)
                    if first.get("finish_reason"):
                        finish_reason = str(first["finish_reason"])
                        terminal_signal = f"finish_reason:{finish_reason}"

            elif protocol == "anthropic_native":
                ev_type = event_obj.get("type") or current_event
                if ev_type == "content_block_delta":
                    delta = event_obj.get("delta") or {}
                    token = delta.get("text")
                    if isinstance(token, str) and token:
                        parts.append(token)
                        chunks_received += 1
                        if on_delta:
                            on_delta(token)
                elif ev_type == "message_delta":
                    delta = event_obj.get("delta") or {}
                    if delta.get("stop_reason"):
                        finish_reason = str(delta["stop_reason"])
                elif ev_type == "message_stop":
                    terminal_signal = "type:message_stop"

            elif protocol == "gemini_native_rest":
                candidates = event_obj.get("candidates") or []
                if candidates:
                    first = candidates[0]
                    content_parts = ((first.get("content") or {}).get("parts")) or []
                    for part in content_parts:
                        if isinstance(part, dict) and isinstance(part.get("text"), str) and part["text"]:
                            parts.append(part["text"])
                            chunks_received += 1
                            if on_delta:
                                on_delta(part["text"])
                    if first.get("finishReason"):
                        finish_reason = str(first["finishReason"])
                        terminal_signal = f"finishReason:{finish_reason}"

            else:
                token = event_obj.get("delta") or event_obj.get("text")
                if isinstance(token, str) and token:
                    parts.append(token)
                    chunks_received += 1
                    if on_delta:
                        on_delta(token)
                if event_obj.get("type") in terminal_events or event_obj.get("done") is True:
                    terminal_signal = f"custom:{event_obj.get('type') or 'done'}"

    if canceled:
        return StreamResult(
            text="".join(parts),
            complete=False,
            canceled=True,
            finish_reason="user_canceled",
            terminal_signal=None,
            chunks_received=chunks_received,
            error_type="USER_CANCELED",
            error_message="用户主动停止生成，连接已释放。",
        )

    if terminal_signal is None:
        return StreamResult(
            text="".join(parts),
            complete=False,
            canceled=False,
            finish_reason=finish_reason,
            terminal_signal=None,
            chunks_received=chunks_received,
            error_type="STREAM_TRUNCATED",
            error_message="流式连接在收到协议正常结束信号前中断，禁止将截断内容当作完整结果。",
        )

    return StreamResult(
        text="".join(parts),
        complete=True,
        canceled=False,
        finish_reason=finish_reason,
        terminal_signal=terminal_signal,
        chunks_received=chunks_received,
    )
