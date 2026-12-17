#!/usr/bin/env node
// Lightweight static guard, not a JS parser, CSP emulator, or runtime test.
import {readFileSync,statSync,realpathSync} from 'node:fs';
import {resolve,relative,isAbsolute,dirname,extname} from 'node:path';
const arg=process.argv.indexOf('--dir');
if(arg<0||!process.argv[arg+1]){console.error('usage: node check-panel-assets.mjs --dir <project> [--require-styles] [--container-layout]');process.exit(2)}
const root=resolve(process.argv[arg+1],'client'); const errors=[]; const warnings=[];
const outside=r=>r==='..'||r.startsWith('../')||r.startsWith('..\\')||isAbsolute(r);
let realRoot,desc;
try{realRoot=realpathSync(root);desc=JSON.parse(readFileSync(resolve(root,'agnes.client.json'),'utf8')).client;if(!desc||typeof desc!=='object')throw Error('missing client descriptor');}
catch(e){console.error('[assets] '+e.message);process.exit(1)}
function check(p){try{
  if(typeof p!=='string'||!p||isAbsolute(p)||/^[a-z][a-z\d+.-]*:/i.test(p)||/[?#\\]/.test(p))throw Error('invalid relative resource path');
  const full=resolve(root,p),r=relative(root,full);
  if(outside(r)||outside(relative(realRoot,realpathSync(full))))throw Error('resource outside client root');
  if(!statSync(full).isFile())throw Error('not file');return r;
}catch(e){errors.push(String(p)+': '+e.message);return null}}
function list(k){const v=desc[k]??[];if(!Array.isArray(v)){errors.push(k+' must be an array');return []}return v}
const styles=list('styles'),assetList=list('assets');
if(process.argv.includes('--require-styles')&&!styles.length)errors.push('client.styles is empty; styled panel requires declared CSS');
for(const s of styles){
 const file=check(s);
 if(typeof s==='string'&&!s.startsWith('./'))warnings.push('prefer descriptor-relative ./ path: '+s);
 if(file&&process.argv.includes('--container-layout')){
  const css=readFileSync(resolve(root,file),'utf8').replace(/\/\*[\s\S]*?\*\//g,'');
  // Opt-in: embedded fixed-shell layouts should not depend on viewport-sized heights.
  // Heuristic, intentionally ignores comments; manual review of intentional local exceptions.
  if(/(?:^|[\s;{])(?:height|min-height|max-height|block-size|min-block-size|max-block-size)\s*:[^;{}]*\b100(?:dvh|vh)\b/i.test(css))
   errors.push(file+': 100vh/100dvh height in embedded fixed-shell CSS; verify relative height chain or document intentional local exception');
 }
}
const assets=new Set(assetList.map(check).filter(Boolean));
const entry=check(desc.entry);const queue=[entry,...assets].filter(Boolean),seen=new Set();
const codeFile=/\.(?:[cm]?js|jsx|tsx?)$/i;
function enqueue(r,s){
 if(!s.startsWith('.'))return;
 const target=relative(root,resolve(root,dirname(r),s));
 const found=check(target);if(found)queue.push(found);
}
while(queue.length){
 const r=queue.shift();if(seen.has(r)||!codeFile.test(r))continue;seen.add(r);
 const code=readFileSync(resolve(root,r),'utf8');
 // Avoid flagging vendored libraries as authored runtime code. Still validate declared paths.
 // Anything in assets/ may include third-party libraries; manually audit executable assets if relevant.
 if(r.startsWith('assets/')||r.startsWith('assets\\'))continue;
 // Approximate removal of whole-line comments; patterns may match string literals or miss aliases.
 const src=code.replace(/^\s*\/\/.*$/gm,'').replace(/\/\*[\s\S]*?\*\//g,'');
 const inject=[/\b(?:document\s*\.\s*)?createElement\s*\(\s*['"]style['"]/i,/<style(?:\s|>)/i,/\b(?:h|createElement|jsx|jsxs)\s*\(\s*['"]style['"]/i];
 if(inject.some(re=>re.test(src)))errors.push(r+': possible runtime inline style node; declare CSS in client.styles instead (inspect match if false positive)');
 // Long literal CSSOM assignments are a risk signal, not proof of CSP failure.
 // Individual dynamic position/style properties are intentionally not blocked.
 for(const m of src.matchAll(/\.style\s*\.\s*cssText\s*=\s*(['"`])((?:\\[\s\S]|(?!\1)[\s\S])*?)\1/g)){
  if(m[2].length>100)warnings.push(r+': long style.cssText assignment; verify CSP and prefer declared CSS classes');
 }
 for(const m of src.matchAll(/import\s*\(\s*new URL\s*\(\s*['"]([^'"]+)['"]\s*,\s*import\.meta\.url\s*\)\s*\.href\s*\)/g)){
  const target=relative(root,resolve(root,dirname(r),m[1]));check(target);if(!assets.has(target))errors.push('undeclared dynamic import: '+target);
 }
 // Common relative static imports/re-exports and string dynamic imports; extensionless resolution left to bundler.
 for(const re of [/\b(?:import|export)\s+(?:[^;\n]*?\s+from\s+)?['"](\.[^'"]+)['"]/g,/\bimport\s*\(\s*['"](\.[^'"]+)['"]\s*\)/g]){
  for(const m of src.matchAll(re)){if(extname(m[1]))enqueue(r,m[1]);else warnings.push(r+': extensionless import requires bundler check: '+m[1]);}
 }
}
for(const w of new Set(warnings))console.warn('[assets] WARN '+w);
if(errors.length){console.error([...new Set(errors)].join('\n'));process.exit(1)} console.log('[assets] OK (static patterns only)');
