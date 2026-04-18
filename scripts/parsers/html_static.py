"""정적 HTML 페이지에서 본문 텍스트 추출 (Readability 유사한 단순 규칙)."""
from __future__ import annotations

from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

_NOISE_TAGS = ("script", "style", "nav", "footer", "aside", "header", "form", "noscript")
_MAIN_SELECTORS = ("main", "article", '[role="main"]', "#content", ".content", "body")


def _extract(html: str) -> str:
    tree = HTMLParser(html)
    # 노이즈 태그 통째 제거
    for tag in _NOISE_TAGS:
        for node in tree.css(tag):
            node.decompose()
    # 우선순위 셀렉터로 본문 컨테이너 선택
    container = None
    for sel in _MAIN_SELECTORS:
        nodes = tree.css(sel)
        if nodes:
            container = nodes[0]
            break
    if container is None:
        return ""
    # 텍스트 추출 + 단락 보존
    text = container.text(separator="\n", strip=True)
    # 2줄 이상 빈 줄 압축
    lines = [ln for ln in text.splitlines()]
    out: list[str] = []
    blank = 0
    for ln in lines:
        if not ln.strip():
            blank += 1
            if blank >= 2:
                continue
        else:
            blank = 0
        out.append(ln)
    return "\n".join(out).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"html_static entry {entry.id}: url 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={"User-Agent": "gccg-sb/0.1 (study; https://github.com/local)"},
        )
        resp.raise_for_status()
    return _extract(resp.text)
