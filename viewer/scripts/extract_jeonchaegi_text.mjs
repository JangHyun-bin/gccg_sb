// Q-net 정보처리기사 출제기준 — Crownix 뷰어 DOM 텍스트 추출
//
// 동작:
//   1) 게시판 → 정보처리기사(2026) 행 클릭 → Crownix popup
//   2) 24 페이지 순회: 각 페이지의 .crownix-text 텍스트 + 좌표 수집
//   3) 좌표 기반으로 행/열 정렬 → markdown 표 형태로 저장
//
// 출력: ref/정처기_출제기준.md, ref/정처기_출제기준.raw.json (디버깅용)

import { chromium } from 'playwright';
import { mkdir, writeFile } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const __dirname = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(__dirname, '..', '..');
const REF_DIR = join(REPO_ROOT, 'ref');
const DEBUG_DIR = join(tmpdir(), `qnet_extract_${Date.now()}`);

const BOARD_URL =
  'https://www.q-net.or.kr/cst006.do?id=cst00601&gSite=Q&gId=&page=1&schText=' +
  encodeURIComponent('정보처리기사') +
  '&schType=T&brdId=Q006&code=1202';

async function main() {
  await mkdir(REF_DIR, { recursive: true });
  await mkdir(DEBUG_DIR, { recursive: true });

  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    acceptDownloads: false,
    locale: 'ko-KR',
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    viewport: { width: 1280, height: 1600 },
  });
  const page = await context.newPage();

  console.log('[1/3] 게시판 → 정보처리기사 2026 행 클릭...');
  await page.goto(BOARD_URL, { waitUntil: 'networkidle', timeout: 30000 });

  const popupPromise = context.waitForEvent('page', { timeout: 30000 }).catch(() => null);
  await page.evaluate(() => {
    // eslint-disable-next-line no-undef
    cst006Report('1320', '991');
  });
  const popup = await popupPromise;
  if (!popup) {
    console.error('     popup 캡처 실패');
    await browser.close();
    process.exit(1);
  }

  await popup.waitForLoadState('networkidle', { timeout: 30000 }).catch(() => {});
  console.log('     popup URL:', popup.url());

  console.log('[2/3] Crownix viewer 로드 대기 (15초)...');
  await popup.waitForTimeout(15000);

  // 총 페이지 수 확인
  const totalPages = await popup.evaluate(() => {
    // toolbar 의 "/ N" 텍스트에서 총 페이지 수 추출
    const wrap = document.querySelector('.crownix-toolbar-wrap');
    if (wrap) {
      const m = wrap.innerText.match(/\/\s*(\d+)/);
      if (m) return parseInt(m[1], 10);
    }
    return 24;
  });
  console.log(`     총 페이지: ${totalPages}`);

  await popup.screenshot({ path: join(DEBUG_DIR, 'page_1.png'), fullPage: false }).catch(() => {});

  // Crownix viewer 의 페이지 이동 — 다음 페이지 버튼 클릭 시도 + 페이지 수 input 사용
  console.log('[3/3] 페이지 순회 텍스트 추출...');

  const allPages = [];

  for (let pageNum = 1; pageNum <= totalPages; pageNum++) {
    if (pageNum > 1) {
      // 다음 페이지 버튼 클릭
      const moved = await popup.evaluate((target) => {
        // crownix 의 page input 직접 변경 시도
        const inp = document.querySelector('.crownix-toolbar-wrap input[type="text"], .crownix-toolbar-wrap input');
        if (inp) {
          inp.value = String(target);
          inp.dispatchEvent(new Event('change', { bubbles: true }));
          inp.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', keyCode: 13, bubbles: true }));
          inp.dispatchEvent(new KeyboardEvent('keypress', { key: 'Enter', keyCode: 13, bubbles: true }));
          inp.dispatchEvent(new KeyboardEvent('keyup', { key: 'Enter', keyCode: 13, bubbles: true }));
          return 'input';
        }
        return null;
      }, pageNum);

      if (!moved) {
        // 다음 버튼 fallback
        await popup.evaluate(() => {
          const btn = document.querySelector('[title*="다음"], [aria-label*="다음"], [id*="next"]');
          if (btn) btn.click();
        });
      }

      await popup.waitForTimeout(1500);
    }

    // 현재 페이지의 .crownix-text 모두 수집 (좌표 포함)
    const texts = await popup.evaluate(() => {
      const out = [];
      document.querySelectorAll('.crownix-text').forEach((el) => {
        const r = el.getBoundingClientRect();
        const t = (el.innerText || '').trim();
        if (!t) return;
        // 화면에 보이는 element 만 (display:none 제외)
        const style = window.getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden') return;
        out.push({
          text: t,
          x: Math.round(r.left),
          y: Math.round(r.top),
          w: Math.round(r.width),
          h: Math.round(r.height),
        });
      });
      return out;
    });

    console.log(`     page ${pageNum}/${totalPages}: ${texts.length} text nodes`);
    allPages.push({ page: pageNum, texts });

    // 디버깅용 스크린샷 (처음 3개 + 마지막)
    if (pageNum <= 3 || pageNum === totalPages) {
      await popup.screenshot({ path: join(DEBUG_DIR, `page_${pageNum}.png`), fullPage: false }).catch(() => {});
    }
  }

  // raw json 저장
  const rawPath = join(REF_DIR, '정처기_출제기준.raw.json');
  await writeFile(rawPath, JSON.stringify(allPages, null, 2), 'utf-8');
  console.log(`     raw JSON: ${rawPath}`);

  // markdown 합성: 페이지별로 y 좌표 → 행, x 좌표 → 열 순서 정렬
  console.log('[4/4] markdown 합성...');
  const md = ['# 정보처리기사 출제기준 (2026.01.01 ~ 2026.12.31)', '', `> Q-net 자료실 자동 추출 (${new Date().toISOString().slice(0, 10)})`, '> 원본 PDF: ref/정처기_출제기준.pdf (소유자 패스워드 보호로 텍스트 레이어 추출 불가, DOM 직접 긁음)', ''];

  for (const { page: pageNum, texts } of allPages) {
    md.push(`\n---\n\n## p.${pageNum}\n`);

    // y 그룹화 (y 가 비슷한 것끼리 같은 행)
    const sorted = texts.slice().sort((a, b) => a.y - b.y || a.x - b.x);
    const lines = [];
    let curLine = [];
    let curY = -999;
    const Y_TOLERANCE = 6;
    for (const t of sorted) {
      if (Math.abs(t.y - curY) > Y_TOLERANCE) {
        if (curLine.length) lines.push(curLine);
        curLine = [t];
        curY = t.y;
      } else {
        curLine.push(t);
      }
    }
    if (curLine.length) lines.push(curLine);

    // 각 행을 x 순으로 정렬, 셀 사이는 ' | '
    for (const ln of lines) {
      const sortedLn = ln.sort((a, b) => a.x - b.x);
      const row = sortedLn.map((c) => c.text.replace(/\s+/g, ' ').trim()).filter(Boolean).join(' | ');
      if (row) md.push(row);
    }
  }

  const mdPath = join(REF_DIR, '정처기_출제기준.md');
  await writeFile(mdPath, md.join('\n'), 'utf-8');
  console.log(`     ✓ markdown: ${mdPath}`);

  await browser.close();
  console.log('\n완료. 디버그 스크린샷:', DEBUG_DIR);
}

main().catch((err) => {
  console.error('ERROR:', err);
  process.exit(99);
});
