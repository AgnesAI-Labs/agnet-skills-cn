---
name: "detecting-aws-iam-privilege-escalation"
name_ar: "كشف تصعيد امتيازات AWS IAM"
description: >-
  Detect AWS IAM privilege escalation paths using boto3 and Cloudsplaining policy analysis to identify overly permissive policies, dangerous permission combinations, and least-privilege violations
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - aws
  - iam
  - privilege
  - escalation
examples:
  - Use detecting aws iam privilege escalation for this task
  - Help me apply detecting aws iam privilege escalation to my current project
name_zh: "AWS IAM 权限提升检测"
description_ar: "اكتشف مسارات تصعيد امتيازات AWS IAM باستخدام boto3 وتحليل سياسات Cloudsplaining لتحديد السياسات المفرطة في السماح وتوليفات الأذونات الخطرة وانتهاكات الامتياز الأدنى."
description_zh: "使用 boto3 拉取 AWS 账户授权详情，借助 Cloudsplaining 风格的策略分析找出过度宽松的策略、危险权限组合（如 PassRole 配合 CreateFunction、CreatePolicyVersion、AssumeRole）和违反最小权限原则的配置。"
examples_zh:
  - "用 boto3 分析我们 AWS 账户里存在哪些 IAM 提权权限组合"
  - "检查哪些带通配符资源的 IAM 策略违反了最小权限原则"
examples_ar:
  - "استخدم كشف تصعيد امتيازات AWS IAM لهذه المهمة"
  - "ساعدني في تطبيق كشف تصعيد امتيازات AWS IAM على مشروعي الحالي"
---

# Detecting AWS IAM Privilege Escalation

## Overview

This skill uses boto3 and Cloudsplaining-style analysis to identify IAM privilege escalation paths in AWS accounts. It downloads the account authorization details, analyzes each policy for dangerous permission combinations (iam:PassRole + lambda:CreateFunction, iam:CreatePolicyVersion, sts:AssumeRole), and flags policies that violate least-privilege principles.


## When to Use

- When investigating security incidents that require detecting aws iam privilege escalation
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.8+ with boto3 library
- AWS credentials with IAM read-only access (iam:GetAccountAuthorizationDetails)
- Optional: cloudsplaining Python package for HTML report generation

## Steps

1. **Download IAM Authorization Details** — Call iam:GetAccountAuthorizationDetails to retrieve all users, groups, roles, and policies
2. **Analyze Policies for Privilege Escalation** — Check each policy for known escalation permission combinations
3. **Identify Wildcard Resource Policies** — Flag policies using Resource: "*" with dangerous actions
4. **Map Principal-to-Policy Relationships** — Build a graph of which principals can access which escalation paths
5. **Score and Prioritize Findings** — Rank findings by severity based on escalation vector type
6. **Generate Report** — Produce structured JSON report with remediation guidance

## Expected Output

- JSON report of privilege escalation findings with severity scores
- List of dangerous permission combinations per principal
- Wildcard resource policy audit results
- Remediation recommendations for each finding
