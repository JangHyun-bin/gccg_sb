"""RFC plain text 다운로드 + 섹션 hint 추출."""
from __future__ import annotations

import re
from pathlib import Path

import httpx

from schema import SourceEntry

# 섹션 헤더 패턴: "1.", "2.1.", "10.5.3." 같은 dotted-number + 두 칸 공백 + 제목
# 들여쓰기 없는 라인 시작에서만 매칭
_SECTION_RE = re.compile(r"^(\d+(?:\.\d+)*\.)\s{1,4}(\S.*)$", re.MULTILINE)


def _extract_section(text: str, header: str) -> str | None:
    """`header` 와 정확히 일치하는 섹션을 다음 섹션(서브섹션 포함) 직전까지 추출."""
    m_target = re.search(
        r"^" + re.escape(header) + r"\s*$",
        text,
        re.MULTILINE,
    )
    if not m_target:
        return None
    start = m_target.start()

    # 다음 섹션 헤더(서브섹션 포함) 찾아 그 직전까지
    after = text[m_target.end():]
    m_next = _SECTION_RE.search(after)
    if m_next:
        return text[start : m_target.end() + m_next.start()].rstrip() + "\n"
    return text[start:].rstrip() + "\n"


def _assemble(text: str, hints: list[str] | None) -> str:
    if not hints:
        return text
    parts: list[str] = []
    for h in hints:
        section = _extract_section(text, h)
        if section:
            parts.append(section)
        else:
            parts.append(f"[--- 섹션 미발견: {h} ---]\n")
    return "\n\n".join(parts)


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"RFC entry {entry.id}: url 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(entry.url, headers={"User-Agent": "jeongcheogi-sanupgisa-study/0.1 (https://github.com/JangHyun-bin/gccg_sb)"})
        resp.raise_for_status()
    text = resp.text
    return _assemble(text, entry.sections_hint)
