

import { readFile, writeFile } from 'node:fs/promises';

const SUBJECTS = [
  '소프트웨어설계',
  '소프트웨어개발',
  '데이터베이스구축',
  '프로그래밍언어활용',
  '정보시스템구축관리',
];

const md = await readFile('D:/HB/gccg_bible/gccg_sb/ref/정처기_출제기준.md', 'utf-8');

const pageBlocks = md.split(/^## p\.\d+$/m).slice(1);

const tree = new Map();

let curSubject = null;
let curMajor = null;
let curMinor = null;
let lastNum = { major: 0, minor: 0, sub: 0 };
let curDepth = null;

function ensureSubject(s) {
  if (!tree.has(s)) tree.set(s, new Map());
  return tree.get(s);
}
function ensureMajor(s, m) {
  const subj = ensureSubject(s);
  if (!subj.has(m)) subj.set(m, new Map());
  return subj.get(m);
}
function ensureMinor(s, m, n) {
  const maj = ensureMajor(s, m);
  if (!maj.has(n)) maj.set(n, []);
  return maj.get(n);
}
function addSub(s, m, n, sub) {
  const list = ensureMinor(s, m, n);
  if (!list.includes(sub)) list.push(sub);
}

for (const pageBody of pageBlocks) {
  const line = pageBody.replace(/\s+/g, ' ').trim();

  const headerIdx = line.indexOf('세세항목');
  let body = line;
  if (headerIdx >= 0) body = line.slice(headerIdx + '세세항목'.length).trim();

  const tokens = body.split(' ').filter(Boolean);

  let i = 0;
  while (i < tokens.length) {
    const tk = tokens[i];

    if (SUBJECTS.includes(tk) && tokens[i + 1] === '20') {

      if (curSubject !== tk) {
        curSubject = tk;
        curMajor = null;
        curMinor = null;
        curDepth = null;
        lastNum = { major: 0, minor: 0, sub: 0 };
      }
      ensureSubject(curSubject);
      i += 2;
      continue;
    }

    const numMatch = tk.match(/^(\d+)\.$/);
    if (numMatch) {
      const num = parseInt(numMatch[1], 10);

      let j = i + 1;
      const nameParts = [];
      while (j < tokens.length && !/^\d+\.$/.test(tokens[j]) && !(SUBJECTS.includes(tokens[j]) && tokens[j + 1] === '20')) {
        nameParts.push(tokens[j]);
        j++;
      }
      const name = nameParts.join(' ').trim();

      if (!curSubject) {

        i = j;
        continue;
      }

      let newDepth;
      if (curDepth === null) {
        newDepth = 'major';
      } else if (num === 1) {

        if (curDepth === 'major') newDepth = 'minor';
        else if (curDepth === 'minor') newDepth = 'sub';
        else newDepth = 'sub';
      } else {

        if (lastNum[curDepth] + 1 === num) {
          newDepth = curDepth;
        } else {

          newDepth = curDepth;
        }
      }

      if (newDepth === 'major') {
        curMajor = name;
        curMinor = null;
        lastNum.major = num;
        lastNum.minor = 0;
        lastNum.sub = 0;
        ensureMajor(curSubject, curMajor);
      } else if (newDepth === 'minor') {
        curMinor = name;
        if (curMajor) ensureMinor(curSubject, curMajor, curMinor);
        lastNum.minor = num;
        lastNum.sub = 0;
      } else if (newDepth === 'sub') {
        if (curMajor && curMinor) addSub(curSubject, curMajor, curMinor, name);
        lastNum.sub = num;
      }
      curDepth = newDepth;

      i = j;
      continue;
    }

    i++;
  }
}

const lines = [];
let totSub = 0,
  totMinor = 0,
  totMajor = 0;
for (const [subj, majors] of tree) {
  lines.push(`\n# ${subj}`);
  for (const [maj, minors] of majors) {
    totMajor++;
    lines.push(`\n## ${maj}`);
    for (const [min, subs] of minors) {
      totMinor++;
      lines.push(`\n### ${min}`);
      for (const sub of subs) {
        totSub++;
        lines.push(`- ${sub}`);
      }
    }
  }
}

await writeFile('D:/HB/gccg_bible/gccg_sb/ref/정처기_트리.md', lines.join('\n'), 'utf-8');
console.log(`\n=== 카운트 ===`);
console.log(`과목: ${tree.size}`);
console.log(`주요항목: ${totMajor}`);
console.log(`세부항목: ${totMinor}`);
console.log(`세세항목: ${totSub}`);
console.log(`\n저장: ref/정처기_트리.md`);
