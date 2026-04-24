<script lang="ts">
  import { onMount } from 'svelte';
  import { Search } from '@lucide/svelte';

  interface MetaItem {
    slug: string;
    title: string;
    subject: string;
    track: string;
    과목?: string;
    snippet?: string;
    url?: string;
  }

  let open = $state(false);
  let query = $state('');
  let results: Array<MetaItem & { id: string }> = $state([]);
  let loaded = $state(false);
  let loading = $state(false);
  let error = $state<string | null>(null);

  let index: any = null;
  let meta: Record<string, MetaItem> = {};

  $effect(() => {
    if (typeof document === 'undefined') return;
    if (open) document.body.dataset.chromeLock = '1';
    else delete document.body.dataset.chromeLock;
  });

  async function ensureLoaded() {
    if (loaded || loading) return;
    loading = true;
    error = null;
    try {
      const res = await fetch('/search-index.json');
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const json = await res.json();
      meta = json.meta ?? {};
      const FlexSearch = (await import('flexsearch')).default;
      index = new (FlexSearch as any).Document({
        tokenize: 'forward',
        document: {
          id: 'id',
          index: [
            { field: 'title', tokenize: 'forward' },
            { field: 'tags', tokenize: 'forward' },
            { field: 'subjectPath', tokenize: 'forward' },
            { field: 'body', tokenize: 'forward' },
          ],
        },
      });
      const indexData = json.index ?? {};
      for (const [k, v] of Object.entries(indexData)) {
        try {
          await index.import(k, v as any);
        } catch (e) {
          // one key failing shouldn't abort all imports
          console.warn('import key failed:', k, e);
        }
      }
      loaded = true;
    } catch (e: any) {
      error = e?.message ?? String(e);
      console.error('Search index load failed:', e);
    } finally {
      loading = false;
    }
  }

  async function doSearch() {
    if (!query.trim()) { results = []; return; }
    await ensureLoaded();
    if (!index) return;
    try {
      const hits = index.search(query, { limit: 10, enrich: false });
      const ids = new Set<string>();
      for (const h of hits) for (const id of h.result) ids.add(id);
      results = Array.from(ids)
        .slice(0, 20)
        .map((id) => ({ id: String(id), ...(meta[id as string] ?? { slug: '', title: id as string, subject: '', track: '' }) }));
    } catch (e) {
      console.error('Search failed:', e);
      results = [];
    }
  }

  function onKey(e: KeyboardEvent) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
      e.preventDefault();
      open = true;
      ensureLoaded();
    }
    if (e.key === 'Escape' && open) {
      open = false;
    }
  }

  onMount(() => {
    window.addEventListener('keydown', onKey);
    window.addEventListener('gccg:open-search', openModal);
    return () => {
      window.removeEventListener('keydown', onKey);
      window.removeEventListener('gccg:open-search', openModal);
    };
  });

  function openModal() {
    open = true;
    ensureLoaded();
  }

  function closeModal(e?: MouseEvent) {
    if (e) e.stopPropagation();
    open = false;
  }

  function onInput(e: Event) {
    query = (e.target as HTMLInputElement).value;
    doSearch();
  }
</script>

<button class="search__trigger" onclick={openModal} aria-label="검색 (Ctrl+K)" title="Ctrl+K">
  <Search size={14} strokeWidth={2} />
  <span class="search__kbd">Ctrl+K</span>
</button>

{#if open}
  <!-- svelte-ignore a11y_click_events_have_key_events -->
  <!-- svelte-ignore a11y_no_static_element_interactions -->
  <div class="search__backdrop" onclick={closeModal}></div>
  <div class="search__modal" role="dialog" aria-modal="true" aria-label="전체 검색">
    <input
      type="search"
      value={query}
      oninput={onInput}
      placeholder="검색어 입력 (제목·태그·본문)"
      autofocus
      aria-label="검색어"
    />
    <div class="search__results">
      {#if loading}
        <div class="search__status">인덱스 로드 중…</div>
      {:else if error}
        <div class="search__status search__status--err">
          인덱스 로드 실패: {error}
          <button onclick={ensureLoaded}>다시 시도</button>
        </div>
      {:else if query && results.length === 0}
        <div class="search__status">결과 없음</div>
      {:else if !query}
        <div class="search__status">검색어를 입력하세요. (Esc로 닫기)</div>
      {/if}
      {#each results as r (r.id)}
        <a class="search__item" href={r.url ?? '#'}>
          <div class="search__item-title">{r.title}</div>
          <div class="search__item-meta">{r.subject}{r.과목 ? ' · ' + r.과목 : ''}</div>
          {#if r.snippet}<div class="search__item-snippet">{r.snippet}</div>{/if}
        </a>
      {/each}
    </div>
  </div>
{/if}

<style>
  .search__trigger {
    background: rgba(255, 255, 255, 0.15);
    color: inherit;
    border: none;
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }
  .search__trigger:hover { background: rgba(255, 255, 255, 0.25); }
  .search__kbd {
    font-family: var(--font-mono);
    font-size: 10px;
    opacity: 0.7;
    padding: 1px 4px;
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 3px;
  }
  @media (max-width: 640px) {
    .search__kbd { display: none; }
  }
  .search__backdrop {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.5);
    z-index: 90;
  }
  .search__modal {
    position: fixed;
    top: 10vh;
    left: 50%;
    transform: translateX(-50%);
    width: min(620px, 90vw);
    background: var(--color-bg);
    color: var(--color-fg);
    border-radius: 12px;
    z-index: 100;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    max-height: 80vh;
    border: 1px solid var(--color-border);
  }
  .search__modal input {
    padding: var(--space-4);
    font-size: 16px;
    border: none;
    border-bottom: 1px solid var(--color-border);
    background: transparent;
    color: inherit;
    outline: none;
    font-family: inherit;
  }
  .search__results { overflow-y: auto; padding: var(--space-2); }
  .search__status {
    padding: var(--space-6) var(--space-4);
    text-align: center;
    color: var(--color-fg-muted);
    font-size: 13px;
  }
  .search__status--err { color: #ef4444; }
  .search__status button {
    margin-left: var(--space-2);
    background: var(--color-accent);
    color: #fff;
    border: none;
    padding: 4px 10px;
    border-radius: 4px;
    cursor: pointer;
  }
  .search__item {
    display: block;
    padding: var(--space-3);
    border-radius: 8px;
    color: inherit;
    text-decoration: none;
    border-bottom: 1px solid var(--color-border);
  }
  .search__item:last-child { border-bottom: none; }
  .search__item:hover { background: var(--color-sidebar-bg); }
  .search__item-title { font-weight: 600; }
  .search__item-meta {
    font-size: 11px;
    color: var(--color-fg-muted);
    margin: 2px 0;
  }
  .search__item-snippet {
    font-size: 12px;
    color: var(--color-fg-muted);
    line-height: 1.4;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
</style>
