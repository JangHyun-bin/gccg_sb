"""HTML 본문 추출 공통 파이프라인.

html_static·gfg 등 selectolax 기반 파서가 공유한다.
- 인라인 element(<em>, <strong>, <code>) 사이 단어 보존을 위해 separator=" " 사용
- 블록 element(<p>, <h1-6>, <li> 등) 끝에 \\n\\n 마커 사전 삽입
- <pre> 블록은 줄바꿈·내부 인라인 보존을 위해 별도 placeholder 처리 후 fenced code block로 복원
"""
from __future__ import annotations

import re

from selectolax.parser import HTMLParser

# 공통 노이즈 태그 (HTML5 시맨틱 + 폼)
DEFAULT_NOISE_TAGS = (
    "script",
    "style",
    "nav",
    "footer",
    "aside",
    "header",
    "form",
    "noscript",
)

# 우선순위 컨테이너 셀렉터 (html_static 기본값)
DEFAULT_CONTAINER_SELECTORS = (
    "main",
    "article",
    '[role="main"]',
    "#content",
    ".content",
    "body",
)

_BLOCK_END_RE = re.compile(
    r"</(p|div|h[1-6]|li|blockquote|section|article|main|tr|table|ul|ol)>",
    re.IGNORECASE,
)
_BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)
_PRE_RE = re.compile(r"<pre[^>]*>(.*?)</pre>", re.DOTALL | re.IGNORECASE)
_TAG_RE = re.compile(r"<[^>]+>")
_ENTITIES = {
    "&lt;": "<",
    "&gt;": ">",
    "&amp;": "&",
    "&quot;": '"',
    "&#39;": "'",
    "&nbsp;": " ",
}

_TRAILING_NAV_PATTERNS = (
    # 단일행 footer 패턴
    re.compile(r"^.*Hosting by.*$", re.IGNORECASE),
    re.compile(r"^.*HTML rendering created.*$", re.IGNORECASE),  # "by"가 다음 줄로 갈 수 있어 키워드만
    re.compile(r"^.*Page last (modified|reviewed).*$", re.IGNORECASE),
    re.compile(r"^.*<<<.*Home.*Next.*>>>.*$", re.IGNORECASE),
    re.compile(r"^.*<<<.*Previous.*Home.*$", re.IGNORECASE),
    re.compile(r"^.*Previous\s+Home\s+Next.*$", re.IGNORECASE),
    re.compile(r"^.*\(c\)\s*\d{4}.*$"),
    re.compile(r"^.*Copyright\s*[©\(c\)]?\s*\d{4}.*$", re.IGNORECASE),
    re.compile(r"^\s*All rights reserved\.?\s*$", re.IGNORECASE),
    re.compile(r"^.*Trending in.*$", re.IGNORECASE),
    re.compile(r"^.*Try GeeksforGeeks.*$", re.IGNORECASE),
    # 다중행 footer 단일 토큰 (POSIX의 분리된 <<< / Previous / Home / Next / >>> 같은 케이스)
    re.compile(r"^\s*<<<\s*$"),
    re.compile(r"^\s*>>>\s*$"),
    re.compile(r"^\s*Previous\s*$", re.IGNORECASE),
    re.compile(r"^\s*Home\s*$", re.IGNORECASE),
    re.compile(r"^\s*Next\s*$", re.IGNORECASE),
    re.compile(r"^\s*by\s+[A-Z][a-z]+(\s+[A-Z][a-z]+)+\s*$"),  # "by Michael Kerrisk" 같은 분리된 라인
)
_TRAILING_WINDOW = 15  # 마지막 15줄 안에서만 검사


def _strip_trailing_nav(text: str) -> str:
    """문서 끝부분의 nav/footer/copyright 라인 제거.

    본문 중간의 같은 키워드는 보존 (마지막 _TRAILING_WINDOW줄 안에서만 패턴 매치).
    """
    lines = text.splitlines()
    if len(lines) <= _TRAILING_WINDOW:
        scan_start = 0
    else:
        scan_start = len(lines) - _TRAILING_WINDOW

    keep = list(lines[:scan_start])
    for ln in lines[scan_start:]:
        if any(p.search(ln) for p in _TRAILING_NAV_PATTERNS):
            continue
        keep.append(ln)
    # trailing 빈 줄 정리
    while keep and not keep[-1].strip():
        keep.pop()
    return ("\n".join(keep) + "\n") if keep else ""


def _decode_entities(s: str) -> str:
    for k, v in _ENTITIES.items():
        s = s.replace(k, v)
    return s


def extract(
    html: str,
    *,
    container_selectors: tuple[str, ...] = DEFAULT_CONTAINER_SELECTORS,
    extra_noise_selectors: tuple[str, ...] = (),
) -> str:
    """HTML → 평문 텍스트.

    인라인은 공백, 블록은 빈 줄, <pre>는 fenced code block로 보존.

    Args:
        html: 원본 HTML 문자열
        container_selectors: 본문 컨테이너 우선순위 셀렉터. 첫 매치 사용.
        extra_noise_selectors: 사이트 특화 추가 노이즈 셀렉터 (예: GfG의 .GFG_AD_*)
    """
    # (1) <pre> 블록은 줄바꿈 보존을 위해 먼저 placeholder로 치환
    pre_blocks: list[str] = []

    def _stash(m):
        inner = _TAG_RE.sub("", m.group(1))
        inner = _decode_entities(inner)
        idx = len(pre_blocks)
        pre_blocks.append(inner)
        return f"\n\n@@PRE_BLOCK_{idx}@@\n\n"

    html = _PRE_RE.sub(_stash, html)

    # (2) 블록 element 끝에 \n\n + <br>은 \n
    html = _BLOCK_END_RE.sub(lambda m: m.group(0) + "\n\n", html)
    html = _BR_RE.sub("\n", html)

    # (3) selectolax 파싱 + 노이즈 제거
    tree = HTMLParser(html)
    for tag in DEFAULT_NOISE_TAGS:
        for node in tree.css(tag):
            node.decompose()
    for sel in extra_noise_selectors:
        for node in tree.css(sel):
            node.decompose()

    # (4) 컨테이너 우선순위 선택
    container = None
    for sel in container_selectors:
        nodes = tree.css(sel)
        if nodes:
            container = nodes[0]
            break
    if container is None:
        return ""

    # (5) 인라인 = 공백 join (문장 보존)
    text = container.text(separator=" ", strip=False)

    # (6) 공백·줄바꿈 정리
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # (7) <pre> placeholder를 fenced code block로 복원
    for i, code in enumerate(pre_blocks):
        text = text.replace(
            f"@@PRE_BLOCK_{i}@@",
            "```\n" + code.strip() + "\n```",
        )

    # (8) trailing nav/footer 휴리스틱 trim
    text = _strip_trailing_nav(text)

    return text.strip() + "\n"
