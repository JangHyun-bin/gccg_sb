"""scripts/parsers/html_static.py — 정적 HTML 본문 추출."""
from pathlib import Path

from parsers import html_static


def test_extract_main_strips_nav_aside_footer(fixtures: Path):
    html = (fixtures / "postgres_doc.html").read_text(encoding="utf-8")
    out = html_static._extract(html)
    assert "Index Only Scan" in out
    assert "index-only scan" in out
    assert "CREATE INDEX" in out
    # 노이즈 제거 확인
    assert "Top Nav" not in out
    assert "Side panel" not in out
    assert "(c) 2026" not in out
    assert "console.log" not in out


def test_extract_falls_back_to_body_when_no_main():
    html = "<html><body><p>just body</p></body></html>"
    out = html_static._extract(html)
    assert "just body" in out


def test_extract_preserves_code_blocks(fixtures: Path):
    html = (fixtures / "postgres_doc.html").read_text(encoding="utf-8")
    out = html_static._extract(html)
    # <pre> 블록은 코드라 행 분리 유지가 이상적이지만, 최소한 텍스트는 들어와야
    assert "CREATE INDEX idx ON t(a) INCLUDE (b);" in out
