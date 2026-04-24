<script lang="ts">
  import { onMount } from 'svelte';

  onMount(async () => {
    const blocks = document.querySelectorAll<HTMLElement>('pre.mermaid');
    if (blocks.length === 0) return;
    try {
      const mermaid = (await import('mermaid')).default;
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      mermaid.initialize({
        startOnLoad: false,
        theme: 'base',
        fontFamily: 'inherit',
        securityLevel: 'loose',
        themeVariables: isDark
          ? {
              // Dark: 순검정 배경 위에서 노드 박스와 텍스트가 또렷하게.
              background: '#000000',
              primaryColor: '#1f2937',
              primaryTextColor: '#ffffff',
              primaryBorderColor: '#60a5fa',
              secondaryColor: '#374151',
              secondaryTextColor: '#ffffff',
              secondaryBorderColor: '#60a5fa',
              tertiaryColor: '#111827',
              tertiaryTextColor: '#ffffff',
              tertiaryBorderColor: '#60a5fa',
              lineColor: '#9ca3af',
              textColor: '#ffffff',
              mainBkg: '#1f2937',
              nodeTextColor: '#ffffff',
              edgeLabelBackground: '#000000',
              actorBkg: '#1f2937',
              actorBorder: '#60a5fa',
              actorTextColor: '#ffffff',
              actorLineColor: '#9ca3af',
              signalColor: '#f5f5f5',
              signalTextColor: '#f5f5f5',
              labelTextColor: '#ffffff',
              loopTextColor: '#ffffff',
              noteBkgColor: '#374151',
              noteTextColor: '#ffffff',
              noteBorderColor: '#60a5fa',
              activationBkgColor: '#374151',
              sequenceNumberColor: '#ffffff',
            }
          : {
              // Light: 순백 배경 위에서 가독성 최대.
              background: '#ffffff',
              primaryColor: '#f1f5f9',
              primaryTextColor: '#0f172a',
              primaryBorderColor: '#3b82f6',
              secondaryColor: '#dbeafe',
              secondaryTextColor: '#0f172a',
              secondaryBorderColor: '#3b82f6',
              tertiaryColor: '#f8fafc',
              tertiaryTextColor: '#0f172a',
              tertiaryBorderColor: '#3b82f6',
              lineColor: '#334155',
              textColor: '#0f172a',
              mainBkg: '#f1f5f9',
              nodeTextColor: '#0f172a',
              edgeLabelBackground: '#ffffff',
              actorBkg: '#f1f5f9',
              actorBorder: '#3b82f6',
              actorTextColor: '#0f172a',
              actorLineColor: '#334155',
              signalColor: '#0f172a',
              signalTextColor: '#0f172a',
              labelTextColor: '#0f172a',
              loopTextColor: '#0f172a',
              noteBkgColor: '#fef3c7',
              noteTextColor: '#0f172a',
              noteBorderColor: '#f59e0b',
              activationBkgColor: '#dbeafe',
              sequenceNumberColor: '#0f172a',
            },
      });
      for (const el of Array.from(blocks)) {
        const src = el.textContent || '';
        const id = 'mermaid-' + Math.random().toString(36).slice(2);
        try {
          const { svg } = await mermaid.render(id, src);
          const wrapper = document.createElement('div');
          wrapper.className = 'mermaid-rendered';
          wrapper.innerHTML = svg;
          el.replaceWith(wrapper);
        } catch (err: any) {
          const msg = (err && err.message ? String(err.message) : String(err)).split('\n')[0];
          el.classList.add('mermaid-error');
          el.textContent = '⚠ Mermaid 파싱 실패: ' + msg + '\n\n' + src;
        }
      }
    } catch (err) {
      console.error('Failed to load mermaid:', err);
    }
  });
</script>

<style>
  :global(pre.mermaid) {
    background: var(--color-code-bg);
    padding: var(--space-4);
    border-radius: var(--radius-md);
    overflow-x: auto;
    margin: 0 0 var(--space-4);
    white-space: pre-wrap;
  }
  :global(pre.mermaid-error) {
    background: #fef2f2;
    border: 1px solid #fca5a5;
    color: #7f1d1d;
  }
  :global(.mermaid-rendered) {
    margin: 0 0 var(--space-4);
    display: flex;
    justify-content: center;
  }
  :global(.mermaid-rendered svg) {
    max-width: 100%;
    height: auto;
  }
</style>
