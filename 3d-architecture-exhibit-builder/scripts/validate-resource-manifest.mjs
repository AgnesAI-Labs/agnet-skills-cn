#!/usr/bin/env node
/** Checks enumerated local resources and source/target consistency. Not a dependency crawler or host test. */
import { createHash } from 'node:crypto'
import { readFileSync, realpathSync, statSync, createReadStream } from 'node:fs'
import { resolve, relative, isAbsolute, sep } from 'node:path'

const option = (key) => { const i = process.argv.indexOf('--' + key); return i < 0 ? undefined : process.argv[i + 1] }
const manifest = option('manifest'), sourceArg = option('source-root'), pluginArg = option('plugin-root')
if (!manifest || !sourceArg) {
  console.error('Usage: node validate-resource-manifest.mjs --manifest <json> --source-root <html-dir> [--plugin-root <plugin-dir>]')
  process.exit(2)
}
let plan, sourceRoot, pluginRoot
try {
  plan = JSON.parse(readFileSync(manifest, 'utf8'))
  sourceRoot = realpathSync(sourceArg)
  pluginRoot = pluginArg ? realpathSync(pluginArg) : null
  for (const root of [sourceRoot, pluginRoot].filter(Boolean)) if (!statSync(root).isDirectory()) throw Error('root is not a directory: ' + root)
} catch (e) { console.error('ERROR: ' + e.message); process.exit(2) }
const errors = [], warnings = [], ids = new Set(), destinations = new Map()
const filled = v => typeof v === 'string' && v.trim().length > 0
const isInside = (root, file) => { const rel = relative(root,file); return rel !== '' && rel !== '..' && !rel.startsWith('..' + sep) && !isAbsolute(rel) }
function local(root, value, label) {
  if (!filled(value) || isAbsolute(value) || /^[a-zA-Z]:/.test(value) || value.includes('\\') || value.split('/').includes('..') || value.includes('\0')) {
    errors.push(label + ': expected safe relative file path'); return null
  }
  try {
    const path = resolve(root, value)
    if (!isInside(root,path)) throw Error('path outside root')
    const real = realpathSync(path)
    if (!isInside(root,real)) throw Error('symlink escapes root')
    if (!statSync(real).isFile()) throw Error('not a file')
    return real
  } catch (e) { errors.push(label + ': ' + e.message); return null }
}
const digest = async file => {
  const h = createHash('sha256')
  for await (const bytes of createReadStream(file)) h.update(bytes)
  return h.digest('hex')
}
function remote(value) {
  try { const u = new URL(value); return ['https:','http:'].includes(u.protocol) && !u.username && !u.password } catch { return false }
}
if (plan?.schema_version !== '1.0' || !filled(plan?.project)) errors.push('schema_version=1.0 and project are required')
if (!Array.isArray(plan?.resources) || !plan.resources.length) errors.push('resources must list at least one real resource; skip manifest for applicable simple projects')
for (const [i, r] of (Array.isArray(plan?.resources) ? plan.resources : []).entries()) {
  const label = 'resources[' + i + ']'
  if (!r || typeof r !== 'object') { errors.push(label + ': expected object'); continue }
  for (const k of ['id','kind','origin','license']) if (!filled(r[k])) errors.push(label + '.' + k + ' missing')
  if (ids.has(r.id)) errors.push(label + ': duplicate id ' + r.id)
  ids.add(r.id)
  if (typeof r.critical !== 'boolean') errors.push(label + '.critical must be boolean')
  if (!['local','embedded','remote'].includes(r.source_kind)) errors.push(label + ': invalid source_kind')
  if (!['pending','copy','adapt','embedded','remote','omit'].includes(r.disposition)) errors.push(label + ': invalid disposition')
  let source
  if (r.source_kind === 'local' || r.source_kind === 'embedded') source = local(sourceRoot,r.source,label + '.source')
  if (r.source_kind === 'embedded' && !filled(r.notes)) errors.push(label + ': embedded source needs locator in notes')
  if (r.source_kind === 'remote') {
    if (!remote(r.source)) errors.push(label + ': expected public HTTP(S) URL')
    warnings.push(label + ': remote reachability, permission and license must be independently verified')
  }
  if (/^(unknown|待核实|未知|不明|待确认)(?:$|[:：\s])/i.test(r.license || '')) {
    warnings.push(label + ': license unresolved')
    if (pluginRoot && r.disposition !== 'omit') errors.push(label + ': resolve license before distribution')
  }
  if (r.disposition === 'omit' && (r.critical || !filled(r.notes))) errors.push(label + ': cannot omit critical asset or omit without justification')
  if (r.disposition === 'adapt' && !filled(r.notes)) errors.push(label + ': adaptation requires reason and visual/interaction recheck')
  if (!pluginRoot) continue
  if (r.disposition === 'pending') { errors.push(label + ': target disposition pending'); continue }
  if (r.disposition === 'omit') continue
  if (r.disposition === 'remote') {
    if (!remote(r.target) || !filled(r.notes)) errors.push(label + ': remote target URL and host verification notes required')
    warnings.push(label + ': remote host success is not tested by this script')
    continue
  }
  const target = local(pluginRoot,r.target,label + '.target')
  if (target && r.disposition !== 'embedded') {
    if (destinations.has(target)) errors.push(label + ': duplicate standalone target ' + r.target)
    destinations.set(target,r.id)
  }
  if (r.disposition === 'copy') {
    if (r.source_kind !== 'local') errors.push(label + ': copy requires local standalone source; use adapt for extraction/localization')
    else if (source && target && await digest(source) !== await digest(target)) errors.push(label + ': copied target SHA-256 differs')
  }
  if (r.disposition === 'embedded' && !filled(r.notes)) errors.push(label + ': embedded target needs locator and verification notes')
}
console.log('[resources] ' + (pluginRoot ? 'source + plugin' : 'source') + ' / ' + (plan?.resources?.length ?? 0) + ' declared entries')
for (const w of warnings) console.warn('WARN: ' + w)
for (const e of errors) console.error('ERROR: ' + e)
console.log('[resources] Static enumeration only; actual dependency closure, licensing, rendering, host and interaction require independent verification.')
process.exit(errors.length ? 1 : 0)
