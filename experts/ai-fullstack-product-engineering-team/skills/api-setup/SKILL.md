---
name: api-setup
name_zh: API集成配置助手
description: Set up API integration with configuration and helper scripts
description_zh: >-
  让 API 接入更简单！通过配置文件和辅助脚本，帮助你完成新 API 的集成配置，梳理接口接入所需的参数与操作步骤，减少重复配置工作，让第三方服务更方便地接入现有项目。
category: development
category_name: Developer Tools
category_name_zh: 开发工具
description_ar: "إعداد تكامل واجهة API مع الإعدادات والنصوص البرمجية المساعدة."
name_ar: "مساعد إعداد تكامل API"
category_name_ar: "أدوات المطوّرين"
examples_zh:
  - 帮我接入这个 API，包括配置和调用示例
  - 为新的第三方服务建立 API 集成
  - 按规范补一份 API 接入说明
examples_ar:
  - "أعدّ تكامل واجهة API هذه مع الإعدادات وأمثلة الاستخدام"
  - "أنشئ تكاملًا لخدمة طرف ثالث جديدة"
  - "اكتب وثائق إعداد API وفق اصطلاحاتنا"
examples:
  - Set up this API with config and usage examples
  - Create an integration for a new third-party service
  - Write API setup docs following our conventions
author: agnes
version: '1.0'
tags:
  - api
  - integration
  - setup
installation_notes: >-
  This skill installs with supporting setup scripts and configuration templates
  from the Skills Marketplace in Agnes Code Desktop.
installation_notes_zh: 该技能从 Agnes Code 桌面端技能市场安装，包含配套的配置脚本与配置模板。
---

# API Setup

This skill scaffolds a third-party API configuration for an existing project. It does not connect to the service or verify an API key. For AI model API implementation, use the dedicated AI model API integration skill.

## Steps

1. Confirm the project directory where the starter configuration should be created.
2. Run `setup.sh <api-name>` from that project directory. The script accepts only letters, numbers, hyphens and underscores, and refuses an existing integration path.
3. Set the environment-variable name in `config.json`, then provide the actual value through the project’s approved secret manager or environment configuration.
4. Implement and test the connection using the provider’s current official documentation and the project’s approved integration method. This Skill does not perform that connection test.

## Configuration

The config template includes:

- `api_key_env`: Name of the environment variable that stores the API key. The secret value must not be written into this file, chat, source code or a committed project file.
- `endpoint`: API endpoint URL, verified against the provider’s official documentation
- `timeout_seconds`: Request timeout in seconds (default: 30)
- `retry_attempts`: Maximum retry count, to be implemented according to the provider’s error and rate-limit behavior

## Verification

After setup, verify:

- [ ] Config file is valid JSON
- [ ] The environment variable is configured through an approved secret-management method and is not committed
- [ ] A project-specific connection test has been implemented and run with authorized credentials
- [ ] Test results distinguish local/mock checks from a real provider connection

## Troubleshooting

### Connection Timeout

If you experience connection timeouts:

1. Check your network connection
2. Verify the endpoint URL is correct
3. Increase `timeout_seconds` only when the provider and project behavior support the change

### Authentication Errors

If you get 401/403 errors:

1. Verify the environment variable is present in the approved runtime configuration
2. Check that the key has the required permissions without printing or storing the secret
3. Confirm the key has not expired through the provider’s approved console
