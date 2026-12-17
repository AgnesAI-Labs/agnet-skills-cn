#!/usr/bin/env node
// Explicit-file hash guard. No automatic tree traversal, backup, restore or publish.
import { readFileSync, writeFileSync, realpathSync, lstatSync } from 'node:fs';
import { resolve, relative, isAbsolute, sep } from 'node:path';
import { createHash } from 'node:crypto';
const [mode,...args]=process.argv.slice(2);
function fail(s){throw new Error(s)}
function json(p){return JSON.parse(readFileSync(p,'utf8'))}
function opts(){const o={};for(let i=0;i<args.length;i+=2){const k=args[i],v=args[i+1];if(!['--dir','--files','--manifest','--allow'].includes(k)||!v||v.startsWith('--')||o[k])fail('invalid arguments');o[k]=v}return o}
function inside(root,p){const r=relative(root,p);return r!==''&&r!=='..'&&!r.startsWith('..'+sep)&&!isAbsolute(r)}
function key(p){if(typeof p!=='string'||!p||/[\\:\x00-\x1f]/.test(p)||isAbsolute(p)||p.split('/').some(x=>!x||x==='.'||x==='..'))fail('invalid relative path');return p}
function list(a){if(!Array.isArray(a))fail('expected path array');const s=new Set(a.map(key));if(s.size!==a.length)fail('duplicate paths');return s}
function hash(root,p){const f=resolve(root,key(p));if(!inside(root,f))fail('outside root: '+p);if(!lstatSync(f).isFile())fail('not a regular in-root file: '+p);const actual=realpathSync(f);if(!inside(root,actual)||actual!==f)fail('not a regular in-root file: '+p);return createHash('sha256').update(readFileSync(f)).digest('hex')}
try{
 const o=opts();if(!o['--dir']||!o['--manifest'])fail('usage: capture --dir DIR --files JSON --manifest JSON | verify --dir DIR --manifest JSON [--allow JSON]');
 const root=realpathSync(o['--dir']);if(!lstatSync(root).isDirectory())fail('project is not a directory');
 if(mode==='capture'){
  if(!o['--files']||o['--allow'])fail('capture requires --files only');
  const files=list(json(o['--files']));if(!files.size)fail('empty inventory');
  const m={schema:1,files:[...files].sort().map(path=>({path,sha256:hash(root,path)}))};
  // Exclusive write: never replace an existing approved baseline.
  writeFileSync(o['--manifest'],JSON.stringify(m,null,2)+'\n',{flag:'wx'});console.log('[baseline] captured '+m.files.length+' files');
 }else if(mode==='verify'){
  if(o['--files'])fail('verify does not accept --files');
  const m=json(o['--manifest']);if(m?.schema!==1||!Array.isArray(m.files)||!m.files.length)fail('invalid baseline');
  const paths=list(m.files.map(f=>f.path));if(m.files.some(f=>typeof f.sha256!=='string'||!(/^[a-f0-9]{64}$/).test(f.sha256)))fail('invalid hash');
  const a=o['--allow']?json(o['--allow']):{};if(!a||typeof a!=='object'||Array.isArray(a)||Object.keys(a).some(k=>!['changed','removed'].includes(k)))fail('invalid allow list');
  const changed=list(a.changed??[]),removed=list(a.removed??[]);
  for(const p of [...changed,...removed])if(!paths.has(p)||(changed.has(p)&&removed.has(p)))fail('invalid or overlapping authorization: '+p);
  const errors=[];for(const f of m.files){
   let h;try{h=hash(root,f.path)}catch(e){if(e.code==='ENOENT'&&removed.has(f.path))continue;errors.push(f.path+': missing or invalid source file');continue}
   if(removed.has(f.path))errors.push(f.path+': authorized removal not applied');
   else if(h!==f.sha256&&!changed.has(f.path))errors.push(f.path+': unexpected modification');
  }
  if(errors.length){for(const e of errors)console.error('[baseline] '+e);process.exitCode=1}else console.log('[baseline] verified '+m.files.length+' inventoried files; check new files and functional regressions separately');
 }else fail('unknown mode');
}catch(e){console.error('[baseline] '+e.message);process.exitCode=1}
