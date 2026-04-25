import { readFile, writeFile } from 'node:fs/promises';
import yaml from 'js-yaml';

const ROOT = 'D:/HB/gccg_bible/gccg_sb';
const tree = JSON.parse(await readFile(`${ROOT}/ref/정처기_트리.json`, 'utf-8'));

const SUBJECT_NUM = {
  소프트웨어설계: 1,
  소프트웨어개발: 2,
  데이터베이스구축: 3,
  프로그래밍언어활용: 4,
  정보시스템구축관리: 5,
};

const sluggify = (s) =>
  s
    .replace(/[(),/\\.]/g, '_')
    .replace(/\s+/g, '_')
    .replace(/_+/g, '_')
    .replace(/^_|_$/g, '');

const topics = [];
for (const [subj, majors] of Object.entries(tree)) {
  const subjNum = SUBJECT_NUM[subj];
  if (!subjNum) continue;
  let majIdx = 0;
  for (const [maj, minors] of Object.entries(majors)) {
    majIdx++;
    let minIdx = 0;
    for (const [min, subs] of Object.entries(minors)) {
      minIdx++;
      let subIdx = 0;
      for (const sub of subs) {
        subIdx++;
        const slug = `${subjNum}_${majIdx}_${minIdx}_${subIdx}_${sluggify(sub)}`;
        topics.push({
          slug,
          대영역번호: subjNum,
          대영역명: subj,
          중영역번호: majIdx,
          중영역명: maj,
          세부번호: minIdx,
          세부명: min,
          세세번호: subIdx,
          세세명: sub,
          related_jeongcheosangi: [],
        });
      }
    }
  }
}

for (let i = 0; i < topics.length; i++) {
  topics[i].prev = i > 0 ? topics[i - 1].slug : null;
  topics[i].next = i < topics.length - 1 ? topics[i + 1].slug : null;
}

await writeFile(
  `${ROOT}/work/jeongcheogi_topics.yaml`,
  yaml.dump({ topics }, { lineWidth: 200, noRefs: true }),
  'utf-8',
);

console.log(`총 토픽: ${topics.length}`);
console.log('저장: work/jeongcheogi_topics.yaml');
