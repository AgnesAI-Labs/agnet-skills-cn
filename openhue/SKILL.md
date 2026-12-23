---
name: openhue
name_ar: "OpenHue"
name_zh: "Hue 灯光控制"
description_ar: "تحكّم في إضاءات Philips Hue ومشاهدها عبر OpenHue CLI."
description: Control Philips Hue lights and scenes via the OpenHue CLI.
description_zh: "通过 OpenHue CLI 控制 Philips Hue 灯光与场景（经 Hue Bridge）。需要用命令行控灯时使用。"
category: lifestyle
category_name: Life Services
category_name_zh: 生活服务
category_name_ar: "خدمات الحياة"
examples:
  - "Dim the living room lights to 30%"
  - "Set the movie scene"
examples_zh:
  - "把客厅灯调暗到 30%"
  - "切换到观影场景"
examples_ar:
  - "اخفض إضاءة غرفة المعيشة إلى 30%"
  - "فعّل مشهد السينما"
author: OpenClaw
version: 1.0.0
tags:
  - openhue
  - lifestyle
  - openclaw
license: MIT
---

# OpenHue CLI

Use `openhue` to control Philips Hue lights and scenes via a Hue Bridge.

## When to Use

Use when:

- "Turn on/off the lights"
- "Dim the living room lights"
- "Set a scene" or "movie mode"
- Controlling specific Hue rooms or zones
- Adjusting brightness, color, or color temperature

## When NOT to Use

Do not use when:

- Non-Hue smart devices (other brands) -> not supported
- HomeKit scenes or Shortcuts -> use Apple's Home app or Shortcuts
- TV or entertainment system control
- Thermostat or HVAC
- Smart plugs (unless Hue smart plugs)

## Common Commands

### List Resources

```bash
openhue get light       # List all lights
openhue get room        # List all rooms
openhue get scene       # List all scenes
```

### Control Lights

```bash
# Turn on/off
openhue set light "Bedroom Lamp" --on
openhue set light "Bedroom Lamp" --off

# Brightness (0-100)
openhue set light "Bedroom Lamp" --on --brightness 50

# Color temperature (cool to warm: 153-500 mirek)
openhue set light "Bedroom Lamp" --on --temperature 300

# Color (by name or hex)
openhue set light "Bedroom Lamp" --on --color red
openhue set light "Bedroom Lamp" --on --rgb "#FF5500"
```

### Control Rooms

```bash
# Turn off entire room
openhue set room "Bedroom" --off

# Set room brightness
openhue set room "Bedroom" --on --brightness 30
```

### Scenes

```bash
# Activate scene
openhue set scene "Relax" --room "Bedroom"
openhue set scene "Concentrate" --room "Office"
```

## Quick Presets

```bash
# Bedtime (dim warm)
openhue set room "Bedroom" --on --brightness 20 --temperature 450

# Work mode (bright cool)
openhue set room "Office" --on --brightness 100 --temperature 250

# Movie mode (dim)
openhue set room "Living Room" --on --brightness 10
```

## Notes

- Bridge must be on local network
- First run requires button press on Hue bridge to pair
- Colors only work on color-capable bulbs (not white-only)
