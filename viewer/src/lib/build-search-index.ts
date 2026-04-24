import FlexSearch from 'flexsearch';

export interface SearchDoc {
  slug: string;
  title: string;
  subject: string;
  track: string;
  과목?: string;
  대영역?: string;
  중영역?: string;
  tags: string[];
  body: string;
}

export interface SearchMeta {
  slug: string;
  title: string;
  subject: string;
  track: string;
  과목?: string;
  snippet?: string;
  // url은 postbuild 스크립트에서 path-mapping 적용 후 채움
  url?: string;
}

export function buildSearchIndex(docs: SearchDoc[]): {
  index: FlexSearch.Document<any>;
  meta: Record<string, SearchMeta>;
  serialized: Record<string, string>;
} {
  const index = new FlexSearch.Document({
    tokenize: 'forward',
    document: {
      id: 'id',
      index: [
        { field: 'title', tokenize: 'forward' },
        { field: 'tags', tokenize: 'forward' },
        { field: 'subjectPath', tokenize: 'forward' },
        { field: 'body', tokenize: 'forward' },
      ],
    },
  } as any);

  const meta: Record<string, SearchMeta> = {};

  docs.forEach((d, i) => {
    const id = String(i);
    const subjectPath = [d.과목, d.대영역, d.중영역].filter(Boolean).join(' ');
    const bodySummary = d.body.slice(0, 3000);
    (index as any).add({
      id,
      title: d.title,
      tags: d.tags.join(' '),
      subjectPath,
      body: bodySummary,
    });
    meta[id] = {
      slug: d.slug,
      title: d.title,
      subject: d.subject,
      track: d.track,
      과목: d.과목,
      snippet: bodySummary.slice(0, 120),
    };
  });

  // 직렬화 (빌드시 dist/search-index.json 쓰기용)
  const serialized: Record<string, string> = {};
  (index as any).export((key: string, data: string) => {
    serialized[key] = data;
  });

  return { index, meta, serialized };
}
