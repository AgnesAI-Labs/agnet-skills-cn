---
name: "performing-threat-emulation-with-atomic-red-team"
name_ar: "محاكاة التهديدات بـ Atomic Red Team"
description: >-
  'Executes Atomic Red Team tests for MITRE ATT&CK technique validation using the atomic-operator Python framework. Loads test definitions from YAML atomics, runs attack simulations, and validates detection coverage. Use when testing SIEM detection rules, validating EDR coverage, or conducting purple team exercises. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - threat
  - emulation
  - atomic
  - red
  - team
examples:
  - Use performing threat emulation with atomic red team for this task
  - Help me apply performing threat emulation with atomic red team to my current project
name_zh: "Atomic Red Team 威胁模拟"
description_ar: "ينفّذ اختبارات Atomic Red Team للتحقق من تقنيات MITRE ATT&CK باستخدام إطار Python atomic-operator. يحمّل تعريفات الاختبار من atomic YAML، ويشغّل محاكاة الهجمات، ويتحقق من تغطية الكشف. استخدمه عند اختبار قواعد كشف SIEM، أو التحقق من تغطية EDR، أو إجراء تمارين فريق بنفسجي."
description_zh: "基于 atomic-operator 框架执行 Atomic Red Team 测试用例，按 MITRE ATT&CK 技术编号模拟攻击行为并验证 SIEM 检测规则与 EDR 覆盖，适用于紫队演练和检测能力评估。"
examples_zh:
  - "用 atomic-operator 跑一下 T1059.001 的原子测试，看看 SIEM 有没有告警"
  - "帮我挑一批 ATT&CK 技术做威胁模拟，验证 EDR 的检测覆盖情况"
examples_ar:
  - "استخدم محاكاة التهديدات بـ Atomic Red Team لهذه المهمة"
  - "ساعدني في تطبيق محاكاة التهديدات بـ Atomic Red Team على مشروعي الحالي"
---

# Performing Threat Emulation with Atomic Red Team


## When to Use

- When conducting security assessments that involve performing threat emulation with atomic red team
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with threat intelligence concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Use atomic-operator to execute Atomic Red Team tests and validate detection coverage
against MITRE ATT&CK techniques.

```python
from atomic_operator import AtomicOperator

operator = AtomicOperator()
# Run a specific technique test
operator.run(
    technique="T1059.001",  # PowerShell execution
    atomics_path="./atomic-red-team/atomics",
)
```

Key workflow:
1. Clone the atomic-red-team repository for test definitions
2. Select ATT&CK techniques matching your detection rules
3. Execute atomic tests using atomic-operator
4. Check SIEM/EDR for corresponding alerts
5. Document detection gaps and update rules

## Examples

```python
# Parse atomic test YAML definitions
import yaml
with open("atomics/T1059.001/T1059.001.yaml") as f:
    tests = yaml.safe_load(f)
for test in tests.get("atomic_tests", []):
    print(f"Test: {test['name']}")
    print(f"  Platforms: {test.get('supported_platforms', [])}")
```
