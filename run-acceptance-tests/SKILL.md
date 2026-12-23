---
name: run-acceptance-tests
name_ar: "تشغيل اختبارات القبول"
description: >-
  Guide for running acceptance tests for a Terraform provider. Use this when
  asked to run an acceptance test or to run a test with the prefix `TestAcc`,
  when a test fails with missing environment variables, or when diagnosing a
  failing or suspiciously passing acceptance test.
author: HashiCorp
version: 0.0.1
license: MPL-2.0
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - run
  - acceptance
  - tests
examples:
  - Use run acceptance tests for this task
  - Help me apply run acceptance tests to my current project
name_zh: "Terraform 验收测试运行"
description_ar: "دليل لتشغيل اختبارات القبول لمزوّد Terraform. يُستخدم عند طلب تشغيل اختبار قبول أو تشغيل اختبار بالبادئة `TestAcc`، أو عندما يفشل اختبار بسبب متغيرات بيئة مفقودة، أو عند تشخيص اختبار قبول فاشل أو ناجح بشكل مريب."
description_zh: >-
  指导运行 Terraform provider 的验收测试（TestAcc 前缀的 Go 测试），处理缺失环境变量、确认测试凭据指向测试账号，并诊断失败或异常通过的测试。
examples_zh:
  - "帮我跑一下 TestAccFeatureHappyPath 这个验收测试"
  - "验收测试报缺少环境变量，帮我排查该怎么配置"
examples_ar:
  - "استخدم تشغيل اختبارات القبول لهذه المهمة"
  - "ساعدني في تطبيق تشغيل اختبارات القبول على مشروعي الحالي"
---

An acceptance test is a Go test function with the prefix `TestAcc`.

Before running: acceptance tests create **real infrastructure** against the
provider's live API, which may incur cost. Confirm the configured
credentials point at a test account before proceeding.

To run a focused acceptance test named `TestAccFeatureHappyPath`:

1. Run `go test -run=TestAccFeatureHappyPath -timeout 60m` with the
   following environment variables:
   - `TF_ACC=1`

   Default to non-verbose test output. Always pass an explicit `-timeout`:
   `go test` kills any test run after 10 minutes by default, and acceptance
   tests routinely exceed that.
1. The acceptance tests may require additional environment variables for
   specific providers. To discover which ones:
   - Read the test's `PreCheck` / `testAccPreCheck` function and search the
     test files: `grep -rn "os.Getenv" --include="*_test.go"`.
   - Check the repository's README, CONTRIBUTING, or `.env.example` for
     documented test setup.
   - The provider's `Configure` method shows how credentials are resolved;
     use the `provider-configuration` skill (if available) to understand a
     credential provider chain.

   Set the variables for the single test invocation
   (`EXAMPLE_API_KEY=... TF_ACC=1 go test ...`) rather than exporting them
   into the shell profile, and never write secret values into files inside
   the repository.

To diagnose a failing acceptance test, use these options, in order. These
options are cumulative: each option includes all the options above it.

1. Run the test again. Use the `-count=1` option to ensure that `go test` does
   not use a cached result.
1. Offer verbose `go test` output. Use the `-v` option.
1. Offer debug-level logging. Enable debug-level logging with the environment
   variable `TF_LOG=debug`.
1. Offer to persist the acceptance test's Terraform workspace. Enable
   persistence with the environment variable `TF_ACC_WORKING_DIR_PERSIST=1`.

A passing acceptance test may be a false negative. To "flip" a passing
acceptance test named `TestAccFeatureHappyPath`:

1. Edit the value of one of the TestCheckFuncs in one of the TestSteps in the
   TestCase.
1. Run the acceptance test. Expect the test to fail.
1. If the test fails, then undo the edit and report a successful flip. Else,
   keep the edit and report an unsuccessful flip.

If a test run is interrupted, real resources may be left behind; run the
provider's sweepers if it registers them (see the `provider-test-patterns`
skill's sweeper reference, if available). For writing or restructuring
tests, use the `provider-test-patterns` skill.
