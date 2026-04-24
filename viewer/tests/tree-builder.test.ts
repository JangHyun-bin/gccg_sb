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
});
