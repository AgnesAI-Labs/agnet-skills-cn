#!/usr/bin/env python3
"""Protocol-aware minimal AI model API client (pure Python stdlib).

Demonstrates:
- Externalized base_url, model, timeout, idempotency, and retry config via env/args.
- Multi-protocol payload/response handling (openai_compatible & gemini_native_rest).
- Flexible error classification:
  * 429 transient rate-limit (honors Retry-After) vs. quota exhausted (no retry).
  * Timeout retry gated by idempotency (timeout != provider did not execute).
  * 5xx and transient network errors: exponential backoff with jitter.
- 3-level structured output validation (strict JSON by default; optional fence stripping).
"""

from __future__ import annotations

import json
import os
import random
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any


class APIError(Exception):
    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        error_category: str = "UNKNOWN",
        retryable: bool = False,
        raw_excerpt: str = "",
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error_category = error_category
        self.retryable = retryable
        self.raw_excerpt = raw_excerpt


@dataclass
class ClientConfig:
    base_url: str
    api_key: str
    model: str
    protocol: str = "openai_compatible"  # openai_compatible | gemini_native_rest
    timeout_s: float = 30.0
    max_retries: int = 2
    base_backoff_s: float = 0.5
    max_backoff_s: float = 8.0
    idempotent_request: bool = False
    idempotency_key: str | None = None

    @classmethod
    def from_env(cls) -> "ClientConfig":
        idem_flag = os.getenv("AI_IDEMPOTENT_REQUEST", "").strip().lower() in {"1", "true", "yes"}
        idem_key = os.getenv("AI_IDEMPOTENCY_KEY", "").strip() or None
        return cls(
            base_url=os.getenv("AI_BASE_URL", "http://127.0.0.1:8787/v1"),
            api_key=os.getenv("AI_API_KEY", ""),
            model=os.getenv("AI_MODEL", "demo-chat-model"),
            protocol=os.getenv("AI_PROTOCOL", "openai_compatible"),
            timeout_s=float(os.getenv("AI_READ_TIMEOUT_MS", "30000")) / 1000.0,
            max_retries=int(os.getenv("AI_MAX_RETRIES", "2")),
            idempotent_request=idem_flag,
            idempotency_key=idem_key,
        )


@dataclass
class ModelResponse:
    content: str
    model: str
    finish_reason: str | None = None
    usage: dict[str, Any] = field(default_factory=dict)
    attempts: int = 1
    protocol: str = "openai_compatible"


QUOTA_KEYWORDS = ("insufficient_quota", "quota_exceeded", "billing_hard_limit", "exceeded your current quota")


def _open(req: urllib.request.Request, timeout: float):
    """Direct-connect local Mock endpoints; preserve proxy behavior for real hosts."""
    host = urllib.parse.urlsplit(req.full_url).hostname or ""
    if host in {"127.0.0.1", "localhost", "::1"}:
        return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=timeout)
    return urllib.request.urlopen(req, timeout=timeout)


def classify_http_error(status_code: int, body_text: str) -> tuple[str, bool]:
    lowered = body_text.lower()
    if status_code in (401, 403):
        return ("AUTH_ERROR", False)
    if status_code in (400, 404, 422):
        return ("CLIENT_REQUEST_ERROR", False)
    if status_code == 429:
        if any(k in lowered for k in QUOTA_KEYWORDS):
            return ("QUOTA_EXHAUSTED", False)
        return ("RATE_LIMITED", True)
    if 500 <= status_code < 600:
        return ("PROVIDER_SERVER_ERROR", True)
    return ("HTTP_ERROR", False)


def _parse_retry_after(headers: Any) -> float | None:
    if not headers:
        return None
    raw = headers.get("Retry-After")
    if not raw:
        return None
    try:
        val = float(raw)
        return max(0.0, val)
    except ValueError:
        return None


