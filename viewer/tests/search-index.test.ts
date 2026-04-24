import { describe, it, expect } from 'vitest';
import { buildSearchIndex, type SearchDoc } from '~/lib/build-search-index';

const docs: SearchDoc[] = [
  {
    slug: 's1', title: 'IDE 도구 활용', subject: '정처산기', track: '필기',
    과목: '정보시스템 기반 기술', 대영역: '테스트 및 배포', 중영역: 'App 테스트',
    tags: ['IDE', '테스트'],
    body: '통합개발환경 정의와 역할. IntelliJ, Eclipse, VSCode. 디버거 테스트 러너 통합.',
  },
  {
    slug: 's2', title: 'TCP/UDP', subject: '정처산기', track: '필기',
    과목: '정보시스템 기반 기술', 대영역: '네트워크', 중영역: '전송 계층',
    tags: ['TCP', 'UDP'],
    body: 'TCP는 연결지향 프로토콜. UDP는 비연결 프로토콜. 3-way handshake.',
  },
];

describe('build-search-index', () => {
  it('IDE 키워드로 s1 매칭', () => {
    const { index, meta } = buildSearchIndex(docs);
    const hits = (index as any).search('IDE');
    const slugs = hits.flatMap((h: any) => h.result).map((id: string) => meta[id].slug);
    expect(slugs).toContain('s1');
  });

  it('TCP 키워드로 s2 매칭', () => {
    const { index, meta } = buildSearchIndex(docs);
    const hits = (index as any).search('TCP');
    const slugs = hits.flatMap((h: any) => h.result).map((id: string) => meta[id].slug);
    expect(slugs).toContain('s2');
  });

  it('title 매칭: IDE 검색 시 title 포함한 s1이 결과에 있음', () => {
    const extra: SearchDoc[] = [
      ...docs,
      { slug: 's3', title: '디버깅', subject: '정처산기', track: '필기',
        과목: '정보시스템 기반 기술', 대영역: '테스트 및 배포', 중영역: 'App 테스트',
        tags: [], body: 'IDE를 사용한 디버깅.' },
    ];
    const { index, meta } = buildSearchIndex(extra);
    const hits = (index as any).search('IDE', { limit: 5 });
    const titleField = hits.find((h: any) => h.field === 'title');
    expect(titleField).toBeDefined();
    expect(titleField!.result.map((id: string) => meta[id].slug)).toContain('s1');
  });

  it('meta 각 항목에 slug/title/subject/track 포함', () => {
    const { meta } = buildSearchIndex(docs);
    const entries = Object.values(meta);
    expect(entries.length).toBe(2);
    for (const m of entries) {
      expect(m.slug).toBeTruthy();
      expect(m.title).toBeTruthy();
      expect(m.subject).toBeTruthy();
      expect(m.track).toBeTruthy();
    }
  });
});
