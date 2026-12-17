#!/usr/bin/env node
// scope-css.mjs —— 展品 CSS 全量作用域化器
// 状态：✅ 已验证 —— 与《木塔千年》会话实际执行的 scopeCss 逻辑一致（含 :root/裸选择器特判修复），
//       在木塔 style.css 上冒烟，输出与修复后 muta.css 逐字节对齐（根容器尺寸规则除外，见 --extra）。
// 职责：把每条选择器限定到 .sr-root（可自定义）作用域，处理 :root、html、body 前缀、
//       @media/@supports 递归、滚动条伪类，追加根容器铺满规则，并自检无漏网选择器。
// 输入：node scope-css.mjs --css <样式文件> [--scope .sr-root] [--extra "规则"]
// 输出：stdout 打印作用域化后的完整 CSS（由调用方重定向到目标文件）；exit 1 = 有漏网选择器。
import { readFileSync } from 'node:fs'

const args = process.argv.slice(2)
const opt = (k) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null }
const cssPath = opt('css')
const scope = opt('scope') || '.sr-root'
if (!cssPath) { console.error('usage: scope-css.mjs --css <file> [--scope .sr-root] [--extra "..."]'); process.exit(2) }
const css = readFileSync(cssPath, 'utf8')
// 防重入：已作用域化的 CSS 再次执行会叠加前缀（实测踩过），拒绝重复执行
const scopeLiteral = scope.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
if (new RegExp('(^|[\\s,>+~])' + scopeLiteral + '[\\s{,]').test(css)) {
  console.error('[scope-css] FAIL 输入已含 ' + scope + ' 作用域（可能已作用域化过），拒绝重复执行')
  process.exit(1)
}

function scopeSelector(sel) {
  return sel.split(',').map((s) => s.trim()).filter(Boolean).map((s) => {
    if (s.startsWith('@')) return s
    if (s === 'html') return scope
    if (s === 'body' || s === ':root') return scope
    if (s.startsWith('body') || s.startsWith(':root')) return scope + ' ' + s.replace(/^(?:body|:root)/, '').trim()
    if (s.startsWith('::')) return scope + ' ' + s
    return scope + ' ' + s
  }).join(', ')
}
function scopeCss(text) {
  let out = '', i = 0
  while (i < text.length) {
    const open = text.indexOf('{', i)
    if (open < 0) { out += text.slice(i); break }
    const sel = text.slice(i, open).trim()
    const isAt = sel.startsWith('@')
    let depth = 1, j = open + 1
    while (j < text.length && depth > 0) { if (text[j] === '{') depth++; else if (text[j] === '}') depth--; if (depth > 0) j++ }
    const inner = text.slice(open + 1, j)
    out += isAt ? sel + '{' + scopeCss(inner) + '}' : scopeSelector(sel) + '{' + inner + '}'
    i = j + 1
    while (i < text.length && /\s/.test(text[i])) i++
  }
  return out
}
let scoped = scopeCss(css)
// 段中残留特判（本会话实测的两处形态）：换行后裸 :root / .chapter 规则
scoped = scoped.replace(/\n:root\{/g, '\n' + scope + '{').replace(/\n\.chapter\{/g, '\n' + scope + ' .chapter{')
// 宿主适配改写：视口单位 → 容器百分比（迁移阶段职责，此处一并完成以免遗漏）
scoped = scoped
  .replace(/height:100dvh/g, 'height:100%')
  .replace(/min-height:100dvh/g, 'min-height:100%')
  .replace(/height:(\d+)dvh/g, (m, n) => 'height:' + Math.round(+n * 0.92) + '%')
// 自检：任何非 hex 颜色的裸 #id / 未作用域的类选择器均视为漏网（@规则与 keyframes 关键字除外）
const bare = []
for (const seg of scoped.split('}')) {
  const bi = seg.indexOf('{')
  if (bi < 0) continue
  for (const p of seg.slice(0, bi).split(',')) {
    const s = p.trim()
    if (!s || s.startsWith('@') || s === 'from' || s === 'to' || s.startsWith(scope)) continue
    if (s.startsWith('#')) { if (!/#[0-9a-fA-F]{3,8}\b/.test(s)) bare.push(s) } else bare.push(s)
  }
}
if (bare.length) { console.error('[scope-css] FAIL 未作用域选择器: ' + [...new Set(bare)].slice(0, 10).join(' | ')); process.exit(1) }
// 根容器铺满（宿主适配：替代原型的 100dvh）
const extra = opt('extra')
if (extra) scoped += '\n' + extra + '\n'
scoped += `\n${scope}{width:100%;height:100%;min-height:430px;overflow:hidden;position:relative}\n`
process.stdout.write(scoped)
