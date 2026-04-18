"""GeeksforGeeks 본문 추출. 사이트 특화 노이즈 클래스 제거.

⚠️ Selector(article.article-content + GFG_AD_*/three_dot_menu/discuss-card)는
   합성 fixture 기준이며 실제 GfG HTML 구조와 다를 가능성 있음. Task 11에서 실 응답으로
   검증·보정.
"""
from __future__ import annotations

import time
from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

# GfG 특화 노이즈 (광고·코멘트·three_dot_menu 등)
_GFG_NOISE_SELECTORS = (
    "script",
    "style",
    "nav",
    "header",
    "footer",
    "[class*='GFG_AD']",
    "[class*='ad-']",
    ".three_dot_menu",
    ".discuss-card",
    ".comments-main-container",
    ".bottom_post_container",
    ".article_bottom_text_container",
)


def _extract(html: str) -> str:
    tree = HTMLParser(html)
    for sel in _GFG_NOISE_SELECTORS:
        for node in tree.css(sel):
            node.decompose()
    article = (
        tree.css_first("article.article-content")
        or tree.css_first("article")
        or tree.css_first("body")
    )
    if article is None:
        return ""
    text = article.text(separator="\n", strip=True)
    lines = []
    blank = 0
    for ln in text.splitlines():
        if not ln.strip():
            blank += 1
            if blank >= 2:
                continue
        else:
            blank = 0
        lines.append(ln)
    return "\n".join(lines).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"gfg entry {entry.id}: url 필요")
    time.sleep(2)  # rate limit (스펙 8절: 1req/2sec)
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 gccg-sb/0.1 (study)",
            },
        )
        resp.raise_for_status()
    return _extract(resp.text)
