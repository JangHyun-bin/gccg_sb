// Prebuild: walks content/docs MVP scope, verifies related/prev/next targets exist.
// Exits non-zero if broken links found.

import { readdir, readFile } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import matter from 'gray-matter';
import { checkLinks } from '../src/lib/link-checker.ts';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DOCS = join(__dirname, '..', 'src', 'content', 'docs');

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

const items = [];
for await (const file of walk(DOCS)) {
  const raw = await readFile(file, 'utf8');
  const { data } = matter(raw);
  if (!data.slug) continue;
  if (data.status && data.status !== 'generated') continue;
  // MVP scope: 정처산기 필기 + 실기, 정처기 필기 (Phase 1.3~)
  const inMvpScope =
    (data.subject === '정처산기' && (data.track === '필기' || data.track === '실기')) ||
    (data.subject === '정처기' && data.track === '필기');
  if (!inMvpScope) continue;
  items.push({
    slug: data.slug,
    related: data.related ?? [],
    prev: data.prev,
    next: data.next,
  });
}

const errors = checkLinks(items);
if (errors.length > 0) {
  console.error(`Link check FAILED — ${errors.length} broken link(s):`);
  for (const e of errors) console.error(`  [${e.kind}] ${e.source} → ${e.target}`);
  process.exit(1);
}
console.log(`Link check OK — ${items.length} entries, 0 errors`);
