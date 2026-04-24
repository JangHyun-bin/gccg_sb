import { describe, it, expect } from 'vitest';
import { toUrlPath, fromUrlPath, SUBJECT_MAP, TRACK_MAP } from '~/lib/path-mapping';

describe('path-mapping', () => {
  it('toUrlPath: 정처산기/필기/slug → jeongcheosangi/pilgi/slug', () => {
    expect(toUrlPath('정처산기', '필기', '3_1_1_ide')).toBe('jeongcheosangi/pilgi/3_1_1_ide');
  });

  it('toUrlPath: 정처산기/실기/slug → jeongcheosangi/silgi/slug', () => {
    expect(toUrlPath('정처산기', '실기', 'silgi-slug')).toBe('jeongcheosangi/silgi/silgi-slug');
  });

  it('toUrlPath: 독학사/전공심화(3과정) → dokhaksa/3dangye (actual frontmatter value)', () => {
    expect(toUrlPath('독학사', '전공심화(3과정)', 'slug-x')).toBe('dokhaksa/3dangye/slug-x');
  });

  it('toUrlPath: 독학사/학위취득종합(4과정) → dokhaksa/4dangye (actual frontmatter value)', () => {
    expect(toUrlPath('독학사', '학위취득종합(4과정)', 'slug-y')).toBe('dokhaksa/4dangye/slug-y');
  });

  it('toUrlPath: 독학사/3단계 → dokhaksa/3dangye (backward compat)', () => {
    expect(toUrlPath('독학사', '3단계', 'slug-z')).toBe('dokhaksa/3dangye/slug-z');
  });

  it('toUrlPath: 알 수 없는 subject/track이면 throw', () => {
    expect(() => toUrlPath('unknown', '필기', 'slug')).toThrow();
    expect(() => toUrlPath('정처산기', 'unknown', 'slug')).toThrow();
  });

  it('fromUrlPath: jeongcheosangi/pilgi → 정처산기/필기', () => {
    expect(fromUrlPath('jeongcheosangi', 'pilgi')).toEqual({
      subject: '정처산기',
      track: '필기',
    });
  });

  it('fromUrlPath: dokhaksa/3dangye → 독학사/3단계 (canonical reverse)', () => {
    expect(fromUrlPath('dokhaksa', '3dangye')).toEqual({
      subject: '독학사',
      track: '3단계',
    });
  });

  it('fromUrlPath: 알 수 없는 키면 null', () => {
    expect(fromUrlPath('unknown', 'pilgi')).toBeNull();
    expect(fromUrlPath('jeongcheosangi', 'unknown')).toBeNull();
  });

  it('SUBJECT_MAP + TRACK_MAP 키 타입 확인', () => {
    expect(SUBJECT_MAP['정처산기']).toBe('jeongcheosangi');
    expect(TRACK_MAP['필기']).toBe('pilgi');
    expect(TRACK_MAP['전공심화(3과정)']).toBe('3dangye');
  });
});
