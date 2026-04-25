import { describe, it, expect } from 'vitest';
import { buildSubjectTree, type CollectionEntry } from '~/lib/tree-builder';

function makeEntry(overrides: Partial<CollectionEntry['data']> & { slug: string }): CollectionEntry {
  const { slug, ...data } = overrides;
  return {
    slug,
    data: {
      subject: '정처산기',
      track: '필기',
      title: '',
      ...data,
    },
  };
}

const sample: CollectionEntry[] = [
  makeEntry({
    slug: '3_1_1_ide',
    subject: '정처산기', track: '필기',
    대영역번호: 3, 대영역: '테스트 및 배포',
    중영역번호: 1, 중영역: 'App 테스트 수행',
    세세번호: 1, title: 'IDE 활용',
  }),
  makeEntry({
    slug: '3_1_2_debug',
    subject: '정처산기', track: '필기',
    대영역번호: 3, 대영역: '테스트 및 배포',
    중영역번호: 1, 중영역: 'App 테스트 수행',
    세세번호: 2, title: '디버깅',
  }),
  makeEntry({
    slug: '1_1_1_var',
    subject: '정처산기', track: '필기',
    대영역번호: 1, 대영역: '기본 문법',
    중영역번호: 1, 중영역: '변수',
    세세번호: 1, title: '변수',
  }),
];

describe('tree-builder (buildSubjectTree)', () => {
  it('subject → track → 대영역 → 중영역 → topic 트리 구성', () => {
    const tree = buildSubjectTree(sample);
    expect(tree.length).toBe(1);
    expect(tree[0].subject).toBe('정처산기');
    const pilgi = tree[0].tracks.find((t) => t.track === '필기')!;
    expect(pilgi).toBeDefined();
    expect(pilgi.대영역.length).toBe(2); // 대영역 1, 3
  });

  it('대영역 숫자 순 정렬', () => {
    const tree = buildSubjectTree(sample);
    const pilgi = tree[0].tracks.find((t) => t.track === '필기')!;
    expect(pilgi.대영역[0].번호).toBe(1);
    expect(pilgi.대영역[1].번호).toBe(3);
  });

  it('중영역 topics 숫자 순 정렬', () => {
    const tree = buildSubjectTree(sample);
    const pilgi = tree[0].tracks.find((t) => t.track === '필기')!;
    const dae3 = pilgi.대영역.find((d) => d.번호 === 3)!;
    const jung1 = dae3.중영역[0];
    expect(jung1.topics![0].slug).toBe('3_1_1_ide');
    expect(jung1.topics![1].slug).toBe('3_1_2_debug');
  });

  it('빈 배열이면 빈 트리', () => {
    expect(buildSubjectTree([])).toEqual([]);
  });

  it('실기 entry — 세세번호 없어도 중영역 topics 에 포함', () => {
    const silgi: CollectionEntry[] = [
      makeEntry({
        slug: '1_1_운영체제_기초_활용',
        subject: '정처산기', track: '실기',
        대영역번호: 1, 대영역: '응용 SW 기초 기술 활용',
        중영역번호: 1, 중영역: '운영체제 기초 활용하기',
        title: '운영체제 기초 활용',
      }),
    ];
    const tree = buildSubjectTree(silgi);
    const subj = tree[0];
    expect(subj.subject).toBe('정처산기');
    const trk = subj.tracks.find((t) => t.track === '실기')!;
    expect(trk).toBeDefined();
    const dae = trk.대영역[0];
    expect(dae.번호).toBe(1);
    const jung = dae.중영역[0];
    expect(jung.번호).toBe(1);
    expect(jung.topics![0].slug).toBe('1_1_운영체제_기초_활용');
    expect(jung.세부).toBeUndefined();
  });

  it('필기와 실기 혼합 entry 도 track 별 분리', () => {
    const mixed: CollectionEntry[] = [
      makeEntry({
        slug: 'pilgi-a', subject: '정처산기', track: '필기',
        대영역번호: 1, 대영역: 'X', 중영역번호: 1, 중영역: 'Y',
        세세번호: 1, title: '필기A',
      }),
      makeEntry({
        slug: 'silgi-z', subject: '정처산기', track: '실기',
        대영역번호: 1, 대영역: 'X', 중영역번호: 2, 중영역: 'Z',
        title: '실기Z',
      }),
    ];
    const tree = buildSubjectTree(mixed);
    const jeongsan = tree[0];
    expect(jeongsan.tracks.length).toBe(2);
    const pilgi = jeongsan.tracks.find((t) => t.track === '필기')!;
    const silgi = jeongsan.tracks.find((t) => t.track === '실기')!;
    expect(pilgi).toBeDefined();
    expect(silgi).toBeDefined();
    expect(pilgi.대영역[0].중영역[0].topics![0].slug).toBe('pilgi-a');
    expect(silgi.대영역[0].중영역[0].topics![0].slug).toBe('silgi-z');
  });

  it('정처기 4단 — 세부번호 있으면 세부 layer 생성', () => {
    const jeongcheogi: CollectionEntry[] = [
      makeEntry({
        slug: 'jcg-1', subject: '정처기', track: '필기',
        대영역번호: 1, 대영역: '소프트웨어 설계',
        중영역번호: 1, 중영역: '요구사항 확인',
        세부번호: 1, 세부명: '소프트웨어 생명주기',
        세세번호: 1, title: '폭포수 모델',
      }),
      makeEntry({
        slug: 'jcg-2', subject: '정처기', track: '필기',
        대영역번호: 1, 대영역: '소프트웨어 설계',
        중영역번호: 1, 중영역: '요구사항 확인',
        세부번호: 1, 세부명: '소프트웨어 생명주기',
        세세번호: 2, title: '나선형 모델',
      }),
    ];
    const tree = buildSubjectTree(jeongcheogi);
    const subj = tree[0];
    expect(subj.subject).toBe('정처기');
    const jung = subj.tracks[0].대영역[0].중영역[0];
    expect(jung.세부).toBeDefined();
    expect(jung.세부!.length).toBe(1);
    expect(jung.세부![0].name).toBe('소프트웨어 생명주기');
    expect(jung.세부![0].topics.length).toBe(2);
    expect(jung.세부![0].topics[0].slug).toBe('jcg-1');
    expect(jung.topics).toBeUndefined();
  });
});
