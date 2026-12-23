---
name: cicd-pipeline-skill
name_ar: "مهارة خطوط CI/CD"
description: >-
  Generates CI/CD pipeline configurations for test automation with GitHub
  Actions, Jenkins, GitLab CI, and Azure DevOps. Includes TestMu AI cloud
  integration. Use when user mentions "CI/CD", "pipeline", "GitHub Actions",
  "Jenkins", "GitLab CI". Triggers on: "CI/CD", "pipeline", "GitHub Actions",
  "Jenkins", "GitLab CI", "Azure DevOps", "automated testing pipeline".
author: TestMu AI
version: '1.0'
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - cicd
  - pipeline
  - skill
examples:
  - Use cicd pipeline skill for this task
  - Help me apply cicd pipeline skill to my current project
name_zh: "CI/CD 测试流水线"
description_ar: "تولّد تهيئات خط أنابيب CI/CD لأتمتة الاختبار مع GitHub Actions وJenkins وGitLab CI وAzure DevOps. تشمل تكامل سحابة TestMu AI. تُستخدم عندما يذكر المستخدم «CI/CD» أو «pipeline» أو «GitHub Actions» أو «Jenkins» أو «GitLab CI». المحفزات: «CI/CD»، «pipeline»، «GitHub Actions»، «Jenkins»، «GitLab CI»، «Azure DevOps»، «automated testing pipeline»."
description_zh: >-
  为自动化测试生成 CI/CD 流水线配置，支持 GitHub Actions、Jenkins、GitLab CI 和 Azure DevOps，并包含 TestMu AI 云端集成。
examples_zh:
  - "帮我写一个在 GitHub Actions 里运行自动化测试的流水线配置"
  - "生成一份 Jenkinsfile，在拉取请求时执行测试并归档报告"
examples_ar:
  - "استخدم مهارة خطوط CI/CD لهذه المهمة"
  - "ساعدني في تطبيق مهارة خطوط CI/CD على مشروعي الحالي"
---

# CI/CD Pipeline Skill

## Core Patterns

### GitHub Actions

```yaml
name: Test Automation
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - run: npm ci
      - run: npx playwright install --with-deps

      # Local tests
      - run: npx playwright test --project=chromium

      # Cloud tests on TestMu AI
      - run: npx playwright test --project="chrome:latest:Windows 11@lambdatest"
        env:
          LT_USERNAME: ${{ secrets.LT_USERNAME }}
          LT_ACCESS_KEY: ${{ secrets.LT_ACCESS_KEY }}

      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: test-results
          path: test-results/
```

### Jenkins (Jenkinsfile)

```groovy
pipeline {
    agent any
    environment {
        LT_USERNAME = credentials('lt-username')
        LT_ACCESS_KEY = credentials('lt-access-key')
    }
    stages {
        stage('Install') { steps { sh 'npm ci' } }
        stage('Test') {
            parallel {
                stage('Unit') { steps { sh 'npx jest' } }
                stage('E2E') { steps { sh 'npx playwright test' } }
                stage('Cloud') { steps { sh 'npx playwright test --project="chrome:latest:Windows 11@lambdatest"' } }
            }
        }
    }
    post {
        always { junit 'test-results/**/*.xml' }
        failure { emailext to: 'team@example.com', subject: 'Tests Failed' }
    }
}
```

### GitLab CI

```yaml
stages: [install, test]

install:
  stage: install
  script: npm ci
  cache: { paths: [node_modules/] }

test:
  stage: test
  parallel:
    matrix:
      - PROJECT: [chromium, firefox, webkit]
  script:
    - npx playwright install --with-deps
    - npx playwright test --project=$PROJECT
  artifacts:
    when: always
    paths: [test-results/]
    reports:
      junit: test-results/**/*.xml
```

## Quick Reference

| CI System | Config File | Secrets |
|-----------|------------|---------|
| GitHub Actions | `.github/workflows/test.yml` | Settings → Secrets |
| Jenkins | `Jenkinsfile` | Credentials store |
| GitLab CI | `.gitlab-ci.yml` | Settings → CI/CD → Variables |
| Azure DevOps | `azure-pipelines.yml` | Library → Variable Groups |

## Deep Patterns

For advanced patterns, debugging guides, CI/CD integration, and best practices,
see `reference/playbook.md`.
