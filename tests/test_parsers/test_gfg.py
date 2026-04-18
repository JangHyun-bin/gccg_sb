"""scripts/parsers/gfg.py — GfG 본문 추출 + 광고/메뉴 제거."""
from pathlib import Path

from parsers import gfg


def test_extract_main_content(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "Introduction of Operating System" in out
    assert "Process Management" in out
    assert "Time-Sharing" in out
    # 인라인 boundary 회귀 가드: <strong> 사이의 prose가 한 문장으로 보존돼야
    assert "An Operating System (OS) is system software" in out


def test_extract_strips_ads_and_widgets(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "[광고]" not in out
    assert "Comment widget" not in out
    assert "Site nav" not in out
    assert "Footer noise" not in out


def test_extract_preserves_inline_emphasis_in_sentence():
    """GfG의 prose 안 인라인 element(<strong>, <em>, <code>)가 단어별로 잘리지 않아야 한다.

    Task 6 fixup이 html_static에 들어갔지만 Task 8 gfg는 같은 코드를 복사하지 못해
    회귀했던 케이스. 공유 helper(_html_extract)로 통합 후 가드.
    """
    html = (
        "<html><body>"
        "<article class='article-content'>"
        "<p>The <strong>page table</strong> stores <em>virtual-to-physical</em> "
        "<code>mappings()</code> for each process.</p>"
        "</article>"
        "</body></html>"
    )
    out = gfg._extract(html)
    assert "The page table stores virtual-to-physical" in out, (
        f"인라인 element 사이 단어가 끊어짐: {out!r}"
    )
    assert "mappings() for each process." in out
