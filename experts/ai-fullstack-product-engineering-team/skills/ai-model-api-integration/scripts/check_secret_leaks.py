#!/usr/bin/env python3
"""Scan files or directories for suspected plaintext API keys and auth headers.

Pure Python standard library implementation.
IMPORTANT: Regex/rule-based scanning only detects known patterns and does NOT
guarantee complete security or zero secret leakage.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    ".next",
    "dist",
    "build",
    ".idea",
    ".vscode",
}

TEXT_CHECK_CHUNK = 4096
INLINE_IGNORE_MARKER = "secret-scan: ignore"

PLACEHOLDER_HINTS = (
    "your_",
    "your-",
    "replace_me",
    "placeholder",
    "example",
    "dummy",
    "sample",
    "mock",
    "fake",
    "test_key",
    "test-key",
    "changeme",
    "not-required",
    "xxxx",
    "****",
    "<",
    "${",
    "process.env",
    "os.getenv",
    "os.environ",
    "system.getenv",
)

PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "OPENAI_OR_COMPAT_SK_KEY",
        "high",
        re.compile(r"\bsk-(?:proj-|ant-|svcacct-|live-|test-)?[A-Za-z0-9_-]{20,}\b"),
    ),
    (
        "GOOGLE_API_KEY",
        "high",
        re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    ),
    (
        "AWS_ACCESS_KEY_ID",
        "high",
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    ),
    (
        "GITHUB_TOKEN",
        "high",
        re.compile(r"\b(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,})\b"),
    ),
    (
        "HUGGINGFACE_TOKEN",
        "high",
        re.compile(r"\bhf_[A-Za-z0-9]{20,}\b"),
    ),
    (
        "PRIVATE_KEY_HEADER",
        "critical",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    ),
    (
        "AUTH_BEARER_HEADER",
        "high",
        re.compile(r"(?i)Authorization['\"]?\s*[:=]\s*['\"]?Bearer\s+([A-Za-z0-9._~+/=-]{16,})"),
    ),
    (
        "HARDCODED_API_KEY_ASSIGNMENT",
        "medium",
        re.compile(
            r"(?i)\b(?:api[_-]?key|x-api-key|x-goog-api-key|secret[_-]?key|access[_-]?token)\b['\"]?\s*[:=]\s*['\"]([A-Za-z0-9._~+/=-]{16,})['\"]"
        ),
    ),
    (
        "UNQUOTED_API_KEY_HEADER_OR_ENV",
        "medium",
        re.compile(
            r"(?i)\b(?:x-api-key|x-goog-api-key|api[_-]?key|secret[_-]?key)\b\s*[:=]\s*([A-Za-z0-9._~+/=-]{16,})(?:\s|$)"
        ),
    ),
    (
        "FRONTEND_PUBLIC_API_KEY_ENV",
        "high",
        re.compile(r"\b(?:NEXT_PUBLIC|VITE|REACT_APP)_[A-Z0-9_]*(?:API_KEY|SECRET|TOKEN)\b"),
    ),
]


def _is_binary_file(path: Path) -> bool:
    try:
        with path.open("rb") as fh:
            chunk = fh.read(TEXT_CHECK_CHUNK)
        return b"\x00" in chunk
    except OSError:
        return True


def _looks_like_placeholder(text: str) -> bool:
    lowered = text.lower()
    return any(hint in lowered for hint in PLACEHOLDER_HINTS)


def _redact(secret: str) -> str:
    if len(secret) <= 8:
        return "***"
    return f"{secret[:4]}...{secret[-4:]}"


def _matches_exclude(rel_path: str, excludes: list[str]) -> bool:
    norm = rel_path.replace("\\", "/")
    for pat in excludes:
        if fnmatch.fnmatch(norm, pat) or pat in norm:
            return True
    return False


def scan_text(content: str, file_label: str) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for line_no, line in enumerate(content.splitlines(), start=1):
        if INLINE_IGNORE_MARKER in line:
            continue
        seen_on_line: set[tuple[str, str]] = set()
        for rule_id, severity, pattern in PATTERNS:
            for match in pattern.finditer(line):
                matched_text = match.group(1) if match.lastindex else match.group(0)
                if rule_id != "FRONTEND_PUBLIC_API_KEY_ENV" and _looks_like_placeholder(matched_text):
                    continue
                redacted = (
                    matched_text
                    if rule_id == "FRONTEND_PUBLIC_API_KEY_ENV"
                    else _redact(matched_text)
                )
                dedup_key = (rule_id, redacted)
                if dedup_key in seen_on_line:
                    continue
                seen_on_line.add(dedup_key)
                findings.append(
                    {
                        "file": file_label,
                        "line": line_no,
                        "rule_id": rule_id,
                        "severity": severity,
                        "redacted_match": redacted,
                    }
                )
    return findings


def scan_path(
    target: Path,
    *,
    max_file_bytes: int = 2 * 1024 * 1024,
    excludes: list[str] | None = None,
) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    files_scanned = 0
    files_skipped = 0
    exclude_list = excludes or []

    if not target.exists():
        raise FileNotFoundError(f"目标路径不存在: {target}")

    if target.is_file():
        candidates = [target]
    else:
        candidates = []
        for root, dirs, files in os.walk(target):
            dirs[:] = [d for d in dirs if d not in DEFAULT_SKIP_DIRS]
            for name in sorted(files):
                candidates.append(Path(root) / name)

    for file_path in candidates:
        rel_str = str(file_path.relative_to(target)) if target.is_dir() else file_path.name
        if exclude_list and _matches_exclude(rel_str, exclude_list):
            files_skipped += 1
            continue

        try:
            if file_path.stat().st_size > max_file_bytes:
                files_skipped += 1
                continue
        except OSError:
            files_skipped += 1
            continue

        if _is_binary_file(file_path):
            files_skipped += 1
            continue

        try:
            text = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            files_skipped += 1
            continue

        files_scanned += 1
        findings.extend(scan_text(text, str(file_path)))

    return {
        "clean": len(findings) == 0,
        "files_scanned": files_scanned,
        "files_skipped": files_skipped,
        "finding_count": len(findings),
        "findings": findings,
        "disclaimer": (
            "本脚本仅基于已知正则规则扫描疑似明文密钥、Authorization 头及前端公开环境变量命名，"
            "未发现告警仅代表当前规则集未命中，不构成绝对安全证明。"
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="扫描源码、配置或日志中的疑似明文 API 密钥与前端密钥暴露风险。"
    )
    parser.add_argument("--path", required=True, help="待扫描的文件或目录路径")
    parser.add_argument(
        "--max-file-bytes",
        type=int,
        default=2 * 1024 * 1024,
        help="单文件扫描大小上限（字节），默认 2MB",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        help="排除的文件路径模式（可重复传入，如 --exclude tests/fixtures/*）",
    )
    args = parser.parse_args(argv)

    if args.max_file_bytes <= 0:
        err = {"clean": False, "error": "max-file-bytes 必须为正整数。"}
        print(json.dumps(err, ensure_ascii=False, indent=2), file=sys.stderr)
        return 2

    try:
        report = scan_path(
            Path(args.path),
            max_file_bytes=args.max_file_bytes,
            excludes=args.exclude,
        )
    except OSError as exc:
        err = {"clean": False, "error": f"扫描失败: {exc}"}
        print(json.dumps(err, ensure_ascii=False, indent=2), file=sys.stderr)
        return 2

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
