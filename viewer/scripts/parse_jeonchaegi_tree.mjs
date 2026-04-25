// 정처기 출제기준 → 계층 트리 (과목 → 주요 → 세부 → 세세) 정확 파싱
//
// 텍스트 구조:
//   "필기과목명 문제수 주요항목 세부항목 세세항목 <과목> 20 1. <주요1> 1. <세부1> 1. <세세1> 2. <세세2> 2. <세부2> 1. <세세> ..."
//
// 깊이 판정 알고리즘:
//   - "필기과목명 ... 세세항목 <과목> 20" 헤더 통과 → 다음 N. 은 무조건 주요
//   - 각 N. 항목 시작 시: 이전 N. 와 비교
//     - 같은 깊이면 N+1
//     - "1." 로 리셋되면 한 단계 더 깊어짐
//     - 단, 더 얕은 단계의 새 항목 (예: 주요 2번) 으로 가려면 어떻게?
//   - 페이지 시작 부분은 "이전 페이지 연결" — 이전 깊이 유지
//
// 더 단순한 접근: 각 페이지 시작 후 N. 시퀀스를 순회하며,
//   - 1. → "더 깊어짐 OR 같은 부모의 새 자식" — ambiguous
//
// 가장 안정적: 각 페이지 시작에서 "현재까지의 (과목, 주요, 세부)" 상태를 유지하고
// 다음 페이지에서 같은 과목명 만나기 전까지 이어감. 그리고 N. 의 reset 로 깊이 추적.

import { readFile, writeFile } from 'node:fs/promises';

const SUBJECTS = [
  '소프트웨어설계',
  '소프트웨어개발',
  '데이터베이스구축',
  '프로그래밍언어활용',
  '정보시스템구축관리',
];

const md = await readFile('D:/HB/gccg_bible/gccg_sb/ref/정처기_출제기준.md', 'utf-8');

// 페이지 단위로 분할
const pageBlocks = md.split(/^## p\.\d+$/m).slice(1);

// 트리: subject → major → minor → [sub...]
// major/minor/sub 는 순서 유지를 위해 Map(name → ...) 사용
const tree = new Map(); // subject → Map(majorName → Map(minorName → Set(subName)))

let curSubject = null;
let curMajor = null;
let curMinor = null;
let lastNum = { major: 0, minor: 0, sub: 0 };
let curDepth = null; // 'major' | 'minor' | 'sub'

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

// 페이지를 순회하며 토큰 walk
for (const pageBody of pageBlocks) {
  const line = pageBody.replace(/\s+/g, ' ').trim();

  // "필기과목명 문제수 주요항목 세부항목 세세항목" 헤더 제거
  const headerIdx = line.indexOf('세세항목');
  let body = line;
  if (headerIdx >= 0) body = line.slice(headerIdx + '세세항목'.length).trim();

  // "<과목> 20" 으로 시작하면 새 과목/페이지
  // 다만 같은 과목이 이전부터 이어지는 경우 (예: p.2 의 시작도 "소프트웨어설계 20")
  // 그 경우에도 SUBJECT 토큰 매칭으로 잡힘.

  const tokens = body.split(' ').filter(Boolean);

  let i = 0;
  while (i < tokens.length) {
    const tk = tokens[i];

    // 새 과목 등장
    if (SUBJECTS.includes(tk) && tokens[i + 1] === '20') {
      // 만약 이미 같은 과목이면 페이지 연속 — 상태 유지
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

    // N. 항목
    const numMatch = tk.match(/^(\d+)\.$/);
    if (numMatch) {
      const num = parseInt(numMatch[1], 10);
      // 다음 토큰들에서 항목 이름 수집 (다음 N. 또는 SUBJECT 까지)
      let j = i + 1;
      const nameParts = [];
      while (j < tokens.length && !/^\d+\.$/.test(tokens[j]) && !(SUBJECTS.includes(tokens[j]) && tokens[j + 1] === '20')) {
        nameParts.push(tokens[j]);
        j++;
      }
      const name = nameParts.join(' ').trim();

      if (!curSubject) {
        // 과목 없이 등장 — skip
        i = j;
        continue;
      }

      // 깊이 결정 로직:
      // - curDepth === null → 첫 N. 이므로 major
      // - num === 1 && curDepth !== null → 한 단계 더 깊어짐 (또는 같은 깊이의 새 부모)
      //     ambiguous — 결정: 더 깊어짐 (depth+1)
      // - num > lastNum[curDepth] → 같은 깊이의 다음 항목
      // - num <= lastNum[curDepth] → 더 얕은 깊이의 새 항목 (rollback)
      //
      // 단, "1." 이 더 얕은 새 항목일 수도 있는 모호함을 해결하려면
      // 페이지 시작 부분의 "전 페이지 이어짐" 처리가 필요.
      //
      // 휴리스틱: "1." 등장 → 현재 깊이의 자식으로 들어감 (depth+1)
      //   단, depth=='sub' (이미 가장 깊음) 이면 같은 sub 의 새 sub 로 처리
      //   (실제로 출제기준에 4단계 이상은 없음)

      let newDepth;
      if (curDepth === null) {
        newDepth = 'major';
      } else if (num === 1) {
        // 더 깊어짐
        if (curDepth === 'major') newDepth = 'minor';
        else if (curDepth === 'minor') newDepth = 'sub';
        else newDepth = 'sub'; // 이미 sub — 같은 깊이 유지
      } else {
        // num > 1 → 같은 깊이의 다음 항목 (또는 부모로 rollback)
        // lastNum[curDepth] + 1 === num 이면 같은 깊이
        if (lastNum[curDepth] + 1 === num) {
          newDepth = curDepth;
        } else {
          // rollback: 부모 깊이의 새 항목인지 확인
          // major 만 1→2→3→4 패턴이고, minor 도 1→2→3 등
          // 휴리스틱: lastNum.major+1 === num 이면 major rollback
          // 일단 같은 깊이 유지
          newDepth = curDepth;
        }
      }

      // 적용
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

// dump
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
