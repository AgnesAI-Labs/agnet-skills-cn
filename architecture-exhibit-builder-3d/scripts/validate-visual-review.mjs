#!/usr/bin/env node
/** Validate visual-review evidence. This checks files and metadata, not image aesthetics. */
import { existsSync, readFileSync } from 'node:fs'
import { isAbsolute, relative, resolve, sep } from 'node:path'

const args = process.argv.slice(2)
const option = (name) => {
  const i = args.indexOf(`--${name}`)
  return i >= 0 ? args[i + 1] : null
}
const reportPath = option('report')
const rootArg = option('root') || process.cwd()
const strict = args.includes('--strict')
if (!reportPath) {
  console.error('Usage: node validate-visual-review.mjs --report <visual-review.json> [--root <project-dir>] [--strict]')
  process.exit(2)
}

let report
try { report = JSON.parse(readFileSync(reportPath, 'utf8')) } catch (err) {
  console.error(`[visual-review] Cannot read/parse report: ${err.message}`)
  process.exit(2)
}

const errors = []
const warnings = []
const requiredViews = ['overall', 'representative_elevation', 'hero_detail', 'materials_lighting', 'key_interaction', 'guided_tour']
const requiredCriteria = ['hero_model', 'signature_details', 'materials_lighting', 'exhibition_layout', 'guided_tour', 'runtime']
const validResult = ['pass', 'fail', 'not_verified']
const validConclusion = ['exhibition_ready', 'demo', 'prototype', 'not_verified']
const add = (arr, msg) => arr.push(msg)

if (!report.project || typeof report.project !== 'string') add(errors, 'project 必须填写项目名称。')
if (!['vision_model', 'human', 'both', 'not_available'].includes(report.review_mode)) add(errors, 'review_mode 必须是 vision_model/human/both/not_available。')
if (!validConclusion.includes(report.conclusion)) add(errors, 'conclusion 必须是 exhibition_ready/demo/prototype/not_verified。')
if (!Array.isArray(report.screenshots)) add(errors, 'screenshots 必须是数组。')
if (!report.criteria || typeof report.criteria !== 'object') add(errors, 'criteria 必须是对象。')
if (!Array.isArray(report.blockers)) add(errors, 'blockers 必须是数组。')

const root = resolve(rootArg)
const screenshotViews = new Set()
const checkedViews = new Set()
const failedViews = new Set()
if (Array.isArray(report.screenshots)) {
  for (const [index, shot] of report.screenshots.entries()) {
    const prefix = `screenshots[${index}]`
    if (!shot || !requiredViews.includes(shot.view)) {
      add(errors, `${prefix}.view 无效：${shot?.view ?? '(empty)'}`)
      continue
    }
    if (screenshotViews.has(shot.view)) add(errors, `${prefix}.view 重复：${shot.view}`)
    screenshotViews.add(shot.view)
    if (!validResult.includes(shot.result)) add(errors, `${prefix}.result 必须是 pass/fail/not_verified。`)
    if (shot.result === 'fail') failedViews.add(shot.view)
    if (shot.result === 'pass' || shot.result === 'fail') {
      if (typeof shot.reviewed_by !== 'string' || !shot.reviewed_by.trim()) add(errors, `${prefix}.reviewed_by 缺失。`)
      else checkedViews.add(shot.view)
    }
    if (!Array.isArray(shot.findings)) add(errors, `${prefix}.findings 必须是数组。`)
    if (typeof shot.path !== 'string' || !shot.path.trim()) {
      add(errors, `${prefix}.path 缺失。`)
      continue
    }
    if (isAbsolute(shot.path)) {
      add(errors, `${prefix}.path 必须是项目目录内的相对路径。`)
      continue
    }
    const file = resolve(root, shot.path)
    const rel = relative(root, file)
    if (rel.startsWith('..' + sep) || rel === '..') {
      add(errors, `${prefix}.path 不得越出项目目录。`)
      continue
    }
    if (!existsSync(file)) add(errors, `${prefix}.截图文件不存在：${shot.path}`)
  }
}

const missingViews = requiredViews.filter((view) => !screenshotViews.has(view))
if (missingViews.length) add(warnings, `缺少截图视角：${missingViews.join(', ')}`)
const unreviewedViews = requiredViews.filter((view) => !checkedViews.has(view))
if (unreviewedViews.length) add(warnings, `尚未完成视觉审阅的视角：${unreviewedViews.join(', ')}`)

if (report.criteria && typeof report.criteria === 'object') {
  for (const key of requiredCriteria) {
    if (!validResult.includes(report.criteria[key])) add(errors, `criteria.${key} 必须是 pass/fail/not_verified。`)
  }
}

if (report.conclusion === 'exhibition_ready') {
  if (report.review_mode === 'not_available') add(errors, '没有视觉审阅能力，不能标记为 exhibition_ready。')
  if (missingViews.length || unreviewedViews.length) add(errors, '展示级必须完成全部必要视角截图和审阅。')
  if (failedViews.size) add(errors, '展示级不能包含未解决的失败视角：' + [...failedViews].join(', '))
  if (report.blockers?.length) add(errors, '仍有 blockers，不能标记为 exhibition_ready。')
  for (const key of requiredCriteria) if (report.criteria?.[key] !== 'pass') add(errors, `展示级要求 criteria.${key}=pass。`)
}
if (strict && (missingViews.length || unreviewedViews.length || failedViews.size || requiredCriteria.some((key) => report.criteria?.[key] !== 'pass'))) {
  add(errors, '--strict 模式要求所有截图和六项质量标准全部通过。')
}

console.log(`[visual-review] ${reportPath}`)
console.log(`[visual-review] conclusion=${report.conclusion ?? 'unknown'} review_mode=${report.review_mode ?? 'unknown'}`)
for (const e of errors) console.error(`ERROR: ${e}`)
for (const w of warnings) console.warn(`WARN: ${w}`)
console.log('[visual-review] 此脚本只验证证据文件和记录完整性，不会自动识别模型精细度或判断画面美观。')
process.exit(errors.length ? 1 : 0)