def _build_request(config: ClientConfig, prompt: str, extra_params: dict[str, Any] | None = None) -> tuple[str, dict[str, str], dict[str, Any]]:
    extra = dict(extra_params or {})
    if config.protocol == "openai_compatible":
        url = f"{config.base_url.rstrip('/')}/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config.api_key}",
        }
        if config.idempotency_key:
            headers["Idempotency-Key"] = config.idempotency_key
        payload: dict[str, Any] = {
            "model": config.model,
            "messages": [{"role": "user", "content": prompt}],
            **extra,
        }
        return url, headers, payload

    if config.protocol == "gemini_native_rest":
        root = config.base_url.rstrip("/")
        if root.endswith("/v1beta") or root.endswith("/v1"):
            url = f"{root}/models/{config.model}:generateContent"
        else:
            url = f"{root}/v1beta/models/{config.model}:generateContent"
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": config.api_key,
        }
        payload = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            **extra,
        }
        return url, headers, payload

    raise ValueError(f"不支持的协议类型: {config.protocol}")


def _parse_response(protocol: str, body: dict[str, Any], default_model: str, attempts: int) -> ModelResponse:
    if protocol == "openai_compatible":
        choices = body.get("choices")
        if not isinstance(choices, list) or not choices:
            raise APIError("响应缺少有效的 choices 列表", error_category="MALFORMED_RESPONSE")
        first = choices[0]
        message = first.get("message") or {}
        content = message.get("content", "")
        return ModelResponse(
            content=content if isinstance(content, str) else json.dumps(content, ensure_ascii=False),
            model=str(body.get("model") or default_model),
            finish_reason=first.get("finish_reason"),
            usage=body.get("usage") if isinstance(body.get("usage"), dict) else {},
            attempts=attempts,
            protocol=protocol,
        )

    if protocol == "gemini_native_rest":
        candidates = body.get("candidates")
        if not isinstance(candidates, list) or not candidates:
            raise APIError("Gemini 原生响应缺少有效的 candidates 列表", error_category="MALFORMED_RESPONSE")
        first = candidates[0]
        parts = ((first.get("content") or {}).get("parts")) or []
        texts = [p.get("text", "") for p in parts if isinstance(p, dict) and isinstance(p.get("text"), str)]
        return ModelResponse(
            content="".join(texts),
            model=default_model,
            finish_reason=first.get("finishReason"),
            usage=body.get("usageMetadata") if isinstance(body.get("usageMetadata"), dict) else {},
            attempts=attempts,
            protocol=protocol,
        )

    raise ValueError(f"不支持的协议类型: {protocol}")


def call_model(
    config: ClientConfig,
    prompt: str,
    *,
    extra_params: dict[str, Any] | None = None,
    sleep_fn: Any = time.sleep,
) -> ModelResponse:
    url, headers, payload = _build_request(config, prompt, extra_params)
    data_bytes = json.dumps(payload).encode("utf-8")

    attempt = 0
    while True:
        attempt += 1
        req = urllib.request.Request(url, data=data_bytes, headers=headers, method="POST")
        try:
            with _open(req, timeout=config.timeout_s) as resp:
                raw_body = resp.read().decode("utf-8", errors="replace")
            try:
                parsed = json.loads(raw_body)
            except json.JSONDecodeError as exc:
                raise APIError(
                    f"响应体不是合法 JSON（疑似传输损坏或网关异常）: {exc}",
                    error_category="TRANSPORT_CORRUPTION",
                    retryable=False,
                    raw_excerpt=raw_body[:200],
                ) from exc
            return _parse_response(config.protocol, parsed, config.model, attempt)

        except urllib.error.HTTPError as exc:
            body_text = ""
            try:
                body_text = exc.read().decode("utf-8", errors="replace")
            except OSError:
                body_text = ""
            category, retryable = classify_http_error(exc.code, body_text)
            if retryable and attempt <= config.max_retries:
                retry_after = _parse_retry_after(exc.headers)
                delay = (
                    retry_after
                    if retry_after is not None
                    else min(config.max_backoff_s, config.base_backoff_s * (2 ** (attempt - 1)))
                    + random.uniform(0.0, 0.1)
                )
                sleep_fn(delay)
                continue
            raise APIError(
                f"HTTP {exc.code} ({category}): {body_text[:200]}",
                status_code=exc.code,
                error_category=category,
                retryable=retryable,
                raw_excerpt=body_text[:200],
            ) from exc

        except (TimeoutError, socket.timeout) as exc:
            can_retry_timeout = bool(config.idempotent_request or config.idempotency_key)
            if can_retry_timeout and attempt <= config.max_retries:
                delay = min(config.max_backoff_s, config.base_backoff_s * (2 ** (attempt - 1))) + random.uniform(0.0, 0.1)
                sleep_fn(delay)
                continue
            raise APIError(
                "请求超时：非幂等请求默认不自动重试，避免重复执行或重复扣费。",
                error_category="TIMEOUT_NO_BLIND_RETRY",
                retryable=can_retry_timeout,
            ) from exc

        except urllib.error.URLError as exc:
            if isinstance(exc.reason, (TimeoutError, socket.timeout)):
                can_retry_timeout = bool(config.idempotent_request or config.idempotency_key)
                if can_retry_timeout and attempt <= config.max_retries:
                    delay = min(config.max_backoff_s, config.base_backoff_s * (2 ** (attempt - 1))) + random.uniform(0.0, 0.1)
                    sleep_fn(delay)
                    continue
                raise APIError(
                    "请求超时：非幂等请求默认不自动重试，避免重复执行或重复扣费。",
                    error_category="TIMEOUT_NO_BLIND_RETRY",
                    retryable=can_retry_timeout,
                ) from exc
            if attempt <= config.max_retries:
                delay = min(config.max_backoff_s, config.base_backoff_s * (2 ** (attempt - 1))) + random.uniform(0.0, 0.1)
                sleep_fn(delay)
                continue
            raise APIError(
                f"网络连接失败: {exc.reason}",
                error_category="NETWORK_ERROR",
                retryable=True,
            ) from exc


