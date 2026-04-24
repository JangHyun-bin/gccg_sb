<script lang="ts">
  import { onMount } from 'svelte';
  import { getStorage } from '~/lib/storage';

  let size: 'sm' | 'md' | 'lg' = $state('md');

  function apply(s: typeof size) {
    if (s === 'md') document.documentElement.removeAttribute('data-font-size');
    else document.documentElement.setAttribute('data-font-size', s);
    getStorage().fontSize.set(s);
    size = s;
  }

  onMount(() => {
    size = getStorage().fontSize.get();
  });
</script>

<div class="fsz" role="group" aria-label="글자 크기">
  <button class:active={size === 'sm'} onclick={() => apply('sm')}>A-</button>
  <button class:active={size === 'md'} onclick={() => apply('md')}>A</button>
  <button class:active={size === 'lg'} onclick={() => apply('lg')}>A+</button>
</div>

<style>
  .fsz { display: inline-flex; gap: 2px; }
  .fsz button {
    background: transparent;
    color: inherit;
    border: 1px solid rgba(255,255,255,0.2);
    padding: 2px 8px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
  }
  .fsz button.active {
    background: rgba(255,255,255,0.2);
    font-weight: 700;
  }
  .fsz button:hover:not(.active) { background: rgba(255,255,255,0.1); }
</style>
