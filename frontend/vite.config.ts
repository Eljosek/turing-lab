import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// BASE_PATH permite publicar el frontend en la raiz de un dominio (Vercel)
// o bajo un subdirectorio (GitHub Pages: /turing-lab/).
export default defineConfig({
  plugins: [react()],
  base: process.env.BASE_PATH || '/',
  build: {
    outDir: 'dist',
    sourcemap: false,
    rollupOptions: {
      output: {
        // Nombres de archivo estables (sin hash). Asi una pagina que quedo
        // cacheada con un HTML viejo sigue encontrando sus recursos y no
        // aparece un 404 al recargar.
        entryFileNames: 'assets/app.js',
        chunkFileNames: 'assets/[name].js',
        assetFileNames: 'assets/app.[ext]',
      },
    },
  },
})
