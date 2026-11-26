import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [
    {
      name: 'decode-space-paths-windows',
      enforce: 'pre',
      resolveId(id) {
        if (id.includes('%20')) {
          return decodeURIComponent(id)
        }
      },
      transformIndexHtml: {
        order: 'pre',
        handler(html) {
          return html.replace(/%20/g, ' ')
        },
      },
    },
  ],
})
