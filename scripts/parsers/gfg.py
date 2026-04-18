"""GeeksforGeeks 본문 추출. 사이트 특화 노이즈 클래스 제거.

실제 추출 로직은 parsers._html_extract.extract()로 위임. GfG 특화 셀렉터만 주입.

⚠️ Selector(article.article-content + GFG_AD_*/three_dot_menu/discuss-card)는
   합성 fixture 기준이며 실제 GfG HTML 구조와 다를 가능성 있음. Task 11에서 실 응답으로
   검증·보정.
"""
from __future__ import annotations

import os
import time
from pathlib import Path

import httpx

from parsers._html_extract import extract as _html_extract_text
from schema import SourceEntry

# GfG 특화 노이즈 (광고·코멘트·three_dot_menu 등)
_GFG_NOISE_SELECTORS = (
    "[class*='GFG_AD']",
    "[class*='ad-']",
    ".three_dot_menu",
    ".discuss-card",
    ".comments-main-container",
    ".bottom_post_container",
    ".article_bottom_text_container",
)

# GfG 컨테이너 우선순위
_GFG_CONTAINER_SELECTORS = (
    "article.article-content",
    "article",
    "body",
)

# Rate limit (GFG_RATE_LIMIT_SECONDS env로 override 가능. Task 11 selector 디버깅 시 0)
RATE_LIMIT_SECONDS = float(os.environ.get("GFG_RATE_LIMIT_SECONDS", "2.0"))


def _extract(html: str) -> str:
    return _html_extract_text(
        html,
        container_selectors=_GFG_CONTAINER_SELECTORS,
        extra_noise_selectors=_GFG_NOISE_SELECTORS,
    )


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"gfg entry {entry.id}: url 필요")
    if RATE_LIMIT_SECONDS > 0:
        time.sleep(RATE_LIMIT_SECONDS)
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={
                # Cloudflare 통과 위해 일반 Chrome UA만 사용 (gccg-sb 마커는 의도적으로 제외)
                "User-Agent": (
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) "
                    "Version/17.0 Safari/605.1.15"
                ),
            },
        )
        resp.raise_for_status()
    return _extract(resp.text)
