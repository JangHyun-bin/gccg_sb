"""정적 HTML 페이지에서 본문 텍스트 추출 (Readability 유사한 단순 규칙)."""
from __future__ import annotations

import re as _re
from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

_NOISE_TAGS = ("script", "style", "nav", "footer", "aside", "header", "form", "noscript")
_MAIN_SELECTORS = ("main", "article", '[role="main"]', "#content", ".content", "body")

_BLOCK_END_RE = _re.compile(
    r"</(p|div|h[1-6]|li|blockquote|section|article|main|tr|table|ul|ol)>",
    _re.IGNORECASE,
)
_BR_RE = _re.compile(r"<br\s*/?>", _re.IGNORECASE)
_PRE_RE = _re.compile(r"<pre[^>]*>(.*?)</pre>", _re.DOTALL | _re.IGNORECASE)
_TAG_RE = _re.compile(r"<[^>]+>")
_ENTITIES = {
    "&lt;": "<",
    "&gt;": ">",
    "&amp;": "&",
    "&quot;": '"',
    "&#39;": "'",
    "&nbsp;": " ",
}


def _decode_entities(s: str) -> str:
    for k, v in _ENTITIES.items():
        s = s.replace(k, v)
    return s


def _extract(html: str) -> str:
    """HTML → 평문 텍스트. 인라인 element는 공백으로, 블록은 \\n\\n로, <pre>는 코드 블록으로 보존."""
    # (1) <pre> 블록은 줄바꿈 보존을 위해 먼저 placeholder로 치환
    pre_blocks: list[str] = []

    def _stash(m):
        inner = _TAG_RE.sub("", m.group(1))  # <pre> 안의 <span> 등 인라인 태그 제거
        inner = _decode_entities(inner)
        idx = len(pre_blocks)
        pre_blocks.append(inner)
        return f"\n\n@@PRE_BLOCK_{idx}@@\n\n"

    html = _PRE_RE.sub(_stash, html)

    # (2) 블록 element 끝에 \n\n 삽입 + <br>은 \n
    html = _BLOCK_END_RE.sub(lambda m: m.group(0) + "\n\n", html)
    html = _BR_RE.sub("\n", html)

    # (3) selectolax로 파싱·노이즈 제거·컨테이너 선택
    tree = HTMLParser(html)
    for tag in _NOISE_TAGS:
        for node in tree.css(tag):
            node.decompose()
    container = None
    for sel in _MAIN_SELECTORS:
        nodes = tree.css(sel)
        if nodes:
            container = nodes[0]
            break
    if container is None:
        return ""

    # (4) 인라인 = 공백 join (문장 보존)
    text = container.text(separator=" ", strip=False)

    # (5) 공백·줄바꿈 정리
    text = _re.sub(r"[ \t]+", " ", text)
    text = _re.sub(r" *\n *", "\n", text)
    text = _re.sub(r"\n{3,}", "\n\n", text)

    # (6) <pre> placeholder를 fenced code block으로 복원
    for i, code in enumerate(pre_blocks):
        text = text.replace(
            f"@@PRE_BLOCK_{i}@@",
            "```\n" + code.strip() + "\n```",
        )

    return text.strip() + "\n"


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
