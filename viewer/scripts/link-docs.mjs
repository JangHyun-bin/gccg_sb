

import { symlink, lstat, readlink, mkdir, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const VIEWER_ROOT = resolve(__dirname, '..');
const CONTENT_DIR = resolve(VIEWER_ROOT, 'src', 'content');
const LINK = resolve(CONTENT_DIR, 'docs');
const TARGET = resolve(VIEWER_ROOT, '..', 'docs');
const RELATIVE_TARGET = '../../../docs';

if (!existsSync(TARGET)) {
  console.error(`ERROR: docs/ target not found at ${TARGET}`);
  process.exit(1);
}

await mkdir(CONTENT_DIR, { recursive: true });

try {
  const st = await lstat(LINK);
  if (st.isSymbolicLink()) {
    const current = await readlink(LINK);
    if (current === RELATIVE_TARGET || resolve(CONTENT_DIR, current) === TARGET) {
      console.log(`OK: ${LINK} already -> ${current}`);
      process.exit(0);
    }

    await rm(LINK);
  } else if (st.isDirectory()) {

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
