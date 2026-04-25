import { describe, it, expect } from 'vitest';
import { buildSubjectTree } from '../src/lib/tree-builder';

const fixture = [
  {
    slug: '1_1_1_1_플랫폼_기능_분석',
    data: {
      subject: '정처기',
      track: '필기',
      대영역번호: 1,
      대영역명: '소프트웨어설계',
      중영역번호: 1,
      중영역명: '요구사항 확인',
      세부번호: 1,
      세부명: '현행 시스템 분석',
      세세번호: 1,
      세세명: '플랫폼 기능 분석',
      title: '플랫폼 기능 분석',
    },
  },
  {
    slug: '1_1_1_2_플랫폼_성능_특성_분석',
    data: {
      subject: '정처기',
      track: '필기',
      대영역번호: 1,
      대영역명: '소프트웨어설계',
      중영역번호: 1,
      중영역명: '요구사항 확인',
      세부번호: 1,
      세부명: '현행 시스템 분석',
      세세번호: 2,
      세세명: '플랫폼 성능 특성 분석',
      title: '플랫폼 성능 특성 분석',
    },
  },
];

describe('tree-builder: 정처기 4단', () => {
  it('대영역 → 중영역 → 세부 → topic 4단 트리 생성', () => {
    const tree = buildSubjectTree(fixture as any);
    const 정처기 = tree.find((s: any) => s.subject === '정처기');
    expect(정처기).toBeDefined();
    const 필기 = 정처기!.tracks.find((t: any) => t.track === '필기');
    expect(필기).toBeDefined();
    const 대영역 = 필기!.대영역;
    expect(대영역).toHaveLength(1);
    expect(대영역[0].name).toBe('소프트웨어설계');
    const 중영역 = 대영역[0].중영역;
    expect(중영역).toHaveLength(1);
    expect(중영역[0].name).toBe('요구사항 확인');
    expect(중영역[0].세부).toBeDefined();
    expect(중영역[0].세부).toHaveLength(1);
    expect(중영역[0].세부![0].name).toBe('현행 시스템 분석');
    expect(중영역[0].세부![0].topics).toHaveLength(2);
  });

  it('정처산기 (3단) 트리 구조 영향 없음', () => {
    const sangi = [
      {
        slug: '1_1_1_운영체제_개념',
        data: {
          subject: '정처산기',
          track: '필기',
          대영역번호: 1,
          대영역명: '정보시스템기반기술',
          중영역번호: 1,
          중영역명: '운영체제 활용',
          title: '운영체제 개념',
        },
      },
    ];
    const tree = buildSubjectTree(sangi as any);
    const 정처산기 = tree.find((s: any) => s.subject === '정처산기');
    const 중 = 정처산기!.tracks[0].대영역[0].중영역[0];
    expect(중.topics).toHaveLength(1);
    expect(중.세부).toBeUndefined();
  });
});
