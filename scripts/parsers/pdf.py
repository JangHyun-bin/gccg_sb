"""PDF 페이지 범위 → plain text. 로컬 ref + URL 다운로드 모두 지원."""
from __future__ import annotations

import tempfile
from pathlib import Path

import httpx
import pdfplumber

from schema import SourceEntry


def _parse_pages(spec: str | None) -> list[int] | None:
    """'1-14' / '5,7,9-12' / '5' / None → page index 리스트.

    None: 전체 페이지 의미 (caller에서 별도 처리).
    카탈로그 typo를 즉시 잡기 위해 검증을 엄격하게 한다.
    """
    if spec is None:
        return None
    pages: list[int] = []
    for raw in spec.split(","):
        part = raw.strip()
        if not part:
            raise ValueError(f"빈 페이지 항목: {spec!r}")
        if "-" in part:
            lo_s, hi_s = part.split("-", 1)
            lo, hi = int(lo_s), int(hi_s)
            if lo < 1 or hi < lo:
                raise ValueError(f"잘못된 페이지 범위: {part!r} (lo={lo}, hi={hi})")
            pages.extend(range(lo, hi + 1))
        else:
            n = int(part)
            if n < 1:
                raise ValueError(f"페이지 번호는 1 이상: {part!r}")
            pages.append(n)
    return pages


def _extract(pdf_path: Path, pages: list[int] | None) -> str:
    out: list[str] = []
    with pdfplumber.open(str(pdf_path)) as doc:
        total = len(doc.pages)
        if pages is None:
            indexed = list(enumerate(doc.pages, start=1))
        else:
            indexed = []
            for n in pages:
                if not (1 <= n <= total):
                    raise IndexError(
                        f"페이지 {n} 범위 초과: PDF 총 {total}쪽 ({pdf_path.name})"
                    )
                indexed.append((n, doc.pages[n - 1]))
        for n, page in indexed:
            txt = page.extract_text() or ""
            out.append(f"\n[--- page {n} ---]\n{txt}")
    return "\n".join(out).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    """SourceEntry → 추출 텍스트.

    entry.ref 우선, 없으면 entry.url 다운로드 후 처리.
    """
    pages = _parse_pages(entry.pages)
    if entry.ref:
        pdf_path = root / entry.ref
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF ref 없음: {pdf_path}")
        return _extract(pdf_path, pages)
    if entry.url:
        with httpx.Client(timeout=60.0, follow_redirects=True) as client:
            resp = client.get(entry.url)
            resp.raise_for_status()
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(resp.content)
            tmp_path = Path(tmp.name)
        try:
            return _extract(tmp_path, pages)
        finally:
            tmp_path.unlink(missing_ok=True)
    raise ValueError(f"PDF entry {entry.id}: ref 또는 url 필요")
