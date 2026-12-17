#!/usr/bin/env node
/** Validate the compact design plan used by 3d-architecture-exhibit-builder. */
import { readFileSync } from 'node:fs'

const args = process.argv.slice(2)
const i = args.indexOf('--plan')
const file = i >= 0 ? args[i + 1] : null
if (!file) {
  console.error('Usage: node validate-exhibit-plan.mjs --plan <design-brief.json>')
  process.exit(2)
}

let plan
try { plan = JSON.parse(readFileSync(file, 'utf8')) } catch (err) {
  console.error(`[plan] Cannot read/parse JSON: ${err.message}`)
  process.exit(2)
}

const errors = []
const warnings = []
const req = (ok, msg) => { if (!ok) errors.push(msg) }
const arr = (v) => Array.isArray(v)
const nonEmpty = (v) => typeof v === 'string' && v.trim().length > 0

req(plan && typeof plan === 'object', '根节点必须是 JSON 对象。')
const project = plan.project || {}
req(nonEmpty(project.name), 'project.name 缺失。')
req(nonEmpty(project.building), 'project.building 缺失。')
req(nonEmpty(project.building_type), 'project.building_type 缺失；独立填写自由类型名称，不使用白名单。')
const filled = (v) => nonEmpty(v) && !/^(待填写|建筑类型|未分类|unknown|tbd|请选择|placeholder)(?:$|[：:\s])/i.test(v.trim())
if (nonEmpty(project.building_type)) req(filled(project.building_type), 'project.building_type 尚为占位内容。')
const analysis = plan.architecture_analysis || {}
for (const key of ['form','structure','signature_components','materials','space','context']) req(filled(analysis[key]), `architecture_analysis.${key} 缺失；不确定时说明不确定内容及依据。`)
req(arr(analysis.feature_decisions) && analysis.feature_decisions.length >= 3, 'architecture_analysis.feature_decisions 至少记录三个辨识特征与实际决定。')
if (arr(analysis.feature_decisions)) {
  const features = new Set()
  analysis.feature_decisions.forEach((item, i) => {
    req(filled(item?.feature) && filled(item?.decision), `architecture_analysis.feature_decisions[${i}] 缺少实际 feature 或 decision。`)
    if (filled(item?.feature)) features.add(item.feature.trim())
  })
  req(features.size >= 3, '辨识特征不可重复凑数。')
}

req(['html', 'html+agh'].includes(project.delivery), 'project.delivery 必须是 html 或 html+agh。')

const migration = plan.migration_plan || {}
if (project.delivery === 'html+agh') {
  req(['provisional','checked','blocked'].includes(migration.status), '插件目标必须填写 migration_plan.status（provisional/checked/blocked），不可未检查。')
  for (const key of ['renderer_runtime','asset_delivery','host_constraints','fallback']) req(filled(migration[key]), `migration_plan.${key} 缺失。`)
  req(typeof migration.resource_manifest_required === 'boolean', 'migration_plan.resource_manifest_required 必须为布尔值。')
  if (migration.status === 'blocked') warnings.push('AGH 前置兼容存在阻塞：先处理，不能直接打包或安装。')
  if (migration.status === 'provisional') warnings.push('AGH 前置兼容仍有待核实项，不代表已通过宿主验证。')
}
const truth = plan.truth_policy || {}
for (const key of ['verified', 'reconstructed', 'illustrative', 'planned']) req(arr(truth[key]), `truth_policy.${key} 必须是数组。`)
if (arr(truth.verified) && arr(truth.reconstructed) && arr(truth.illustrative) &&
    !truth.verified.length && !truth.reconstructed.length && !truth.illustrative.length) {
  warnings.push('尚未记录任何事实或复原边界；历史建筑项目应补充可信度说明。')
}

const model = plan.model || {}
req(arr(model.hero_components) && model.hero_components.length > 0, 'model.hero_components 至少需要一个主体构件。')
req(arr(model.detail_focus) && model.detail_focus.length >= 2 && model.detail_focus.length <= 4, 'model.detail_focus 应选择 2–4 个重点细节。')
req(arr(model.interactive_parts), 'model.interactive_parts 必须是数组。')
req(arr(model.simplified_areas), 'model.simplified_areas 必须是数组。')
req(['threejs', 'webgl2', 'existing', 'other'].includes(model.renderer), 'model.renderer 必须是 threejs/webgl2/existing/other。')
req(['existing_asset', 'procedural', 'hybrid'].includes(model.strategy), 'model.strategy 必须是 existing_asset/procedural/hybrid。')
req(nonEmpty(model.asset_plan), 'model.asset_plan 缺失：说明现成模型资源的查找、使用或不使用原因。')
req(nonEmpty(model.geometry_plan), 'model.geometry_plan 缺失：说明主体和重点构件的实际建模方式。')
const budget = model.quality_budget || {}
for (const key of ['hero', 'detail', 'environment']) req(['high', 'medium', 'low'].includes(budget[key]), `model.quality_budget.${key} 必须是 high/medium/low。`)
if (budget.hero !== 'high') errors.push('主体模型精度必须为 high。')
if (budget.detail !== 'high') errors.push('重点构件精度必须为 high。')

