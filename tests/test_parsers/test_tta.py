"""scripts/parsers/tta.py — TTA 용어집 단건 추출."""
from pathlib import Path

from parsers import tta


def test_extract_first_definition(fixtures: Path):
    html = (fixtures / "tta_운영체제.html").read_text(encoding="utf-8")
    out = tta._extract(html, term="운영체제")
    assert "운영체제" in out
    assert "Operating System" in out
    assert "프로세스 관리" in out
    # 두 번째 결과는 포함되지 않아야 (단건 조회)
    assert "OS 단위의 보안" not in out


def test_extract_returns_marker_when_no_match(fixtures: Path):
    html = "<html><body><p>no results</p></body></html>"
    out = tta._extract(html, term="없는용어")
    assert "[--- TTA 검색 결과 없음:" in out
