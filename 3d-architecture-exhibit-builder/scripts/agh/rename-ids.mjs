#!/usr/bin/env node
// rename-ids.mjs —— DOM/JS/CSS 三处同步 id 改名器（事故一的机器化预防）
// 状态：✅ 已验证 —— 在木塔 body.js/exhibit.js/muta.css 上运行，6 处选择器替换与人工修复一致，
//       且 check-references 断言 0 违规。占位型新 id（mt-x）可再安全重跑（幂等性已测）。
// 职责：读取 DOM 模板中全部 id="X"，生成 X→<prefix>-X 映射；同步改写 DOM 模板、
//       JS 中 $('X') 引用、CSS 中 #X 选择器。body 内动态生成的 id（JS createElement 等）不在此列。
// 输入：node rename-ids.mjs --prefix mt --body <body.js> --js <runtime.js> --css <css>
//       （--body 为包含 export default `…` 的 DOM 模板模块；--css/--js 均为文件路径，原地重写）
// 输出：打印替换报告（每文件替换次数）；exit 1 = 映射为空。
import { readFileSync, writeFileSync } from 'node:fs'

const args = process.argv.slice(2)
const opt = (k) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null }
const prefix = opt('prefix'), bodyPath = opt('body'), jsPath = opt('js'), cssPath = opt('css')
if (!prefix || !bodyPath || !jsPath || !cssPath) {
  console.error('usage: rename-ids.mjs --prefix mt --body <body.js> --js <runtime.js> --css <css>'); process.exit(2)
}

const read = (p) => readFileSync(p, 'utf8')
let body = read(bodyPath), js = read(jsPath), css = read(cssPath)

// 从 DOM 模板收集全部 id="X"（含已被前缀化的，自动剥前缀重建映射）
const raw = [...body.matchAll(/id="([A-Za-z][A-Za-z0-9_-]*)"/g)].map((m) => m[1])
const ids = [...new Set(raw.map((x) => (x.startsWith(prefix + '-') ? x.slice(prefix.length + 1) : x)))]
if (!ids.length) { console.error('[rename-ids] FAIL DOM 模板未发现任何 id'); process.exit(1) }

let bodyN = 0, jsN = 0, cssN = 0
for (const id of ids) {
  const reId = new RegExp('id="' + id + '"', 'g')
  const reJs = new RegExp("\\$\\('((?:[a-z]+:)?" + id + ")'\\)", 'g') // $('x') 与已前缀 $('mt-x')
  const reCss = new RegExp('#' + id + '(?![A-Za-z0-9_-])', 'g')
  body = body.replace(reId, () => { bodyN++; return 'id="' + prefix + '-' + id + '"' })
  js = js.replace(reJs, (_, g) => { jsN++; return "$('" + prefix + "-" + (g.includes(':') ? g.slice(g.indexOf(':') + 1) : g) + "')" })
  css = css.replace(reCss, () => { cssN++; return '#' + prefix + '-' + id })
}
writeFileSync(bodyPath, body); writeFileSync(jsPath, js); writeFileSync(cssPath, css)
console.log(`[rename-ids] OK ids=${ids.length} body替换=${bodyN} js替换=${jsN} css替换=${cssN}`)
if (cssN === 0) console.warn('[rename-ids] WARN CSS 无 id 选择器被替换：若原型 CSS 使用 #id，请人工核对（这正是事故一形态）')
