---
name: "analyzing-kubernetes-audit-logs"
name_ar: "تحليل سجلات تدقيق Kubernetes"
description: >-
  Parses Kubernetes API server audit logs (JSON lines) to detect exec-into-pod, secret access, RBAC modifications, privileged pod creation, and anonymous API access, and builds SIEM detection rules from the event patterns. Use when investigating a suspected cluster compromise, reconstructing what an attacker did through the API server, or writing Kubernetes-specific detection content. Keywords: audit policy, audit log, kube-apiserver, exec into pod, RBAC change, anonymous access, detection rules. Do not use for syscall-level detection inside a running container - use detecting-container-runtime-threats-with-falco. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - kubernetes
  - audit
  - logs
examples:
  - Use analyzing kubernetes audit logs for this task
  - Help me apply analyzing kubernetes audit logs to my current project
name_zh: "Kubernetes 审计日志分析"
description_ar: "يحلل سجلات تدقيق خادم API في Kubernetes (صيغة JSON lines) لاكتشاف تنفيذ الأوامر داخل الحاويات (exec-into-pod)، والوصول إلى الأسرار، وتعديلات RBAC، وإنشاء الحاويات ذات الصلاحيات المرتفعة، والوصول المجهول إلى API، ويبني قواعد كشف SIEM من أنماط الأحداث. يُستخدم عند التحقيق في اشتباه اختراق عنقود، أو إعادة بناء ما فعله مهاجم عبر خادم API، أو كتابة محتوى كشف خاص بـ Kubernetes. الكلمات المفتاحية: audit policy، audit log، kube-apiserver، exec into pod، RBAC change، anonymous access، detection rules. لا يُستخدم للكشف على مستوى استدعاءات النظام داخل حاوية قيد التشغيل - استخدم detecting-container-runtime-threats-with-falco."
description_zh: "解析 kube-apiserver 审计日志（JSON lines），检测 exec 进入 Pod、读取 Secret、修改 RBAC、创建特权 Pod 和匿名 API 访问等事件，并基于事件模式编写面向 Kubernetes 的 SIEM 检测规则。"
examples_zh:
  - "分析这份 kube-apiserver 审计日志，看有没有 exec 进 Pod 或读取 Secret 的行为"
  - "写检测规则识别集群里的匿名访问和 RBAC 变更"
examples_ar:
  - "استخدم تحليل سجلات تدقيق Kubernetes لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات تدقيق Kubernetes على مشروعي الحالي"
---

# Analyzing Kubernetes Audit Logs


## When to Use

- When investigating security incidents that require analyzing kubernetes audit logs
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with container security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Parse Kubernetes audit log files (JSON lines format) to detect security-relevant
events including unauthorized access, privilege escalation, and data exfiltration.

```python
import json

with open("/var/log/kubernetes/audit.log") as f:
    for line in f:
        event = json.loads(line)
        verb = event.get("verb")
        resource = event.get("objectRef", {}).get("resource")
        user = event.get("user", {}).get("username")
        if verb == "create" and resource == "pods/exec":
            print(f"Pod exec by {user}")
```

Key events to detect:
1. pods/exec and pods/attach (shell into containers)
2. secrets access (get/list/watch)
3. clusterrolebindings creation (RBAC escalation)
4. Privileged pod creation
5. Anonymous or system:unauthenticated access

## Examples

```python
# Detect secret enumeration
if verb in ("get", "list") and resource == "secrets":
    print(f"Secret access: {user} -> {event['objectRef'].get('name')}")
```
