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
  type Level5 = Map<string, DocEntry[]>;
  type Level4 = Map<string, Level5>;
  type Level3 = Map<string, Level4>;
  type Level2 = Map<string, Level3>;
  type Level1 = Map<string, Level2>;

  const bySubject: Level1 = new Map();

  for (const e of entries) {
    const subj = e.subject;
    const trk = e.track;
    const gwa = `${e.과목번호 ?? 0}. ${e.과목 ?? ''}`;
    const dae = `${e.대영역번호 ?? 0}. ${e.대영역 ?? ''}`;
    const jung = `${e.중영역번호 ?? 0}. ${e.중영역 ?? ''}`;
    if (!bySubject.has(subj)) bySubject.set(subj, new Map());
    const m1 = bySubject.get(subj)!;
    if (!m1.has(trk)) m1.set(trk, new Map());
    const m2 = m1.get(trk)!;
    if (!m2.has(gwa)) m2.set(gwa, new Map());
    const m3 = m2.get(gwa)!;
    if (!m3.has(dae)) m3.set(dae, new Map());
    const m4 = m3.get(dae)!;
    if (!m4.has(jung)) m4.set(jung, []);
    m4.get(jung)!.push(e);
  }

  const result: TreeNode[] = [];
  for (const [subj, m1] of bySubject) {
    const subjNode: TreeNode = { label: subj, children: [] };
    for (const [trk, m2] of m1) {
      const trkNode: TreeNode = { label: trk, children: [] };
      const gwas = [...m2.entries()].map(([label, m]) => ({
        num: parseInt(label) || 0,
        label,
        m,
      }));
      gwas.sort(sortByNum);
      for (const g of gwas) {
        const gwaNode: TreeNode = { label: g.label, children: [] };
        const daes = [...g.m.entries()].map(([label, m]) => ({
          num: parseInt(label) || 0,
          label,
          m,
        }));
        daes.sort(sortByNum);
        for (const d of daes) {
          const daeNode: TreeNode = { label: d.label, children: [] };
          const jungs = [...d.m.entries()].map(([label, arr]) => ({
            num: parseInt(label) || 0,
            label,
            arr,
          }));
          jungs.sort(sortByNum);
          for (const j of jungs) {
            const jungNode: TreeNode = { label: j.label, children: [] };
            j.arr.sort((a, b) => (a.세세번호 ?? 0) - (b.세세번호 ?? 0));
            for (const topic of j.arr) {
              jungNode.children!.push({
                label: `${topic.세세번호 ?? 0}. ${topic.title}`,
                slug: topic.slug,
              });
            }
            daeNode.children!.push(jungNode);
          }
          gwaNode.children!.push(daeNode);
        }
        trkNode.children!.push(gwaNode);
      }
      subjNode.children!.push(trkNode);
    }
    result.push(subjNode);
  }
  return result;
}
