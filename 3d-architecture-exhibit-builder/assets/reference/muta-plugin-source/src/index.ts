import { defineAgnesPlugin } from '@agnes/plugin-runtime'

// 木塔千年 is a pure presentation plugin: it contributes the browser profile
// page (declared in client/agnes.client.json) and registers no backend tools.
// The exhibition runs entirely client-side with WebGL and a canvas fallback.
export const main = defineAgnesPlugin({
  apply(_ctx) {
    // No backend registrations required; the UI page is the whole deliverable.
  },
})
