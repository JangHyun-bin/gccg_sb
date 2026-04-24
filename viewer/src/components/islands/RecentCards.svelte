<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  interface Props {
    titleMap?: Record<string, string>;
    urlMap?: Record<string, string>;
  }
  let { titleMap = {}, urlMap = {} }: Props = $props();

  let items: Array<{ slug: string; visitedAt: number }> = $state([]);

  onMount(() => {
    items = getStorage().recent.get().slice(0, 5);
  });
</script>

{#if items.length > 0}
  <section class="recent-cards">
    <h2>최근 방문</h2>
    <ul>
      {#each items as it (it.slug)}
        <li>
          <a href={urlMap[it.slug] ?? '#'}>{titleMap[it.slug] ?? it.slug}</a>
        </li>
      {/each}
    </ul>
  </section>
{/if}

<style>
  .recent-cards {
    margin: var(--space-6) 0;
    padding: var(--space-4);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);
    background: var(--color-sidebar-bg);
  }
  .recent-cards h2 { margin: 0 0 var(--space-3); border: none; padding: 0; font-size: 1.1rem; }
  .recent-cards ul { list-style: none; padding: 0; margin: 0; }
  .recent-cards li { padding: var(--space-2) 0; border-bottom: 1px solid var(--color-border); }
  .recent-cards li:last-child { border-bottom: none; }
  .recent-cards a { color: var(--color-accent); text-decoration: none; }
  .recent-cards a:hover { text-decoration: underline; }
</style>
