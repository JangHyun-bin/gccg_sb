

import { readFile, writeFile } from 'node:fs/promises';

const SUBJECTS = [
  '소프트웨어설계',
  '소프트웨어개발',
  '데이터베이스구축',
  '프로그래밍언어활용',
  '정보시스템구축관리',
];

const md = await readFile('D:/HB/gccg_bible/gccg_sb/ref/정처기_출제기준.md', 'utf-8');

const pages = md.split(/^## p\.\d+$/m).slice(1);

const tree = new Map();

let curSubject = null;
let curMajor = null;
let curMinor = null;

for (const pageBody of pages) {

  const line = pageBody.replace(/\s+/g, ' ').trim();

  const tokens = line.split(' ');

  const numPattern = /(\d+)\.\s+([가-힣A-Za-z0-9].+?)(?=\s+\d+\.\s+|\s+(소프트웨어설계|소프트웨어개발|데이터베이스구축|프로그래밍언어활용|정보시스템구축관리)\s+20|$)/g;

  let i = 0;
  while (i < tokens.length) {
    const tk = tokens[i];

    if (SUBJECTS.includes(tk) && tokens[i + 1] === '20') {
      curSubject = tk;
      curMajor = null;
      curMinor = null;
      if (!tree.has(curSubject)) tree.set(curSubject, new Map());
      i += 2;
      continue;
    }

    if (/^\d+\.$/.test(tk)) {

      const num = parseInt(tk.slice(0, -1), 10);
      const name = tokens[i + 1] || '';

      let phrase = name;
      let j = i + 2;

      while (j < tokens.length && !/^\d+\.$/.test(tokens[j]) && !SUBJECTS.includes(tokens[j])) {
        phrase += ' ' + tokens[j];
        j++;
      }

      i = j;
      continue;
    }
    i++;
  }
}

console.log(`\n과목별 raw item dump 준비 — 출력 파일에 저장`);

const fullText = md.replace(/\s+/g, ' ');

const allItems = [];
const re = /(\d+)\.\s+([가-힣][^0-9]*?)(?=\s+\d+\.\s+|\s+(?:소프트웨어설계|소프트웨어개발|데이터베이스구축|프로그래밍언어활용|정보시스템구축관리)\s+20|$)/g;
let m;
while ((m = re.exec(fullText)) !== null) {
  allItems.push({ num: parseInt(m[1], 10), name: m[2].trim() });
}

console.log(`\n총 추출 항목: ${allItems.length}`);

const uniqueNames = [...new Set(allItems.map((x) => x.name))];
console.log(`중복 제거 후: ${uniqueNames.length}`);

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
