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
  },
})
