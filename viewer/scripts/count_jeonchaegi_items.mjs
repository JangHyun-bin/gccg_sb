// 정처기 출제기준.md 에서 5과목/주요항목/세부항목/세세항목 카운트
//
// 페이지 텍스트는 한 줄로 합쳐져 있고 패턴:
//   "필기과목명 문제수 주요항목 세부항목 세세항목 <과목명> 20 1. <주요> 1. <세부> 1. <세세> 2. <세세> ..."
// 페이지 경계로 같은 과목/주요/세부가 반복될 수 있음 — dedupe 필요.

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
const pages = md.split(/^## p\.\d+$/m).slice(1);

// 결과 누적: subject → 주요 → 세부 → Set<세세>
const tree = new Map();

let curSubject = null;
let curMajor = null;
let curMinor = null;

for (const pageBody of pages) {
  // 한 줄로 정리
  const line = pageBody.replace(/\s+/g, ' ').trim();
  // 토큰 단위로 분리
  const tokens = line.split(' ');

  // 상태머신 스캔
  // 패턴 인식:
  //   - 과목명 (SUBJECTS 중 하나) + "20" → 새 과목 시작
  //   - "N." 형태 + 다음 토큰이 한글 시작 → 주요/세부/세세 항목
  //
  // 깊이는 N. 등장 순서로 추적: 같은 페이지 내에서
  //   "N. major" "N. minor" "N. sub" 의 N 값이 1,2,3 으로 reset 되며 깊이가 안 바뀜
  // 그래서 단순히 N. 토큰 개수로는 깊이 판정 불가
  //
  // 더 신뢰할 수 있는 방법: 위치 단위 (필기과목명 → 주요 → 세부 → 세세).
  // 헤더 "필기과목명 문제수 주요항목 세부항목 세세항목" 가 각 페이지 머리에 등장.
  // 그 뒤로 "<과목명> 20 1. <주요> 1. <세부> 1. <세세> 2. <세세> ..." 패턴.
  //
  // 단순화: "1. X 1. Y 1. Z 2. Z ..." 처럼 1. 두 번 연속이 아닌 한 같은 깊이 유지.
  // 깊이 판단을 token 위치 기반으로:
  //   "<과목>" 후 첫 "1." → major
  //   "<major이름>" 후 첫 "1." → minor
  //   "<minor이름>" 후 "1." 부터 sub
  //
  // 차라리 raw 텍스트를 보고 hand-tagging 하자. 그럴 시간이 안 되니
  // heuristic 으로: SUBJECT 만나면 reset. "1." 이 나온 위치에서 직전 N. 의
  // depth 를 추적.

  // 모든 N. 위치 + 다음 phrase 추출
  const numPattern = /(\d+)\.\s+([가-힣A-Za-z0-9].+?)(?=\s+\d+\.\s+|\s+(소프트웨어설계|소프트웨어개발|데이터베이스구축|프로그래밍언어활용|정보시스템구축관리)\s+20|$)/g;

  // 더 robust 한 방법: 토큰 단위 walk
  let i = 0;
  while (i < tokens.length) {
    const tk = tokens[i];

    // 새 과목 등장
    if (SUBJECTS.includes(tk) && tokens[i + 1] === '20') {
      curSubject = tk;
      curMajor = null;
      curMinor = null;
      if (!tree.has(curSubject)) tree.set(curSubject, new Map());
      i += 2;
      continue;
    }

    // "N." 형태
    if (/^\d+\.$/.test(tk)) {
      // 바로 뒤가 항목 이름
      // 이 항목이 major 인지 minor 인지 sub 인지 판단:
      // 직전에 같은 N. 패턴이 "리셋(1.)" 됐는지 보고 판단해야 하나 단순화로:
      // - curMajor 가 null 이면 major
      // - curMajor 있고 curMinor null 이면 minor
      // - 둘 다 있으면 sub
      // - 단, "1." 이 다시 나오면서 다음 토큰이 이미 본 major 이름이면 major 리셋
      //
      // 근데 실제 데이터: 페이지 시작에서 같은 과목/major/minor 가 반복되며 그 다음에 새 sub 가 나옴.
      // → header 부분 (반복) 처리 필요.
      //
      // 일단 단순 누적: 위치 기반 depth 추적
      // 우선 단순 dump 해보자
      const num = parseInt(tk.slice(0, -1), 10);
      const name = tokens[i + 1] || '';
      // 문맥 정보 다음 토큰까지 묶기
      let phrase = name;
      let j = i + 2;
      // 다음 N. 또는 SUBJECT 까지 모음
      while (j < tokens.length && !/^\d+\.$/.test(tokens[j]) && !SUBJECTS.includes(tokens[j])) {
        phrase += ' ' + tokens[j];
        j++;
      }
      // dump (디버깅)
      // console.log(`[${curSubject}] ${num}. ${phrase}`);

      // depth 결정 — 단순: phrase 길이/형태로는 어렵, 추후 처리
      i = j;
      continue;
    }
    i++;
  }
}

// 위 자동 분류 어려우니 raw dump 으로 사용자에게 제시
console.log(`\n과목별 raw item dump 준비 — 출력 파일에 저장`);

// 더 단순한 카운트: 전체 마크다운에서 패턴 매칭
const fullText = md.replace(/\s+/g, ' ');

// "1. X 2. Y 3. Z" 같은 시퀀스의 leaf 추출
// 가장 깊은 leaf 는 "N. 한글이름" 이고, 다음에 또 "N. 한글이름" 이 오는 패턴
// leaf 후보 = 모든 "N. <name>" 토큰
const allItems = [];
const re = /(\d+)\.\s+([가-힣][^0-9]*?)(?=\s+\d+\.\s+|\s+(?:소프트웨어설계|소프트웨어개발|데이터베이스구축|프로그래밍언어활용|정보시스템구축관리)\s+20|$)/g;
let m;
while ((m = re.exec(fullText)) !== null) {
  allItems.push({ num: parseInt(m[1], 10), name: m[2].trim() });
}

console.log(`\n총 추출 항목: ${allItems.length}`);

// 중복 제거 (이름 기반)
const uniqueNames = [...new Set(allItems.map((x) => x.name))];
console.log(`중복 제거 후: ${uniqueNames.length}`);

// 저장
await writeFile(
  'D:/HB/gccg_bible/gccg_sb/ref/정처기_항목_dump.txt',
  allItems.map((x) => `${x.num}. ${x.name}`).join('\n'),
  'utf-8',
);
console.log('dump: ref/정처기_항목_dump.txt');

await writeFile(
  'D:/HB/gccg_bible/gccg_sb/ref/정처기_항목_unique.txt',
  uniqueNames.join('\n'),
  'utf-8',
);
console.log('unique: ref/정처기_항목_unique.txt');
