import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { resolve } from 'node:path'

// Two pages: the landing page at / and the workbench at /app/.
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: [
      // Recharts imports decimal.js-light's default export. The pre-bundler picks the
      // package's old browser build, whose default comes back undefined and crashes the
      // complexity chart ("import_decimal.default is not a constructor"). Use its ES module.
      { find: /^decimal\.js-light$/, replacement: resolve(import.meta.dirname, 'node_modules/decimal.js-light/decimal.mjs') },
    ],
  },
  build: {
    rollupOptions: {
      input: {
        main: resolve(import.meta.dirname, 'index.html'),
        app: resolve(import.meta.dirname, 'app/index.html'),
      },
    },
  },
})
