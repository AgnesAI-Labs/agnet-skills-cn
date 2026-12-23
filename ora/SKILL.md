---
name: ora
name_ar: "Ora"
description: >-
  Add terminal spinners with Ora. Use when showing loading indicators in CLI
  tools, displaying progress during async operations, or building polished
  command-line interfaces with status feedback.
author: terminal-skills
version: 1.1.0
license: Apache-2.0
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - ora
  - cli
  - spinner
  - loading
  - terminal
examples:
  - Use ora for this task
  - Help me apply ora to my current project
name_zh: "Ora 终端加载动画"
description_ar: "أضف مؤشرات دوران للطرفية باستخدام Ora. استخدمه عند عرض مؤشرات التحميل في أدوات CLI، أو إظهار التقدم أثناء العمليات غير المتزامنة، أو بناء واجهات سطر أوامر مصقولة مع تغذية راجعة للحالة."
description_zh: >-
  使用 Ora 为命令行工具添加优雅的终端加载动画，在异步操作期间显示进度并用成功或失败状态收尾，支持多步骤任务、Promise 封装和静默模式。
examples_zh:
  - "复制构建产物时加个 Ora 加载动画，别把日志弄乱"
  - "给这个 CLI 的异步请求加 spinner，完成后显示成功提示"
examples_ar:
  - "استخدم Ora لهذه المهمة"
  - "ساعدني في تطبيق Ora على مشروعي الحالي"
---

# Ora

## Overview

Ora creates elegant terminal spinners. Show progress during async operations (API calls, file processing, builds), then succeed/fail with a final status.

## Instructions

Install with `npm install ora` (current major is 9, which needs Node.js 20 or newer).

### Step 1: Basic Spinner

```typescript
import ora from 'ora'

const spinner = ora('Installing dependencies...').start()

try {
  await exec('npm install')  // your own async helper, e.g. execa
  spinner.succeed('Dependencies installed')
} catch (err) {
  spinner.fail('Installation failed')
  process.exit(1)
}
```

### Step 2: Multi-Step Operations

```typescript
async function deploy(env: string) {
  const spinner = ora()

  spinner.start('Building project...')
  await build()
  spinner.succeed('Build complete')

  spinner.start('Running tests...')
  const results = await runTests()
  spinner.succeed(`${results.passed} tests passed`)

  spinner.start(`Deploying to ${env}...`)
  const url = await deployToCloud(env)
  spinner.succeed(`Deployed to ${url}`)

  spinner.start('Verifying deployment...')
  await healthCheck(url)
  spinner.succeed('Deployment verified ✓')
}
```

### Step 3: With Other Libraries

```typescript
import ora from 'ora'
import chalk from 'chalk'

const spinner = ora({
  text: 'Processing files...',
  color: 'cyan',
  spinner: 'dots',       // or 'line', 'arc', 'bouncingBar'
})

spinner.start()
spinner.text = `Processing ${chalk.bold('image-001.png')}...`
// ... after processing
spinner.text = `Processing ${chalk.bold('image-002.png')}...`

spinner.stopAndPersist({
  symbol: chalk.green('✓'),
  text: `Processed ${chalk.bold('42')} files in ${chalk.gray('3.2s')}`,
})
```

### Step 4: Wrap a Promise

`oraPromise` starts the spinner, then calls `succeed` or `fail` for you:

```typescript
import { oraPromise } from 'ora'

const user = await oraPromise(fetchUser('u_4821'), {
  text: 'Loading user...',
  successText: (u) => `Loaded ${u.email}`,
  failText: (err) => `Could not load user: ${(err as Error).message}`,
})
```

Result in a terminal: a spinner while the request runs, then `✔ Loaded maria@shop.dev`.

## Examples

### "Show a spinner while I copy build artifacts, and keep my log lines readable"

```typescript
import ora from 'ora'

const spinner = ora({ text: 'Copying artifacts...', prefixText: '[build]' }).start()
for (const file of ['app.js', 'app.css', 'index.html']) {
  spinner.text = `Copying ${file}...`
  await copyToDist(file)
  console.log(`copied ${file}`)   // ora clears the spinner, prints, and redraws it
}
spinner.succeed('3 files copied to dist/')
```

### "Make my CLI quiet with --json and in pipes"

```typescript
const spinner = ora({ text: 'Fetching report...', isSilent: process.argv.includes('--json') }).start()
const report = await fetchReport()
spinner.stop()
if (process.argv.includes('--json')) console.log(JSON.stringify(report))
```

`isSilent: true` suppresses the spinner and all of its text; plain `isEnabled: false` still prints the text without animation.

## Guidelines

- `succeed()` / `fail()` / `warn()` / `info()` stop the spinner with a status icon.
- `stopAndPersist()` for custom symbols/text when the built-in statuses don't fit.
- Update `spinner.text` during long operations to show progress.
- Ora is ESM-only (since v6). Use `import ora from 'ora'`; from CommonJS use a dynamic `await import('ora')`.
- Without a TTY (pipes, CI) the spinner is disabled and ora only prints the text. Spinners write to stderr by default, so stdout stays clean for piped output.
- Only one spinner at a time. For parallel tasks use listr2 or spinnies.
- Synchronous work freezes the animation, and ora does not animate inside worker threads: post messages to the main thread and drive the spinner there.
- By default ora puts stdin in raw mode (`discardStdin`); blocking the event loop delays Ctrl+C. Keep work async or set `discardStdin: false`.
- Prompts (inquirer, prompts) conflict with a running spinner: `stop()` it before asking.
