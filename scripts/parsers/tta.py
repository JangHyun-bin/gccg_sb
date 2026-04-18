"""TTA 정보통신용어사전(word.tta.or.kr) 단건 조회.

TTA 검색 페이지 응답에서 첫 번째 .word-result 의 title + definition 추출.

⚠️ Selector(.word-result/.word-title/.word-definition/.word-source)는 합성 fixture
   기준이며 실제 TTA HTML 구조와 다를 가능성 있음. Task 11에서 실 응답으로 검증·보정.
"""
from __future__ import annotations

from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

TTA_SEARCH_URL = "http://word.tta.or.kr/dictionary/dictionaryView.do"


def _extract(html: str, term: str) -> str:
    tree = HTMLParser(html)
    first = tree.css_first(".word-result")
    if first is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"
    title_node = first.css_first(".word-title")
    def_node = first.css_first(".word-definition")
    source_node = first.css_first(".word-source")

    parts: list[str] = []
    if title_node:
        parts.append(f"# {title_node.text(strip=True)}")
    if def_node:
        parts.append(def_node.text(separator="\n", strip=True))
    if source_node:
        parts.append(f"\n— {source_node.text(strip=True)}")
    return "\n\n".join(parts).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.term:
        raise ValueError(f"TTA entry {entry.id}: term 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            TTA_SEARCH_URL,
            params={"word_seq": "", "searchWord": entry.term},
            headers={"User-Agent": "gccg-sb/0.1 (study)"},
        )
        resp.raise_for_status()
    return _extract(resp.text, entry.term)
