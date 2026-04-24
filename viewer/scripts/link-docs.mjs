// Prebuild: ensure viewer/src/content/docs is a symlink to ../../../docs.
// Local Windows dev creates a junction via scripts/viewer_link_docs.py (Makefile target).
// On Vercel (Linux), git checkout doesn't contain the junction (it's gitignored), so this
// script creates a real symlink before astro build runs.
//
// Idempotent: if the link/dir already exists and resolves correctly, exit 0.

import { symlink, lstat, readlink, mkdir, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const VIEWER_ROOT = resolve(__dirname, '..');
const CONTENT_DIR = resolve(VIEWER_ROOT, 'src', 'content');
const LINK = resolve(CONTENT_DIR, 'docs');
const TARGET = resolve(VIEWER_ROOT, '..', 'docs');
const RELATIVE_TARGET = '../../../docs'; // relative so symlink is portable

if (!existsSync(TARGET)) {
  console.error(`ERROR: docs/ target not found at ${TARGET}`);
  process.exit(1);
}

// Ensure parent dir exists
await mkdir(CONTENT_DIR, { recursive: true });

// Already linked correctly?
try {
  const st = await lstat(LINK);
  if (st.isSymbolicLink()) {
    const current = await readlink(LINK);
    if (current === RELATIVE_TARGET || resolve(CONTENT_DIR, current) === TARGET) {
      console.log(`OK: ${LINK} already -> ${current}`);
      process.exit(0);
    }
    // Stale symlink — remove and recreate
    await rm(LINK);
  } else if (st.isDirectory()) {
    // Real directory (copy fallback from local Windows dev or stale). Leave alone —
    // astro collection will read from it. This happens when Python fallback ran locally.
    console.log(`OK: ${LINK} is a real directory (copy fallback)`);
    process.exit(0);
  } else {
    await rm(LINK);
  }
} catch (e) {
  if (e && e.code !== 'ENOENT') throw e;
}

await symlink(RELATIVE_TARGET, LINK, 'dir');
console.log(`Symlinked ${LINK} -> ${RELATIVE_TARGET}`);
