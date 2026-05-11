"""정적 HTML 페이지에서 본문 텍스트 추출 (Readability 유사한 단순 규칙).

실제 추출 로직은 parsers._html_extract.extract() 공유 헬퍼로 위임.
"""
from __future__ import annotations

from pathlib import Path

import httpx

from parsers._html_extract import extract as _html_extract_text
from schema import SourceEntry


def _extract(html: str) -> str:
    """기존 시그니처 유지 (테스트 호환). 실제 동작은 _html_extract.extract."""
    return _html_extract_text(html)


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"html_static entry {entry.id}: url 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={"User-Agent": "jeongcheogi-sanupgisa-study/0.1 (https://github.com/JangHyun-bin/gccg_sb)"},
        )
        resp.raise_for_status()
    return _extract(resp.text)
