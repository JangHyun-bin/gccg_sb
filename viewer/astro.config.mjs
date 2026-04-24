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
      manifest: false, // 수동 manifest.webmanifest 사용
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
    // Astro의 기본 Shiki가 mermaid 코드블록을 `<pre class="astro-code">`로 감싸서
    // rehype-mermaid가 인식할 수 없게 만든다. 기본 highlighting을 끄고
    // Task 11에서 @shikijs/rehype로 mermaid 제외한 하이라이팅을 다시 적용한다.
    syntaxHighlight: false,
    rehypePlugins: [
      [
        rehypeMermaid,
        {
          // MVP 트레이드오프: Spec B 생성 콘텐츠의 Mermaid 11.x 호환성 이슈로
          // 빌드시 inline-svg가 11개 페이지 전체를 empty shell로 만드는 문제 발생.
          // 임시 해결: pre-mermaid 전략으로 <pre class="mermaid"> 만 출력하고
          // 클라이언트 mermaid.js가 렌더. 번들 비용 ~200KB는 받아들이되
          // V2에서 콘텐츠 sanitize 후 inline-svg로 복귀 계획.
          strategy: 'pre-mermaid',
        },
      ],
      [
        // rehype-mermaid가 mermaid 블록을 먼저 <pre class="mermaid">로 변환한 뒤
        // shiki가 남은 코드 블록(<pre><code class="language-*">)만 하이라이팅한다.
        rehypeShiki,
        {
          themes: {
            light: 'github-light',
            dark: 'github-dark',
          },
          defaultColor: false, // CSS 변수로 light/dark 테마 전환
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
