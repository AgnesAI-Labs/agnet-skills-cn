---
name: diagnose-gateway
name_ar: "تشخيص Gateway"
name_zh: "Gateway 只读诊断"
description_ar: "شخّص فشل Gateway والإعداد والأسرار والقنوات والمنافذ بأوامر قراءة فقط من سطر واحد."
description: Diagnose Gateway, config, secrets, channels, and port failures with read-only one-liners.
description_zh: "用只读一行命令诊断 Gateway、配置、密钥、渠道与端口故障：不写配置、不重启服务、不打印密钥明文，每次运行以可观察的验证结果收尾。Gateway 不工作时排查用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Why is the gateway unreachable?"
  - "Check the channel config without restarting"
examples_zh:
  - "Gateway 连不上了，查一下"
  - "不重启的前提下核对渠道配置"
examples_ar:
  - "لماذا لا يمكن الوصول إلى Gateway؟"
  - "تحقق من إعداد القناة دون إعادة التشغيل"
author: OpenClaw
version: 1.0.0
tags:
  - diagnose
  - gateway
  - development
  - openclaw
license: MIT
---

# Diagnose the Gateway

This playbook is read-only: no config writes, no service restarts, no `doctor --fix`, no killing listeners. Never print secret values; report only redacted SecretRef owner state. Every run ends with the observable Prove result or an exact explanation of why it could not be proven.

## Gather

```
openclaw doctor --lint
openclaw gateway status --deep
openclaw config validate
openclaw channels status
openclaw models status
openclaw channels logs --channel <id>
```

`doctor --lint` is read-only and can exit `1` for findings: read the report and continue the remaining checks. Do not substitute ordinary `doctor` or `doctor --non-interactive`; they can copy legacy config and migrate state without `--fix`.

On managed installs, bounded recent logs: `./scripts/clawlog.sh` (repo checkout) or the log path printed at gateway startup (`/tmp/openclaw/openclaw-<date>.log` by default).

Check these signatures without guessing:

- invalid config or schema errors (`config validate` names the exact key and line);
- degraded SecretRef owners — report the owner, never ids or values;
- expired or rejected channel authentication (`channels status` per account);
- `EADDRINUSE`, a second gateway listener, or service/config port mismatch (`lsof -nP -iTCP:<port> -sTCP:LISTEN`);
- gateway crash loops: read the last startup stack in the gateway log; a schema-valid config rules out schema rejection, not a port, dependency, or runtime failure. Report the first supported cause or the unresolved crash.

Correlate timestamps and identify the first owner-boundary failure.

## Mutate

Nothing. Do not change config, migrate state, or alter services. Diagnostic commands may still produce incidental logs or cache bookkeeping.

## Repair

Translate each finding into the next action, naming the responsible skill when one exists: `configure-channel`, `add-model-provider`, or `cloud-image-bake`. Recommend `openclaw doctor --fix --non-interactive` only as a separately approved step.

## Prove

Repeat the smallest read-only check that exposes the condition and record its output, for example:

```
openclaw gateway status --deep
openclaw channels status --probe
```

If access, logs, or the gateway are unavailable, report that exact blocker rather than declaring a cause.

## Report

Findings in causal order with evidence for each; current gateway/config/SecretRef/channel/port state; one recommended next skill or operator action. State explicitly that no config/service repairs or state migrations were performed.

Further reference: https://docs.openclaw.ai/gateway/troubleshooting
