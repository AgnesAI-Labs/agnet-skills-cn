#!/usr/bin/env node
/**
 * Heuristic static audit for a 3D architecture exhibit HTML file.
 * It does not render the page and cannot prove model fidelity or real interaction.
 */
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { spawnSync } from 'node:child_process'

const args = process.argv.slice(2)
const opt = (name) => {
  const i = args.indexOf(`--${name}`)
  return i >= 0 ? (args[i + 1] ?? true) : null
}
const htmlPath = opt('html')
const jsonOutput = Boolean(opt('json'))
const strict = Boolean(opt('strict'))

if (!htmlPath || typeof htmlPath !== 'string') {
  console.error('Usage: node audit-exhibit-html.mjs --html <file.html> [--json] [--strict]')
  process.exit(2)
}

let html
try { html = readFileSync(htmlPath, 'utf8') } catch (err) {
  console.error(`[audit] Cannot read ${htmlPath}: ${err.message}`)
  process.exit(2)
}

const errors = []
const warnings = []
const info = []
const add = (arr, code, message) => arr.push({ code, message })

if (!/<!doctype\s+html/i.test(html)) add(warnings, 'doctype', '未发现 HTML5 doctype。')
if (!/<html\b/i.test(html) || !/<body\b/i.test(html)) add(errors, 'document-structure', '缺少 <html> 或 <body>。')
if (!/<meta\b[^>]*charset=/i.test(html)) add(warnings, 'charset', '未发现 charset 声明。')
if (!/<meta\b[^>]*name=["']viewport["']/i.test(html)) add(warnings, 'viewport', '未发现 viewport 设置，移动/窄窗口可能显示异常。')

const ids = [...html.matchAll(/\bid\s*=\s*(["'])(.*?)\1/gi)].map(m => m[2])
const idCounts = new Map()
for (const id of ids) idCounts.set(id, (idCounts.get(id) || 0) + 1)
const duplicateIds = [...idCounts.entries()].filter(([, count]) => count > 1)
for (const [id, count] of duplicateIds) add(errors, 'duplicate-id', `DOM ID "${id}" 出现 ${count} 次。`)
info.push({ code: 'dom-ids', message: `检测到 ${ids.length} 个 ID，${duplicateIds.length} 个重复 ID。` })

const canvasCount = (html.match(/<canvas\b/gi) || []).length
const createsCanvas = /createElement\s*\(\s*["']canvas["']\s*\)/i.test(html)
if (canvasCount === 0 && !createsCanvas) add(errors, 'canvas-missing', '没有发现 Canvas，也没有发现动态创建 Canvas 的代码。')
else if (canvasCount === 0 && createsCanvas) add(warnings, 'canvas-dynamic', 'Canvas 由脚本动态创建；请在浏览器中确认它实际挂载到正确容器。')
info.push({ code: 'canvas-count', message: `静态 Canvas 数量：${canvasCount}。` })

const buttonBlocks = [...html.matchAll(/<button\b([^>]*)>([\s\S]*?)<\/button>/gi)]
let unnamedButtons = 0
for (const [, attrs, inner] of buttonBlocks) {
  const label = (inner.replace(/<[^>]+>/g, ' ').replace(/&nbsp;|&#160;/g, ' ').trim())
  const hasAria = /\baria-label\s*=\s*(["']).+?\1/i.test(attrs)
  const hasTitle = /\btitle\s*=\s*(["']).+?\1/i.test(attrs)
  if (!label && !hasAria && !hasTitle) unnamedButtons++
}
if (buttonBlocks.length === 0) add(warnings, 'buttons-missing', '没有发现 <button>；如果交互控件由其他元素实现，请人工确认可访问名称和操作。')
if (unnamedButtons > 0) add(warnings, 'button-name', `${unnamedButtons} 个按钮没有可见文字、aria-label 或 title。`)
info.push({ code: 'button-count', message: `检测到 ${buttonBlocks.length} 个按钮。` })

const scriptRe = /<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi
const scripts = [...html.matchAll(scriptRe)]
let inlineScripts = 0
let externalScripts = 0
let syntaxFailures = 0
const tempDir = mkdtempSync(join(tmpdir(), 'exhibit-audit-'))
try {
  for (let i = 0; i < scripts.length; i++) {
    const attrs = scripts[i][1]
    const code = scripts[i][2]
    const src = /\bsrc\s*=\s*(["'])(.*?)\1/i.exec(attrs)?.[2]
    const type = /\btype\s*=\s*(["'])(.*?)\1/i.exec(attrs)?.[2]?.toLowerCase() || ''
    if (src) {
      externalScripts++
      continue
    }
    if (type === 'importmap' || type === 'application/json' || type === 'application/ld+json') {
      try { JSON.parse(code.trim()) } catch { add(errors, 'script-json', `第 ${i + 1} 个 ${type} 脚本不是有效 JSON。`) }
      continue
    }
    if (!code.trim()) continue
    inlineScripts++
    const ext = type === 'module' ? 'mjs' : 'js'
    const file = join(tempDir, `inline-${i + 1}.${ext}`)
    writeFileSync(file, code)
    const result = spawnSync(process.execPath, ['--check', file], { encoding: 'utf8' })
    if (result.status !== 0) {
      syntaxFailures++
      const detail = (result.stderr || result.stdout || '语法检查失败').trim().split('\n').slice(-3).join(' ')
      add(errors, 'script-syntax', `第 ${i + 1} 个内联脚本语法检查失败：${detail}`)
    }
  }
} finally {
  rmSync(tempDir, { recursive: true, force: true })
}
info.push({ code: 'script-count', message: `内联脚本 ${inlineScripts} 个，外部脚本 ${externalScripts} 个，语法失败 ${syntaxFailures} 个。` })

const externalRefs = []
// Only resource-bearing attributes are dependencies. Ordinary <a href> citations are not.
const resourceTags = /<(script|img|source|video|audio|iframe|model-viewer|link)\b([^>]*)>/gi
for (const tag of html.matchAll(resourceTags)) {
  const tagName = tag[1].toLowerCase()
  const attrs = tag[2]
  const rel = /\brel\s*=\s*(["'])(.*?)\1/i.exec(attrs)?.[2]?.toLowerCase() || ''
  const candidates = []
  const src = /\bsrc\s*=\s*(["'])(.*?)\1/i.exec(attrs)?.[2]
  if (src) candidates.push(src)
  if (tagName === 'link' && /stylesheet|preload|modulepreload|icon/.test(rel)) {
    const href = /\bhref\s*=\s*(["'])(.*?)\1/i.exec(attrs)?.[2]
    if (href) candidates.push(href)
  }
  for (const value of candidates) {
    const url = value.trim()
    if (/^(?:https?:)?\/\//i.test(url)) externalRefs.push(url)
  }
}
if (externalRefs.length) {
  const unique = [...new Set(externalRefs)]
  add(warnings, 'external-dependencies', `发现 ${unique.length} 个 HTTP(S) 资源依赖。请确认版本锁定、CORS、联网要求和 AGH 资源迁移方式。`)
  info.push({ code: 'external-urls', message: unique.slice(0, 12).join(' | ') })
}

if (/\bon(?:click|pointerdown|pointerup|mousemove|change|input|keydown)\s*=/i.test(html)) {
  add(warnings, 'inline-event-handler', '发现 HTML 内联事件属性；迁移到 AGH 前应检查 CSP 和脚本边界。')
}
if (/\b100d?vh\b/i.test(html)) add(warnings, 'viewport-height-unit', '发现 vh/dvh 单位；独立 HTML 可用，但迁移到 AGH 时需按宿主容器高度适配。')
if (/document\.(?:querySelector|querySelectorAll|getElementById)\s*\(/.test(html)) {
  add(warnings, 'global-dom-query', '发现 document 级 DOM 查询；迁移到 AGH 时应限定在插件根容器。')
}
if (/window\.addEventListener\s*\(/.test(html) && !/removeEventListener\s*\(/.test(html)) {
  add(warnings, 'global-listener-cleanup', '发现 window 级事件监听，但未发现 removeEventListener；请确认卸载时清理。')
}
if (/requestAnimationFrame\s*\(/.test(html) && !/cancelAnimationFrame\s*\(/.test(html)) {
  add(warnings, 'raf-cleanup', '发现 requestAnimationFrame，但未发现 cancelAnimationFrame；请确认渲染循环可停止。')
}
if (/TODO|待实现|即将开放|功能开发中|coming\s+soon|not\s+implemented/i.test(html)) {
  add(warnings, 'placeholder-content', '发现疑似 TODO 或未实现占位内容，请确认没有空壳功能。')
}
if (!/chapter|章节|tour|导览/i.test(html)) add(warnings, 'chapter-flow', '未发现章节或导览相关标记；如果项目不需要章节，请人工确认叙事结构。')
if (!/addEventListener|onclick|onpointer|onchange|oninput/i.test(html)) add(warnings, 'interaction-hooks', '未发现常见事件绑定标记；请确认控件是否有真实交互。')
if (!/resize|ResizeObserver|setSize|canvas\.width|drawingBuffer/i.test(html)) add(warnings, 'resize-handling', '未发现常见画布尺寸更新标记；请人工确认窗口缩放后渲染尺寸正确。')

if (strict) {
  for (const w of [...warnings]) {
    if (['chapter-flow', 'interaction-hooks', 'resize-handling', 'external-dependencies'].includes(w.code)) {
      add(errors, `strict-${w.code}`, w.message)
    }
  }
}

const report = {
  file: htmlPath,
  bytes: Buffer.byteLength(html),
  summary: { errors: errors.length, warnings: warnings.length, canvases: canvasCount, buttons: buttonBlocks.length, inlineScripts, externalScripts },
  errors,
  warnings,
  info,
  limitation: '静态启发式检查；不执行页面，不验证 WebGL 是否真正渲染、不验证模型精度、视觉质量或按钮行为。必须继续做浏览器和 AGH 实机验收。'
}

if (jsonOutput) console.log(JSON.stringify(report, null, 2))
else {
  console.log(`[audit] ${htmlPath}`)
  console.log(`[audit] errors=${errors.length} warnings=${warnings.length} canvases=${canvasCount} buttons=${buttonBlocks.length} inlineScripts=${inlineScripts} externalScripts=${externalScripts}`)
  for (const e of errors) console.error(`ERROR ${e.code}: ${e.message}`)
  for (const w of warnings) console.warn(`WARN  ${w.code}: ${w.message}`)
  for (const i of info) console.log(`INFO  ${i.code}: ${i.message}`)
  console.log(`LIMIT: ${report.limitation}`)
}

process.exit(errors.length ? 1 : 0)
