---
name: "implementing-soar-playbook-for-phishing"
name_ar: "تنفيذ كتيب SOAR للتصيّد"
description: >-
  Automates phishing incident response by calling the Splunk SOAR (Phantom) REST API to create containers, attach artifacts (emails, URLs, attachments), and trigger response playbooks. Use when building or wiring up a Splunk SOAR phishing playbook, ingesting a suspected phishing report into SOAR, or automating containment and triage for phishing incidents.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - soar
  - playbook
  - phishing
examples:
  - Use implementing soar playbook for phishing for this task
  - Help me apply implementing soar playbook for phishing to my current project
name_zh: "钓鱼邮件 SOAR 响应剧本"
description_ar: "يؤتمت الاستجابة لحوادث التصيّد باستدعاء REST API الخاص بـ Splunk SOAR (Phantom) لإنشاء حاويات وإرفاق عناصر (رسائل بريد وروابط ومرفقات) وتشغيل كتيبات الاستجابة. يُستخدم عند بناء أو ربط كتيب Splunk SOAR للتصيّد، أو إدخال بلاغ تصيّد مشتبه به إلى SOAR، أو أتمتة الاحتواء والفرز لحوادث التصيّد."
description_zh: "通过 Splunk SOAR（Phantom）REST API 自动化钓鱼事件响应：解析可疑邮件的信头与正文，创建 SOAR 容器并挂载发件人、URL、IP、文件哈希等失陷指标，触发调查剧本并轮询处置结果。"
examples_zh:
  - "用 Splunk SOAR REST API 把用户上报的钓鱼邮件创建成容器并挂上 IOC 触发剧本"
  - "自动解析钓鱼邮件的发件人、URL 和附件哈希然后交给 SOAR 调查"
examples_ar:
  - "استخدم تنفيذ كتيب SOAR للتصيّد لهذه المهمة"
  - "ساعدني في تطبيق تنفيذ كتيب SOAR للتصيّد على مشروعي الحالي"
---


# Implementing SOAR Playbook for Phishing

## Overview

This skill implements a phishing incident response workflow using the Splunk SOAR (formerly Phantom) REST API. When a suspected phishing email is reported, the agent parses email headers and body, creates a SOAR container representing the incident, attaches artifacts containing indicators of compromise (sender address, URLs, IP addresses, file hashes), triggers an automated investigation playbook, and polls for action results.

Splunk SOAR orchestrates and automates security operations through playbooks that chain together investigative and response actions. The REST API at `/rest/container`, `/rest/artifact`, and `/rest/playbook_run` enables programmatic incident creation and automation triggering from external tools, email gateways, and SIEM alerts.


## When to Use

- When deploying or configuring implementing soar playbook for phishing capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Python 3.9 or later with `requests` and `email` modules
- Splunk SOAR instance (Cloud or On-Premises) with REST API access
- SOAR API token with permissions to create containers and trigger playbooks
- Network connectivity to SOAR instance on port 443
- A configured phishing investigation playbook in SOAR

## Steps

1. **Parse the phishing email**: Read the email file (.eml format) and extract headers including From, To, Subject, Reply-To, Return-Path, Received, Message-ID, X-Mailer, and authentication results (SPF, DKIM, DMARC). Extract URLs and IP addresses from the email body.

2. **Authenticate to SOAR REST API**: Use the API token in the `ph-auth-token` header to authenticate all REST API requests to the SOAR instance.

3. **Create a container**: POST to `/rest/container` with the incident label, name, description, severity, and status. The container represents the phishing incident and receives a container ID in the response.

4. **Add email header artifacts**: POST to `/rest/artifact` with `container_id` and CEF (Common Event Format) fields containing sender address (`fromAddress`), recipient (`toAddress`), subject, originating IP (`sourceAddress`), and Message-ID. Set `run_automation` to False for all but the last artifact.

5. **Add URL artifacts**: For each URL extracted from the email body, create an artifact with CEF field `requestURL` and type `url`. These artifacts feed into URL reputation checks in the playbook.

6. **Trigger the playbook**: POST to `/rest/playbook_run` with the playbook ID or name and the container ID. This initiates the automated investigation workflow.

7. **Poll action results**: GET `/rest/action_run` filtered by container ID to monitor playbook progress. Poll until all actions reach a terminal state (success, failed, or cancelled).

8. **Compile response report**: Aggregate playbook action results into a summary report with verdicts from URL reputation, domain reputation, IP geolocation, and email header analysis.

## Expected Output

```json
{
  "incident": {
    "container_id": 1542,
    "status": "new",
    "severity": "high",
    "artifacts_created": 5
  },
  "playbook": {
    "name": "phishing_investigate",
    "run_id": 892,
    "status": "success",
    "actions_completed": 8
  },
  "verdict": "malicious",
  "indicators": {
    "sender_domain_reputation": "malicious",
    "urls_flagged": 2,
    "spf_result": "fail",
    "dkim_result": "fail"
  }
}
```
