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

// ──────────────────────────────────────────────
// buildSubjectTree — structured tree (Spec E)
// ──────────────────────────────────────────────

export interface TopicNode {
  번호: number;
  name: string;
  slug: string;
}

export interface SeBuNode {
  번호: number;
  name: string;
  topics: TopicNode[];
}

export interface JungYeokNode {
  번호: number;
  name: string;
  topics?: TopicNode[];
  세부?: SeBuNode[];
}

export interface DaeYeokNode {
  번호: number;
  name: string;
  중영역: JungYeokNode[];
}

export interface TrackNode {
  track: string;
  대영역: DaeYeokNode[];
}

export interface SubjectNode {
  subject: string;
  tracks: TrackNode[];
}

/** Entry shape as produced by Astro content collections (slug + data). */
export interface CollectionEntry {
  slug: string;
  data: {
    subject: string;
    track: string;
    대영역번호?: number;
    대영역명?: string;
    중영역번호?: number;
    중영역명?: string;
    세부번호?: number;
    세부명?: string;
    세세번호?: number;
    세세명?: string;
    title: string;
    [key: string]: unknown;
  };
}

export function buildSubjectTree(entries: CollectionEntry[]): SubjectNode[] {
  const subjectMap = new Map<string, Map<string, Map<number, { node: DaeYeokNode; jungMap: Map<number, { node: JungYeokNode; sebuMap: Map<number, SeBuNode> }> }>>>();

  for (const entry of entries) {
    const { subject, track, 대영역번호 = 0, 대영역명 = '', 중영역번호 = 0, 중영역명 = '', 세부번호, 세부명 = '', 세세번호 = 0, title } = entry.data;
    const slug = entry.slug;

    if (!subjectMap.has(subject)) subjectMap.set(subject, new Map());
    const trackMap = subjectMap.get(subject)!;

    if (!trackMap.has(track)) trackMap.set(track, new Map());
    const daeMap = trackMap.get(track)!;

    if (!daeMap.has(대영역번호)) {
      daeMap.set(대영역번호, { node: { 번호: 대영역번호, name: 대영역명, 중영역: [] }, jungMap: new Map() });
    }
    const daeEntry = daeMap.get(대영역번호)!;

    if (!daeEntry.jungMap.has(중영역번호)) {
      const jungNode: JungYeokNode = { 번호: 중영역번호, name: 중영역명 };
      daeEntry.node.중영역.push(jungNode);
      daeEntry.jungMap.set(중영역번호, { node: jungNode, sebuMap: new Map() });
    }
    const jungEntry = daeEntry.jungMap.get(중영역번호)!;
    const jungNode = jungEntry.node;

    const topic: TopicNode = { 번호: 세세번호, name: title, slug };

    const has세부 = subject === '정처기' && 세부번호 != null;

    if (has세부) {
      // 4-level: push into 세부 layer
      if (!jungEntry.sebuMap.has(세부번호!)) {
        const sebuNode: SeBuNode = { 번호: 세부번호!, name: 세부명, topics: [] };
        if (!jungNode.세부) jungNode.세부 = [];
        jungNode.세부.push(sebuNode);
        jungEntry.sebuMap.set(세부번호!, sebuNode);
      }
      jungEntry.sebuMap.get(세부번호!)!.topics.push(topic);
    } else {
      // 3-level: push directly into 중영역.topics
      if (!jungNode.topics) jungNode.topics = [];
      jungNode.topics.push(topic);
    }
  }

  const result: SubjectNode[] = [];
  for (const [subject, trackMap] of subjectMap) {
    const tracks: TrackNode[] = [];
    for (const [track, daeMap] of trackMap) {
      const 대영역 = [...daeMap.values()]
        .sort((a, b) => a.node.번호 - b.node.번호)
        .map((d) => {
          d.node.중영역.sort((a, b) => a.번호 - b.번호);
          return d.node;
        });
      tracks.push({ track, 대영역 });
    }
    result.push({ subject, tracks });
  }
  return result;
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
