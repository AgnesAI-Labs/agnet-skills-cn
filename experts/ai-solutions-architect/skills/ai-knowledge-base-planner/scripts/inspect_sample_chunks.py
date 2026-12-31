#!/usr/bin/env python3
"""Lightweight Pure-Stdlib Sample Text Chunking Previewer (S013).

Supports plain text / Markdown / CSV samples only. For scanned PDFs, complex
tables, or binary Office files, use an external OCR/layout parser first and
inspect the extracted text.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path
from typing import Dict, List


def chunk_heading(text: str) -> List[Dict[str, str]]:
    chunks: List[Dict[str, str]] = []
    heading_stack: List[str] = []
    buf: List[str] = []
    in_fence = False

    def flush() -> None:
        body = "\n".join(buf).strip()
        if body:
            title_path = " > ".join(heading_stack) if heading_stack else "(根目录)"
            chunks.append({"title_path": title_path, "text": body})
        buf.clear()

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            buf.append(line)
            continue
        if not in_fence:
            m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
            if m:
                flush()
                level = len(m.group(1))
                title = m.group(2).strip()
                heading_stack = heading_stack[: level - 1]
                heading_stack.append(title)
                continue
        buf.append(line)
    flush()
    return chunks


def chunk_paragraph(text: str, max_chars: int = 500) -> List[Dict[str, str]]:
    paras = [p.strip() for p in re.split(r"\n\s*\n+", text) if p.strip()]
    chunks: List[Dict[str, str]] = []
    cur: List[str] = []
    cur_len = 0
    for p in paras:
        if cur and cur_len + len(p) + 2 > max_chars:
            chunks.append({"title_path": f"P{len(chunks)+1}", "text": "\n\n".join(cur)})
            cur = []
            cur_len = 0
        cur.append(p)
        cur_len += len(p) + 2
    if cur:
        chunks.append({"title_path": f"P{len(chunks)+1}", "text": "\n\n".join(cur)})
    return chunks


def chunk_window(text: str, chunk_size: int = 400, overlap: int = 60) -> List[Dict[str, str]]:
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须大于 0")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap 必须满足 0 <= overlap < chunk_size")
    clean = text.strip()
    if not clean:
        return []
    step = chunk_size - overlap
    chunks: List[Dict[str, str]] = []
    pos = 0
    while pos < len(clean):
        part = clean[pos : pos + chunk_size].strip()
        if part:
            chunks.append({"title_path": f"W{len(chunks)+1}", "text": part})
        if pos + chunk_size >= len(clean):
            break
        pos += step
    return chunks


def inspect_chunks(
    text: str,
    mode: str = "heading",
    chunk_size: int = 400,
    overlap: int = 60,
    oversized_threshold: int = 800,
) -> Dict[str, object]:
    if mode == "heading":
        chunks = chunk_heading(text)
    elif mode == "paragraph":
        chunks = chunk_paragraph(text, max_chars=chunk_size)
    elif mode == "window":
        chunks = chunk_window(text, chunk_size=chunk_size, overlap=overlap)
    else:
        raise ValueError(f"不支持的切分模式: {mode}")

    lengths = [len(c["text"]) for c in chunks]
    oversized = [i + 1 for i, n in enumerate(lengths) if n > oversized_threshold]
    short_chunks = [i + 1 for i, n in enumerate(lengths) if n < 40]
    warnings: List[str] = []
    if not chunks:
        warnings.append("未生成任何有效文本块，请检查样例文件是否为空或编码异常")
    if oversized:
        warnings.append(f"存在超长块（>{oversized_threshold} 字符），建议考虑父子块或二次细分：{oversized[:10]}")
    if short_chunks:
        warnings.append(f"存在过短块（<40 字符），建议与相邻段落合并以保留上下文：{short_chunks[:10]}")

    return {
        "mode": mode,
        "chunk_count": len(chunks),
        "char_stats": {
            "min": min(lengths) if lengths else 0,
            "median": statistics.median(lengths) if lengths else 0,
            "max": max(lengths) if lengths else 0,
        },
        "warnings": warnings,
        "preview": [
            {
                "index": i + 1,
                "title_path": c["title_path"],
                "chars": len(c["text"]),
                "head": c["text"][:100].replace("\n", " "),
            }
            for i, c in enumerate(chunks[:10])
        ],
        "disclaimer": "本脚本仅处理纯文本/Markdown/CSV 样例，不内置 PDF/OCR 解析器。",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lightweight Sample Chunking Previewer (S013)")
    parser.add_argument("--input", required=True, help="Path to UTF-8 text/markdown/csv sample file")
    parser.add_argument("--mode", choices=["heading", "paragraph", "window"], default="heading")
    parser.add_argument("--chunk-size", type=int, default=400)
    parser.add_argument("--overlap", type=int, default=60)
    parser.add_argument("--oversized", type=int, default=800)
    args = parser.parse_args()

    path = Path(args.input)
    if path.suffix.lower() in {".pdf", ".docx", ".pptx", ".xlsx", ".png", ".jpg", ".jpeg"}:
        print(
            json.dumps(
                {
                    "status": "unsupported_binary",
                    "message": f"暂不直接解析二进制格式 {path.suffix}，请先使用外部解析/OCR 工具导出为 .txt 或 .md 样例再检查。",
                },
                ensure_ascii=False,
                indent=2,
            ),
            file=sys.stderr,
        )
        return 2

    try:
        text = path.read_text(encoding="utf-8")
        res = inspect_chunks(
            text,
            mode=args.mode,
            chunk_size=args.chunk_size,
            overlap=args.overlap,
            oversized_threshold=args.oversized,
        )
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
