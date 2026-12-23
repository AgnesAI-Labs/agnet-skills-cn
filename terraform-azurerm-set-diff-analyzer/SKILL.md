---
name: terraform-azurerm-set-diff-analyzer
name_ar: "محلّل فروق مجموعات AzureRM في Terraform"
name_zh: "Terraform Set Diff 分析"
description_ar: "حلّل مخرجات خطة Terraform بصيغة JSON لمزوّد AzureRM للتمييز بين فروق إيجابية خاطئة (تغييرات ترتيبية فقط في السمات من نوع Set) وتغييرات الموارد الفعلية. استخدمه عند مراجعة مخرجات خطة terraform لموارد Azure مثل Application Gateway وLoad Balancer وFirewall وFront Door وNSG وموارد أخرى بسمات من نوع Set تسبب فروقًا زائفة بسبب تغييرات الترتيب الداخلي."
description: Analyze Terraform plan JSON output for AzureRM Provider to distinguish between false-positive diffs (order-only changes in Set-type attributes) and actual resource changes. Use when reviewing terraform plan output for Azure resources like Application Gateway, Load Balancer, Firewall, Front Door, NSG, and other resources with Set-type attributes that cause spurious diffs due to internal ordering changes.
description_zh: "分析 Terraform plan JSON（AzureRM Provider），区分 Set 类型属性因内部顺序变化导致的假阳性 diff 与真实资源变更，适用于 Application Gateway、Firewall、Front Door 等。plan 看起来一堆变更但实际没动时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Why does our plan show changes we didn't make?"
  - "Filter the order-only diffs in this plan"
examples_zh:
  - "plan 里怎么冒出这些没改过的变更？"
  - "把纯顺序变化的 diff 过滤掉"
examples_ar:
  - "لماذا تعرض خطتنا تغييرات لم نجريها؟"
  - "رشّح الفروق الترتيبية فقط في هذه الخطة"
author: GitHub
version: 1.0.0
tags:
  - terraform
  - azurerm
  - set
  - diff
  - analyzer
license: MIT
---

# Terraform AzureRM Set Diff Analyzer

A skill to identify "false-positive diffs" in Terraform plans caused by AzureRM Provider's Set-type attributes and distinguish them from actual changes.

## When to Use

- `terraform plan` shows many changes, but you only added/removed a single element
- Application Gateway, Load Balancer, NSG, etc. show "all elements changed"
- You want to automatically filter false-positive diffs in CI/CD

## Background

Terraform's Set type compares by position rather than by key, so when adding or removing elements, all elements appear as "changed". This is a general Terraform issue, but it's particularly noticeable with AzureRM resources that heavily use Set-type attributes like Application Gateway, Load Balancer, and NSG.

These "false-positive diffs" don't actually affect the resources, but they make reviewing terraform plan output difficult.

## Prerequisites

- Python 3.8+

If Python is unavailable, install via your package manager (e.g., `apt install python3`, `brew install python3`) or from [python.org](https://www.python.org/downloads/).

## Basic Usage

```bash
# 1. Generate plan JSON output
terraform plan -out=plan.tfplan
terraform show -json plan.tfplan > plan.json

# 2. Analyze
python scripts/analyze_plan.py plan.json
```

## Troubleshooting

- **`python: command not found`**: Use `python3` instead, or install Python
- **`ModuleNotFoundError`**: Script uses only standard library; ensure Python 3.8+

## Detailed Documentation

- [scripts/README.md](scripts/README.md) - All options, output formats, exit codes, CI/CD examples
- [references/azurerm_set_attributes.md](references/azurerm_set_attributes.md) - Supported resources and attributes
