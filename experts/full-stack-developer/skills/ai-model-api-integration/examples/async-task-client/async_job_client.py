#!/usr/bin/env python3
"""Async model generation job client (e.g., video/image generation) in pure stdlib.

Demonstrates:
- Task submission with Idempotency-Key to prevent duplicate generation & double billing.
- Custom auth header support (Bearer or native vendor headers like x-goog-api-key).
- Persisting task_id immediately after submission.
- Exponential backoff polling with cap, transient 429/5xx/network tolerance on
  idempotent GET polls, total max wait time, and explicit status handling
  (queued / running / succeeded / failed / canceled / expired / timeout).
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from typing import Any


@dataclass
class AsyncJobResult:
    task_id: str
    idempotency_key: str
    status: str  # succeeded | failed | canceled | expired | timeout
    output_url: str | None = None
    error_message: str | None = None
    polls: int = 0


def _open(req: urllib.request.Request, timeout: float):
    """Direct-connect local Mock endpoints; preserve proxy behavior for real hosts."""
    host = urllib.parse.urlsplit(req.full_url).hostname or ""
    if host in {"127.0.0.1", "localhost", "::1"}:
        return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=timeout)
    return urllib.request.urlopen(req, timeout=timeout)


def _build_auth_headers(
    api_key: str,
    *,
    auth_header_name: str = "Authorization",
    auth_scheme: str = "Bearer",
    extra_headers: dict[str, str] | None = None,
) -> dict[str, str]:
    headers = dict(extra_headers or {})
    if api_key:
        headers[auth_header_name] = f"{auth_scheme} {api_key}".strip() if auth_scheme else api_key
    return headers


def submit_async_job(
    submit_url: str,
    *,
    api_key: str,
    payload: dict[str, Any],
    idempotency_key: str | None = None,
    auth_header_name: str = "Authorization",
    auth_scheme: str = "Bearer",
    extra_headers: dict[str, str] | None = None,
    timeout_s: float = 30.0,
) -> tuple[str, str]:
    idem_key = idempotency_key or f"job-{uuid.uuid4().hex}"
    headers = _build_auth_headers(
        api_key,
        auth_header_name=auth_header_name,
        auth_scheme=auth_scheme,
        extra_headers=extra_headers,
    )
    headers["Content-Type"] = "application/json"
    headers["Idempotency-Key"] = idem_key
    req = urllib.request.Request(
        submit_url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with _open(req, timeout=timeout_s) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    task_id = str(data.get("task_id") or data.get("id") or "")
    if not task_id:
        raise ValueError("异步任务提交响应缺少 task_id。")
    return task_id, idem_key


def poll_async_job(
    status_url_template: str,
    *,
    task_id: str,
    idempotency_key: str,
    api_key: str,
    poll_interval_s: float = 0.5,
    backoff_factor: float = 1.5,
    max_interval_s: float = 10.0,
    max_wait_s: float = 30.0,
    timeout_s: float = 15.0,
    auth_header_name: str = "Authorization",
    auth_scheme: str = "Bearer",
    extra_headers: dict[str, str] | None = None,
    sleep_fn: Any = time.sleep,
) -> AsyncJobResult:
    status_url = status_url_template.format(task_id=task_id)
    headers = _build_auth_headers(
        api_key,
        auth_header_name=auth_header_name,
        auth_scheme=auth_scheme,
        extra_headers=extra_headers,
    )
    deadline = time.monotonic() + max_wait_s
    current_interval = max(0.01, poll_interval_s)
    polls = 0

    while True:
        polls += 1
        req = urllib.request.Request(status_url, headers=headers, method="GET")
        try:
            with _open(req, timeout=timeout_s) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code in (429,) or 500 <= exc.code < 600:
                if time.monotonic() >= deadline:
                    return AsyncJobResult(
                        task_id=task_id,
                        idempotency_key=idempotency_key,
                        status="timeout",
                        error_message=f"轮询期间持续遇到 HTTP {exc.code} 且已超最大等待时间。",
                        polls=polls,
                    )
                sleep_fn(current_interval)
                current_interval = min(max_interval_s, current_interval * max(1.0, backoff_factor))
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            if time.monotonic() >= deadline:
                return AsyncJobResult(
                    task_id=task_id,
                    idempotency_key=idempotency_key,
                    status="timeout",
                    error_message=f"轮询网络异常且已超最大等待时间: {exc}",
                    polls=polls,
                )
            sleep_fn(current_interval)
            current_interval = min(max_interval_s, current_interval * max(1.0, backoff_factor))
            continue

        status = str(body.get("status", "")).lower()
        if status in ("succeeded", "completed"):
            return AsyncJobResult(
                task_id=task_id,
                idempotency_key=idempotency_key,
                status="succeeded",
                output_url=body.get("output_url"),
                polls=polls,
            )
        if status in ("failed", "error"):
            return AsyncJobResult(
                task_id=task_id,
                idempotency_key=idempotency_key,
                status="failed",
                error_message=str(body.get("error") or "任务执行失败"),
                polls=polls,
            )
        if status in ("canceled", "cancelled"):
            return AsyncJobResult(
                task_id=task_id,
                idempotency_key=idempotency_key,
                status="canceled",
                polls=polls,
            )
        if status == "expired":
            return AsyncJobResult(
                task_id=task_id,
                idempotency_key=idempotency_key,
                status="expired",
                error_message=str(body.get("error") or "任务已过期，请核对后重新发起新任务。"),
                polls=polls,
            )

        if time.monotonic() >= deadline:
            return AsyncJobResult(
                task_id=task_id,
                idempotency_key=idempotency_key,
                status="timeout",
                error_message=f"轮询超过最大等待时间 {max_wait_s}s，请凭 task_id={task_id} 后续继续查询，切勿直接重复提交。",
                polls=polls,
            )

        sleep_fn(current_interval)
        current_interval = min(max_interval_s, current_interval * max(1.0, backoff_factor))
