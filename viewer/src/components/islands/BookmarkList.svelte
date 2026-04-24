<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  interface Props {
    titleMap?: Record<string, string>;
    urlMap?: Record<string, string>;
  }
  let { titleMap = {}, urlMap = {} }: Props = $props();

  let items: string[] = $state([]);

  onMount(() => { items = getStorage().bookmarks.get(); });

  function remove(slug: string) {
    getStorage().bookmarks.toggle(slug);
    items = getStorage().bookmarks.get();
  }
</script>

{#if items.length === 0}
  <p class="bml__empty">아직 북마크가 없습니다. 토픽 페이지 상단의 <strong>☆ 북마크</strong> 버튼을 눌러 추가하세요.</p>
{:else}
  <ul class="bml">
    {#each items as slug (slug)}
      <li>
        <a href={urlMap[slug] ?? '#'}>{titleMap[slug] ?? slug}</a>
        <button onclick={() => remove(slug)} aria-label="북마크 제거" title="제거">✕</button>
      </li>
    {/each}
  </ul>
{/if}

<style>
  .bml { list-style: none; padding: 0; margin: 0; }
  .bml li {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: var(--space-2) var(--space-3);
    border-bottom: 1px solid var(--color-border);
    gap: var(--space-2);
  }
  .bml a { flex: 1; color: inherit; text-decoration: none; }
  .bml a:hover { color: var(--color-accent); text-decoration: underline; }
  .bml button {
    background: transparent;
    border: none;
    color: var(--color-fg-muted);
    cursor: pointer;
    font-size: 16px;
    padding: 4px 8px;
    border-radius: 4px;
  }
  .bml button:hover { background: var(--color-sidebar-bg); color: #ef4444; }
  .bml__empty {
    color: var(--color-fg-muted);
    padding: var(--space-6);
    background: var(--color-sidebar-bg);
    border-radius: var(--radius-md);
    text-align: center;
  }
</style>
