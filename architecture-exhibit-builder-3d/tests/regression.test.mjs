import test from 'node:test'
import assert from 'node:assert/strict'
import { mkdtempSync, mkdirSync, readFileSync, writeFileSync, rmSync, symlinkSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { spawnSync } from 'node:child_process'
const root = fileURLToPath(new URL('../', import.meta.url))
const cli = (script,...args) => spawnSync(process.execPath,[resolve(root,'scripts',script),...args],{encoding:'utf8'})
const assertExit = (v, code) => assert.equal(v.status,code,v.stdout+'\n'+v.stderr)
const fixture = (t) => {const path=mkdtempSync(join(tmpdir(),'exhibit-regression-'));t.after(()=>rmSync(path,{recursive:true,force:true}));return path}
const json = (x) => JSON.parse(readFileSync(resolve(root,x),'utf8'))
const save = (file,x) => {writeFileSync(file,JSON.stringify(x));return file}
test('plan accepts arbitrary independently described type, not a whitelist',t=>{
  const dir=fixture(t), p=json('assets/templates/baoen-plan.example.json')
  // Deliberately synthetic input, not factual architectural research or a generated scene.
  p.project.building='Synthetic regression object'
  p.project.building_type='岩体镂刻与轻质索网复合体系-自定义'
  p.architecture_analysis={form:'自由曲面连续过渡',structure:'岩体与索网相互独立',signature_components:'三个不同构件',materials:'石与金属的表面差异',space:'内外空间分区',context:'与地形关系',feature_decisions:[{feature:'岩体',decision:'不规则曲面网格'},{feature:'索网',decision:'沿曲线生成索段'},{feature:'地形',decision:'按尺度关系组织镜头'}]}
  const f=save(join(dir,'brief.json'),p)
  assertExit(cli('validate-exhibit-plan.mjs','--plan',f),0)
  p.project.building_type=''
  save(f,p); assertExit(cli('validate-exhibit-plan.mjs','--plan',f),1)
  p.project.building_type='未知新类型'
  p.architecture_analysis.feature_decisions[1].feature='岩体'
  save(f,p); assertExit(cli('validate-exhibit-plan.mjs','--plan',f),1)
  p.architecture_analysis.feature_decisions[1].feature='索网'
  delete p.migration_plan.fallback
  save(f,p); assertExit(cli('validate-exhibit-plan.mjs','--plan',f),1)
  p.project.delivery='html'; delete p.migration_plan
  save(f,p); assertExit(cli('validate-exhibit-plan.mjs','--plan',f),0)
})
test('example plan passes; blank universal template is not an actual completed plan',()=>{
  assertExit(cli('validate-exhibit-plan.mjs','--plan',resolve(root,'assets/templates/baoen-plan.example.json')),0)
  assertExit(cli('validate-exhibit-plan.mjs','--plan',resolve(root,'assets/templates/exhibit-plan.template.json')),1)
})
test('multi-resource source and plugin path/hash checks',t=>{
  const dir=fixture(t), html=join(dir,'html'), plugin=join(dir,'plugin')
  mkdirSync(join(html,'assets'),{recursive:true});mkdirSync(join(plugin,'client','assets'),{recursive:true})
  const files=['arbitrary.glb','surface.png','decoder.wasm','viewer.mjs']
  for(const name of files){writeFileSync(join(html,'assets',name),'synthetic:'+name);writeFileSync(join(plugin,'client','assets',name),'synthetic:'+name)}
  const manifest={schema_version:'1.0',project:'Synthetic multi-resource test',resources:files.map(name=>({id:name,kind:name.split('.').pop(),source_kind:'local',source:'assets/'+name,origin:'synthetic test bytes',license:'test fixture',critical:true,disposition:'copy',target:'client/assets/'+name,notes:''}))}
  const file=save(join(dir,'manifest.json'),manifest)
  const src=()=>cli('validate-resource-manifest.mjs','--manifest',file,'--source-root',html)
  const pack=()=>cli('validate-resource-manifest.mjs','--manifest',file,'--source-root',html,'--plugin-root',plugin)
  assertExit(src(),0);assertExit(pack(),0)
  rmSync(join(plugin,'client','assets','surface.png'));assertExit(pack(),1)
  writeFileSync(join(plugin,'client','assets','surface.png'),'different'); assertExit(pack(),1)
  writeFileSync(join(plugin,'client','assets','surface.png'),'synthetic:surface.png')
  manifest.resources[0].source='../outside.glb';save(file,manifest);assertExit(src(),1)
  manifest.resources[0].source='assets/arbitrary.glb';manifest.resources[0].disposition='omit';save(file,manifest);assertExit(pack(),1)
  manifest.resources[0].disposition='copy';manifest.resources[0].license='unknown';save(file,manifest);assertExit(pack(),1)
  manifest.resources[0].license='test fixture';manifest.resources[0].target='client/assets/external.glb'
  writeFileSync(join(dir,'external.glb'),'synthetic:arbitrary.glb');symlinkSync(join(dir,'external.glb'),join(plugin,'client','assets','external.glb'));save(file,manifest);assertExit(pack(),1)
  manifest.resources[0].target='client/assets/arbitrary.glb';manifest.resources[0].disposition='pending';save(file,manifest);assertExit(src(),0);assertExit(pack(),1)
})
test('preview authorization gate and unchanged workflow modes',t=>{
  const dir=fixture(t),s=json('assets/templates/workflow-state.template.json'),f=join(dir,'state.json')
  const run=()=>cli('validate-workflow-state.mjs','--state',save(f,s))
  assertExit(run(),0)
  s.mode='preview_then_plugin';s.phase='awaiting_html_review';s.plugin_authorized=false;s.next_allowed_action='wait_for_user_review';assertExit(run(),0)
  s.agh.status='building';assertExit(run(),1)
  s.agh.status='not_started';s.plugin_authorized=true;assertExit(run(),1)
  s.mode='html_only';s.plugin_authorized=false;assertExit(run(),0)
  s.mode='prompt_only';assertExit(run(),0)
  s.mode='direct_migration';s.plugin_authorized=true;assertExit(run(),0)
})
test('visual report fails when reviewed shot fails despite green criteria',t=>{
  const dir=fixture(t),r=json('assets/templates/visual-review.template.json'),f=join(dir,'visual.json')
  const views=['overall','representative_elevation','hero_detail','materials_lighting','key_interaction','guided_tour']
  r.project='Synthetic evidence only';r.review_mode='human';r.conclusion='exhibition_ready';r.blockers=[]
  r.criteria=Object.fromEntries(['hero_model','signature_details','materials_lighting','exhibition_layout','guided_tour','runtime'].map(x=>[x,'pass']))
  r.screenshots=views.map((view,i)=>{const path='fixture-'+i+'.png';writeFileSync(join(dir,path),Buffer.from([137,80,78,71,13,10,26,10]));return {view,path,result:'pass',reviewed_by:'synthetic fixture',findings:[]}})
  const run=()=>cli('validate-visual-review.mjs','--report',save(f,r),'--root',dir,'--strict')
  assertExit(run(),0)
  r.screenshots[1].result='fail';assertExit(run(),1)
  r.screenshots[1].result='pass';r.review_mode='not_available';assertExit(run(),1)
})
