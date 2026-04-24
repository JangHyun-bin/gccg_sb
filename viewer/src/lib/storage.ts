export const STORAGE_VERSION = 1;

type Theme = 'light' | 'dark' | 'system';
type FontSize = 'sm' | 'md' | 'lg';
type RecentItem = { slug: string; visitedAt: number };

function read<T>(key: string, fallback: T): T {
  if (typeof localStorage === 'undefined') return fallback;
  try {
    const raw = localStorage.getItem(key);
    if (raw === null) return fallback;
    return JSON.parse(raw) as T;
  } catch {
    return fallback;
  }
}

function write<T>(key: string, value: T): void {
  if (typeof localStorage === 'undefined') return;
  try {
    localStorage.setItem(key, JSON.stringify(value));
    localStorage.setItem('gccg:storage-version', String(STORAGE_VERSION));
  } catch {
    // 쿼터 초과 등 — recent를 축소 후 재시도
    try {
      const recent = read<RecentItem[]>('gccg:recent', []);
      if (recent.length > 0) {
        localStorage.setItem('gccg:recent', JSON.stringify(recent.slice(0, 3)));
        localStorage.setItem(key, JSON.stringify(value));
      }
    } catch {
      // 조용히 포기
    }
  }
}

export function getStorage() {
  return {
    bookmarks: {
      get(): string[] { return read<string[]>('gccg:bookmarks', []); },
      has(slug: string): boolean { return this.get().includes(slug); },
      toggle(slug: string): void {
        const cur = this.get();
        const i = cur.indexOf(slug);
        if (i >= 0) cur.splice(i, 1);
        else cur.push(slug);
        write('gccg:bookmarks', cur);
      },
      set(slugs: string[]): void { write('gccg:bookmarks', slugs); },
    },
    recent: {
      get(): RecentItem[] { return read<RecentItem[]>('gccg:recent', []); },
      visit(slug: string): void {
        const cur = this.get().filter((x) => x.slug !== slug);
        cur.unshift({ slug, visitedAt: Date.now() });
        if (cur.length > 10) cur.length = 10;
        write('gccg:recent', cur);
      },
    },
    theme: {
      get(): Theme { return read<Theme>('gccg:theme', 'system'); },
      set(t: Theme): void { write('gccg:theme', t); },
    },
    fontSize: {
      get(): FontSize { return read<FontSize>('gccg:font-size', 'md'); },
      set(s: FontSize): void { write('gccg:font-size', s); },
    },
  };
}
