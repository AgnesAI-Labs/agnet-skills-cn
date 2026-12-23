---
name: "implementing-siem-correlation-rules-for-apt"
name_ar: "قواعد ارتباط SIEM لأنماط APT"
description: >-
  Write multi-event correlation rules in Splunk SPL and Sigma format that detect APT lateral movement by chaining Windows authentication events (4624, 4648), process execution (4688, Sysmon Event 1), and network connections (Sysmon Event 3) across hosts within sliding time windows. Use when building SIEM correlation searches to surface multi-stage attack sequences that single-event detections miss, such as pass-the-hash or lateral movement chains.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - siem
  - correlation
  - rules
  - apt
examples:
  - Use implementing siem correlation rules for apt for this task
  - Help me apply implementing siem correlation rules for apt to my current project
name_zh: "APT 横向移动 SIEM 关联规则"
description_ar: "اكتب قواعد ارتباط متعددة الأحداث بصيغة Splunk SPL وSigma لكشف الحركة الجانبية لـ APT عبر ربط أحداث مصادقة Windows (4624، 4648) وتنفيذ العمليات (4688، Sysmon Event 1) واتصالات الشبكة (Sysmon Event 3) عبر المضيفين ضمن نوافذ زمنية منزلقة. يُستخدم عند بناء عمليات بحث ارتباط SIEM لإظهار تسلسلات هجوم متعددة المراحل تفوتها الكشوفات أحادية الحدث، مثل pass-the-hash أو سلاسل الحركة الجانبية."
description_zh: "用 Splunk SPL 和 Sigma 编写多事件关联规则，在滑动时间窗口内串联 Windows 登录事件（4624、4648）、进程创建（4688、Sysmon 1）与网络连接（Sysmon 3），识别哈希传递、PsExec 式横向移动等单事件检测漏掉的攻击链。"
examples_zh:
  - "写一条 Sigma 规则检测 4624 类型 3 登录后立刻创建后续攻击进程的行为"
  - "用 Splunk SPL 做跨主机的 RDP 登录后服务安装关联检测"
examples_ar:
  - "استخدم قواعد ارتباط SIEM لأنماط APT لهذه المهمة"
  - "ساعدني في تطبيق قواعد ارتباط SIEM لأنماط APT على مشروعي الحالي"
---


# Implementing SIEM Correlation Rules for APT


## When to Use

- When deploying or configuring implementing siem correlation rules for apt capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install requests pyyaml sigma-cli`
2. Connect to the Splunk REST API and define correlation searches that chain multiple event types across hosts.
3. Build Sigma rules in YAML that express multi-step detection logic for lateral movement patterns:
   - RDP logon (4624 LogonType=10) followed by service installation (7045) on same target within 15 minutes
   - Pass-the-Hash: NTLM logon (4624 LogonType=3) followed by process creation (4688) of admin tools
   - PsExec-style: Named pipe creation (Sysmon 17/18) correlated with remote service creation (7045)
4. Convert Sigma rules to Splunk SPL using `sigma-cli convert`.
5. Deploy correlation searches to Splunk ES via the REST API.
6. Run the agent to generate and install correlation rules, then audit existing rules for coverage gaps.

```bash
python scripts/agent.py --splunk-url https://localhost:8089 --username admin --password changeme --output correlation_report.json
```

## Examples

### Detect RDP Lateral Movement Chain
```
index=wineventlog (EventCode=4624 Logon_Type=10) OR (EventCode=7045)
| transaction Computer maxspan=15m startswith=(EventCode=4624) endswith=(EventCode=7045)
| where eventcount >= 2
| table _time Computer Account_Name ServiceName
```

### Sigma Rule for PsExec Lateral Movement
```yaml
title: PsExec Lateral Movement Detection
logsource:
  product: windows
  service: sysmon
detection:
  pipe_created:
    EventID: 17
    PipeName|startswith: '\PSEXESVC'
  service_installed:
    EventID: 7045
    ServiceFileName|contains: 'PSEXESVC'
  timeframe: 5m
  condition: pipe_created | near service_installed
level: high
```
