export interface DocEntry {
  subject: string;
  track: string;
  과목?: string;
  과목번호?: number;
  대영역?: string;
  대영역번호?: number;
  중영역?: string;
  중영역번호?: number;
  세세번호?: number;
  slug: string;
  title: string;
}

export interface TreeNode {
  label: string;
  slug?: string;
  urlPath?: string;
  children?: TreeNode[];
}

const sortByNum = (a: { num?: number }, b: { num?: number }) =>
  (a.num ?? 0) - (b.num ?? 0);

export function buildTree(entries: DocEntry[]): TreeNode[] {
  // 트랙이 '필기' 인 경우: subject → track → 과목 → 대 → 중 → 세세 leaf (기존)
  // 트랙이 '실기' 등: subject → track → 대 → 중 leaf (과목/세세 생략)

  type LeafBucket = DocEntry[];
  // nested maps keyed by label string
  const bySubject = new Map<string, Map<string, Map<string, Map<string, Map<string, Map<string, LeafBucket>>>>>>();

  function pathFor(e: DocEntry): string[] {
    const subj = e.subject;
    const trk = e.track;
    // 필기 는 과목 layer, 그 외는 과목 label 을 빈 문자열 로 통합
    const hasGwa = e.과목번호 !== undefined || (e.과목 ?? '') !== '';
    const gwa = hasGwa ? `${e.과목번호 ?? 0}. ${e.과목 ?? ''}` : '';
    const dae = `${e.대영역번호 ?? 0}. ${e.대영역 ?? ''}`;
    const jung = `${e.중영역번호 ?? 0}. ${e.중영역 ?? ''}`;
    return [subj, trk, gwa, dae, jung];
  }

  for (const e of entries) {
    const [subj, trk, gwa, dae, jung] = pathFor(e);
    if (!bySubject.has(subj)) bySubject.set(subj, new Map());
    const m1 = bySubject.get(subj)!;
    if (!m1.has(trk)) m1.set(trk, new Map());
    const m2 = m1.get(trk)!;
    if (!m2.has(gwa)) m2.set(gwa, new Map());
    const m3 = m2.get(gwa)!;
    if (!m3.has(dae)) m3.set(dae, new Map());
    const m4 = m3.get(dae)!;
    if (!m4.has(jung)) m4.set(jung, new Map());
    const m5 = m4.get(jung)!;
    const key = e.slug; // 세세번호 없는 실기 대비 slug key 사용
    if (!m5.has(key)) m5.set(key, []);
    m5.get(key)!.push(e);
  }

  const result: TreeNode[] = [];
  for (const [subj, m1] of bySubject) {
    const subjNode: TreeNode = { label: subj, children: [] };
    for (const [trk, m2] of m1) {
      const trkNode: TreeNode = { label: trk, children: [] };
      // 과목 layer: 빈 라벨(gwa='') 은 생략하고 하위(대영역) 를 track 바로 아래로
      const gwas = [...m2.entries()].map(([label, m]) => ({
        num: parseInt(label) || 0,
        label,
        m,
        skip: label === '',
      }));
      gwas.sort(sortByNum);
      for (const g of gwas) {
        const daesParent = g.skip ? trkNode : ((): TreeNode => {
          const n: TreeNode = { label: g.label, children: [] };
          trkNode.children!.push(n);
          return n;
        })();

        const daes = [...g.m.entries()].map(([label, m]) => ({
          num: parseInt(label) || 0,
          label,
          m,
        }));
        daes.sort(sortByNum);
        for (const d of daes) {
          const daeNode: TreeNode = { label: d.label, children: [] };
          const jungs = [...d.m.entries()].map(([label, m]) => ({
            num: parseInt(label) || 0,
            label,
            m,
          }));
          jungs.sort(sortByNum);
          for (const j of jungs) {
            // 중영역 하위 엔트리 수집
            const bucket: DocEntry[] = [];
            for (const arr of j.m.values()) bucket.push(...arr);
            bucket.sort((a, b) => (a.세세번호 ?? 0) - (b.세세번호 ?? 0));

            // 세세번호 있는 항목이 하나라도 있으면 중영역은 branch, 세세 leaf 로 내려감
            const hasSesae = bucket.some((e) => e.세세번호 !== undefined);
            if (hasSesae) {
              const jungNode: TreeNode = { label: j.label, children: [] };
              for (const topic of bucket) {
                jungNode.children!.push({
                  label: `${topic.세세번호 ?? 0}. ${topic.title}`,
                  slug: topic.slug,
                });
              }
              daeNode.children!.push(jungNode);
            } else {
              // 세세 없음 — 중영역 자체가 leaf. 같은 중영역에 여러 entry 면 복수 leaf.
              for (const topic of bucket) {
                daeNode.children!.push({
                  label: topic.title ? `${j.label} — ${topic.title}` : j.label,
                  slug: topic.slug,
                });
              }
            }
          }
          daesParent.children!.push(daeNode);
        }
      }
      subjNode.children!.push(trkNode);
    }
    result.push(subjNode);
  }
  return result;
}
