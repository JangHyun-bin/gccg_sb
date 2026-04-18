"""scripts/parsers/gfg.py — GfG 본문 추출 + 광고/메뉴 제거."""
from pathlib import Path

from parsers import gfg


def test_extract_main_content(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "Introduction of Operating System" in out
    assert "Process Management" in out
    assert "Time-Sharing" in out


def test_extract_strips_ads_and_widgets(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "[광고]" not in out
    assert "Comment widget" not in out
    assert "Site nav" not in out
    assert "Footer noise" not in out
