<script lang="ts">
  import { onMount } from 'svelte';

  onMount(async () => {
    const blocks = document.querySelectorAll<HTMLElement>('pre.mermaid');
    if (blocks.length === 0) return;
    try {
      const mermaid = (await import('mermaid')).default;
      const theme = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'default';
      mermaid.initialize({
        startOnLoad: false,
        theme,
        fontFamily: 'inherit',
        securityLevel: 'loose',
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
