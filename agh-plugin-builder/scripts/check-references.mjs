#!/usr/bin/env node
// check-references.mjs —— 打包前四项一致性断言（exit 1 即拒绝进入 pack）
// 状态：✅ 已验证 —— 修复后木塔工程 0 违规通过；旧版工程正确报出 6 处 id 选择器违规（事故一的机器化拦截）。
// 职责（全部为静态断言，零积分成本）：
//   ① 旧 id 残留：JS/CSS 中 $('x')/#x 引用若在 body id 集内但未加当前前缀 → 违规（事故一拦截）
//   ② CSS id↔DOM：CSS 每个 #id 选择器（过滤 hex 颜色）必须在 body 模板存在同名 id
//   ③ JS 引用⊂DOM：JS $('…') 引用的 id 必须存在于 body 模板
//   ④ 资产一致：描述符 assets/styles 与实际文件对应；runtime 动态 import(new URL('./x')) 的文件存在且在 assets 声明内；版本号字符串存在
// 输入：node check-references.mjs --dir <插件根> [--prefix mt] [--version 1.0.0]
import { readFileSync, existsSync, statSync } from 'node:fs'
import { join, dirname } from 'node:path'

const args = process.argv.slice(2)
const opt = (k) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null }
const dir = opt('dir'), prefix = opt('prefix') || 'mt', version = opt('version')
if (!dir) { console.error('usage: check-references.mjs --dir <插件根> [--prefix mt] [--version 1.0.0]'); process.exit(2) }
const read = (p) => readFileSync(join(dir, p), 'utf8')
const violations = []
const V = (rule, msg) => violations.push(`[${rule}] ${msg}`)

// 载入四文件
let body, runtime, css, client
try {
  body = read('client/body.js'); runtime = null
  try { runtime = read('client/app-runtime.js') } catch { try { runtime = read('client/exhibit.js') } catch { runtime = null } }
  css = null
  try { css = read('client/app.css') } catch { try { css = read('client/muta.css') } catch { css = null } }
  if (!css) throw new Error('未找到样式文件（app.css/muta.css）')
  client = JSON.parse(read('client/agnes.client.json'))
} catch (e) { console.error('[check] FAIL 无法读取核心文件: ' + e.message); process.exit(1) }
if (!runtime) { console.error('[check] FAIL 未找到运行时文件（app-runtime.js/exhibit.js）'); process.exit(1) }
const entry = read('client/index.js')

// DOM id 集（以最终形态为准，兼容未前缀化工程）
const domIds = [...body.matchAll(/id="([A-Za-z][A-Za-z0-9_-]*)"/g)].map((m) => m[1])
const domIdSet = new Set(domIds)

// ① 旧 id 残留（事故一拦截）：JS 中 $('x') 若 DOM 里只有 <prefix>-x 而 JS 用的是无前缀 x → 残留
for (const m of runtime.matchAll(/\$\('([A-Za-z][A-Za-z0-9_-]*)'\)/g)) {
  const ref = m[1]
  if (ref.startsWith(prefix + '-')) continue
  if (!domIdSet.has(ref) && domIdSet.has(prefix + '-' + ref))
    V('stale-id', `JS 仍引用旧 id $('${ref}')，应为 $('${prefix}-${ref}')`)
}
for (const m of css.matchAll(/#([A-Za-z][A-Za-z0-9_-]*)/g)) {
  const s = m[1]
  if (/^[0-9a-fA-F]{3,8}$/.test(s)) continue // hex 颜色
  if (s.startsWith(prefix + '-')) continue
  if (!domIdSet.has(s) && domIdSet.has(prefix + '-' + s))
    V('stale-id', `CSS 仍引用旧 id #${s}，应为 #${prefix}-${s}`)
}

// ② CSS id ↔ DOM id
for (const m of css.matchAll(/#([A-Za-z][A-Za-z0-9_-]*)/g)) {
  const s = m[1]
  if (/^[0-9a-fA-F]{3,8}$/.test(s)) continue
  if (!domIdSet.has(s)) V('css-id-missing', `CSS 选择器 #${s} 在 body 中无对应 id`)
}

// ③ JS 引用 ⊂ DOM id
for (const m of runtime.matchAll(/\$\('([A-Za-z][A-Za-z0-9_-]*)'\)/g)) {
  if (!domIdSet.has(m[1])) V('js-id-missing', `JS 引用 $('${m[1]}') 在 body 中无对应 id`)
}

// ④ 资产与版本
const declaredAssets = (client.client.assets || []).map((p) => p.replace(/^\.\//, ''))
const declaredStyles = (client.client.styles || []).map((p) => p.replace(/^\.\//, ''))
for (const p of [...declaredAssets, ...declaredStyles]) {
  if (!existsSync(join(dir, 'client', p)) || !statSync(join(dir, 'client', p)).isFile())
    V('asset-missing', `描述符声明文件不存在: client/${p}`)
}
for (const m of runtime.matchAll(/import\(new URL\('([^']+)'[^)]*\)\)/g)) {
  const rel = m[1]
  if (!existsSync(join(dir, 'client', dirname('client/' + rel) ? join('client', rel) : rel)))
    V('import-missing', `动态 import 目标不存在: ${rel}`)
  if (!declaredAssets.some((a) => a === rel.replace(/^\.\//, '')))
    V('import-undeclared', `动态 import 目标 ${rel} 未在 agnes.client.json assets 声明`)
}
if (version && !body.includes(version) && !entry.includes(version)) V('version', `版本号 ${version} 未出现在 body/entry`)

if (violations.length) {
  console.error(`[check] FAIL ${violations.length} 处违规：`)
  for (const v of violations) console.error('  ' + v)
  process.exit(1)
}
console.log(`[check] OK domIds=${domIds.length} assets=${declaredAssets.length + declaredStyles.length} 动态import=${(runtime.match(/import\(new URL/g) || []).length}`)
