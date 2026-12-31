#!/usr/bin/env python3
"""Validate an AI model API capability & configuration profile JSON file.

Pure Python standard library implementation. Checks structural integrity,
protocol validity, capability vs. requested_features conflicts, security
boundaries (frontend key exposure, custom endpoint trust, recursive plaintext
key scan, URL embedded credentials), and runtime parameter pitfalls.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

VALID_PROTOCOLS = {
    "openai_compatible",
    "vendor_native_rest",
    "vendor_official_sdk",
    "cloud_hosted",
    "local_deployed",
    "enterprise_custom_gateway",
}

VALID_ENVIRONMENTS = {"dev", "test", "prod"}

VALID_ENDPOINT_TRUST = {
    "official",
    "local",
    "enterprise_verified",
    "third_party_compatible",
    "unverified",
}

KNOWN_CAPABILITIES = {
    "text_generation",
    "streaming",
    "reasoning",
    "structured_output",
    "tool_calling",
    "multimodal_image_input",
    "multimodal_audio_input",
    "multimodal_video_input",
    "image_generation",
    "video_generation_async",
    "asr",
    "tts",
    "embedding",
    "rerank",
}

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "0.0.0.0"}

FORBIDDEN_PLAINTEXT_KEY_FIELDS = {"api_key", "secret_key", "access_token", "bearer_token"}


def _issue(code: str, field: str, message: str) -> dict[str, str]:
    return {"code": code, "field": field, "message": message}


def _reject_nonstandard_json_constant(token: str) -> Any:
    raise ValueError(f"JSON 不允许非标准数值常量: {token}")


def _scan_plaintext_keys_recursive(obj: Any, path: str, errors: list[dict[str, str]]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            child_path = f"{path}.{k}" if path else str(k)
            if isinstance(k, str) and k.lower() in FORBIDDEN_PLAINTEXT_KEY_FIELDS:
                if isinstance(v, str) and v.strip():
                    errors.append(
                        _issue(
                            "PLAINTEXT_KEY_IN_CONFIG",
                            child_path,
                            f"禁止在配置文件中直接放置明文凭据字段 {child_path}，请改为 api_key_env 引用环境变量。",
                        )
                    )
            _scan_plaintext_keys_recursive(v, child_path, errors)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _scan_plaintext_keys_recursive(item, f"{path}[{idx}]", errors)


def validate_profile(data: Any) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    if not isinstance(data, dict):
        errors.append(
            _issue("INVALID_ROOT_TYPE", "$", "配置文件顶层必须是 JSON 对象（object）。")
        )
        return {
            "valid": False,
            "error_count": len(errors),
            "warning_count": len(warnings),
            "errors": errors,
            "warnings": warnings,
        }

    # 0. Recursive scan for forbidden plaintext secret fields anywhere in the JSON tree
    _scan_plaintext_keys_recursive(data, "", errors)

    # 1. Basic top-level fields
    provider = data.get("provider")
    if not isinstance(provider, str) or not provider.strip():
        errors.append(_issue("MISSING_PROVIDER", "provider", "缺少有效的 provider 名称。"))

    env = data.get("environment")
    if env is None:
        warnings.append(
            _issue("MISSING_ENVIRONMENT", "environment", "建议显式声明 environment（dev/test/prod）以隔离各环境凭据。")
        )
    elif not isinstance(env, str) or env not in VALID_ENVIRONMENTS:
        errors.append(
            _issue(
                "INVALID_ENVIRONMENT",
                "environment",
                f"environment 必须为 {sorted(VALID_ENVIRONMENTS)} 之一。",
            )
        )

    protocol = data.get("protocol_type")
    if not isinstance(protocol, str) or protocol not in VALID_PROTOCOLS:
        errors.append(
            _issue(
                "INVALID_PROTOCOL",
                "protocol_type",
                f"protocol_type 必须为 {sorted(VALID_PROTOCOLS)} 之一，严禁默认全部按 OpenAI-compatible 处理。",
            )
        )

    # 2. Endpoint validation & security boundary checks
    endpoint = data.get("endpoint")
    if not isinstance(endpoint, dict):
        errors.append(_issue("INVALID_ENDPOINT", "endpoint", "endpoint 必须是对象。"))
        endpoint = {}
    else:
        base_url = endpoint.get("base_url")
        if not isinstance(base_url, str) or not base_url.strip():
            errors.append(_issue("MISSING_BASE_URL", "endpoint.base_url", "缺少 endpoint.base_url。"))
        else:
            parsed = urlparse(base_url.strip())
            if parsed.scheme not in {"http", "https"} or not parsed.hostname:
                errors.append(
                    _issue(
                        "INVALID_BASE_URL",
                        "endpoint.base_url",
                        "endpoint.base_url 必须是合法的 http:// 或 https:// URL。",
                    )
                )
            else:
                if parsed.username or parsed.password:
                    errors.append(
                        _issue(
                            "URL_EMBEDDED_CREDENTIALS",
                            "endpoint.base_url",
                            "禁止在 endpoint.base_url 中内嵌用户名或密码（user:pass@host），请改用独立认证头与环境变量。",
                        )
                    )
                if parsed.scheme == "http" and parsed.hostname not in LOCAL_HOSTS:
                    warnings.append(
                        _issue(
                            "INSECURE_HTTP_ENDPOINT",
                            "endpoint.base_url",
                            "非本机地址使用明文 HTTP 存在密钥与数据窃听风险，建议改用 HTTPS。",
                        )
                    )

        trust = endpoint.get("endpoint_trust")
        if trust is not None and (not isinstance(trust, str) or trust not in VALID_ENDPOINT_TRUST):
            errors.append(
                _issue(
                    "INVALID_ENDPOINT_TRUST",
                    "endpoint.endpoint_trust",
                    f"endpoint_trust 必须为 {sorted(VALID_ENDPOINT_TRUST)} 之一。",
                )
            )
        elif trust in {"third_party_compatible", "unverified"}:
            warnings.append(
                _issue(
                    "UNTRUSTED_OR_THIRD_PARTY_ENDPOINT",
                    "endpoint.endpoint_trust",
                    "当前端点标记为第三方兼容或未核验地址，请确认来源与信任关系，切勿将官方真实密钥误发给未授权网关。",
                )
            )
        elif trust is None:
            warnings.append(
                _issue(
                    "MISSING_ENDPOINT_TRUST",
                    "endpoint.endpoint_trust",
                    "建议显式标记 endpoint_trust（official/local/enterprise_verified/third_party_compatible/unverified）。",
                )
            )

        api_key_env = endpoint.get("api_key_env")
        if protocol != "local_deployed":
            if not isinstance(api_key_env, str) or not api_key_env.strip():
                warnings.append(
                    _issue(
                        "MISSING_API_KEY_ENV",
                        "endpoint.api_key_env",
                        "非本地部署协议建议声明 api_key_env（或对应 IAM/ADC 认证方式）。",
                    )
                )

        if protocol == "cloud_hosted":
            region = endpoint.get("region")
            deployment = endpoint.get("deployment_name")
            if (not isinstance(region, str) or not region.strip()) and (
                not isinstance(deployment, str) or not deployment.strip()
            ):
                warnings.append(
                    _issue(
                        "CLOUD_HOSTED_METADATA_MISSING",
                        "endpoint",
                        "cloud_hosted 协议通常需要明确 region 或 deployment_name，请核对云平台官方文档。",
                    )
                )

    # 3. Model validation
    model = data.get("model")
    if not isinstance(model, dict):
        errors.append(_issue("INVALID_MODEL", "model", "model 必须是对象。"))
    else:
        model_id = model.get("model_id")
        if not isinstance(model_id, str) or not model_id.strip():
            errors.append(_issue("MISSING_MODEL_ID", "model.model_id", "缺少有效的 model.model_id。"))
        for num_field in ("context_window", "max_output_tokens"):
            val = model.get(num_field)
            if val is not None and (isinstance(val, bool) or not isinstance(val, int) or val <= 0):
                errors.append(
                    _issue(
                        "INVALID_MODEL_LIMIT",
                        f"model.{num_field}",
                        f"model.{num_field} 必须是正整数。",
                    )
                )

    # 4. Capabilities vs requested_features conflict check
    capabilities = data.get("capabilities")
    if not isinstance(capabilities, dict):
        errors.append(_issue("INVALID_CAPABILITIES", "capabilities", "capabilities 必须是对象。"))
        capabilities = {}
    else:
        for cap_k, cap_v in capabilities.items():
            if not isinstance(cap_v, bool):
                errors.append(
                    _issue(
                        "INVALID_CAPABILITY_VALUE",
                        f"capabilities.{cap_k}",
                        f"capabilities.{cap_k} 必须为布尔值（true/false）。",
                    )
                )

    requested = data.get("requested_features")
    if not isinstance(requested, list):
        errors.append(
            _issue("INVALID_REQUESTED_FEATURES", "requested_features", "requested_features 必须是字符串数组。")
        )
        requested = []
    else:
        for idx, feat in enumerate(requested):
            if not isinstance(feat, str) or not feat.strip():
                errors.append(
                    _issue(
                        "INVALID_FEATURE_ITEM",
                        f"requested_features[{idx}]",
                        "requested_features 的每一项必须为非空字符串。",
                    )
                )
                continue
            if feat not in KNOWN_CAPABILITIES:
                warnings.append(
                    _issue(
                        "UNKNOWN_CAPABILITY",
                        f"requested_features[{idx}]",
                        f"未在标准能力清单中的特性 '{feat}'，请确认是否在 capabilities 中正确声明。",
                    )
                )
            if capabilities.get(feat) is not True:
                errors.append(
                    _issue(
                        "CAPABILITY_CONFLICT",
                        f"requested_features[{idx}]",
                        f"需求特性 '{feat}' 未被当前模型能力矩阵支持（capabilities.{feat} 不为 true），禁止静默忽略，请更换模型或调整需求。",
                    )
                )

    # 5. Runtime parameters & protocol nuance checks
    runtime = data.get("runtime_parameters")
    if runtime is not None and not isinstance(runtime, dict):
        errors.append(_issue("INVALID_RUNTIME_PARAMETERS", "runtime_parameters", "runtime_parameters 必须是对象。"))
        runtime = {}
    elif isinstance(runtime, dict):
        timeout_ms = runtime.get("timeout_ms")
        if timeout_ms is not None and (
            isinstance(timeout_ms, bool)
            or not isinstance(timeout_ms, (int, float))
            or not math.isfinite(timeout_ms)
            or timeout_ms <= 0
        ):
            errors.append(
                _issue("INVALID_TIMEOUT", "runtime_parameters.timeout_ms", "timeout_ms 必须为有限正数。")
            )

        max_retries = runtime.get("max_retries")
        if max_retries is not None and (
            isinstance(max_retries, bool) or not isinstance(max_retries, int) or max_retries < 0
        ):
            errors.append(
                _issue("INVALID_MAX_RETRIES", "runtime_parameters.max_retries", "max_retries 必须为非负整数。")
            )

        if capabilities.get("reasoning") is True and runtime.get("temperature") is not None:
            warnings.append(
                _issue(
                    "REASONING_TEMPERATURE_CAUTION",
                    "runtime_parameters.temperature",
                    "当前模型启用了 reasoning 能力，部分推理模型不支持或会拒绝 temperature 参数，请以官方文档为准。",
                )
            )

        if "video_generation_async" in requested or "image_generation" in requested:
            if runtime.get("idempotency_supported") is False:
                warnings.append(
                    _issue(
                        "ASYNC_GENERATION_IDEMPOTENCY_RISK",
                        "runtime_parameters.idempotency_supported",
                        "当前生成任务未启用幂等键支持，超时重试可能导致重复生成与重复扣费，请谨慎配置重试策略。",
                    )
                )

        if "streaming" in requested:
            terminator = runtime.get("stream_terminator")
            if protocol == "vendor_native_rest" and terminator == "done_only":
                warnings.append(
                    _issue(
                        "STREAM_TERMINATOR_MISMATCH",
                        "runtime_parameters.stream_terminator",
                        "厂商原生 REST 协议的流式终态不一定使用 [DONE]，请按官方文档校验结束事件或 stop_reason。",
                    )
                )

    # 6. Frontend exposure checks
    fe = data.get("frontend_exposure")
    if fe is not None:
        if not isinstance(fe, dict):
            errors.append(_issue("INVALID_FRONTEND_EXPOSURE", "frontend_exposure", "frontend_exposure 必须是对象。"))
        else:
            if fe.get("server_key_in_frontend") is True:
                errors.append(
                    _issue(
                        "SERVER_KEY_EXPOSED_TO_FRONTEND",
                        "frontend_exposure.server_key_in_frontend",
                        "严禁将长期服务端 API 密钥暴露给前端浏览器或客户端构建产物，必须通过后端代理调用。",
                    )
                )

    # 7. Official documentation check
    doc_check = data.get("doc_verification")
    if not isinstance(doc_check, dict) or doc_check.get("official_doc_checked") is not True:
        warnings.append(
            _issue(
                "OFFICIAL_DOC_NOT_VERIFIED",
                "doc_verification.official_doc_checked",
                "尚未标记已完成官方文档核对，上线前请务必核对真实 endpoint、认证头与参数约束。",
            )
        )

    return {
        "valid": len(errors) == 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="校验 AI 模型 API 能力画像与配置 JSON 的完整性、能力冲突与安全边界。"
    )
    parser.add_argument("--input", required=True, help="待校验的配置 JSON 文件路径")
    args = parser.parse_args(argv)

    path = Path(args.input)
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw, parse_constant=_reject_nonstandard_json_constant)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
        err_payload = {
            "valid": False,
            "error_count": 1,
            "warning_count": 0,
            "errors": [
                _issue("INPUT_READ_OR_PARSE_ERROR", str(path), f"无法读取或解析 JSON 文件: {exc}")
            ],
            "warnings": [],
        }
        print(json.dumps(err_payload, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    result = validate_profile(data)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
