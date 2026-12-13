---
name: mtls-configuration
description: >-
  Configure mutual TLS (mTLS) for zero-trust service-to-service communication.
  Use when implementing zero-trust networking, certificate management, or
  securing internal service communication.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/cloud-infrastructure/skills/mtls-configuration
category: development
category_name: Developer Tools
category_name_zh: 开发工具
tags:
  - mtls
  - configuration
examples:
  - Use mtls configuration for this task
  - Help me apply mtls configuration to my current project
name_zh: mTLS 双向认证
description_zh: 配置双向 TLS（mTLS）实现零信任服务间通信，涵盖证书管理与内部服务通信加密加固。
examples_zh:
  - 使用 mTLS 双向认证处理此任务
  - 帮我将 mTLS 双向认证应用到当前项目
---

# mTLS Configuration

Comprehensive guide to implementing mutual TLS for zero-trust service mesh communication.

## When to Use This Skill

- Implementing zero-trust networking
- Securing service-to-service communication
- Certificate rotation and management
- Debugging TLS handshake issues
- Compliance requirements (PCI-DSS, HIPAA)
- Multi-cluster secure communication

## Core Concepts

### 1. mTLS Flow

```
┌─────────┐                              ┌─────────┐
│ Service │                              │ Service │
│    A    │                              │    B    │
└────┬────┘                              └────┬────┘
     │                                        │
┌────┴────┐      TLS Handshake          ┌────┴────┐
│  Proxy  │◄───────────────────────────►│  Proxy  │
│(Sidecar)│  1. ClientHello             │(Sidecar)│
│         │  2. ServerHello + Cert      │         │
│         │  3. Client Cert             │         │
│         │  4. Verify Both Certs       │         │
│         │  5. Encrypted Channel       │         │
└─────────┘                              └─────────┘
```

### 2. Certificate Hierarchy

```
Root CA (Self-signed, long-lived)
    │
    ├── Intermediate CA (Cluster-level)
    │       │
    │       ├── Workload Cert (Service A)
    │       └── Workload Cert (Service B)
    │
    └── Intermediate CA (Multi-cluster)
            │
            └── Cross-cluster certs
```

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Start with PERMISSIVE** - Migrate gradually to STRICT
- **Monitor certificate expiry** - Set up alerts
- **Use short-lived certs** - 24h or less for workloads
- **Rotate CA periodically** - Plan for CA rotation
- **Log TLS errors** - For debugging and audit

### Don'ts

- **Don't disable mTLS** - For convenience in production
- **Don't ignore cert expiry** - Automate rotation
- **Don't use self-signed certs** - Use proper CA hierarchy
- **Don't skip verification** - Verify the full chain
