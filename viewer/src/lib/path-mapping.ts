export const SUBJECT_MAP = {
  '정처산기': 'jeongcheosangi',
  '정처기': 'jeongcheogi',
} as const;

export const TRACK_MAP = {
  '필기': 'pilgi',
  '실기': 'silgi',
} as const;

type SubjectKo = keyof typeof SUBJECT_MAP;
type TrackKo = keyof typeof TRACK_MAP;
type SubjectEn = (typeof SUBJECT_MAP)[SubjectKo];
type TrackEn = (typeof TRACK_MAP)[TrackKo];

const SUBJECT_REV: Record<SubjectEn, SubjectKo> = {
  jeongcheosangi: '정처산기',
  jeongcheogi: '정처기',
};

const TRACK_REV: Record<TrackEn, TrackKo> = {
  pilgi: '필기',
  silgi: '실기',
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
