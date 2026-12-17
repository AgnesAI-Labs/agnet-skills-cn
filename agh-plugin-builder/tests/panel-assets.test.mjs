import {test} from 'node:test';import assert from 'node:assert/strict';
import {mkdtempSync,mkdirSync,writeFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';import {join} from 'node:path';import {spawnSync} from 'node:child_process';import {fileURLToPath} from 'node:url';
const script=fileURLToPath(new URL('../scripts/check-panel-assets.mjs',import.meta.url));
function fixture(t,{styles=['./app.css'],assets=['./runtime.js'],runtime='export const x=1',entry="import './runtime.js'",extra={},requireStyles=true,containerLayout=false}={}){
 const dir=mkdtempSync(join(tmpdir(),'agh-check-'));t.after(()=>rmSync(dir,{recursive:true,force:true}));const c=join(dir,'client');mkdirSync(c);for(const [name,body] of Object.entries({'agnes.client.json':JSON.stringify({client:{entry:'./index.js',styles,assets}}),'index.js':entry,'runtime.js':runtime,'app.css':'.app{display:grid}',...extra})){const f=join(c,name);mkdirSync(join(f,'..'),{recursive:true});writeFileSync(f,body)}
 return spawnSync(process.execPath,[script,'--dir',dir,...(requireStyles?['--require-styles']:[]),...(containerLayout?['--container-layout']:[])],{encoding:'utf8'});
}
test('valid panel',t=>assert.equal(fixture(t).status,0));
test('missing declared CSS',t=>assert.notEqual(fixture(t,{styles:['./missing.css']}).status,0));
test('empty styles with required styling',t=>assert.notEqual(fixture(t,{styles:[]}).status,0));
test('unstyled panel allowed if no require flag',t=>assert.equal(fixture(t,{styles:[],requireStyles:false}).status,0));
test('runtime style injection even without declaration',t=>assert.notEqual(fixture(t,{styles:[],requireStyles:false,runtime:"document.createElement('style')"}).status,0));
test('React createElement style',t=>assert.notEqual(fixture(t,{runtime:"h('style',null,'x')"}).status,0));
test('transitive static import scanned',t=>assert.notEqual(fixture(t,{runtime:"import './deep.js'",extra:{'deep.js':"const v = React.createElement('style')"}}).status,0));
test('missing relative import',t=>assert.notEqual(fixture(t,{runtime:"import './missing.js'"}).status,0));
test('missing dynamic asset declaration',t=>assert.notEqual(fixture(t,{runtime:"import(new URL('./assets/lib.js',import.meta.url).href)",extra:{'assets/lib.js':'export const x=1'}}).status,0));
test('valid dynamic asset',t=>assert.equal(fixture(t,{assets:['./runtime.js','./assets/lib.js'],runtime:"import(new URL('./assets/lib.js',import.meta.url).href)",extra:{'assets/lib.js':'export const x=1'}}).status,0));
test('legacy relative path accepted with warning',t=>{const r=fixture(t,{styles:['app.css']});assert.equal(r.status,0);assert.match(r.stderr,/prefer descriptor-relative/)});
test('outside root rejected',t=>assert.notEqual(fixture(t,{styles:['../app.css']}).status,0));

test('long cssText warns without blocking',t=>{const r=fixture(t,{runtime:"node.style.cssText = '"+'color:red;'.repeat(12)+"'"});assert.equal(r.status,0);assert.match(r.stderr,/long style\.cssText/)});
test('short cssText and individual style assignments are not blocked',t=>{const r=fixture(t,{runtime:"node.style.cssText='color:red'; node.style.left='2px'"});assert.equal(r.status,0);assert.doesNotMatch(r.stderr,/long style\.cssText/)});
test('fixed-shell viewport height blocked when opted in',t=>{const r=fixture(t,{containerLayout:true,extra:{'app.css':'.app {height:100vh}'}});assert.equal(r.status,1);assert.match(r.stderr,/100vh\/100dvh/)});
test('fixed-shell calc dvh blocked when opted in',t=>{const r=fixture(t,{containerLayout:true,extra:{'app.css':'.app { min-block-size:calc(100dvh - 10px) }'}});assert.equal(r.status,1)});
test('ordinary panel viewport height not globally forbidden',t=>assert.equal(fixture(t,{extra:{'app.css':'.app{height:100vh}'}}).status,0));
test('container-relative layout and CSS comments accepted',t=>assert.equal(fixture(t,{containerLayout:true,extra:{'app.css':'/* .bad{height:100vh} */ .app {height:100%;min-height:0} .main{flex:1;overflow-y:auto}'}}).status,0));
test('viewport height in width property not blocked',t=>assert.equal(fixture(t,{containerLayout:true,extra:{'app.css':'.icon{width:100vh;height:100%}'}}).status,0));
