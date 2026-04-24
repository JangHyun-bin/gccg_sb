import { describe, it, expect, beforeEach, vi } from 'vitest';
import { getStorage, STORAGE_VERSION } from '~/lib/storage';

// localStorage mock
class MemoryStorage {
  private m = new Map<string, string>();
  getItem(k: string) { return this.m.has(k) ? this.m.get(k)! : null; }
  setItem(k: string, v: string) { this.m.set(k, v); }
  removeItem(k: string) { this.m.delete(k); }
  clear() { this.m.clear(); }
  get length() { return this.m.size; }
  key(i: number) { return [...this.m.keys()][i] ?? null; }
}

beforeEach(() => {
  vi.stubGlobal('localStorage', new MemoryStorage());
});

describe('storage', () => {
  it('bookmarks: 빈 배열 기본값', () => {
    expect(getStorage().bookmarks.get()).toEqual([]);
  });
  it('bookmarks: 추가/제거/토글', () => {
    const b = getStorage().bookmarks;
    b.toggle('slug-a');
    expect(b.get()).toEqual(['slug-a']);
    b.toggle('slug-b');
    expect(b.get()).toEqual(['slug-a', 'slug-b']);
    b.toggle('slug-a');
    expect(b.get()).toEqual(['slug-b']);
    expect(b.has('slug-b')).toBe(true);
    expect(b.has('slug-a')).toBe(false);
  });
  it('recent: 방문 시 중복 제거 + 최신 맨 앞', () => {
    const r = getStorage().recent;
    r.visit('a'); r.visit('b'); r.visit('c'); r.visit('a');
    expect(r.get().map((x) => x.slug)).toEqual(['a', 'c', 'b']);
  });
  it('recent: 최대 10개까지만', () => {
    const r = getStorage().recent;
    for (let i = 0; i < 15; i++) r.visit(`s${i}`);
    expect(r.get().length).toBe(10);
    expect(r.get()[0].slug).toBe('s14');
  });
  it('theme: 읽기/쓰기', () => {
    const t = getStorage().theme;
    expect(t.get()).toBe('system');
    t.set('dark');
    expect(t.get()).toBe('dark');
  });
  it('fontSize: 기본 md', () => {
    expect(getStorage().fontSize.get()).toBe('md');
  });
  it('version: 현재 버전 보증', () => {
    getStorage().bookmarks.toggle('a');
    expect(localStorage.getItem('gccg:storage-version')).toBe(String(STORAGE_VERSION));
  });
});
