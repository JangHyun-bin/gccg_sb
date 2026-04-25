// Postbuild: walks content/docs, collects MVP-scoped topics, builds FlexSearch index,
// writes dist/search-index.json.
//
// Note: FlexSearch 0.7.x `index.export(callback)` is async — we collect all keys first
// via a Promise wrapper.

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
    // skip _outline / _meta and superpowers/ README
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
  // MVP scope: 정처산기 필기 + 실기, 정처기 필기 (Phase 1.3~)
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

// Build index (in-memory)
const { index, meta } = buildSearchIndex(docs);

// Enrich meta with URLs
for (const id of Object.keys(meta)) {
  const m = meta[id];
  try {
    m.url = '/' + toUrlPath(m.subject, m.track, m.slug);
  } catch {
    m.url = '#';
  }
}

// Export index — FlexSearch 0.7.x uses callback that fires multiple times for each key.
// Wrap in a Promise that resolves after "store" key fires (always last per FlexSearch source).
// Safer: collect all keys, then resolve on next microtask after export call.
const serialized = await new Promise((resolve) => {
  const out = {};
  index.export((key, data) => {
    out[key] = data;
  });
  // export schedules async writes; give them a tick
  setTimeout(() => resolve(out), 500);
});

await mkdir(DIST, { recursive: true });
const payload = { meta, index: serialized };
const outPath = join(DIST, 'search-index.json');
await writeFile(outPath, JSON.stringify(payload));

const bytes = JSON.stringify(payload).length;
console.log(`Search index written: ${docs.length} docs, ${Object.keys(serialized).length} index keys, ${(bytes / 1024).toFixed(1)} KB uncompressed`);
