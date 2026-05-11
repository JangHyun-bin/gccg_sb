import { defineConfig } from 'astro/config';
import svelte from '@astrojs/svelte';
import rehypeMermaid from 'rehype-mermaid';
import rehypeShiki from '@shikijs/rehype';
import AstroPWA from '@vite-pwa/astro';

export default defineConfig({
  site: 'https://gccg-sb.vercel.app',
  integrations: [
    svelte(),
    AstroPWA({
      registerType: 'autoUpdate',
      injectRegister: 'inline',
      manifest: false,
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,ico,json,woff2}'],
        maximumFileSizeToCacheInBytes: 10 * 1024 * 1024,
        navigateFallback: '/offline',
        runtimeCaching: [
          {
            urlPattern: /\.(png|jpg|jpeg|svg)$/,
            handler: 'CacheFirst',
            options: {
              cacheName: 'images',
              expiration: { maxEntries: 200, maxAgeSeconds: 30 * 24 * 60 * 60 },
            },
          },
        ],
      },
    }),
  ],
  markdown: {

    syntaxHighlight: false,
    rehypePlugins: [
      [
        rehypeMermaid,
        {

          strategy: 'pre-mermaid',
        },
      ],
      [

        rehypeShiki,
        {
          themes: {
            light: 'github-light',
            dark: 'github-dark',
          },
          defaultColor: false,
          langs: [
            'c', 'cpp', 'python', 'javascript', 'typescript',
            'sql', 'bash', 'shell', 'java', 'json', 'yaml',
            'html', 'css', 'xml', 'plaintext',
          ],
        },
      ],
    ],
  },
  vite: {
    resolve: {
      alias: {
        '~': new URL('./src', import.meta.url).pathname,
      },
    },
  },
});
