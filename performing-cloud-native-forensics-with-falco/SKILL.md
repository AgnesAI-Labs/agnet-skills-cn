---
name: "performing-cloud-native-forensics-with-falco"
name_ar: "الأدلة الجنائية السحابية بـ Falco"
description: >-
  'Uses Falco YAML rules for runtime threat detection in containers and Kubernetes, monitoring syscalls for shell spawns, file tampering, network anomalies, and privilege escalation. Manages Falco rules via the Falco gRPC API and parses Falco alert output. Use when building container runtime security or investigating k8s cluster compromises. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - cloud
  - native
  - forensics
  - falco
examples:
  - Use performing cloud native forensics with falco for this task
  - Help me apply performing cloud native forensics with falco to my current project
name_zh: "Falco 云原生运行时取证"
description_ar: "يستخدم قواعد YAML في Falco لاكتشاف التهديدات وقت التشغيل في الحاويات وKubernetes، بمراقبة استدعاءات النظام لإنشاء الأصداف وتلاعب الملفات وشذوذات الشبكة وتصعيد الصلاحيات. يدير قواعد Falco عبر Falco gRPC API ويحلل مخرجات تنبيهات Falco. استخدمه عند بناء أمان وقت تشغيل الحاويات أو التحقيق في اختراق عناقيد k8s."
description_zh: "编写 Falco YAML 规则做容器与 Kubernetes 运行时威胁检测，监控 shell 启动、文件篡改、网络异常和提权等系统调用行为，通过 Falco gRPC API 管理规则并解析告警用于事件响应。"
examples_zh:
  - "写一条 Falco 规则检测容器内启动 shell 并解析这类告警做取证"
  - "用 Falco gRPC API 加载自定义规则，排查 K8s 集群可疑提权行为"
examples_ar:
  - "استخدم الأدلة الجنائية السحابية بـ Falco لهذه المهمة"
  - "ساعدني في تطبيق الأدلة الجنائية السحابية بـ Falco على مشروعي الحالي"
---

# Performing Cloud Native Forensics with Falco


## When to Use

- When conducting security assessments that involve performing cloud native forensics with falco
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with cloud security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Deploy and manage Falco rules for runtime security detection in containerized
environments. Parse Falco alerts for incident response.

```yaml
# Custom Falco rule for detecting shell in container
- rule: Shell Spawned in Container
  desc: Detect shell process started in a container
  condition: >
    spawned_process and container
    and proc.name in (bash, sh, zsh, dash, csh)
    and not proc.pname in (docker-entrypo, supervisord)
  output: >
    Shell spawned in container
    (user=%user.name command=%proc.cmdline container=%container.name
     image=%container.image.repository)
  priority: WARNING
  tags: [container, shell, mitre_execution]
```

Key detection rules:
1. Shell spawn in non-interactive containers
2. Sensitive file access (/etc/shadow, /etc/passwd)
3. Outbound connections from unexpected containers
4. Privilege escalation via setuid/setgid
5. Container escape via mount or ptrace

## Examples

```bash
# Run Falco with custom rules
falco -r /etc/falco/custom_rules.yaml -o json_output=true
# Parse JSON alerts
cat /var/log/falco/alerts.json | python3 -c "import json,sys; [print(json.loads(l)['output']) for l in sys.stdin]"
```
