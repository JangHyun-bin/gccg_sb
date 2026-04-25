import { readFile, writeFile, readdir } from 'node:fs/promises';
import { join } from 'node:path';
import yaml from 'js-yaml';

const ROOT = 'D:/HB/gccg_bible/gccg_sb';

// 1. 정처산기 70 slug + title 수집
const sangiPath = `${ROOT}/docs/정처산기/필기`;
const sangiSubjects = await readdir(sangiPath);
const sangiTopics = [];
for (const subj of sangiSubjects) {
  if (subj.startsWith('_')) continue;
  const dir = join(sangiPath, subj);
  let files = [];
  try { files = await readdir(dir); } catch { continue; }
  for (const f of files) {
    if (!f.endsWith('.md') || f.startsWith('_')) continue;
    const slug = f.replace(/\.md$/, '');
    const content = await readFile(join(dir, f), 'utf-8');
    const titleM = content.match(/^title:\s*["']?(.+?)["']?\s*$/m);
    const title = titleM ? titleM[1] : slug;
    sangiTopics.push({ slug, title });
  }
}
console.log(`정처산기 토픽: ${sangiTopics.length}`);

// 2. 정처기 토픽 명세 로드
const topicsYaml = yaml.load(await readFile(`${ROOT}/work/jeongcheogi_topics.yaml`, 'utf-8'));
const giTopics = topicsYaml.topics;
console.log(`정처기 토픽: ${giTopics.length}`);

// 3. 키워드 토큰화 + 매칭
const tokenize = (s) =>
  s
    .replace(/[(),/\\.]/g, ' ')
    .split(/\s+/)
    .filter((t) => t.length >= 2);

const matchScore = (a, b) => {
  const ta = new Set(tokenize(a));
  const tb = new Set(tokenize(b));
  let hit = 0;
  for (const t of ta) if (tb.has(t)) hit++;
  return hit;
};

const map = {};
for (const gi of giTopics) {
  const giText = `${gi.세부명} ${gi.세세명}`;
  const candidates = [];
  for (const sangi of sangiTopics) {
    const score = matchScore(giText, sangi.title);
    if (score >= 1) candidates.push({ slug: sangi.slug, score });
  }
  candidates.sort((a, b) => b.score - a.score);
  map[gi.slug] = {
    related_jeongcheosangi: candidates.slice(0, 3).map((c) => c.slug),
    overlap_estimate:
      candidates.length === 0 ? 'none' : candidates[0].score >= 2 ? 'full' : 'partial',
  };
}

await writeFile(
  `${ROOT}/work/jeongcheogi_cross_link_map.yaml`,
  yaml.dump(map, { lineWidth: 200 }),
  'utf-8',
);

const stats = { full: 0, partial: 0, none: 0 };
for (const v of Object.values(map)) stats[v.overlap_estimate]++;
console.log('매칭 통계:', stats);
console.log('저장: work/jeongcheogi_cross_link_map.yaml');
