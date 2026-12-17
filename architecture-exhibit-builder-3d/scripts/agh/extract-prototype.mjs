#!/usr/bin/env node
// extract-prototype.mjs —— 单文件 HTML 展品原型四段拆分器
// 状态：✅ 已验证 —— 逻辑与《木塔千年》会话实际执行的解析一致，并在 muta-v0.5.html 上
//       冒烟对照（style/body/app 锚点定位成功、importmap 依赖解码字节级一致）。
// 职责：提取 <style>、<body> 静态结构、<script type="module"> 应用脚本，
//       并把 importmap data-URI 依赖解码为 assets/<name>.js，输出提取报告。
// 输入：node extract-prototype.mjs --html <原型.html> --out <输出目录>
// 输出：style.css / body.html / app.js / assets/*.js / extract-report.json
// 适用条件：单 <style>、单 <script type="module">、body 内无内联脚本；变体直接拒绝并提示交模型处理。
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { join } from 'node:path'

const args = process.argv.slice(2)
const opt = (k) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null }
const htmlPath = opt('html'), outDir = opt('out')
if (!htmlPath || !outDir) { console.error('usage: extract-prototype.mjs --html <path> --out <dir>'); process.exit(2) }

const fail = (msg) => { console.error('[extract] FAIL: ' + msg); process.exit(1) }
const src = readFileSync(htmlPath, 'utf8')

// 1) <style> … </style>（第一段；多段视为结构变体，拒绝继续以免静默丢样式）
const s0 = src.indexOf('<style>')
const s1 = src.indexOf('</style>', s0)
if (s0 < 0 || s1 < 0) fail('未找到 <style> 块')
if (src.indexOf('<style>', s1) >= 0) fail('存在多个 <style> 块（未支持的结构变体），请模型人工拆分')
const css = src.slice(s0 + 7, s1)

// 2) <body> … <script type="module">（静态结构段）
const b0 = src.indexOf('<body>')
const m0 = src.indexOf('<script type="module">', b0)
if (b0 < 0 || m0 < 0) fail('未找到 <body> 或 <script type="module"> 边界')
const body = src.slice(b0 + 6, m0)
if (/<script[\s>]/i.test(body)) fail('body 内含内联脚本（宿主 CSP 禁止且未支持该变体），请先并入 module 脚本')

// 3) 应用脚本：module 起点到末尾 </script> 或文件尾
let app = src.slice(m0 + '<script type="module">'.length)
const e0 = app.lastIndexOf('</script>')
if (e0 >= 0) app = app.slice(0, e0)

// 4) importmap data-URI 依赖（全文扫描，解码为独立 ESM 资产）
const deps = {}
for (const m of src.matchAll(/["']([A-Za-z0-9_.$-]+)["']\s*:\s*["']data:text\/javascript;base64,([A-Za-z0-9+/=]+)["']/g)) {
  deps[m[1]] = Buffer.from(m[2], 'base64').toString('utf8')
}

mkdirSync(join(outDir, 'assets'), { recursive: true })
writeFileSync(join(outDir, 'style.css'), css)
writeFileSync(join(outDir, 'body.html'), body)
writeFileSync(join(outDir, 'app.js'), app)
for (const [name, code] of Object.entries(deps)) writeFileSync(join(outDir, 'assets', name + '.js'), code)
const report = {
  source: htmlPath, styleBytes: Buffer.byteLength(css), bodyBytes: Buffer.byteLength(body),
  appBytes: Buffer.byteLength(app),
  inlineDeps: Object.fromEntries(Object.entries(deps).map(([k, v]) => [k, Buffer.byteLength(v)])),
  warnings: Object.keys(deps).length === 0 ? ['未发现 importmap data-URI 依赖：若原型依赖外部库，需模型决定内置或运行时加载'] : [],
}
writeFileSync(join(outDir, 'extract-report.json'), JSON.stringify(report, null, 2))
console.log('[extract] OK', JSON.stringify(report))
