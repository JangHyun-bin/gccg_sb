import { describe, it, expect } from 'vitest';
import { checkLinks } from '~/lib/link-checker';

const entries = [
  { slug: 'a', related: ['b.md', 'c.md'], prev: undefined, next: 'b.md' },
  { slug: 'b', related: ['a.md'], prev: 'a.md', next: 'c.md' },
  { slug: 'c', related: [], prev: 'b.md', next: undefined },
];

describe('link-checker', () => {
  it('모든 링크 유효하면 빈 배열', () => {
    expect(checkLinks(entries)).toEqual([]);
  });
  it('존재하지 않는 related 링크 검출', () => {
    const bad = [...entries, { slug: 'd', related: ['ghost.md'], prev: undefined, next: undefined }];
    const errs = checkLinks(bad);
    expect(errs.length).toBe(1);
    expect(errs[0]).toMatchObject({ source: 'd', kind: 'related', target: 'ghost.md' });
  });
  it('존재하지 않는 prev/next 검출', () => {
    const bad = [{ slug: 'x', related: [], prev: 'ghost.md', next: 'also-ghost.md' }];
    const errs = checkLinks(bad);
    expect(errs.length).toBe(2);
    expect(errs.map((e) => e.kind).sort()).toEqual(['next', 'prev']);
  });
  it('null prev는 무시 (체인 시작)', () => {
    const entries2 = [{ slug: 'start', related: [], prev: null, next: 'second.md' }, { slug: 'second', related: [], prev: 'start.md', next: undefined }];
    expect(checkLinks(entries2)).toEqual([]);
  });
});
