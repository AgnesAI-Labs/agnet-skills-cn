// 木塔千年 · 应县木塔交互式 3D 数字展品 (v1.0.0)
// AGH tool-with-panel plugin entry. The exhibition is a faithful migration of the
// confirmed v0.5 HTML prototype: same model, materials, colors, layout, animation
// state machine and interactions. No model simplification, no redesign.
import React from 'react'
import { initMuta, disposeMuta } from './exhibit.js'
import html from './body.js'

const h = React.createElement

function MutaPage() {
  const hostRef = React.useRef(null)
  React.useEffect(() => {
    const host = hostRef.current
    if (!host) return
    // Static structure first, then the prototype script binds all controls.
    const root = document.createElement('div')
    root.className = 'muta-root'
    root.innerHTML = html
    host.appendChild(root)
    const fail = (message) => {
      root.querySelector('#mt-loading')?.setAttribute('hidden', '')
      const note = document.createElement('div')
      note.style.cssText =
        'position:absolute;inset:auto 12px 12px;color:#f3e6c8;background:#3a2d20d9;border:1px solid #a5834d;border-radius:8px;padding:8px 12px;font-size:12px;z-index:9'
      note.textContent = '三维渲染初始化失败 / WebGL unavailable: ' + message
      root.appendChild(note)
    }
    initMuta(root).then(() => {
      if (!root.querySelector('#mt-view')) fail('exhibit did not mount')
    }, (error) => fail(error instanceof Error ? error.message : String(error)))
    return () => {
      try {
        disposeMuta()
      } catch {}
      root.remove()
    }
  }, [])
  return h('div', {
    'aria-label': '木塔千年 · 应县木塔构造图谱',
    style: { width: '100%', height: '100%', minHeight: '430px' },
    ref: hostRef,
  })
}

export function apply(ctx, config) {
  ctx.homeEntries.register({
    id: 'muta-millennium',
    icon: 'plugin',
    titleKey: 'muta-millennium',
    order: 50,
    placement: 'secondary',
    component: MutaPage,
  })
}
