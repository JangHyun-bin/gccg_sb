import { describe, it, expect } from 'vitest';
import { SUBJECT_MAP, toUrlPath, fromUrlPath } from '~/lib/path-mapping';

describe('path-mapping: 정처기', () => {
  it('정처기 → jeongcheogi (SUBJECT_MAP)', () => {
    expect(SUBJECT_MAP['정처기']).toBe('jeongcheogi');
  });

  it('jeongcheogi → 정처기 (fromUrlPath reverse)', () => {
    const result = fromUrlPath('jeongcheogi', 'pilgi');
    expect(result?.subject).toBe('정처기');
  });

  it('기존 정처산기 매핑 영향 없음', () => {
    expect(SUBJECT_MAP['정처산기']).toBe('jeongcheosangi');
    const result = fromUrlPath('jeongcheosangi', 'pilgi');
    expect(result?.subject).toBe('정처산기');
  });
});
