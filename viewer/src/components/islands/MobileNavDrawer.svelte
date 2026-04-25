<script lang="ts">
  import type { SubjectNode } from '~/lib/tree-builder';

  interface Props {
    tree: SubjectNode[];
    urlMap: Record<string, string>;
  }
  let { tree = [], urlMap = {} }: Props = $props();

  let open = $state(false);

  function toggle() { open = !open; }
  function close() { open = false; }

  function onEsc(e: KeyboardEvent) {
    if (e.key === 'Escape' && open) close();
  }

  $effect(() => {
    if (open) {
      document.body.style.overflow = 'hidden';
      document.body.dataset.chromeLock = '1';
      document.addEventListener('keydown', onEsc);
    } else {
      document.body.style.overflow = '';
      delete document.body.dataset.chromeLock;
      document.removeEventListener('keydown', onEsc);
    }
    return () => {
      document.body.style.overflow = '';
      delete document.body.dataset.chromeLock;
      document.removeEventListener('keydown', onEsc);
    };
  });
</script>

<button class="drawer__trigger" onclick={toggle} aria-label="메뉴" aria-expanded={open}>☰</button>

{#if open}
  <!-- svelte-ignore a11y_click_events_have_key_events -->
  <!-- svelte-ignore a11y_no_static_element_interactions -->
  <div class="drawer__backdrop" onclick={close}></div>
  <aside class="drawer" role="dialog" aria-modal="true">
    <div class="drawer__head">
      <strong>전체 목록</strong>
      <button onclick={close} aria-label="닫기">✕</button>
    </div>
    <ul class="drawer__tree">
      {#each tree as subj}
        <li class="drawer__branch drawer__branch--d0">
          <span>{subj.subject}</span>
        </li>
        {#each subj.tracks as trk}
          <li class="drawer__branch drawer__branch--d1" style="padding-left: 12px">
            <span>{trk.track}</span>
          </li>
          {#each trk.대영역 as dae}
            <li class="drawer__branch drawer__branch--d2" style="padding-left: 24px">
              <span>{dae.name}</span>
            </li>
            {#each dae.중영역 as jung}
              <li class="drawer__branch drawer__branch--d3" style="padding-left: 36px">
                <span>{jung.name}</span>
              </li>
              {#if jung.세부 && jung.세부.length > 0}
                {#each jung.세부 as seBu}
                  <li class="drawer__branch drawer__branch--d4" style="padding-left: 48px">
                    <span>{seBu.name}</span>
                  </li>
                  {#each seBu.topics as tp}
                    <li class="drawer__leaf" style="padding-left: 60px">
                      <a href={urlMap[tp.slug] ?? '#'}>{tp.name}</a>
                    </li>
                  {/each}
                {/each}
              {:else}
                {#each (jung.topics ?? []) as tp}
                  <li class="drawer__leaf" style="padding-left: 48px">
                    <a href={urlMap[tp.slug] ?? '#'}>{tp.name}</a>
                  </li>
                {/each}
              {/if}
            {/each}
          {/each}
        {/each}
      {/each}
    </ul>
  </aside>
{/if}

<style>
  .drawer__trigger {
    background: transparent;
    color: inherit;
    border: 1px solid rgba(255,255,255,0.2);
    padding: 4px 12px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 16px;
    font-family: inherit;
  }
  .drawer__trigger:hover { background: rgba(255,255,255,0.1); }
  .drawer__backdrop {
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.5);
    z-index: 90;
  }
  .drawer {
    position: fixed;
    top: 0;
    left: 0;
    bottom: 0;
    width: 85vw;
    max-width: 340px;
    background: var(--color-bg);
    color: var(--color-fg);
    z-index: 100;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    box-shadow: 4px 0 20px rgba(0,0,0,0.3);
  }
  .drawer__head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: var(--space-3) var(--space-4);
    border-bottom: 1px solid var(--color-border);
    position: sticky;
    top: 0;
    background: var(--color-bg);
  }
  .drawer__head button {
    background: transparent;
    border: none;
    color: inherit;
    font-size: 18px;
    cursor: pointer;
    padding: 4px 8px;
  }
  .drawer__tree { list-style: none; padding: var(--space-2); margin: 0; font-size: 13px; }
  .drawer__tree li { padding: 2px 0; }
  .drawer__branch--d0 span { font-weight: 700; }
  .drawer__branch--d1 span { font-weight: 600; }
  .drawer__branch--d2 span,
  .drawer__branch--d3 span,
  .drawer__branch--d4 span { color: var(--color-fg-muted); }
  .drawer__leaf a {
    color: var(--color-accent);
    text-decoration: none;
    padding: 2px 4px;
    border-radius: 3px;
    display: inline-block;
  }
  .drawer__leaf a:hover { background: var(--color-accent-bg); }
</style>
