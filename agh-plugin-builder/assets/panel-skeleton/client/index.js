import React from 'react'
import { initApp, disposeApp } from './app-runtime.js'
import html from './body.js'
const h = React.createElement
function AppPage() {
  const hostRef = React.useRef(null)
  React.useEffect(() => {
    const host = hostRef.current
    if (!host) return
    const root = document.createElement('div')
    root.className = 'sr-root'
    root.innerHTML = html // trusted local template only; never inject untrusted user or remote HTML
    host.appendChild(root)
    // Optional workbench-only: verify host geometry and policy first; use a unique project class.
    // const wrapper = host.closest('.home-page.home-page-plugin')
    // const wrapperClass = 'your-plugin-full-bleed'
    // wrapper?.classList.add(wrapperClass)
    // Add matching rules from app.css and release class during cleanup (ref-count if shared).
    let active = true
    const fail = (error) => {
      if (!active) return
      const note = document.createElement('div')
      note.setAttribute('role', 'alert')
      note.textContent = '初始化失败：' + (error instanceof Error ? error.message : String(error))
      root.appendChild(note)
    }
    Promise.resolve().then(() => active && initApp(root)).catch(fail)
    return () => { active = false; try { disposeApp(root) } finally {
      // Optional: wrapper?.classList.remove(wrapperClass)
      root.remove()
    } }
  }, [])
  return h('div', { ref: hostRef, 'aria-label': '<插件名>', className: 'sr-mount' })
}
export function apply(ctx, config) {
  ctx.homeEntries.register({ id:'<your-plugin-id>', icon:'plugin', titleKey:'<your-plugin-id>', order:50, placement:'secondary', component:AppPage })
}
