---
name: "implementing-security-chaos-engineering"
name_ar: "هندسة الفوضى الأمنية"
description: >-
  'Implements security chaos engineering experiments that deliberately disable or degrade security controls to verify detection and response capabilities. Tests WAF bypass, firewall rule removal, log pipeline disruption, and EDR disablement scenarios using boto3 and subprocess. Use when validating SOC detection coverage and resilience. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - security
  - chaos
  - engineering
examples:
  - Use implementing security chaos engineering for this task
  - Help me apply implementing security chaos engineering to my current project
name_zh: "安全混沌工程实验"
description_ar: "ينفذ تجارب هندسة الفوضى الأمنية التي تعطل أو تضعف ضوابط الأمان عن قصد للتحقق من قدرات الكشف والاستجابة. يختبر تجاوز WAF وإزالة قواعد الجدار الناري وتعطيل خط أنابيب السجلات وتعطيل EDR باستخدام boto3 وsubprocess. يُستخدم عند التحقق من تغطية الكشف ومرونة SOC."
description_zh: "设计并执行刻意停用或降级安全控制的安全混沌实验，例如临时放开安全组、移除防火墙规则、破坏日志管道或禁用 EDR，用 boto3 和子进程脚本验证 SOC 的检测、告警和响应能力是否可靠。"
examples_zh:
  - "临时在 AWS 安全组开放 22 端口，验证 GuardDuty 和 Config 会不会在 SLA 内告警"
  - "设计一组安全混沌实验，验证 CloudTrail 被关闭时 SOC 能不能发现"
examples_ar:
  - "استخدم هندسة الفوضى الأمنية لهذه المهمة"
  - "ساعدني في تطبيق هندسة الفوضى الأمنية على مشروعي الحالي"
---

# Implementing Security Chaos Engineering


## When to Use

- When deploying or configuring implementing security chaos engineering capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Design and execute security chaos experiments that intentionally break security
controls to verify that detection, alerting, and response systems work correctly.

```python
# Example: Verify detection when a security group is opened
import boto3
ec2 = boto3.client("ec2")

# Chaos experiment: temporarily add 0.0.0.0/0 rule
ec2.authorize_security_group_ingress(
    GroupId="sg-12345",
    IpProtocol="tcp", FromPort=22, ToPort=22,
    CidrIp="0.0.0.0/0",
)
# Verify: does GuardDuty/Config alert fire within SLA?
# Rollback: remove the rule after verification
```

Key experiments:
1. Open a security group and verify Config Rule alerts
2. Disable CloudTrail and verify detection time
3. Create IAM admin user and verify alert triggers
4. Simulate log pipeline failure and check monitoring gaps
5. Deploy test malware hash and verify EDR response

## Examples

```python
# Rollback function for safe experiment execution
def run_experiment(setup_fn, verify_fn, rollback_fn, timeout=300):
    try:
        setup_fn()
        result = verify_fn(timeout)
    finally:
        rollback_fn()
    return result
```
