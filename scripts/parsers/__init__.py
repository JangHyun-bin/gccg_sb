"""파서 5종 registry. pull_sources.py가 entry.type 으로 dispatch.

## 마커 컨벤션 (raw_sources 출력 형식)

각 파서는 plain UTF-8 텍스트를 반환하지만, 메타·실패 표기에 다음 마커를 사용한다:

- `[--- page N ---]` (PDF) — 페이지 경계, 위치 metadata
- `[--- 섹션 미발견: <header> ---]` (RFC) — sections_hint 매치 실패
- `[--- TTA 검색 결과 없음: <term> ---]` (TTA) — TTA 검색 0건
- (HTML/GfG는 마커 없음 — 빈 컨테이너 시 ""\\n 반환)

마커 패턴 `^\\[--- .* ---\\]$` — Spec B에서 5개+ 누적되면 _markers.py로 통합 검토.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Callable

from parsers import gfg, html_static, pdf, rfc, tta

if TYPE_CHECKING:
    from pathlib import Path

    from schema import SourceEntry

PARSERS: dict[str, Callable[["SourceEntry", "Path"], str]] = {
    "pdf": pdf.parse,
    "rfc": rfc.parse,
    "html_static": html_static.parse,
    "tta": tta.parse,
    "gfg": gfg.parse,
}
