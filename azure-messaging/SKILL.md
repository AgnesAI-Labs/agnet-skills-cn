---
name: azure-messaging
name_ar: "مراسلة Azure"
name_zh: "Azure 消息服务排障"
description_ar: "يصحح ويحل مشكلات Azure Messaging SDKs لـ Event Hubs وService Bus. يغطي فشل الاتصال وأخطاء المصادقة ومشكلات معالجة الرسائل ومشكلات إعداد SDK. متى: خطأ Event Hub SDK، ومشكلة Service Bus SDK، وفشل اتصال المراسلة، وخطأ AMQP، ومشكلة Event Processor Host، وفقدان قفل الرسالة، وانتهاء قفل الرسالة، وتجديد القفل، ودفعة تجديد القفل، ومهلة الإرسال، وانفصال المستقبِل، وتصحيح SDK، وazure messaging SDK، ومستهلك Event Hub، ومشكلة قائمة Service Bus، وخطأ اشتراك الموضوع، وتمكين التسجيل لـ Event Hub، وتسجيل Service Bus، وeventhub python، وservicebus java، وeventhub javascript، وservicebus dotnet، ونقطة تحقق Event Hub، وعدم استقبال Event Hub للرسائل، والرسالة الميتة في Service Bus، وقفل المعالجة الدفعية، وانتهاء قفل الجلسة، ومهلة الخمول، والاتصال غير النشط، وانفصال الارتباط، وإعادة الاتصال البطيئة، وخطأ الجلسة، والأحداث المكررة، وإعادة تعيين الإزاحة، واستقبال الدفعة."
description: "Troubleshoot and resolve issues with Azure Messaging SDKs for Event Hubs and Service Bus. Covers connection failures, authentication errors, message processing issues, and SDK configuration problems. WHEN: event hub SDK error, service bus SDK issue, messaging connection failure, AMQP error, event processor host issue, message lock lost, message lock expired, lock renewal, lock renewal batch, send timeout, receiver disconnected, SDK troubleshooting, azure messaging SDK, event hub consumer, service bus queue issue, topic subscription error, enable logging event hub, service bus logging, eventhub python, servicebus java, eventhub javascript, servicebus dotnet, event hub checkpoint, event hub not receiving messages, service bus dead letter, batch processing lock, session lock expired, idle timeout, connection inactive, link detach, slow reconnect, session error, duplicate events, offset reset, receive batch."
description_zh: "排查 Azure Event Hubs 和 Service Bus SDK 问题：连接失败、认证错误、消息锁丢失或过期、锁续期、发送超时、接收端断连、检查点与日志配置等。消息 SDK 报错或行为异常时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Event processor keeps losing the message lock"
  - "Enable logging for the Service Bus SDK"
examples_zh:
  - "事件处理器总是丢消息锁"
  - "给 Service Bus SDK 打开日志"
examples_ar:
  - "معالج الأحداث يفقد قفل الرسالة باستمرار"
  - "فعّل التسجيل لـ Service Bus SDK"
author: Microsoft
version: 1.2.1
tags:
  - azure
  - messaging
  - development
  - microsoft
license: MIT
---

# Azure Messaging SDK Troubleshooting

## Quick Reference

| Property | Value |
|----------|-------|
| **Services** | Azure Event Hubs, Azure Service Bus |
| **MCP Tools** | `mcp_azure_mcp_eventhubs`, `mcp_azure_mcp_servicebus` |
| **Best For** | Diagnosing SDK connection, auth, and message processing issues |

## When to Use This Skill

- SDK connection failures, auth errors, or AMQP link errors
- Idle timeout, connection inactivity, or slow reconnection after disconnect
- AMQP link detach or detach-forced errors
- Message lock lost, message lock expired, lock renewal failures, or batch lock timeouts
- Session lock lost, session lock expired, or session receiver errors
- Event processor or message handler stops processing
- Duplicate events or checkpoint offset resets
- SDK configuration questions (retry, prefetch, batch size, receive batch behavior)

## MCP Tools

| Tool | Command | Use |
|------|---------|-----|
| `mcp_azure_mcp_eventhubs` | Namespace/hub ops | List namespaces, hubs, consumer groups |
| `mcp_azure_mcp_servicebus` | Queue/topic ops | List namespaces, queues, topics, subscriptions |
| `mcp_azure_mcp_monitor` | `logs_query` | Query diagnostic logs with KQL |
| `mcp_azure_mcp_resourcehealth` | `get` | Check service health status |
| `mcp_azure_mcp_documentation` | Doc search | Search Microsoft Learn for troubleshooting docs |

## Diagnosis Workflow

1. **Identify the SDK and version** — Check the prompt for SDK and version clues; if not stated, proceed with diagnosis and ask later if needed
2. **Check resource health** — Use `mcp_azure_mcp_resourcehealth` to verify the namespace is healthy
3. **Review the error message** — Match against language-specific troubleshooting guide
4. **Look up documentation** — Use `mcp_azure_mcp_documentation` to search Microsoft Learn for the error or topic
5. **Check configuration** — Verify connection string, entity name, consumer group
6. **Recommend fix** — Apply remediation, citing documentation found


## Troubleshooting Guides

Connectivity, SDK, and auth troubleshooting guides are located in the azure-diagnostics skill under `troubleshooting/messaging/`.

## References

- Use `mcp_azure_mcp_documentation` to search Microsoft Learn for latest guidance.