import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['icons/*.png', 'icons/*.svg'],
      manifest: {
        name: 'KrishiPulse',
        short_name: 'KrishiPulse',
        description: 'Smart Farming Advisory — Irrigation, Disease, Weather',
        theme_color: '#166534',
        background_color: '#0f1117',
        display: 'standalone',
        orientation: 'portrait',
        start_url: '/',
        icons: [
          { src: '/icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: '/icons/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any maskable' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,ico,png,svg,woff2}'],
        runtimeCaching: [
          {
            urlPattern: /\/advisory\//,
            handler: 'NetworkFirst',
            options: {
              cacheName: 'advisory-cache',
              expiration: { maxAgeSeconds: 6 * 60 * 60 },
              networkTimeoutSeconds: 5,
            },
          },
        ],
      },
    }),
  ],
  server: {
    port: 5173,
    host: true,
    allowedHosts: true,
    proxy: {
      '/health': 'http://127.0.0.1:8000',
      '/api': 'http://127.0.0.1:8000',
      '/voice': 'http://127.0.0.1:8000',
      '/advisory': 'http://127.0.0.1:8000',
      '/telemetry': 'http://127.0.0.1:8000',
      '/report': 'http://127.0.0.1:8000',
      '/farmer': 'http://127.0.0.1:8000',
      '/hardware': 'http://127.0.0.1:8000',
      '/insurance': 'http://127.0.0.1:8000',
      '/node/': 'http://127.0.0.1:8000',
      '/uploads': 'http://127.0.0.1:8000',
    },
  },
  preview: {
    port: 5173,
    host: true,
    allowedHosts: true,
    proxy: {
      '/health': 'http://127.0.0.1:8000',
      '/api': 'http://127.0.0.1:8000',
      '/voice': 'http://127.0.0.1:8000',
      '/advisory': 'http://127.0.0.1:8000',
      '/telemetry': 'http://127.0.0.1:8000',
      '/report': 'http://127.0.0.1:8000',
      '/farmer': 'http://127.0.0.1:8000',
      '/hardware': 'http://127.0.0.1:8000',
      '/insurance': 'http://127.0.0.1:8000',
      '/node/': 'http://127.0.0.1:8000',
      '/uploads': 'http://127.0.0.1:8000',
    },
  },
})
