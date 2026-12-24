#!/usr/bin/env python3
"""Multimodal, Embedding, and Rerank payload helpers (pure Python stdlib).

Demonstrates:
- Image input validation (file size, MIME type, AND magic-byte signature check)
  and base64 encoding for both OpenAI-compatible and Gemini native REST formats.
- Redacted logging helper so raw base64 payloads never pollute logs.
- Clean payload builders for Embedding (batch chunking) and Rerank (index remapping).
"""

from __future__ import annotations

import base64
import mimetypes
import uuid
from pathlib import Path
from typing import Any

ALLOWED_IMAGE_MIMES = {"image/png", "image/jpeg", "image/webp", "image/gif"}
ALLOWED_AUDIO_MIMES = {"audio/wav", "audio/x-wav", "audio/mpeg", "audio/mp4", "audio/ogg", "audio/webm"}


def _audio_mime(path: Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    if mime == "audio/x-wav":
        return "audio/wav"
    if mime not in ALLOWED_AUDIO_MIMES:
        raise ValueError(f"不支持的音频 MIME 类型: {mime}，允许范围: {sorted(ALLOWED_AUDIO_MIMES)}")
    return mime


def _validate_audio_file(audio_path: str | Path, max_bytes: int) -> tuple[Path, str, bytes]:
    path = Path(audio_path)
    if not path.is_file():
        raise FileNotFoundError(f"音频文件不存在: {path}")
    raw = path.read_bytes()
    if not raw:
        raise ValueError("音频文件为空。")
    if len(raw) > max_bytes:
        raise ValueError(f"音频大小 {len(raw)} 字节超过上限 {max_bytes} 字节。")
    mime = _audio_mime(path)
    if mime == "audio/wav" and not raw.startswith(b"RIFF"):
        raise ValueError("WAV 文件缺少 RIFF 魔数，已拒绝上传。")
    if mime == "audio/mpeg" and not raw.startswith(b"ID3") and not raw.startswith(b"\xff\xfb"):
        raise ValueError("MP3 文件缺少 ID3/帧同步魔数，已拒绝上传。")
    return path, mime, raw


def build_audio_transcription_request(
    *, model: str, audio_path: str | Path, language: str | None = None,
    max_bytes: int = 25 * 1024 * 1024,
) -> tuple[bytes, dict[str, str], dict[str, Any]]:
    """Build an OpenAI-compatible multipart transcription request without logging audio bytes."""
    path, mime, raw = _validate_audio_file(audio_path, max_bytes)
    boundary = f"----AgnesAudio{uuid.uuid4().hex}"
    fields = [("model", model)]
    if language:
        fields.append(("language", language))
    chunks: list[bytes] = []
    for key, value in fields:
        chunks += [f"--{boundary}\r\n".encode(), f'Content-Disposition: form-data; name="{key}"\r\n\r\n'.encode(), value.encode(), b"\r\n"]
    chunks += [f"--{boundary}\r\n".encode(), f'Content-Disposition: form-data; name="file"; filename="{path.name}"\r\n'.encode(), f"Content-Type: {mime}\r\n\r\n".encode(), raw, b"\r\n", f"--{boundary}--\r\n".encode()]
    body = b"".join(chunks)
    return body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}, {"model": model, "audio_mime": mime, "audio_bytes": len(raw), "audio_bytes_omitted_in_log": True}


def build_audio_speech_payload(*, model: str, text: str, voice: str, response_format: str = "wav") -> dict[str, Any]:
    """Build a vendor-neutral TTS JSON payload; binary response is handled by the provider client."""
    if not text.strip():
        raise ValueError("TTS 文本不能为空。")
    if response_format not in {"wav", "mp3", "opus", "aac", "flac"}:
        raise ValueError(f"不支持的音频输出格式: {response_format}")
    return {"model": model, "input": text, "voice": voice, "response_format": response_format}


def _detect_image_magic(raw: bytes) -> str | None:
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if raw.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if raw.startswith((b"GIF87a", b"GIF89a")):
        return "image/gif"
    if len(raw) >= 12 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "image/webp"
    return None


