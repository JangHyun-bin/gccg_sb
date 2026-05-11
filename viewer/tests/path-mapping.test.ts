import { describe, it, expect } from 'vitest';
import { toUrlPath, fromUrlPath, SUBJECT_MAP, TRACK_MAP } from '~/lib/path-mapping';

describe('path-mapping', () => {
  it('toUrlPath: 정처산기/필기/slug → jeongcheosangi/pilgi/slug', () => {
    expect(toUrlPath('정처산기', '필기', '3_1_1_ide')).toBe('jeongcheosangi/pilgi/3_1_1_ide');
  });

  it('toUrlPath: 정처산기/실기/slug → jeongcheosangi/silgi/slug', () => {
    expect(toUrlPath('정처산기', '실기', 'silgi-slug')).toBe('jeongcheosangi/silgi/silgi-slug');
  });

  it('toUrlPath: 정처기/필기/slug → jeongcheogi/pilgi/slug', () => {
    expect(toUrlPath('정처기', '필기', '1_1_1_1_플랫폼')).toBe('jeongcheogi/pilgi/1_1_1_1_플랫폼');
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

  it('fromUrlPath: jeongcheogi/pilgi → 정처기/필기', () => {
    expect(fromUrlPath('jeongcheogi', 'pilgi')).toEqual({
      subject: '정처기',
      track: '필기',
    });
  });

  it('fromUrlPath: 알 수 없는 키면 null', () => {
    expect(fromUrlPath('unknown', 'pilgi')).toBeNull();
    expect(fromUrlPath('jeongcheosangi', 'unknown')).toBeNull();
  });

  it('SUBJECT_MAP + TRACK_MAP 키 타입 확인', () => {
    expect(SUBJECT_MAP['정처산기']).toBe('jeongcheosangi');
    expect(SUBJECT_MAP['정처기']).toBe('jeongcheogi');
    expect(TRACK_MAP['필기']).toBe('pilgi');
    expect(TRACK_MAP['실기']).toBe('silgi');
  });
});
