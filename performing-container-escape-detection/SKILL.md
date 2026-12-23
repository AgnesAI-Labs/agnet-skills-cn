---
name: "performing-container-escape-detection"
name_ar: "كشف الهروب من الحاويات"
description: >-
  Audits container and pod configuration for escape-enabling misconfiguration using the Kubernetes Python client - privileged flags, dangerous capability grants, host path mounts, shared namespaces, and CVE-2022-0492 style cgroup abuse. Use when sweeping a cluster for workloads that could break out, producing a posture report, or checking configuration before enforcement is switched on. Keywords: privileged, hostPath, hostPID, capabilities, CVE-2022-0492, cgroup, kubernetes python client, posture audit. Do not use for runtime syscall-based detection - use detecting-container-escape-attempts. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - container
  - escape
  - detection
examples:
  - Use performing container escape detection for this task
  - Help me apply performing container escape detection to my current project
name_zh: "容器逃逸配置审计"
description_ar: "يدقّق إعداد الحاويات والـ pods لاكتشاف الإعدادات الخاطئة الممكّنة للهروب باستخدام عميل Kubernetes في Python — أعلام privileged، ومنح القدرات الخطرة، وتركيب مسارات المضيف، ومساحات الأسماء المشتركة، وإساءة استخدام cgroup بأسلوب CVE-2022-0492. استخدمه عند مسح عنقود بحثًا عن أحمال عمل قد تهرب، أو إنتاج تقرير وضع، أو فحص الإعداد قبل تشغيل الفرض. كلمات مفتاحية: privileged، hostPath، hostPID، capabilities، CVE-2022-0492، cgroup، kubernetes python client، posture audit. لا تستخدمه للكشف وقت التشغيل القائم على استدعاءات النظام — استخدم detecting-container-escape-attempts."
description_zh: "用 Kubernetes Python 客户端审计 Pod 与容器配置中的逃逸风险，包括 privileged、危险 capability、hostPath 挂载、共享主机命名空间和 CVE-2022-0492 式 cgroup 滥用，输出安全态势报告。"
examples_zh:
  - "用 Kubernetes Python 客户端扫一遍集群里哪些 Pod 开了 privileged 或 hostPath"
  - "审计所有命名空间的容器配置，找出可能被用来逃逸的 CAP_SYS_ADMIN 和共享命名空间"
examples_ar:
  - "استخدم كشف الهروب من الحاويات لهذه المهمة"
  - "ساعدني في تطبيق كشف الهروب من الحاويات على مشروعي الحالي"
---

# Performing Container Escape Detection


## When to Use

- When conducting security assessments that involve performing container escape detection
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with container security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Audit Kubernetes pods for container escape vectors including privileged mode,
dangerous capabilities, host namespace sharing, and writable hostPath mounts.

```python
from kubernetes import client, config
config.load_kube_config()
v1 = client.CoreV1Api()

pods = v1.list_pod_for_all_namespaces()
for pod in pods.items:
    for container in pod.spec.containers:
        sc = container.security_context
        if sc and sc.privileged:
            print(f"PRIVILEGED: {pod.metadata.namespace}/{pod.metadata.name}")
```

Key escape vectors:
1. Privileged containers (full host access)
2. CAP_SYS_ADMIN capability
3. Host PID/Network/IPC namespace sharing
4. Writable hostPath mounts to / or /etc
5. Docker socket mount (/var/run/docker.sock)

## Examples

```python
# Check for docker socket mounts
for vol in pod.spec.volumes or []:
    if vol.host_path and "docker.sock" in (vol.host_path.path or ""):
        print(f"Docker socket exposed: {pod.metadata.name}")
```
