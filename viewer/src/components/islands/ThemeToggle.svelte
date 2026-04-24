<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  let current: 'light' | 'dark' | 'system' = $state('system');

  function apply(t: 'light' | 'dark' | 'system') {
    const effective = t === 'system'
      ? (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
      : t;
    document.documentElement.setAttribute('data-theme', effective);
    getStorage().theme.set(t);
    current = t;
  }

  onMount(() => {
    current = getStorage().theme.get();
  });

  function cycle() {
    const order: Array<'light' | 'dark' | 'system'> = ['light', 'dark', 'system'];
    const next = order[(order.indexOf(current) + 1) % order.length];
    apply(next);
  }
</script>

<button class="toggle" onclick={cycle} aria-label="테마 전환" title={`테마: ${current}`}>
  {current === 'dark' ? '🌙' : current === 'light' ? '☀️' : '🖥️'}
</button>

<style>
  .toggle {
    background: transparent;
    color: inherit;
    border: 1px solid rgba(255,255,255,0.2);
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 14px;
    line-height: 1;
  }
  .toggle:hover { background: rgba(255,255,255,0.1); }
</style>
