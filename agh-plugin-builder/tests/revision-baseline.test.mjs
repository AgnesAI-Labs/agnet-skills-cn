import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
const script=fileURLToPath(new URL('../scripts/check-revision-baseline.mjs',import.meta.url));
function run(...a){return spawnSync(process.execPath,[script,...a],{encoding:'utf8'})}
function fixture(t){const d=mkdtempSync(join(tmpdir(),'agh-baseline-'));t.after(()=>rmSync(d,{recursive:true,force:true}));const root=join(d,'project');mkdirSync(root);writeFileSync(join(root,'a.js'),'const a=1');writeFileSync(join(root,'b.js'),'const b=2');const files=join(d,'files.json'),m=join(d,'base.json'),allow=join(d,'allow.json');writeFileSync(files,JSON.stringify(['a.js','b.js']));const capture=()=>run('capture','--dir',root,'--files',files,'--manifest',m);const verify=(a)=>run('verify','--dir',root,'--manifest',m,...(a?['--allow',allow]:[]));const setAllow=(obj)=>writeFileSync(allow,JSON.stringify(obj));return {d,root,files,m,capture,verify,setAllow}}
test('unchanged source passes',t=>{const f=fixture(t);assert.equal(f.capture().status,0);assert.equal(f.verify().status,0)});
test('unexpected edits blocked',t=>{const f=fixture(t);assert.equal(f.capture().status,0);writeFileSync(join(f.root,'a.js'),'changed');assert.match(f.verify().stderr,/unexpected modification/)});
test('allowed change passes, unrelated edit blocked',t=>{const f=fixture(t);f.capture();f.setAllow({changed:['a.js']});writeFileSync(join(f.root,'a.js'),'changed');assert.equal(f.verify(true).status,0);writeFileSync(join(f.root,'b.js'),'changed');assert.equal(f.verify(true).status,1)});
test('missing source blocked even when change allowed',t=>{const f=fixture(t);f.capture();rmSync(join(f.root,'a.js'));f.setAllow({changed:['a.js']});assert.equal(f.verify(true).status,1)});
test('explicit removal passes only when removed',t=>{const f=fixture(t);f.capture();f.setAllow({removed:['a.js']});assert.equal(f.verify(true).status,1);rmSync(join(f.root,'a.js'));assert.equal(f.verify(true).status,0)});
test('capture refuses to overwrite baseline',t=>{const f=fixture(t);assert.equal(f.capture().status,0);assert.equal(f.capture().status,1)});
test('outside path rejected',t=>{const f=fixture(t);writeFileSync(f.files,JSON.stringify(['../files.json']));assert.equal(f.capture().status,1)});
test('symlink rejected',t=>{const f=fixture(t);symlinkSync(join(f.root,'b.js'),join(f.root,'link.js'));writeFileSync(f.files,JSON.stringify(['link.js']));assert.equal(f.capture().status,1)});
test('unknown or overlapping change permissions rejected',t=>{const f=fixture(t);f.capture();f.setAllow({changed:['missing.js']});assert.equal(f.verify(true).status,1);f.setAllow({changed:['a.js'],removed:['a.js']});assert.equal(f.verify(true).status,1)});
