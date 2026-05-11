

import { readdir, readFile, writeFile, mkdir } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import matter from 'gray-matter';
import { buildSearchIndex } from '../src/lib/build-search-index.ts';
import { toUrlPath } from '../src/lib/path-mapping.ts';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DOCS = join(__dirname, '..', 'src', 'content', 'docs');
const DIST = join(__dirname, '..', 'dist');

async function* walk(dir) {
  const entries = await readdir(dir, { withFileTypes: true });
  for (const e of entries) {

    if (e.name.startsWith('_')) continue;
    const p = join(dir, e.name);
    if (e.isDirectory()) {
      if (e.name === 'superpowers') continue;
      yield* walk(p);
    } else if (e.name.endsWith('.md')) {
      yield p;
    }
  }
}

const docs = [];
for await (const file of walk(DOCS)) {
  const raw = await readFile(file, 'utf8');
  const { data, content } = matter(raw);
  if (!data.slug || !data.title) continue;
  if (data.status && data.status !== 'generated') continue;

  const inMvpScope =
    (data.subject === '정처산기' && (data.track === '필기' || data.track === '실기')) ||
    (data.subject === '정처기' && data.track === '필기');
  if (!inMvpScope) continue;
  docs.push({
    slug: data.slug,
    title: data.title,
    subject: data.subject,
    track: data.track,
    과목: data.과목,
    대영역: data.대영역,
    중영역: data.중영역,
    tags: data.tags ?? [],
    body: content.slice(0, 3000),
  });
}

const { index, meta } = buildSearchIndex(docs);

for (const id of Object.keys(meta)) {
  const m = meta[id];
  try {
    m.url = '/' + toUrlPath(m.subject, m.track, m.slug);
  } catch {
    m.url = '#';
  }
}

const serialized = await new Promise((resolve) => {
  const out = {};
  index.export((key, data) => {
    out[key] = data;
  });

  setTimeout(() => resolve(out), 500);
});

await mkdir(DIST, { recursive: true });
const payload = { meta, index: serialized };
const outPath = join(DIST, 'search-index.json');
await writeFile(outPath, JSON.stringify(payload));

const bytes = JSON.stringify(payload).length;
console.log(`Search index written: ${docs.length} docs, ${Object.keys(serialized).length} index keys, ${(bytes / 1024).toFixed(1)} KB uncompressed`);
