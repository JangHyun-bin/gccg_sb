export const SUBJECT_MAP = {
  '정처산기': 'jeongcheosangi',
  '정처기': 'jeongcheogi',
  '독학사': 'dokhaksa',
} as const;

export const TRACK_MAP = {
  // 정처산기
  '필기': 'pilgi',
  '실기': 'silgi',
  // 독학사 — 실제 frontmatter 값 (primary)
  '전공심화(3과정)': '3dangye',
  '학위취득종합(4과정)': '4dangye',
  // 독학사 — 디렉토리/구어 이름 (backward compat)
  '3단계': '3dangye',
  '4단계': '4dangye',
} as const;

type SubjectKo = keyof typeof SUBJECT_MAP;
type TrackKo = keyof typeof TRACK_MAP;
type SubjectEn = (typeof SUBJECT_MAP)[SubjectKo];
type TrackEn = (typeof TRACK_MAP)[TrackKo];

// Reverse map — use canonical (shortest) Korean for each URL key
const SUBJECT_REV: Record<SubjectEn, SubjectKo> = {
  jeongcheosangi: '정처산기',
  jeongcheogi: '정처기',
  dokhaksa: '독학사',
};

// For tracks, multiple Korean values map to the same URL key.
// Canonical reverse uses the short directory form ('필기', '실기', '3단계', '4단계').
const TRACK_REV: Record<TrackEn, TrackKo> = {
  pilgi: '필기',
  silgi: '실기',
  '3dangye': '3단계',
  '4dangye': '4단계',
};

export function toUrlPath(subject: string, track: string, slug: string): string {
  const s = SUBJECT_MAP[subject as SubjectKo];
  const t = TRACK_MAP[track as TrackKo];
  if (!s || !t) {
    throw new Error(`Unknown subject/track: ${subject}/${track}`);
  }
  return `${s}/${t}/${slug}`;
}

export function fromUrlPath(
  subjectKey: string,
  trackKey: string,
): { subject: SubjectKo; track: TrackKo } | null {
  const subject = SUBJECT_REV[subjectKey as SubjectEn];
  const track = TRACK_REV[trackKey as TrackEn];
  if (!subject || !track) return null;
  return { subject, track };
}
