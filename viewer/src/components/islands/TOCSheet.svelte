<script lang="ts">
  import { ListTree } from '@lucide/svelte';
  interface Heading { depth: number; slug: string; text: string }
  interface Props { headings?: Heading[] }
  let { headings = [] }: Props = $props();

  let open = $state(false);
  const items = $derived(headings.filter((h) => h.depth >= 2 && h.depth <= 3));

  function toggle() { open = !open; }
  function close() { open = false; }

  function go(e: MouseEvent, slug: string) {
    e.preventDefault();
    close();
    const el = document.getElementById(slug);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      // Update URL hash for shareable links (no jump since smooth scroll)
      history.replaceState(null, '', '#' + slug);
    }
  }

  function onEsc(e: KeyboardEvent) {
    if (e.key === 'Escape' && open) close();
  }

  $effect(() => {
    if (open) document.addEventListener('keydown', onEsc);
    else document.removeEventListener('keydown', onEsc);
    return () => document.removeEventListener('keydown', onEsc);
  });

  $effect(() => {
    if (typeof document === 'undefined') return;
    if (open) document.body.dataset.chromeLock = '1';
    else delete document.body.dataset.chromeLock;
  });
</script>

<button class="tsh__trigger" onclick={toggle} aria-expanded={open}>
  <ListTree size={16} strokeWidth={2} /> 목차
</button>

{#if open}
  <!-- svelte-ignore a11y_click_events_have_key_events -->
  <!-- svelte-ignore a11y_no_static_element_interactions -->
  <div class="tsh__backdrop" onclick={close}></div>
  <div class="tsh" role="dialog" aria-modal="true">
    <div class="tsh__head">
      <strong>이 페이지 목차</strong>
      <button onclick={close} aria-label="닫기">✕</button>
    </div>
    <ul class="tsh__list">
      {#if items.length === 0}
        <li class="tsh__empty">목차가 없습니다.</li>
      {:else}
        {#each items as h (h.slug)}
          <li class="tsh__item" class:tsh__item--indent={h.depth === 3}>
            <a href={'#' + h.slug} onclick={(e) => go(e, h.slug)}>{h.text}</a>
          </li>
        {/each}
      {/if}
    </ul>
  </div>
{/if}

<style>
  .tsh__trigger {
    background: var(--color-accent);
    color: #fff;
    border: none;
    padding: 6px 14px;
    border-radius: 4px;
    font-size: 13px;
    font-family: inherit;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }
  .tsh__backdrop {
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.5);
    z-index: 90;
  }
  .tsh {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    max-height: 70vh;
    background: var(--color-bg);
    color: var(--color-fg);
    border-top-left-radius: 16px;
    border-top-right-radius: 16px;
    z-index: 100;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
  }
  .tsh__head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: var(--space-3) var(--space-4);
    border-bottom: 1px solid var(--color-border);
    position: sticky;
    top: 0;
    background: var(--color-bg);
  }
  .tsh__head button {
    background: transparent;
    border: none;
    color: inherit;
    font-size: 18px;
    cursor: pointer;
    padding: 4px 8px;
  }
  .tsh__list { list-style: none; padding: var(--space-3); margin: 0; }
  .tsh__item {
    padding: var(--space-2) 0;
    border-bottom: 1px solid var(--color-border);
  }
  .tsh__item:last-child { border-bottom: none; }
  .tsh__item--indent { padding-left: var(--space-4); color: var(--color-fg-muted); }
  .tsh__item a {
    color: inherit;
    text-decoration: none;
    display: block;
    padding: 4px 0;
  }
  .tsh__empty { color: var(--color-fg-muted); padding: var(--space-4); text-align: center; }
</style>
