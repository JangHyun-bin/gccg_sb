// Q-net 정보처리기사 출제기준 PDF/HWP 다운로드 자동화
//
// 동작:
//   1) 출제기준 게시판으로 직접 이동 (/cst006.do?id=cst00601&code=1202)
//   2) 게시글 리스트에서 "정보처리기사" 포함 가장 최신 행의 제목 링크 클릭 → 상세 페이지
//   3) 상세 페이지의 첨부파일(.pdf/.hwp) 다운로드
//
// 실행: cd viewer && node scripts/fetch_jeonchaegi_pdf.mjs
// 출력: D:/HB/gccg_bible/gccg_sb/ref/정처기_출제기준.{pdf|hwp|hwpx}

import { chromium } from 'playwright';
import { mkdir, writeFile, readdir, stat } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const __dirname = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(__dirname, '..', '..');
const REF_DIR = join(REPO_ROOT, 'ref');
const DOWNLOAD_DIR = join(tmpdir(), `qnet_dl_${Date.now()}`);

const BOARD_URL =
  'https://www.q-net.or.kr/cst006.do?id=cst00601&gSite=Q&gId=&page=1&schText=' +
  encodeURIComponent('정보처리기사') +
  '&schType=T&brdId=Q006&code=1202';
const TARGET_KEYWORD = '정보처리기사';

