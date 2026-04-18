"""TTA 정보통신용어사전(terms.tta.or.kr) 2-step 조회.

POC fixup F6 (2026-04-18): 기존 word.tta.or.kr/dictionaryView.do GET 가정이 잘못
(homepage로 302 redirect)이라 fundamental rewrite. Task 11 진단 참조.

흐름:
1. GET /main.do → JSESSIONID 획득
2. POST /dictionary/searchList.do (div_big_cd=51 용어사전 탭) → 검색 결과
3. (선택) 첫 결과의 word_seq 로 GET /dictionary/dictionaryView.do?word_seq=... → 본 정의

Selectors (실 응답 기반):
  - 검색 결과 entry: ul.mb_35 > li > dl
    - 제목: dt > a > b (font 강조태그 제거)
    - snippet: dd
    - word_seq: dt > a[href="javascript:fn_dictionaryView('XXX')"] regex
  - detail page: div#cont > dl > dd > div.no_css
"""
from __future__ import annotations

import re
from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

TTA_BASE = "https://terms.tta.or.kr"
TTA_HOME = f"{TTA_BASE}/main.do"
TTA_SEARCH = f"{TTA_BASE}/dictionary/searchList.do"
TTA_VIEW = f"{TTA_BASE}/dictionary/dictionaryView.do"

_WORD_SEQ_RE = re.compile(r"fn_dictionaryView\('([^']+)'\)")
_USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) "
    "Version/17.0 Safari/605.1.15"
)


def _strip_font(text_html: str) -> str:
    """<font color="#ff3300">강조</font> 태그 제거. 텍스트만 남김."""
    return re.sub(
        r"<font[^>]*>(.*?)</font>", r"\1", text_html, flags=re.DOTALL | re.IGNORECASE
    )


def _extract_word_seq(html: str) -> str | None:
    """검색 결과 첫 li의 dt > a[href]에서 word_seq 추출."""
    tree = HTMLParser(html)
    li = tree.css_first("ul.mb_35 > li")
    if li is None:
        return None
    a = li.css_first("dt > a")
    if a is None:
        return None
    href = a.attributes.get("href") or ""
    m = _WORD_SEQ_RE.search(href)
    return m.group(1) if m else None


def _extract_search(html: str, term: str) -> str:
    """검색 결과 페이지에서 첫 li의 제목 + snippet + word_seq 추출."""
    tree = HTMLParser(html)
    li = tree.css_first("ul.mb_35 > li")
    if li is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"
    dl = li.css_first("dl")
    if dl is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"

    parts: list[str] = []

    # 제목 (font 강조 제거)
    title_node = dl.css_first("dt > a > b")
    if title_node is not None:
        title_html = title_node.html or ""
        title_clean = _strip_font(title_html)
        title_text = HTMLParser(title_clean).text(strip=True)
        if title_text:
            parts.append(f"# {title_text}")

    # snippet
    dd = dl.css_first("dd")
    if dd is not None:
        snippet = dd.text(separator=" ", strip=True)
        if snippet:
            parts.append(snippet)

    # word_seq (detail page follow 가능)
    seq = _extract_word_seq(html)
    if seq:
        parts.append(f"\nword_seq: {seq}")

    parts.append("\n— TTA 정보통신용어사전 (terms.tta.or.kr)")
    return "\n\n".join(parts).strip() + "\n"


def _extract_view(html: str) -> str:
    """detail page에서 본 정의 추출."""
    tree = HTMLParser(html)
    parts: list[str] = []

    # 카테고리 badge
    badge = tree.css_first("span.header_bigdiv")
    if badge:
        parts.append(f"[분류: {badge.text(strip=True)}]")

    # 제목
    title = tree.css_first("div#cont > dl > dt")
    if title:
        parts.append(f"# {title.text(strip=True)}")

    # 본 정의
    body = tree.css_first("div#cont > dl > dd > div.no_css")
    if body:
        parts.append(body.text(separator="\n", strip=True))

    parts.append("\n— TTA 정보통신용어사전 (terms.tta.or.kr)")
    return "\n\n".join(parts).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.term:
        raise ValueError(f"TTA entry {entry.id}: term 필요")

    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        # Step 1: cookie 획득
        client.get(TTA_HOME, headers={"User-Agent": _USER_AGENT})

        # Step 2: search (용어사전 탭 강제: div_big_cd=51)
        form = {
            "searchTerm": entry.term,
            "div_big_cd": "51",
            "div_big_cd_in": "51",
            "searchContent": "conts01",
            "searchRange": "all",
            "listCount": "10",
            "listPage": "1",
            "orderby": "WEIGHT",
            "reFlag": "N",
            "orderbyOption": "TRUE",
            "firstWord": "N",
            "firstWordVal": "ㄱ",
            "searchCate": "bigram",
            "pageMode": "item",
        }
        search_resp = client.post(
            TTA_SEARCH,
            data=form,
            headers={
                "User-Agent": _USER_AGENT,
                "Referer": TTA_HOME,
            },
        )
        search_resp.raise_for_status()
        search_html = search_resp.text

        # Step 3 (선택): detail page follow
        seq = _extract_word_seq(search_html)
        if seq:
            view_resp = client.get(
                TTA_VIEW,
                params={"word_seq": seq},
                headers={"User-Agent": _USER_AGENT, "Referer": TTA_HOME},
            )
            if view_resp.status_code == 200:
                # 검색 결과 + 본 정의 둘 다 합치기
                return (
                    _extract_search(search_html, entry.term)
                    + "\n---\n\n"
                    + _extract_view(view_resp.text)
                )

    return _extract_search(search_html, entry.term)