def validate_structured_output(
    raw_text: str,
    *,
    required_fields: list[str] | None = None,
    field_types: dict[str, type] | None = None,
    allow_markdown_fence: bool = False,
) -> dict[str, Any]:
    """3-level structured output validation:
    Level 1: JSON syntax (strict by default; strip markdown code fence only when
             allow_markdown_fence=True).
    Level 2: Basic required fields presence.
    Level 3: Field type/schema compliance.
    """
    stripped = raw_text.strip()
    if allow_markdown_fence and stripped.startswith("```"):
        lines = stripped.splitlines()
        if len(lines) >= 3 and lines[-1].strip() == "```":
            stripped = "\n".join(lines[1:-1]).strip()

    try:
        parsed = json.loads(stripped)
    except json.JSONDecodeError as exc:
        return {
            "ok": False,
            "level": "L1_SYNTAX",
            "error_type": "JSON_PARSE_ERROR",
            "message": f"JSON 语法解析失败（可能被截断或包含非 JSON 文本）: {exc}",
            "data": None,
        }

    if not isinstance(parsed, dict):
        return {
            "ok": False,
            "level": "L2_BASIC_FIELDS",
            "error_type": "SCHEMA_ROOT_NOT_OBJECT",
            "message": "结构化输出顶层必须为 JSON 对象。",
            "data": parsed,
        }

    missing = [f for f in (required_fields or []) if f not in parsed]
    if missing:
        return {
            "ok": False,
            "level": "L2_BASIC_FIELDS",
            "error_type": "MISSING_REQUIRED_FIELDS",
            "message": f"缺少必填字段: {missing}",
            "data": parsed,
        }

    type_errors = []
    for key, expected_type in (field_types or {}).items():
        if key in parsed:
            val = parsed[key]
            if expected_type is int and isinstance(val, bool):
                type_errors.append(f"{key}: expected int, got bool")
            elif not isinstance(val, expected_type):
                type_errors.append(f"{key}: expected {expected_type.__name__}, got {type(val).__name__}")

    if type_errors:
        return {
            "ok": False,
            "level": "L3_SCHEMA_TYPES",
            "error_type": "SCHEMA_TYPE_MISMATCH",
            "message": "; ".join(type_errors),
            "data": parsed,
        }

    return {"ok": True, "level": "L3_PASSED", "error_type": None, "message": "校验通过", "data": parsed}


if __name__ == "__main__":
    cfg = ClientConfig.from_env()
    resp = call_model(cfg, "Hello, verify minimal connectivity.")
    print(json.dumps(resp.__dict__, ensure_ascii=False, indent=2))
