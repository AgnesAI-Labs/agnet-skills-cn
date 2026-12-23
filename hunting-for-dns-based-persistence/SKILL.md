---
name: "hunting-for-dns-based-persistence"
name_ar: "صيد الثبات عبر DNS"
description: >-
  Hunts for DNS-based persistence mechanisms such as DNS hijacking, dangling CNAME records enabling subdomain takeover, wildcard DNS abuse, and unauthorized zone or NS delegation changes, using passive DNS history (SecurityTrails API), Route53/Azure DNS/Cloudflare audit logs, and zone transfer analysis. Use when investigating suspected DNS hijacking or subdomain takeover, or when threat hunting for DNS record tampering that persists across credential rotations and endpoint reimaging.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - dns
  - based
  - persistence
examples:
  - Use hunting for dns based persistence for this task
  - Help me apply hunting for dns based persistence to my current project
name_zh: "DNS 持久化机制狩猎"
description_ar: "يصطاد آليات الثبات القائمة على DNS مثل اختطاف DNS وسجلات CNAME المعلقة التي تسمح بالاستيلاء على النطاقات الفرعية وإساءة استخدام DNS الشامل وتغييرات تفويض المنطقة أو NS غير المصرح بها، باستخدام تاريخ DNS السلبي (SecurityTrails API) وسجلات تدقيق Route53/Azure DNS/Cloudflare وتحليل نقل المنطقة. استخدمه عند التحقيق في اشتباه اختطاف DNS أو الاستيلاء على نطاق فرعي، أو عند صيد تهديدات التلاعب بسجلات DNS التي تصمد عبر تدوير بيانات الاعتماد وإعادة تصوير نقاط النهاية."
description_zh: "借助 SecurityTrails 被动 DNS 历史、Route53/Azure DNS/Cloudflare 审计日志和区域传送分析，检测 DNS 劫持、悬空 CNAME 导致的子域接管、通配符 DNS 滥用以及未授权的 NS 委派变更等 DNS 持久化机制。"
examples_zh:
  - "用 SecurityTrails 的被动 DNS 历史检查这个域有没有悬空 CNAME 导致子域接管"
  - "审计 Cloudflare 和 Route53 的 DNS 变更日志，看看有没有未授权的 NS 委派修改"
examples_ar:
  - "استخدم صيد الثبات عبر DNS لهذه المهمة"
  - "ساعدني في تطبيق صيد الثبات عبر DNS على مشروعي الحالي"
---

# Hunting for DNS-based Persistence

## Overview

Attackers establish DNS-based persistence by hijacking DNS records, creating unauthorized subdomains, abusing wildcard DNS entries, or modifying NS delegations to redirect traffic through attacker-controlled infrastructure. These techniques survive credential rotations, endpoint reimaging, and traditional remediation because DNS changes persist independently of compromised hosts. Detection requires passive DNS historical analysis, zone file auditing, and monitoring for unauthorized record modifications. This skill covers hunting methodologies using SecurityTrails passive DNS API, DNS audit logs from Route53/Azure DNS/Cloudflare, and zone transfer analysis.


## When to Use

- When investigating security incidents that require hunting for dns based persistence
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- SecurityTrails API key (free tier provides 50 queries/month)
- Access to DNS provider audit logs (Route53, Azure DNS, Cloudflare, or on-premises DNS)
- Python 3.9+ with requests library
- DNS zone file access or AXFR capability for internal zones
- Historical DNS baseline for comparison

## Steps

### Step 1: Baseline DNS Records

Export current DNS zone records and establish baseline for all authorized A, AAAA, CNAME, MX, NS, and TXT records.

### Step 2: Query Passive DNS History

Use SecurityTrails API to retrieve historical DNS records and identify unauthorized changes, new subdomains, and CNAME records pointing to decommissioned services (dangling CNAMEs).

### Step 3: Detect Anomalies

Compare current records against baseline to identify unauthorized modifications, wildcard records that resolve all subdomains, NS delegation changes, and MX record hijacking.

### Step 4: Investigate Findings

Correlate DNS anomalies with threat intelligence feeds, check resolution targets against known malicious infrastructure, and validate record ownership.

## Expected Output

JSON report listing DNS anomalies with record type, historical changes, risk severity, and remediation recommendations for each finding.