def encode_image_file(
    image_path: str | Path,
    *,
    max_bytes: int = 10 * 1024 * 1024,
) -> tuple[str, str, int]:
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"图片文件不存在: {path}")

    size = path.stat().st_size
    if size <= 0:
        raise ValueError("图片文件为空。")
    if size > max_bytes:
        raise ValueError(f"图片大小 {size} 字节超过上限 {max_bytes} 字节。")

    mime, _ = mimetypes.guess_type(str(path))
    if mime not in ALLOWED_IMAGE_MIMES:
        raise ValueError(f"不支持的图片 MIME 类型: {mime}，允许范围: {sorted(ALLOWED_IMAGE_MIMES)}")

    raw = path.read_bytes()
    magic_mime = _detect_image_magic(raw)
    if magic_mime != mime:
        raise ValueError(
            f"文件内容魔数与扩展名不匹配（扩展名: {mime}，实际检测: {magic_mime or 'unknown'}），已拒绝上传。"
        )

    encoded = base64.b64encode(raw).decode("ascii")
    return mime, encoded, size


def build_image_understanding_payload(
    *,
    protocol: str,
    model: str,
    prompt: str,
    image_path: str | Path,
    max_bytes: int = 10 * 1024 * 1024,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Returns (request_payload, safe_log_summary)."""
    mime, b64, size = encode_image_file(image_path, max_bytes=max_bytes)

    if protocol == "openai_compatible":
        payload: dict[str, Any] = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                    ],
                }
            ],
        }
    elif protocol == "gemini_native_rest":
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": prompt},
                        {"inline_data": {"mime_type": mime, "data": b64}},
                    ],
                }
            ]
        }
    else:
        raise ValueError(f"不支持的多模态协议类型: {protocol}")

    safe_log = {
        "protocol": protocol,
        "model": model,
        "prompt_chars": len(prompt),
        "image_mime": mime,
        "image_bytes": size,
        "base64_omitted_in_log": True,
    }
    return payload, safe_log


def build_embedding_batch_payload(
    *,
    model: str,
    texts: list[str],
    dimensions: int | None = None,
) -> dict[str, Any]:
    if not texts or any(not isinstance(t, str) or not t.strip() for t in texts):
        raise ValueError("texts 必须为非空字符串列表。")
    payload: dict[str, Any] = {"model": model, "input": texts}
    if dimensions is not None:
        if dimensions <= 0:
            raise ValueError("dimensions 必须为正整数。")
        payload["dimensions"] = dimensions
    return payload


def chunk_embedding_batches(texts: list[str], *, batch_size: int = 32) -> list[list[tuple[int, str]]]:
    """Split texts into indexed batches so partial failures can be retried without losing order."""
    if batch_size <= 0:
        raise ValueError("batch_size 必须为正整数。")
    indexed = list(enumerate(texts))
    return [indexed[i : i + batch_size] for i in range(0, len(indexed), batch_size)]


def build_rerank_payload(
    *,
    model: str,
    query: str,
    documents: list[str],
    top_n: int = 5,
) -> dict[str, Any]:
    if not query.strip():
        raise ValueError("query 不能为空。")
    if not documents:
        raise ValueError("documents 不能为空。")
    if top_n <= 0:
        raise ValueError("top_n 必须为正整数。")
    return {
        "model": model,
        "query": query,
        "documents": documents,
        "top_n": min(top_n, len(documents)),
    }


def map_rerank_results(
    documents: list[str],
    provider_results: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Map provider rerank items back to original documents via verified index."""
    mapped: list[dict[str, Any]] = []
    for item in provider_results:
        idx = item.get("index")
        if not isinstance(idx, int) or idx < 0 or idx >= len(documents):
            raise ValueError(f"Rerank 响应包含越界或非法 index: {idx}")
        mapped.append(
            {
                "index": idx,
                "relevance_score": item.get("relevance_score", item.get("score")),
                "document": documents[idx],
            }
        )
    return mapped
