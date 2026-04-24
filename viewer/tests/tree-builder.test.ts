import { describe, it, expect } from 'vitest';
import { buildTree, type DocEntry } from '~/lib/tree-builder';

const sample: DocEntry[] = [
  { subject: '정처산기', track: '필기', 과목: '정보시스템 기반 기술', 과목번호: 1,
    대영역: '테스트 및 배포', 대영역번호: 3, 중영역: 'App 테스트 수행', 중영역번호: 1,
    세세번호: 1, slug: '3_1_1_ide', title: 'IDE 활용' },
  { subject: '정처산기', track: '필기', 과목: '정보시스템 기반 기술', 과목번호: 1,
    대영역: '테스트 및 배포', 대영역번호: 3, 중영역: 'App 테스트 수행', 중영역번호: 1,
    세세번호: 2, slug: '3_1_2_debug', title: '디버깅' },
  { subject: '정처산기', track: '필기', 과목: '프로그래밍언어 활용', 과목번호: 2,
    대영역: '기본 문법', 대영역번호: 1, 중영역: '변수', 중영역번호: 1,
    세세번호: 1, slug: '1_1_1_var', title: '변수' },
];

describe('tree-builder', () => {
  it('subject → track → 과목 → 대영역 → 중영역 → topic 트리 구성', () => {
    const tree = buildTree(sample);
    expect(tree.length).toBe(1);
    expect(tree[0].label).toBe('정처산기');
    const pilgi = tree[0].children!.find((c) => c.label === '필기')!;
    expect(pilgi.children!.length).toBe(2); // 과목 1, 과목 2
    const subject1 = pilgi.children!.find((c) => c.label.startsWith('1.'))!;
    expect(subject1.children![0].label).toMatch(/^3\./); // 대영역 3
  });

  it('동일 세세번호끼리 숫자 순 정렬', () => {
    const tree = buildTree(sample);
    const topics = tree[0].children!
      .find((c) => c.label === '필기')!
      .children!.find((c) => c.label.startsWith('1.'))!
      .children![0].children![0].children!;
    expect(topics[0].slug).toBe('3_1_1_ide');
    expect(topics[1].slug).toBe('3_1_2_debug');
  });

  it('빈 배열이면 빈 트리', () => {
    expect(buildTree([])).toEqual([]);
  });

  it('세세번호 없으면 중영역이 leaf (실기 케이스)', () => {
    const silgi: DocEntry[] = [
      {
        subject: '정처산기',
        track: '실기',
        대영역: '응용 SW 기초 기술 활용',
        대영역번호: 1,
        중영역: '운영체제 기초 활용하기',
        중영역번호: 1,
        slug: '1_1_운영체제_기초_활용',
        title: '운영체제 기초 활용',
        // 과목/과목번호/세세번호 없음
      },
    ];
    const tree = buildTree(silgi);
    const subj = tree[0];
    expect(subj.label).toBe('정처산기');
    const trk = subj.children!.find((c) => c.label === '실기')!;
    expect(trk).toBeDefined();

    // 실기에서는 과목 level 이 없어야 함 — 대영역이 track 바로 아래
    const dae = trk.children![0];
    expect(dae.label).toMatch(/^1\./);
    const jung = dae.children![0];
    expect(jung.label).toMatch(/^1\./);
    // 중영역 노드 자체가 leaf (children 비어있고 slug 있음)
    expect(jung.slug).toBe('1_1_운영체제_기초_활용');
    expect(jung.children).toBeUndefined();
  });

  it('필기와 실기 혼합 entry 도 올바르게 분기', () => {
    const mixed: DocEntry[] = [
      // 필기
      { subject: '정처산기', track: '필기', 과목: 'A', 과목번호: 1,
        대영역: 'X', 대영역번호: 1, 중영역: 'Y', 중영역번호: 1,
        세세번호: 1, slug: 'pilgi-a', title: '필기A' },
      // 실기
      { subject: '정처산기', track: '실기',
        대영역: 'X', 대영역번호: 1, 중영역: 'Z', 중영역번호: 2,
        slug: 'silgi-z', title: '실기Z' },
    ];
    const tree = buildTree(mixed);
    const jeongsan = tree[0];
    expect(jeongsan.children!.length).toBe(2); // 필기 + 실기
    const pilgi = jeongsan.children!.find((c) => c.label === '필기')!;
    const silgi = jeongsan.children!.find((c) => c.label === '실기')!;
    expect(pilgi).toBeDefined();
    expect(silgi).toBeDefined();
    // 필기 쪽은 과목 layer 존재
    expect(pilgi.children![0].label).toMatch(/^1\. /);
    // 실기 쪽은 과목 생략, 대영역이 첫 자식
    expect(silgi.children![0].label).toMatch(/^1\./);
  });
});
