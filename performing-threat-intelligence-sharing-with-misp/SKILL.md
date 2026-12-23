---
name: "performing-threat-intelligence-sharing-with-misp"
name_ar: "مشاركة استخبارات التهديد بـ MISP"
description: >-
  Uses PyMISP (the official MISP REST API library) to create events with structured IOCs (IPs, domains, hashes, URLs), enrich them with MITRE ATT&CK tags and galaxy clusters, manage sharing groups and distribution levels, search existing intelligence, and export in STIX 2.1 format. Use when creating, enriching, or sharing threat intelligence events on a MISP instance, or integrating IOC feeds with other platforms.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - threat
  - intelligence
  - sharing
  - misp
examples:
  - Use performing threat intelligence sharing with misp for this task
  - Help me apply performing threat intelligence sharing with misp to my current project
name_zh: "PyMISP 威胁情报共享"
description_ar: "يستخدم PyMISP (مكتبة MISP REST API الرسمية) لإنشاء أحداث بمؤشرات اختراق مهيكلة (عناوين IP ونطاقات وتجزئات وعناوين URL)، وإثرائها بوسوم MITRE ATT&CK ومجموعات galaxy، وإدارة مجموعات المشاركة ومستويات التوزيع، والبحث في الاستخبارات القائمة، والتصدير بصيغة STIX 2.1. استخدمه عند إنشاء أو إثراء أو مشاركة أحداث استخبارات التهديد على نسخة MISP، أو دمج خلاصات IOC مع منصات أخرى."
description_zh: "通过官方库 PyMISP 操作 MISP 实例：创建含 IP、域名、哈希、URL 等结构化 IOC 的事件，打上 MITRE ATT&CK 标签与 galaxy 簇，管理共享组和分发级别，并导出 STIX 2.1 格式情报。"
examples_zh:
  - "用 PyMISP 把这几条 IOC 建成一个事件并加上 ATT&CK 标签"
  - "把 MISP 里上周的威胁事件导出成 STIX 2.1 发给合作单位"
examples_ar:
  - "استخدم مشاركة استخبارات التهديد بـ MISP لهذه المهمة"
  - "ساعدني في تطبيق مشاركة استخبارات التهديد بـ MISP على مشروعي الحالي"
---
# Performing Threat Intelligence Sharing with MISP

## Overview

MISP (Malware Information Sharing Platform) is an open-source threat intelligence platform designed for collecting, storing, distributing, and sharing cybersecurity indicators and threat information. PyMISP is the official Python library for interacting with MISP instances via the REST API, enabling programmatic event creation, attribute management, tag assignment, galaxy cluster attachment, and feed synchronization. This skill covers using PyMISP to create events with structured IOCs (IP addresses, domains, file hashes, URLs), enrich events with MITRE ATT&CK tags, manage sharing groups and distribution levels, search for existing intelligence, and export in STIX 2.1 format for interoperability with other platforms.


## When to Use

- When conducting security assessments that involve performing threat intelligence sharing with misp
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- MISP instance (v2.4+) with API access enabled
- Python 3.9+ with `pymisp` (`pip install pymisp`)
- MISP API key (Settings > Auth Keys)
- Understanding of MISP data model (Events, Attributes, Objects, Tags, Galaxies)
- Knowledge of TLP marking and sharing protocols

## Steps

1. Install PyMISP: `pip install pymisp`
2. Initialize `ExpandedPyMISP(url, key, ssl=True)` connection
3. Create a `MISPEvent` with info, distribution level, threat level, and analysis status
4. Add attributes via `event.add_attribute(type, value)` for IPs, domains, hashes
5. Apply TLP tags and MITRE ATT&CK technique tags
6. Publish the event with `misp.publish(event)`
7. Search existing events with `misp.search(controller='events', value=..., type_attribute=...)`
8. Enable and configure threat feeds for automatic IOC ingestion
9. Export events in STIX 2.1 format for cross-platform sharing
10. Validate sharing group configuration and sync server settings

## Expected Output

A JSON report summarizing events created, attributes added, tags applied, feed sync status, and any correlation hits against existing intelligence, with event IDs and distribution metadata.
