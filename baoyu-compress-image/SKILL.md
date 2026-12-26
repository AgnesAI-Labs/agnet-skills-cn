---
name: "baoyu-compress-image"
name_zh: "图片压缩"
description: "Compresses images to WebP (default) or PNG with automatic tool selection. Use when user asks to \"compress image\", \"optimize image\", \"convert to webp\", or reduce image file size."
description_zh: "将图片压缩为 WebP（默认）或 PNG，并自动选择合适工具。适用于用户要求压缩图片、优化图片、转换为 WebP 或减小图片体积时。"
author: "JimLiu"
version: "1.56.1"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "baoyu"
  - "compress"
  - "image"
  - "creative"
examples:
  - "Use baoyu compress image for this task"
  - "Help me apply baoyu compress image to my current project"
examples_zh:
  - "使用图片压缩处理此任务"
  - "帮助我将图片压缩应用到当前项目中"
---

# Image Compressor

Tool auto-selection order: sips → cwebp → ImageMagick → Sharp.

## Script Directory

`{baseDir}` = this SKILL.md's directory. Resolve `${BUN_X}`: `bun` if installed; else `npx -y bun`; else suggest installing bun. Replace `{baseDir}` and `${BUN_X}` with actual values.

| Script | Purpose |
|--------|---------|
| `scripts/main.ts` | Image compression CLI |

## Preferences (EXTEND.md)

First found wins:

| Priority | Path | Scope |
|----------|------|-------|
| 1 | `.baoyu-skills/baoyu-compress-image/EXTEND.md` | Project |
| 2 | `${XDG_CONFIG_HOME:-$HOME/.config}/baoyu-skills/baoyu-compress-image/EXTEND.md` | XDG |
| 3 | `$HOME/.baoyu-skills/baoyu-compress-image/EXTEND.md` | User home |

If none found, use defaults. **EXTEND.md supports**: default format, default quality, keep-original preference.

## Usage

```bash
${BUN_X} {baseDir}/scripts/main.ts <input> [options]
${BUN_X} {baseDir}/scripts/main.ts image.png                    # → WebP, replaces original
${BUN_X} {baseDir}/scripts/main.ts image.png -f png --keep      # keep PNG format and original
${BUN_X} {baseDir}/scripts/main.ts ./images/ -r -q 75           # directory, recursive
```

Output: `image.png → image.webp (245KB → 89KB, 64% reduction)`

## Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `<input>` | | File or directory | Required |
| `--output` | `-o` | Output path | Same path, new ext |
| `--format` | `-f` | webp, png, jpeg | webp |
| `--quality` | `-q` | Quality 0-100 | 80 |
| `--keep` | `-k` | Keep original | false |
| `--recursive` | `-r` | Process subdirs | false |
| `--json` | | JSON output | false |

## Extension Support

Custom configurations via EXTEND.md. See **Preferences** section for paths and supported options.
