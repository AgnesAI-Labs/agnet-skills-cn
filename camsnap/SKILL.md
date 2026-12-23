---
name: camsnap
name_ar: "التقاط الكاميرا (camsnap)"
name_zh: "摄像头抓拍"
description_ar: "التقاط إطارات أو مقاطع من كاميرات RTSP/ONVIF وكاميرات الويب المحلية، بما في ذلك التحكم عن بُعد بالدوران/الإمالة/التكبير عبر USB."
description: Capture frames or clips from RTSP/ONVIF cameras and local webcams, including USB pan/tilt/zoom control.
description_zh: "从 RTSP/ONVIF 摄像头和本地网络摄像头抓取帧或片段，包括 USB 云台（变焦/平移/俯仰）控制。需要命令行抓取摄像头画面时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Grab a snapshot from the front door camera"
  - "Record a 10-second clip from the webcam"
examples_zh:
  - "从门口摄像头抓一张快照"
  - "用网络摄像头录一段 10 秒的片段"
examples_ar:
  - "التقط لقطة من كاميرا الباب الأمامي"
  - "سجّل مقطعًا مدته 10 ثوانٍ من كاميرا الويب"
author: OpenClaw
version: 1.0.0
tags:
  - camsnap
  - development
  - openclaw
license: MIT
---

# camsnap

Use `camsnap` to grab snapshots, clips, or motion events from configured cameras.

Setup

- Config file: `~/.config/camsnap/config.yaml`
- Add camera: `camsnap add --name kitchen --host 192.168.0.10 --user user --pass pass`

Common commands

- Discover: `camsnap discover --info`
- Snapshot: `camsnap snap kitchen --out shot.jpg`
- Clip: `camsnap clip kitchen --dur 5s --out clip.mp4`
- Motion watch: `camsnap watch kitchen --threshold 0.2 --action '...'`
- Doctor: `camsnap doctor --probe`

Local webcams (macOS)

- List devices: `camsnap devices`
- Snapshot from a local camera: `camsnap snap --device 0 --out webcam.jpg`
- PTZ position and ranges: `camsnap ptz status --device 0`
- Move a gimbal camera: `camsnap ptz goto --device 0 --pan 45 --tilt -18`
- Also `camsnap ptz move` (relative deltas) and `camsnap ptz home`.

Notes

- Requires `ffmpeg` on PATH.
- Prefer a short test capture before longer clips.
- PTZ needs macOS Camera permission: these cameras only service UVC controls while streaming, so `camsnap` holds a capture session open for the operation.
- Motion commands verify the settled position and exit non-zero if the camera did not reach it. On-camera AI framing can override manual positioning; disable tracking if moves keep missing.
