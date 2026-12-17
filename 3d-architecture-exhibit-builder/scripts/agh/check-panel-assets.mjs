#!/usr/bin/env node
// 轻量补检：入口/声明路径、动态 import(new URL(...).href) 等；不是完整 JS/CSS 解析器。
import {readFileSync,statSync} from 'node:fs'; import {resolve,relative,isAbsolute,dirname} from 'node:path';
const arg=process.argv.indexOf('--dir'); if(arg<0||!process.argv[arg+1]){console.error('usage: node check-panel-assets.mjs --dir <project>');process.exit(2)}
const root=resolve(process.argv[arg+1],'client'); const errors=[];
const desc=JSON.parse(readFileSync(resolve(root,'agnes.client.json'),'utf8')).client;
const normalize=p=>{const r=relative(root,resolve(root,p));if(isAbsolute(p)||r==='..'||r.startsWith('../')||r.startsWith('..\\')) throw Error('unsafe path: '+p);return r};
const check=p=>{try{const r=normalize(p); if(!statSync(resolve(root,r)).isFile())throw Error('not file');return r}catch(e){errors.push(p+': '+e.message);return null}};
const assets=new Set((desc.assets||[]).map(check)); const files=[desc.entry,...(desc.styles||[]),...(desc.assets||[])];
for(const p of files){const r=check(p);if(!r||!r.endsWith('.js')||r.startsWith('assets/'))continue;const code=readFileSync(resolve(root,r),'utf8');for(const m of code.matchAll(/import\s*\(\s*new URL\s*\(\s*['"]([^'"]+)['"]\s*,\s*import\.meta\.url\s*\)\s*\.href\s*\)/g)){const target=relative(root,resolve(root,dirname(r),m[1]));check(target);if(!assets.has(target))errors.push('undeclared dynamic import: '+target)}}
if(errors.length){console.error(errors.join('\n'));process.exit(1)} console.log('[assets] OK');
