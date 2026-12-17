// 纯前端面板占位：用确认后的业务逻辑替换。所有 DOM 查询在 root 内；异步操作需检查存活状态。
const instances = new WeakMap()
export async function initApp(root) {
  if (instances.has(root)) return
  const controller = new AbortController()
  const cleanup = []
  instances.set(root, {controller, cleanup})
  const button = root.querySelector('#sr-action')
  const status = root.querySelector('#sr-status')
  button?.addEventListener('click', () => { if (status) status.textContent = '示例按钮已触发' }, {signal:controller.signal})
  // 注册 interval / rAF / observer / renderer 等资源时把对应释放操作加入 cleanup。
  // await 后检查 controller.signal.aborted；不要继续向已卸载 DOM 写入。
}
export function disposeApp(root) {
  const instance = instances.get(root)
  if (!instance) return
  instance.controller.abort()
  for (const fn of instance.cleanup.reverse()) { try { fn() } catch {} }
  instances.delete(root)
}
