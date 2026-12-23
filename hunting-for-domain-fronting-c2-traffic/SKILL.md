---
name: "hunting-for-domain-fronting-c2-traffic"
name_ar: "صيد حركة C2 عبر Domain Fronting"
description: >-
  Detects domain fronting C2 traffic by analyzing SNI-vs-HTTP-Host-header mismatches in proxy logs and inspecting TLS certificate discrepancies with pyOpenSSL. Use when hunting for command-and-control traffic hidden behind legitimate CDN domains, or when investigating proxy/TLS logs for signs of domain fronting evasion.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - domain
  - fronting
  - c2
  - traffic
examples:
  - Use hunting for domain fronting c2 traffic for this task
  - Help me apply hunting for domain fronting c2 traffic to my current project
name_zh: "域前置 C2 流量检测"
description_ar: "يكتشف حركة C2 بتقنية domain fronting بتحليل عدم تطابق SNI مقابل ترويسة HTTP Host في سجلات الوكيل وفحص اختلافات شهادات TLS بـ pyOpenSSL. استخدمه عند صيد حركة القيادة والتحكم المخفية خلف نطاقات CDN شرعية، أو عند التحقيق في سجلات الوكيل/TLS بحثًا عن آثار تهرب domain fronting."
description_zh: "通过比对代理日志中 TLS SNI 与 HTTP Host 头的不一致，并用 pyOpenSSL 检查证书差异，检测借用合法 CDN 域名隐藏 C2 的域前置（MITRE ATT&CK T1090.004）流量。"
examples_zh:
  - "检查代理日志里 SNI 是高信誉 CDN 域名但 Host 头指向陌生域名的连接"
  - "用 pyOpenSSL 看一下这些 TLS 握手证书和 SNI 是否匹配，判断有没有域前置 C2"
examples_ar:
  - "استخدم صيد حركة C2 عبر Domain Fronting لهذه المهمة"
  - "ساعدني في تطبيق صيد حركة C2 عبر Domain Fronting على مشروعي الحالي"
---

# Hunting for Domain Fronting C2 Traffic

## Overview

Domain fronting (MITRE ATT&CK T1090.004) is a technique where attackers use different domain names in the TLS SNI field and the HTTP Host header to disguise C2 traffic behind legitimate CDN-hosted domains. This skill detects domain fronting by parsing proxy/web gateway logs for SNI-Host header mismatches, analyzing TLS certificates for CDN provider identification, flagging connections where the SNI points to a high-reputation domain but the Host header targets an attacker-controlled domain, and correlating with known CDN provider IP ranges.


## When to Use

- When investigating security incidents that require hunting for domain fronting c2 traffic
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Web proxy or secure web gateway logs with SNI and Host header fields
- Python 3.8+ with pyOpenSSL and cryptography libraries
- TLS inspection enabled on proxy for Host header visibility
- CDN provider IP range lists (CloudFront, Azure CDN, Cloudflare)

## Steps

1. Parse proxy logs for connections with both SNI and Host header fields
2. Compare SNI domain against HTTP Host header for mismatches
3. Extract TLS certificate Subject and SAN fields using pyOpenSSL
4. Identify CDN-hosted connections via certificate issuer and IP ranges
5. Flag high-confidence domain fronting where SNI and Host differ on CDN IPs
6. Score alerts based on domain reputation differential
7. Generate detection report with network flow context

## Expected Output

JSON report containing detected domain fronting indicators with SNI-Host pairs, certificate details, CDN provider identification, confidence scores, and MITRE ATT&CK technique mapping.