const scene = plan.scene || {}
req(nonEmpty(scene.visual_direction), 'scene.visual_direction 缺失。')
for (const key of ['palette', 'materials', 'lighting_scenes', 'signature_features', 'differentiators', 'avoid_patterns']) req(arr(scene[key]), `scene.${key} 必须是数组。`)
for (const key of ['exhibit_narrative', 'layout_concept', 'navigation_pattern', 'graphic_language', 'material_strategy', 'lighting_strategy']) req(nonEmpty(scene[key]), `scene.${key} 缺失。`)
if (arr(scene.signature_features) && scene.signature_features.length < 3) errors.push('scene.signature_features 至少需要 3 个建筑辨识特征。')
if (arr(scene.differentiators) && scene.differentiators.length < 3) errors.push('scene.differentiators 至少需要 3 项有意义的设计差异，不能只写更换配色。')
if (arr(scene.differentiators) && scene.differentiators.length >= 3) {
  const paletteOnly = scene.differentiators.every((item) => typeof item === 'string' && /配色|主题色|颜色|换色/.test(item) && !/布局|构图|导航|信息|字体|图形|场景|氛围|交互|镜头|材质|结构/.test(item))
  if (paletteOnly) errors.push('scene.differentiators 不能全部只是更换颜色。')
}
if (arr(scene.avoid_patterns) && !scene.avoid_patterns.length) warnings.push('scene.avoid_patterns 为空；请确认本项目没有需要避开的通用设计套路。')

const chapters = plan.chapters
req(arr(chapters), 'chapters 必须是数组。')
if (arr(chapters)) {
  if (chapters.length < 3 || chapters.length > 10) warnings.push(`当前章节数为 ${chapters.length}；按建筑内容决定数量，不要为凑数扩展。`)
  const chapterIds = new Set()
  chapters.forEach((chapter, index) => {
    const prefix = `chapters[${index}]`
    for (const key of ['id', 'title', 'goal', 'camera_target', 'model_state', 'interaction', 'start_pose', 'end_pose', 'camera_motion', 'focus_object', 'hold_reason', 'transition']) {
      req(nonEmpty(chapter?.[key]), `${prefix}.${key} 缺失。`)
    }
    if (nonEmpty(chapter?.id)) {
      if (chapterIds.has(chapter.id)) errors.push(`${prefix}.id 重复：${chapter.id}`)
      chapterIds.add(chapter.id)
    }
  })
}

const tour = plan.tour || {}
req(typeof tour.enabled === 'boolean', 'tour.enabled 必须是布尔值。')
for (const key of ['narrative', 'timing_policy', 'camera_language', 'manual_takeover', 'resume_policy']) req(nonEmpty(tour[key]), `tour.${key} 缺失。`)
if (tour.enabled && arr(chapters) && chapters.length < 3) warnings.push('自动导览章节偏少，请确认内容足以形成完整参观过程。')

const quality = plan.quality || {}
req(['exhibition', 'demo', 'prototype'].includes(quality.target_level), 'quality.target_level 必须是 exhibition/demo/prototype。')
req(arr(quality.must_pass) && quality.must_pass.length >= 6, 'quality.must_pass 至少列出六项质量门槛。')
const requiredViews = ['overall', 'representative_elevation', 'hero_detail', 'materials_lighting', 'key_interaction', 'guided_tour']
req(arr(quality.visual_review_views), 'quality.visual_review_views 必须是数组。')
if (arr(quality.visual_review_views)) {
  const missing = requiredViews.filter((view) => !quality.visual_review_views.includes(view))
  if (missing.length) errors.push(`quality.visual_review_views 缺少必要视角：${missing.join(', ')}`)
}

const interactions = plan.interactions || {}
req(arr(interactions.basic), 'interactions.basic 必须是数组。')
req(arr(interactions.special), 'interactions.special 必须是数组。')
if (arr(interactions.basic) && !interactions.basic.length && arr(interactions.special) && !interactions.special.length) warnings.push('未配置基础或专属交互；请确认用户确实只需要静态展示。')

const performance = plan.performance || {}
req(arr(performance.quality_modes), 'performance.quality_modes 必须是数组。')
if (performance.pixel_ratio_cap !== undefined && !(Number(performance.pixel_ratio_cap) > 0 && Number(performance.pixel_ratio_cap) <= 3)) errors.push('performance.pixel_ratio_cap 应在 0 到 3 之间。')

req(arr(plan.sources), 'sources 必须是数组；无网络或无外部资料时可以为空数组。')
if (arr(plan.sources)) plan.sources.forEach((source, index) => {
  if (!nonEmpty(source?.title)) errors.push(`sources[${index}].title 缺失。`)
  if (!nonEmpty(source?.supports)) errors.push(`sources[${index}].supports 缺失。`)
})

console.log(`[plan] ${file}`)
for (const e of errors) console.error(`ERROR: ${e}`)
for (const w of warnings) console.warn(`WARN: ${w}`)
if (!errors.length) console.log('[plan] 结构检查通过；建筑事实、模型策略和视觉质量仍需实际验证。')
process.exit(errors.length ? 1 : 0)
