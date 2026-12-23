---
name: "performing-red-team-with-covenant"
name_ar: "الفريق الأحمر بـ Covenant"
description: >-
  Conducts red team operations using the Covenant C2 framework for authorized adversary simulation, covering listener setup, grunt deployment, task execution, and lateral movement tracking. Use when standing up or operating a Covenant command-and-control server for an authorized red team engagement.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - red
  - team
  - covenant
examples:
  - Use performing red team with covenant for this task
  - Help me apply performing red team with covenant to my current project
name_zh: "Covenant C2 红队操作"
description_ar: "يجري عمليات فريق أحمر باستخدام إطار Covenant C2 لمحاكاة الخصم المصرّح بها، بما يغطي إعداد المستمعين ونشر grunts وتنفيذ المهام وتتبع الحركة الجانبية. استخدمه عند إنشاء أو تشغيل خادم قيادة وتحكم Covenant لـ مهمة فريق أحمر مصرّح به."
description_zh: "使用 Covenant C2 框架开展授权对手模拟，通过其 REST API 配置 HTTP/HTTPS 监听器、生成 launcher、部署 grunt、在受控主机执行任务并跟踪横向移动。"
examples_zh:
  - "用 Covenant 的 REST API 创建一个 HTTPS 监听器并生成 PowerShell launcher"
  - "在 Covenant 里部署 grunt 到目标主机并跟踪执行的任务和横向移动"
examples_ar:
  - "استخدم الفريق الأحمر بـ Covenant لهذه المهمة"
  - "ساعدني في تطبيق الفريق الأحمر بـ Covenant على مشروعي الحالي"
---
# Performing Red Team Operations with Covenant C2

## Overview

Covenant is a collaborative .NET C2 framework for red teamers that provides a Swagger-documented REST API for managing listeners, launchers, grunts (agents), and tasks. This skill covers automating Covenant operations through its API for authorized red team engagements: creating HTTP/HTTPS listeners, generating binary and PowerShell launchers, deploying grunts, executing tasks on compromised hosts, and tracking lateral movement.


## When to Use

- When conducting security assessments that involve performing red team with covenant
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Covenant C2 server deployed (Docker or .NET 6)
- Python 3.9+ with `requests` library
- Covenant API token (obtained via /api/users/login)
- Written authorization for red team engagement
- Isolated lab or authorized target environment

## Steps

### Step 1: Authenticate to Covenant API
Obtain a JWT token by posting credentials to /api/users/login endpoint.

### Step 2: Create Listener
Configure an HTTP or HTTPS listener with callback URLs and bind address.

### Step 3: Generate Launcher
Create a binary, PowerShell, or MSBuild launcher tied to the listener for grunt deployment.

### Step 4: Deploy and Manage Grunts
Monitor grunt callbacks, execute tasks, and collect output from compromised hosts.

### Step 5: Document Operations
Generate an operations report documenting all actions, timestamps, and findings.

## Expected Output

JSON report with listener configuration, active grunts, executed tasks, and task output for engagement documentation.
