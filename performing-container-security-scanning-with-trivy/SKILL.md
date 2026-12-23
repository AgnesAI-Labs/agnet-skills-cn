---
name: "performing-container-security-scanning-with-trivy"
name_ar: "فحص أمان الحاويات بـ Trivy"
description: >-
  Runs Trivy across every target type it supports - container images, filesystems, Git repositories, and Kubernetes clusters - for OS and dependency vulnerabilities, IaC misconfiguration, exposed secrets, and licences, generating CycloneDX or SPDX SBOMs. Use when integrating Trivy into CI/CD, deploying the Trivy Kubernetes operator, scanning non-image targets, or triaging results at scale. Keywords: Trivy, trivy k8s, operator, SBOM, CycloneDX, SPDX, misconfig, secret scanning. Do not use for a single Docker image scan - use scanning-docker-images-with-trivy.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - container
  - security
  - trivy
examples:
  - Use performing container security scanning with trivy for this task
  - Help me apply performing container security scanning with trivy to my current project
name_zh: "Trivy 容器安全扫描"
description_ar: "يشغّل Trivy عبر كل أنواع الأهداف التي يدعمها — صور الحاويات وأنظمة الملفات ومستودعات Git وعناقيد Kubernetes — لثغرات نظام التشغيل والتبعيات، وإعداد IaC الخاطئ، والأسرار المكشوفة، والتراخيص، مع توليد SBOM بصيغة CycloneDX أو SPDX. استخدمه عند دمج Trivy في CI/CD، أو نشر مشغّل Trivy لـ Kubernetes، أو فحص أهداف غير الصور، أو فرز النتائج على نطاق واسع. كلمات مفتاحية: Trivy، trivy k8s، operator، SBOM، CycloneDX، SPDX، misconfig، secret scanning. لا تستخدمه لفحص صورة Docker واحدة — استخدم scanning-docker-images-with-trivy."
description_zh: "使用 Trivy 扫描容器镜像、文件系统、Git 仓库和 Kubernetes 集群，检测 OS 与依赖漏洞、IaC 错误配置、密钥泄漏和许可证问题，生成 CycloneDX 或 SPDX SBOM，并部署 Trivy Operator 和接入 CI/CD。"
examples_zh:
  - "用 Trivy 扫描我们的镜像仓库并生成 CycloneDX 格式的 SBOM"
  - "在 CI 里加 Trivy 扫描，还部署 Trivy Operator 对 K8s 集群做配置和漏洞检查"
examples_ar:
  - "استخدم فحص أمان الحاويات بـ Trivy لهذه المهمة"
  - "ساعدني في تطبيق فحص أمان الحاويات بـ Trivy على مشروعي الحالي"
---

# Performing Container Security Scanning with Trivy

## Overview

Trivy is an open-source security scanner by Aqua Security that detects vulnerabilities in OS packages and language-specific dependencies, infrastructure-as-code misconfigurations, exposed secrets, and software license issues across container images, filesystems, Git repositories, and Kubernetes clusters. Trivy generates Software Bill of Materials (SBOM) in CycloneDX and SPDX formats for supply chain transparency. This skill covers comprehensive container image scanning, CI/CD pipeline integration, Kubernetes operator deployment, and scan result triage for security operations.


## When to Use

- When conducting security assessments that involve performing container security scanning with trivy
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Trivy v0.50+ installed (binary, Docker, or Homebrew)
- Docker daemon access for local image scanning
- Container registry credentials for remote image scanning
- CI/CD platform (GitHub Actions, GitLab CI, Jenkins) for pipeline integration
- Kubernetes cluster for Trivy Operator deployment (optional)

## Steps

### Step 1: Scan Container Images

Run vulnerability and secret scanning against container images from local builds or remote registries. Configure severity thresholds and ignore unfixed vulnerabilities.

### Step 2: Generate SBOM

Produce CycloneDX or SPDX SBOM documents from scanned images for supply chain compliance and vulnerability tracking across the software lifecycle.

### Step 3: Scan IaC and Kubernetes Manifests

Detect misconfigurations in Dockerfiles, Kubernetes YAML, Terraform, and Helm charts using built-in policy checks aligned with CIS benchmarks.

### Step 4: Integrate into CI/CD

Add Trivy scanning as a pipeline gate that blocks builds with critical/high vulnerabilities, generates SARIF reports for GitHub Advanced Security, and produces JUnit XML for test dashboards.

## Expected Output

JSON/table report listing CVEs with severity, CVSS scores, fixed versions, affected packages, misconfiguration findings, and exposed secrets with file locations.
