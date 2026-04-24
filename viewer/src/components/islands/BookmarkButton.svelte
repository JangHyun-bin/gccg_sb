<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  let { slug }: { slug: string } = $props();
  let on = $state(false);

  onMount(() => { on = getStorage().bookmarks.has(slug); });

  function toggle() {
    getStorage().bookmarks.toggle(slug);
    on = !on;
  }
</script>

<button class="bm" class:on onclick={toggle} aria-label={on ? '북마크 제거' : '북마크 추가'} aria-pressed={on}>
  {on ? '★' : '☆'} 북마크
</button>

<style>
  .bm {
    background: transparent;
    color: inherit;
    border: 1px solid rgba(255,255,255,0.2);
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
  }
  .bm:hover { background: rgba(255,255,255,0.1); }
  .bm.on {
    background: #fbbf24;
    color: #1e293b;
    border-color: #fbbf24;
    font-weight: 700;
  }
</style>
