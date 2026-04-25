// 정처기 출제기준 raw.json → 4단 트리 (순서 기반 정확 분류)
// Note: raw.json stores all text per page in one node (all x=112, not per-column).
// Strategy:
//   Two-pass approach using double-1 lookahead depth heuristic.
//   Pass 1: track major/minor state page-by-page (fullDepth) to build
//           per-subject cleaned streams (page-context repeats removed).
//   Pass 2: parse cleaned streams with double-1 lookahead for accurate depth.
import { readFile, writeFile } from 'node:fs/promises';

const REF = 'D:/HB/gccg_bible/gccg_sb/ref';
const raw = JSON.parse(await readFile(`${REF}/정처기_출제기준.raw.json`, 'utf-8'));

const SUBJECTS = [
  '소프트웨어설계', '소프트웨어개발', '데이터베이스구축',
  '프로그래밍언어활용', '정보시스템구축관리',
];

const HEADER_WORDS = new Set([
  '필기과목명', '문제수', '주요항목', '세부항목', '세세항목',
  '직무분야', '정보통신', '중직무분야', '정보기술', '자격종목',
  '정보처리기사', '적용기간', '검정방법', '객관식', '시험시간',
]);

const FILGI_PAGES = raw.filter(p =>
  p.page <= 10 && !(p.texts[0]?.text || '').includes('출 제 기 준 ( 실 기 )')
);

const isItemStart = (t) => /^\d+[.]\s/.test(t) || /^\d+\s\S/.test(t);
const isSkip = (t) =>
  !t || HEADER_WORDS.has(t) || t === '20' || t === '100'
  || /^\d{4}/.test(t) || t.startsWith('~') || t.startsWith('○')
  || t.includes('출 제 기 준') || t.startsWith('2시간');

function getNum(t) { const m = t?.match(/^(\d+)/); return m ? parseInt(m[1]) : null; }
function getName(t) { const m = t?.match(/^\d+[.\s]\s*(.*)/); return m ? m[1].trim() : null; }

// Extract page items, merging continuation lines
function getPageBlocks(page) {
  const pageItems = [];
  for (const rawLine of (page.texts[0]?.text || '').split('\n')) {
    const t = rawLine.trim();
    if (isSkip(t)) continue;
    if (SUBJECTS.includes(t)) { pageItems.push({ type: 'subject', text: t }); continue; }
    if (isItemStart(t)) { pageItems.push({ type: 'item', text: t }); continue; }
    if (pageItems.length > 0 && pageItems[pageItems.length - 1].type === 'item') pageItems[pageItems.length - 1].text += t;
  }
  const blocks = []; let cur = null;
  for (const item of pageItems) {
    if (item.type === 'subject') { if (cur) blocks.push(cur); cur = { subj: item.text, items: [] }; }
    else if (cur) cur.items.push(item.text);
  }
  if (cur) blocks.push(cur);
  return blocks;
}

// Full depth determination with double-1 lookahead (used in both Pass 1 and Pass 2)
function fullDepth(num, curDepth, lastNum, nextNum, nextNextNum) {
  if (curDepth === null) return 'major';
  const nextIsOne = nextNum === 1;
  const doubleOne = nextIsOne && nextNextNum === 1;

  if (num === 1) {
    if (curDepth === 'major') return 'minor';
    if (curDepth === 'minor') return 'sub';
    // curDepth === 'sub': num=1 at sub level
    // If next item is also 1. → this is a new minor (not sub), e.g. "1. 시스템카탈로그와 뷰" → "1. 데이터모델링 및 설계"
    if (nextIsOne) return 'minor';
    return 'sub';
  }
  if (curDepth === 'sub' || curDepth === 'minor') {
    if (nextIsOne) {
      // doubleOne (next=1, nextNext=1) is a strong signal for MAJOR only when num confirms it
      if (doubleOne && lastNum.major + 1 === num) return 'major';
      if (curDepth === 'sub') {
        if (lastNum.minor + 1 === num && !(lastNum.major + 1 === num && lastNum.minor === 0)) return 'minor';
        if (lastNum.major + 1 === num) return 'major';
        return 'minor';
      }
      if (lastNum.major + 1 === num) return 'major';
      return 'minor';
    }
    if (curDepth === 'sub') {
      if (lastNum.sub + 1 === num) return 'sub';
      if (lastNum.minor + 1 === num) return 'minor';
      if (lastNum.major + 1 === num && lastNum.minor > 0) return 'major';
      return 'sub';
    }
    if (curDepth === 'minor') {
      if (lastNum.major + 1 === num) return 'major';
      if (lastNum.minor + 1 === num) return 'minor';
      return 'minor';
    }
  }
  return curDepth;
}

console.log('파싱 시작 (순서 기반, double-1 lookahead, two-pass)');

