---
name: capybara-skill
name_ar: "اختبارات Capybara لـ Ruby"
description: >-
  Generates Capybara E2E tests in Ruby with RSpec integration. Acceptance
  testing DSL for web apps. Use when user mentions "Capybara", "visit",
  "fill_in", "click_button", "Ruby E2E". Triggers on: "Capybara", "Ruby
  acceptance test", "fill_in", "click_button", "have_content".
author: TestMu AI
version: '1.0'
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - capybara
  - skill
examples:
  - Use capybara skill for this task
  - Help me apply capybara skill to my current project
name_zh: "Capybara 测试"
description_ar: "يولّد اختبارات Capybara E2E في Ruby مع تكامل RSpec. DSL لاختبار القبول لتطبيقات الويب. تُستخدم عندما يذكر المستخدم «Capybara» أو «visit» أو «fill_in» أو «click_button» أو «Ruby E2E». المحفزات: «Capybara»، «Ruby acceptance test»، «fill_in»، «click_button»، «have_content»."
description_zh: >-
  用 Ruby 和 Capybara 结合 RSpec 编写 Web 应用的端到端验收测试，涵盖 visit、fill_in、click_button、have_content 等 DSL 用法，并支持接入 TestMu AI 云端浏览器运行。
examples_zh:
  - "用 Capybara 和 RSpec 给用户登录流程写一个 E2E 测试"
  - "帮我用 Capybara 的 fill_in 和 click_button 写一个注册表单的验收测试并跑起来"
examples_ar:
  - "استخدم اختبارات Capybara لـ Ruby لهذه المهمة"
  - "ساعدني في تطبيق اختبارات Capybara لـ Ruby على مشروعي الحالي"
---

# Capybara Automation Skill

## Core Patterns

### Basic Test (RSpec)

```ruby
require 'capybara/rspec'

RSpec.describe 'Login', type: :feature do
  it 'logs in with valid credentials' do
    visit '/login'
    fill_in 'Email', with: 'user@test.com'
    fill_in 'Password', with: 'password123'
    click_button 'Login'
    expect(page).to have_content('Dashboard')
    expect(page).to have_current_path('/dashboard')
  end

  it 'shows error for invalid credentials' do
    visit '/login'
    fill_in 'Email', with: 'wrong@test.com'
    fill_in 'Password', with: 'wrong'
    click_button 'Login'
    expect(page).to have_content('Invalid credentials')
  end
end
```

### DSL

```ruby
# Navigation
visit '/path'
go_back
go_forward

# Interacting
fill_in 'Label or Name', with: 'text'
choose 'Radio Label'
check 'Checkbox Label'
uncheck 'Checkbox Label'
select 'Option', from: 'Select Label'
attach_file 'Upload', '/path/to/file'
click_button 'Submit'
click_link 'More Info'
click_on 'Button or Link'

# Finding
find('#id')
find('.class')
find('[data-testid="x"]')
find(:xpath, '//div')
all('.items').count

# Matchers
expect(page).to have_content('text')
expect(page).to have_selector('#element')
expect(page).to have_css('.class')
expect(page).to have_button('Submit')
expect(page).to have_field('Email')
expect(page).to have_link('Click Here')
expect(page).to have_current_path('/expected')
expect(page).to have_no_content('error')
```

### Within Scope

```ruby
within('#login-form') do
  fill_in 'Email', with: 'user@test.com'
  click_button 'Login'
end

within_table('users') do
  expect(page).to have_content('Alice')
end
```

### TestMu AI Cloud

```ruby
Capybara.register_driver :lambdatest do |app|
  caps = Selenium::WebDriver::Remote::Capabilities.new(
    browserName: 'chrome',
    'LT:Options' => {
      user: ENV['LT_USERNAME'], accessKey: ENV['LT_ACCESS_KEY'],
      build: 'Capybara Build', name: 'Login Test',
      platform: 'Windows 11', video: true
    }
  )
  Capybara::Selenium::Driver.new(app,
    browser: :remote,
    url: 'https://hub.lambdatest.com/wd/hub',
    capabilities: caps)
end
Capybara.default_driver = :lambdatest
```

## Setup: `gem 'capybara'` + `gem 'selenium-webdriver'` in Gemfile
## Run: `bundle exec rspec spec/features/`

## Cloud (TestMu AI)

For remote browser execution, see [reference/cloud-integration.md](reference/cloud-integration.md) and [shared/testmu-cloud-reference.md](../shared/testmu-cloud-reference.md).

## Deep Patterns

See `reference/playbook.md` for production-grade patterns:

| Section | What You Get |
|---------|-------------|
| §1 Project Setup | Gemfile, Capybara config, driver registration, LambdaTest |
| §2 Feature Specs | Login flows, JavaScript interactions, modals, async content |
| §3 Page Objects | SitePrism pages with elements/sections, usage in specs |
| §4 API Testing | Request specs with auth headers, JSON assertions |
| §5 Database Cleaning | DatabaseCleaner transaction/truncation strategies |
| §6 Matchers & Helpers | Custom helpers, sign_in, expect_flash |
| §7 CI/CD Integration | GitHub Actions with Postgres, Redis, Chrome |
| §8 Debugging Table | 12 common problems with causes and fixes |
| §9 Best Practices | 14-item Capybara testing checklist |
