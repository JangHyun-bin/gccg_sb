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

/** Entry shape as produced by Astro content collections (slug + data).
 *  Field names match the actual content schema (대영역, 중영역, not 대영역명/중영역명).
 */
export interface CollectionEntry {
  slug: string;
  data: {
    subject: string;
    track: string;
    대영역번호?: number;
    /** 대영역 label (schema field: 대영역) */
    대영역?: string;
    중영역번호?: number;
    /** 중영역 label (schema field: 중영역) */
    중영역?: string;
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
    const { subject, track, 대영역번호 = 0, 대영역 = '', 중영역번호 = 0, 중영역 = '', 세부번호, 세부명 = '', 세세번호 = 0, title } = entry.data;
    const 대영역명 = 대영역;
    const 중영역명 = 중영역;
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

