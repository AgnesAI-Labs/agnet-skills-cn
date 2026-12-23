---
name: pytest-coverage
name_ar: "تغطية اختبارات pytest"
name_zh: "pytest 覆盖率"
description_ar: "شغّل اختبارات pytest مع قياس التغطية، واكتشف الأسطر التي تفتقر إلى التغطية، وارفع التغطية إلى 100%."
description: "Run pytest tests with coverage, discover lines missing coverage, and increase coverage to 100%."
description_zh: "跑 pytest 带覆盖率报告、找出未覆盖的行并把覆盖率提到 100%。要补测试覆盖时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Find the uncovered lines in this module"
  - "Push our coverage to 100%"
examples_zh:
  - "看看这个模块哪些行没覆盖到"
  - "把覆盖率拉到 100%"
examples_ar:
  - "ابحث عن الأسطر غير المغطاة في هذه الوحدة"
  - "ارفع تغطيتنا إلى 100%"
author: GitHub
version: 1.0.0
tags:
  - pytest
  - coverage
  - development
  - github
license: MIT
---

The goal is for the tests to cover all lines of code.

Generate a coverage report with:

pytest --cov --cov-report=annotate:cov_annotate

If you are checking for coverage of a specific module, you can specify it like this:

pytest --cov=your_module_name --cov-report=annotate:cov_annotate

You can also specify specific tests to run, for example:

pytest tests/test_your_module.py --cov=your_module_name --cov-report=annotate:cov_annotate

Open the cov_annotate directory to view the annotated source code.
There will be one file per source file. If a file has 100% source coverage, it means all lines are covered by tests, so you do not need to open the file.

For each file that has less than 100% test coverage, find the matching file in cov_annotate and review the file.

If a line starts with a ! (exclamation mark), it means that the line is not covered by tests.
Add tests to cover the missing lines.

Keep running the tests and improving coverage until all lines are covered.
