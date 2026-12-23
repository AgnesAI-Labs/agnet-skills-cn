---
name: "analyzing-azure-activity-logs-for-threats"
name_ar: "تحليل سجلات نشاط Azure للتهديدات"
description: >-
  'Queries Azure Monitor activity logs and sign-in logs via azure-monitor-query to detect suspicious administrative operations, impossible travel, privilege escalation, and resource modifications. Builds KQL queries for threat hunting in Azure environments. Use when investigating suspicious Azure tenant activity or building cloud SIEM detections. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - azure
  - activity
  - logs
  - threats
examples:
  - Use analyzing azure activity logs for threats for this task
  - Help me apply analyzing azure activity logs for threats to my current project
name_zh: "Azure 活动日志威胁分析"
description_ar: "يستعلم سجلات نشاط Azure Monitor وسجلات تسجيل الدخول عبر azure-monitor-query لكشف العمليات الإدارية المشبوهة، والسفر المستحيل، ورفع الصلاحيات، وتعديلات الموارد. يبني استعلامات KQL لصيد التهديدات في بيئات Azure. يُستخدم عند التحقيق في نشاط مستأجر Azure مشبوه أو بناء كشوف SIEM سحابية."
description_zh: "通过 azure-monitor-query 查询 Azure Monitor 活动日志和登录日志，编写 KQL 检测可疑管理操作、不可能行程、权限提升和资源配置变更；适用于调查可疑的 Azure 租户活动或构建云 SIEM 检测规则。"
examples_zh:
  - "查一下 Azure 登录日志里有没有不可能行程和异常提权"
  - "帮我写 KQL 检测 Azure 租户里高危的管理操作和资源配置修改"
examples_ar:
  - "استخدم تحليل سجلات نشاط Azure للتهديدات لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات نشاط Azure للتهديدات على مشروعي الحالي"
---

# Analyzing Azure Activity Logs for Threats


## When to Use

- When investigating security incidents that require analyzing azure activity logs for threats
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Use azure-monitor-query to execute KQL queries against Azure Log Analytics workspaces,
detecting suspicious admin operations and sign-in anomalies.

```python
from azure.identity import DefaultAzureCredential
from azure.monitor.query import LogsQueryClient
from datetime import timedelta

credential = DefaultAzureCredential()
client = LogsQueryClient(credential)

response = client.query_workspace(
    workspace_id="WORKSPACE_ID",
    query="AzureActivity | where OperationNameValue has 'MICROSOFT.AUTHORIZATION/ROLEASSIGNMENTS/WRITE' | take 10",
    timespan=timedelta(hours=24),
)
```

Key detection queries:
1. Role assignment changes (privilege escalation)
2. Resource group and subscription modifications
3. Key vault secret access from new IPs
4. Network security group rule changes
5. Conditional access policy modifications

## Examples

```python
# Detect new Global Admin role assignments
query = '''
AuditLogs
| where OperationName == "Add member to role"
| where TargetResources[0].modifiedProperties[0].newValue has "Global Administrator"
'''
```