async function main() {
  await mkdir(REF_DIR, { recursive: true });
  await mkdir(DOWNLOAD_DIR, { recursive: true });

  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    acceptDownloads: true,
    locale: 'ko-KR',
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  });
  const page = await context.newPage();

  console.log('[1/4] 출제기준 게시판 접속...');
  await page.goto(BOARD_URL, { waitUntil: 'networkidle', timeout: 30000 });
  console.log(`     URL: ${page.url()}`);

  // 디버그 dump
  await writeFile(join(DOWNLOAD_DIR, 'step1_board.html'), await page.content(), 'utf-8');
  await page.screenshot({ path: join(DOWNLOAD_DIR, 'step1_board.png'), fullPage: true });

  console.log('[2/4] "정보처리기사" 포함 행 탐색...');

  // 게시판 list — 보통 table/li 안의 a 가 제목 링크
  const rows = await page.evaluate((kw) => {
    const out = [];
    // 게시글 행 후보
    const candidates = document.querySelectorAll(
      'table.board_list tbody tr, table tbody tr, ul.board_list li, ul li, .list_item',
    );
    candidates.forEach((el, i) => {
      const text = el.innerText.replace(/\s+/g, ' ').trim();
      if (!text.includes(kw)) return;
      if (text.length < 5 || text.length > 600) return;
      const links = [...el.querySelectorAll('a')].map((a) => ({
        href: a.href,
        text: a.innerText.trim(),
        onclick: a.getAttribute('onclick'),
      }));
      out.push({ idx: i, text, links });
    });
    return out;
  }, TARGET_KEYWORD);

  console.log(`     매칭 행: ${rows.length}`);
  rows.slice(0, 5).forEach((r, i) => {
    console.log(`     [${i}] ${r.text.slice(0, 100)}`);
    r.links.forEach((l) =>
      console.log(`         a: "${l.text.slice(0, 50)}" href=${(l.href || '').slice(0, 100)} onclick=${(l.onclick || '').slice(0, 80)}`),
    );
  });

  if (rows.length === 0) {
    console.log('     ❌ 매칭 없음.');
    await browser.close();
    process.exit(2);
  }

  // 첫 행의 제목 링크 (보통 첫 번째 a) 클릭
  const target = rows[0];
  const titleLink = target.links.find((l) => l.text.includes(TARGET_KEYWORD)) || target.links[0];
  if (!titleLink) {
    console.log('     ❌ 클릭할 링크 없음.');
    await browser.close();
    process.exit(3);
  }
  console.log(`     선택: "${titleLink.text.slice(0, 60)}"`);
  console.log(`     onclick: ${titleLink.onclick || '(none)'}`);
  console.log(`     href: ${titleLink.href || '(none)'}`);

  console.log('[3/4] 상세 페이지(팝업) 캡처...');
  // cst006Report 는 popup window 를 여는 함수. popup 이벤트 listen.
  const popupPromise = context.waitForEvent('page', { timeout: 30000 }).catch(() => null);

  if (titleLink.onclick) {
    await page.evaluate((onclick) => {
      // eslint-disable-next-line no-eval
      eval(onclick);
    }, titleLink.onclick);
  } else {
    await page.locator('a', { hasText: TARGET_KEYWORD }).first().click();
  }

  let detailPage = await popupPromise;
  if (!detailPage) {
    console.log('     popup 못 받음, 현재 페이지 사용');
    detailPage = page;
  } else {
    console.log('     popup 캡처됨');
  }

  await detailPage.waitForLoadState('networkidle', { timeout: 30000 }).catch(() => {});
  await detailPage.waitForTimeout(2000);

  await writeFile(join(DOWNLOAD_DIR, 'step3_detail.html'), await detailPage.content(), 'utf-8');
  await detailPage.screenshot({ path: join(DOWNLOAD_DIR, 'step3_detail.png'), fullPage: true }).catch(() => {});
  console.log(`     popup URL: ${detailPage.url()}`);
  console.log(`     dump: ${join(DOWNLOAD_DIR, 'step3_detail.html')}`);

  // Crownix viewer 로드 대기
  console.log('     Crownix viewer 로드 대기 (10초)...');
  await detailPage.waitForTimeout(10000);
  await detailPage.screenshot({ path: join(DOWNLOAD_DIR, 'step3b_crownix_loaded.png'), fullPage: true }).catch(() => {});

  // Crownix toolbar 버튼 dump
  const toolbarItems = await detailPage.evaluate(() => {
    const items = [];
    document.querySelectorAll('[class*="crownix"], [id*="crownix"], button, [role="button"], .toolbar *, [class*="toolbar"]').forEach((el) => {
      const txt = (el.innerText || el.title || el.getAttribute('aria-label') || '').trim().slice(0, 40);
      const cls = el.className || '';
      if (!txt && !cls) return;
      items.push({ tag: el.tagName, txt, cls: typeof cls === 'string' ? cls.slice(0, 80) : '' });
    });
    return items.slice(0, 50);
  });
  console.log(`     toolbar items: ${toolbarItems.length}`);
  toolbarItems.slice(0, 30).forEach((t, i) =>
    console.log(`       [${i}] <${t.tag}> "${t.txt}" .${t.cls.slice(0, 60)}`),
  );

  // PDF 저장 버튼 탐색 — crownix 의 toolbar item id/class 보통 "save", "pdf"
  console.log('[4/4] Crownix PDF export 시도...');
  const pdfBtnInfo = await detailPage.evaluate(() => {
    // 가능한 PDF 버튼 selector
    const sels = [
      '[title*="PDF"]',
      '[title*="pdf"]',
      '[aria-label*="PDF"]',
      '[class*="pdf"]',
      '[id*="pdf"]',
      'a[onclick*="pdf"]',
      'button[onclick*="pdf"]',
    ];
    const found = [];
    sels.forEach((s) => {
      document.querySelectorAll(s).forEach((el) => {
        found.push({ sel: s, tag: el.tagName, txt: (el.innerText || el.title || '').slice(0, 40), id: el.id, cls: typeof el.className === 'string' ? el.className.slice(0, 60) : '' });
      });
    });
    return found.slice(0, 10);
  });
  console.log(`     PDF 버튼 후보: ${pdfBtnInfo.length}`);
  pdfBtnInfo.forEach((b, i) => console.log(`       [${i}] ${b.sel} <${b.tag}> "${b.txt}" #${b.id} .${b.cls}`));

  // viewer.exportFile 호출 시도
  const exported = await detailPage.evaluate(() => {
    if (typeof window.viewer !== 'undefined' && window.viewer) {
      const v = window.viewer;
      const methods = [];
      for (const k in v) methods.push(k);
      return { methods: methods.slice(0, 80) };
    }
    return { methods: null };
  });
  console.log(`     viewer methods: ${exported.methods ? exported.methods.length : 'null'}`);
  if (exported.methods) console.log(`       ${exported.methods.slice(0, 30).join(', ')}`);

  // 우선 PDF 버튼 클릭 시도
  const downloadPromise2 = detailPage.waitForEvent('download', { timeout: 30000 }).catch(() => null);
  const clicked = await detailPage.evaluate(() => {
    const sels = ['[title*="PDF"]', '[aria-label*="PDF"]', '[class*="pdf"]', '[id*="pdf"]'];
    for (const s of sels) {
      const el = document.querySelector(s);
      if (el) {
        el.click();
        return s;
      }
    }
    return null;
  });
  console.log(`     PDF 버튼 클릭: ${clicked || '(못 찾음)'}`);

  if (clicked) {
    await detailPage.waitForTimeout(3000);
    // 다이얼로그가 떴을 수 있음 — 확인 버튼 클릭
    await detailPage.screenshot({ path: join(DOWNLOAD_DIR, 'step4_after_pdf_click.png'), fullPage: true }).catch(() => {});
    const okClicked = await detailPage.evaluate(() => {
      const buttons = [...document.querySelectorAll('button, a')];
      const ok = buttons.find((b) => /확인|OK|예|저장|export/i.test(b.innerText || ''));
      if (ok) {
        ok.click();
        return ok.innerText.trim();
      }
      return null;
    });
    if (okClicked) console.log(`     dialog 버튼 클릭: ${okClicked}`);
  }

  const dl = await downloadPromise2;
  if (dl) {
    const suggestedName = dl.suggestedFilename();
    const ext = suggestedName.match(/\.(pdf|hwp|hwpx)$/i)?.[0] || '.pdf';
    const outFile = join(REF_DIR, `정처기_출제기준${ext}`);
    await dl.saveAs(outFile);
    const stats = await stat(outFile);
    console.log(`     ✓ 저장: ${outFile} (${stats.size} bytes, original: ${suggestedName})`);
    await browser.close();
    console.log('\n완료. ref/ 디렉토리:');
    const files = await readdir(REF_DIR);
    files.forEach((f) => console.log(`  - ${f}`));
    return;
  }

  console.log('     PDF 버튼 경로 실패 — 기존 첨부파일 fallback 시도...');
  const dlLinks = await detailPage.evaluate(() => {
    const items = [];
    document.querySelectorAll('a').forEach((a) => {
      const href = a.href || '';
      const text = (a.innerText || '').trim();
      const onclick = a.getAttribute('onclick') || '';
      if (
        /\.(pdf|hwp|hwpx|zip|docx?)/i.test(href) ||
        /file_?down|download/i.test(href) ||
        /file_?down|download/i.test(onclick) ||
        /파일/.test(text) ||
        /다운/.test(text) ||
        /첨부/.test(text)
      ) {
        items.push({ text, href, onclick });
      }
    });
    return items;
  });

  console.log(`     첨부 후보: ${dlLinks.length}`);
  dlLinks.slice(0, 10).forEach((l, i) =>
    console.log(`     [${i}] "${l.text}" href=${l.href.slice(0, 100)} onclick=${l.onclick.slice(0, 100)}`),
  );

  if (dlLinks.length === 0) {
    console.log('     ❌ 첨부 못 찾음.');
    await browser.close();
    process.exit(4);
  }

  // PDF > HWP > HWPX 우선
  const priority = [/\.pdf/i, /\.hwpx/i, /\.hwp/i];
  let chosen = null;
  for (const re of priority) {
    chosen = dlLinks.find((l) => re.test(l.href) || re.test(l.text));
    if (chosen) break;
  }
  if (!chosen) chosen = dlLinks[0];
  console.log(`     선택: "${chosen.text}"`);

  // 다운로드 시도 — onclick 우선, 실패시 href fetch
  const downloadPromise = detailPage.waitForEvent('download', { timeout: 30000 }).catch(() => null);

  if (chosen.onclick) {
    await detailPage.evaluate((oc) => {
      // eslint-disable-next-line no-eval
      eval(oc);
    }, chosen.onclick);
  } else if (chosen.href) {
    try {
      await detailPage.goto(chosen.href, { timeout: 15000 });
    } catch {
      // download triggered, navigate fails — that's expected
    }
  }

  const download = await downloadPromise;
  if (download) {
    const suggestedName = download.suggestedFilename();
    const ext = suggestedName.match(/\.(pdf|hwp|hwpx|zip|docx?)$/i)?.[0] || '.pdf';
    const outFile = join(REF_DIR, `정처기_출제기준${ext}`);
    await download.saveAs(outFile);
    const stats = await stat(outFile);
    console.log(`     ✓ 저장: ${outFile} (${stats.size} bytes, original: ${suggestedName})`);
  } else {
    // fetch fallback
    console.log('     download 이벤트 없음. fetch 시도...');
    if (chosen.href && chosen.href !== '#' && !chosen.href.startsWith('javascript:')) {
      const response = await context.request.get(chosen.href);
      const buffer = await response.body();
      const ext = chosen.href.match(/\.(pdf|hwp|hwpx|zip|docx?)/i)?.[0] || '.pdf';
      const outFile = join(REF_DIR, `정처기_출제기준${ext}`);
      await writeFile(outFile, buffer);
      console.log(`     ✓ fetch 저장: ${outFile} (${buffer.length} bytes)`);
    } else {
      console.log('     ❌ 다운로드 실패.');
      await browser.close();
      process.exit(5);
    }
  }

  await browser.close();

  console.log('\n완료. ref/ 디렉토리:');
  const files = await readdir(REF_DIR);
  files.forEach((f) => console.log(`  - ${f}`));
}

main().catch((err) => {
  console.error('ERROR:', err);
  process.exit(99);
});