// PASS 1: Process page by page, tracking major/minor state.
// At each new page block for the same subject, skip items that match curMajor/curMinor.
// Build per-subject cleaned item lists.
// Uses fullDepth (double-1 lookahead) so cMajor/cMinor are tracked accurately.

const subjState = {}; // subjectName → {cMajor, cMinor, cDepth, cLast}
const subjClean = {}; // subjectName → [clean item texts]

for (const page of FILGI_PAGES) {
  for (const block of getPageBlocks(page)) {
    const { subj, items } = block;
    if (!subjState[subj]) {
      subjState[subj] = { cMajor: null, cMinor: null, cDepth: null, cLast: { major: 0, minor: 0, sub: 0 } };
      subjClean[subj] = [];
    }
    const state = subjState[subj];
    const clean = subjClean[subj];

    // At page start (not first time we see this subject), skip context repeats:
    // Skip the first item if it matches state.cMajor,
    // and the second item if it matches state.cMinor.
    let itemOffset = 0;
    if (state.cMajor !== null) { // not first page for this subject
      if (items.length > 0 && getName(items[0]) === state.cMajor) {
        itemOffset = 1; // skip major repeat
        if (items.length > 1 && state.cMinor && getName(items[1]) === state.cMinor) {
          itemOffset = 2; // skip minor repeat too
        }
      }
    }

    for (let i = itemOffset; i < items.length; i++) {
      const text = items[i];
      const num = getNum(text);
      const name = getName(text);
      if (num === null || !name) continue;
      const nextNum = i + 1 < items.length ? getNum(items[i + 1]) : null;
      const nextNextNum = i + 2 < items.length ? getNum(items[i + 2]) : null;

      const newDepth = fullDepth(num, state.cDepth, state.cLast, nextNum, nextNextNum);

      if (newDepth === 'major') {
        state.cMajor = name; state.cMinor = null;
        state.cLast.major = num; state.cLast.minor = 0; state.cLast.sub = 0;
      } else if (newDepth === 'minor') {
        state.cMinor = name;
        state.cLast.minor = num; state.cLast.sub = 0;
      } else {
        state.cLast.sub = num;
      }
      state.cDepth = newDepth;

      clean.push(text);
    }
  }
}

// PASS 2: Parse each subject's cleaned stream with double-1 lookahead.
const tree = {};
for (const subj of SUBJECTS) {
  const items = subjClean[subj] || [];
  tree[subj] = {};
  let cMajor = null, cMinor = null, cDepth = null;
  let cLast = { major: 0, minor: 0, sub: 0 };

  for (let i = 0; i < items.length; i++) {
    const num = getNum(items[i]);
    const name = getName(items[i]);
    if (num === null || !name) continue;
    const nextNum = i + 1 < items.length ? getNum(items[i + 1]) : null;
    const nextNextNum = i + 2 < items.length ? getNum(items[i + 2]) : null;
    const newDepth = fullDepth(num, cDepth, cLast, nextNum, nextNextNum);
    if (newDepth === 'major') {
      cMajor = name; cMinor = null;
      cLast.major = num; cLast.minor = 0; cLast.sub = 0;
      if (!tree[subj][cMajor]) tree[subj][cMajor] = {};
    } else if (newDepth === 'minor') {
      if (!cMajor) continue;
      cMinor = name;
      cLast.minor = num; cLast.sub = 0;
      if (!tree[subj][cMajor][cMinor]) tree[subj][cMajor][cMinor] = [];
    } else {
      if (!cMajor || !cMinor) continue;
      const list = tree[subj][cMajor][cMinor];
      if (!list.includes(name)) list.push(name);
      cLast.sub = num;
    }
    cDepth = newDepth;
  }
}

// Dump results
const lines = [];
let totMajor = 0, totMinor = 0, totSub = 0;
for (const subj of SUBJECTS) {
  const majors = tree[subj] || {};
  const majorKeys = Object.keys(majors);
  lines.push(`\n# ${subj} (${majorKeys.length} 주요)`);
  for (const maj of majorKeys) {
    totMajor++;
    lines.push(`\n## ${maj}`);
    for (const [min, subs] of Object.entries(majors[maj])) {
      totMinor++;
      lines.push(`\n### ${min} (${subs.length} 세세)`);
      for (const s of subs) { totSub++; lines.push(`- ${s}`); }
    }
  }
}
await writeFile(`${REF}/정처기_트리_v2.md`, lines.join('\n'), 'utf-8');
await writeFile(`${REF}/정처기_트리.json`, JSON.stringify(tree, null, 2), 'utf-8');

console.log(`\n과목: ${SUBJECTS.filter(s => Object.keys(tree[s] || {}).length > 0).length}, 주요: ${totMajor}, 세부: ${totMinor}, 세세: ${totSub}`);
console.log('저장: ref/정처기_트리_v2.md, ref/정처기_트리.json');
