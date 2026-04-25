import { readFile, readdir, stat } from 'node:fs/promises';
import { join } from 'node:path';

const ROOT = 'D:/HB/gccg_bible/gccg_sb/docs/정처기/필기';

const REQUIRED_SECTIONS = [
  /^## 1\. 학습 목표/m,
  /^## 2\. 개념 이해/m,
  /^## 3\. 심화/m,
  /^## 4\. 실무 적용/m,
  /^## 5\. 오개념 정복/m,
  /^## 6\. 기출[·\-]변형 문제/m,
  /^## 7\. 출제 트렌드 분석/m,
];

let total = 0, pass = 0, fail = 0;
const errors = [];

async function walk(dir) {
  const items = await readdir(dir);
  for (const item of items) {
    const full = join(dir, item);
    const s = await stat(full);
    if (s.isDirectory()) {
      await walk(full);
    } else if (item.endsWith('.md') && !item.startsWith('_')) {
      total++;
      const content = await readFile(full, 'utf-8');
      const missing = REQUIRED_SECTIONS.filter((re) => !re.test(content));
      const size = Buffer.byteLength(content, 'utf-8');
      const sizeOk = size >= 60 * 1024 && size <= 110 * 1024;
      if (missing.length === 0 && sizeOk) {
        pass++;
      } else {
        fail++;
        errors.push({
          file: full.replace(ROOT, ''),
          missing: missing.map((re) => re.source),
          size: `${(size / 1024).toFixed(1)} KB`,
          sizeOk,
        });
      }
    }
  }
}

try {
  await walk(ROOT);
} catch (e) {
  if (e.code === 'ENOENT') {
    console.log(`No 정처기 dir yet (${ROOT}). OK.`);
    process.exit(0);
  }
  throw e;
}

console.log(`\n=== Spec E section check ===`);
console.log(`Total: ${total}, Pass: ${pass}, Fail: ${fail}`);
if (errors.length) {
  for (const e of errors.slice(0, 20)) {
    console.log(`\n${e.file} (${e.size}, sizeOK=${e.sizeOk})`);
    e.missing.forEach((m) => console.log(`  missing: ${m}`));
  }
  if (errors.length > 20) console.log(`\n... and ${errors.length - 20} more`);
}
process.exit(fail > 0 ? 1 : 0);
