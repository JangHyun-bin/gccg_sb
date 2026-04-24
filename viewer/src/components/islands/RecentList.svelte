<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  interface Props {
    titleMap?: Record<string, string>;
    urlMap?: Record<string, string>;
  }
  let { titleMap = {}, urlMap = {} }: Props = $props();

  let open = $state(false);
  let items: Array<{ slug: string; visitedAt: number }> = $state([]);

  function refresh() {
    items = getStorage().recent.get();
  }

  onMount(() => {
    refresh();
  });

  function toggle() {
    if (!open) refresh();
    open = !open;
  }

  function onDocClick(e: MouseEvent) {
    if (!open) return;
    const target = e.target as Node;
    const root = document.querySelector('.recent');
    if (root && !root.contains(target)) open = false;
  }

  $effect(() => {
    if (open) {
      document.addEventListener('click', onDocClick);
    } else {
      document.removeEventListener('click', onDocClick);
    }
    return () => document.removeEventListener('click', onDocClick);
  });
</script>

<div class="recent">
  <button onclick={toggle} aria-label="최근 방문" aria-expanded={open}>최근 {items.length > 0 ? `(${items.length})` : ''}</button>
  {#if open}
    <div class="recent__dropdown" role="menu">
      {#if items.length === 0}
        <div class="recent__empty">아직 방문 기록이 없습니다.</div>
      {:else}
        <ul>
          {#each items as it (it.slug)}
            <li>
              <a href={urlMap[it.slug] ?? '#'}>{titleMap[it.slug] ?? it.slug}</a>
            </li>
          {/each}
        </ul>
      {/if}
    </div>
  {/if}
</div>

<style>
  .recent { position: relative; }
  .recent > button {
    background: transparent;
    color: inherit;
    border: 1px solid rgba(255,255,255,0.2);
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
  }
  .recent > button:hover { background: rgba(255,255,255,0.1); }
  .recent__dropdown {
    position: absolute;
    right: 0;
    top: calc(100% + 4px);
    background: var(--color-bg);
    color: var(--color-fg);
    border: 1px solid var(--color-border);
    border-radius: 6px;
    padding: 8px;
    min-width: 280px;
    max-height: 300px;
    overflow-y: auto;
    z-index: 20;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
  }
  .recent__dropdown ul { list-style: none; padding: 0; margin: 0; }
  .recent__dropdown li { padding: 4px 0; font-size: 13px; border-bottom: 1px solid var(--color-border); }
  .recent__dropdown li:last-child { border-bottom: none; }
  .recent__dropdown a {
    color: inherit;
    text-decoration: none;
    display: block;
    padding: 4px 6px;
    border-radius: 4px;
  }
  .recent__dropdown a:hover { background: var(--color-sidebar-bg); color: var(--color-accent); }
  .recent__empty { font-size: 13px; color: var(--color-fg-muted); padding: 8px 4px; text-align: center; }
</style>
