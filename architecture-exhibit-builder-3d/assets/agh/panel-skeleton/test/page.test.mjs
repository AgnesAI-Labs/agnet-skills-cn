import assert from 'node:assert/strict'
import { readFile, stat } from 'node:fs/promises'
import { test } from 'node:test'
const read = p => readFile(new URL(p, import.meta.url), 'utf8')
test('descriptor and declared files agree', async () => {
  const pkg=JSON.parse(await read('../package.json'))
  const {client}=JSON.parse(await read('../client/agnes.client.json'))
  assert.equal(client.id,pkg.name)
  assert.equal(client.homeEntries[0].id,client.id)
  assert.equal(pkg.agnes.clientDescriptors[0].rowId,`ext:${pkg.name}/main`)
  for(const path of [client.entry,...client.styles,...client.assets]) assert.ok((await stat(new URL('../client/'+path,import.meta.url))).isFile())
  const entry=await read('../client/index.js'), body=await read('../client/body.js')
  assert.ok(entry.includes(client.id))
  assert.ok(body.includes(pkg.version))
  assert.ok(!entry.includes('<your-plugin-id>') && !body.includes('<插件名>'), 'replace placeholders before delivery')
})
