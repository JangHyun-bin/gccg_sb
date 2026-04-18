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


def test_extract_preserves_inline_emphasis_in_sentence():
    """인라인 element(em/strong/code)가 문장 중간에 있을 때 단어별로 잘리지 않아야 한다.

    selectolax의 separator='\\n' 기본 동작이 인라인 element마다 줄바꿈을 만들어
    PostgreSQL docs·Linux man의 prose가 단어 한 개씩 한 줄로 깨졌던 문제 회귀.
    """
    html = (
        "<html><body><main>"
        "<p>The <em>quick</em> <strong>brown</strong> <code>fox()</code> jumps.</p>"
        "</main></body></html>"
    )
    out = html_static._extract(html)
    assert "The quick brown" in out, f"인라인 element 사이 단어가 끊어짐: {out!r}"
    assert "fox() jumps." in out


def test_extract_preserves_pre_block_newlines():
    """<pre> 블록의 줄바꿈은 보존돼야 (코드 블록은 fenced code로 변환)."""
    html = (
        "<html><body><main>"
        "<p>Example:</p>"
        "<pre>line1\nline2\nline3</pre>"
        "<p>After.</p>"
        "</main></body></html>"
    )
    out = html_static._extract(html)
    assert "line1\nline2\nline3" in out
    assert "Example:" in out
    assert "After." in out
    # 코드 블록 마커 확인
    assert "```" in out


def test_extract_separates_paragraphs():
    """블록 element는 \\n\\n 단락 구분 보존."""
    html = (
        "<html><body><main>"
        "<p>Para one.</p>"
        "<p>Para two.</p>"
        "</main></body></html>"
    )
    out = html_static._extract(html)
    # 두 단락 사이에 빈 줄 (\n\n) 존재
    assert "Para one." in out and "Para two." in out
    # Para one과 Para two가 같은 줄에 붙지 않아야
    assert "Para one. Para two." not in out


def test_extract_strips_trailing_navigation_markers():
    """문서 끝의 << Previous / Home / Next >>, (c), Hosting by 같은 nav/footer 제거."""
    html = (
        "<html><body><main>"
        "<h1>Real Content</h1>"
        "<p>Body paragraph here.</p>"
        "</main>"
        "<div>Hosting by Some Provider</div>"
        "<div>&lt;&lt;&lt; Previous Home Next &gt;&gt;&gt;</div>"
        "<div>(c) 2026 Some Org</div>"
        "</body></html>"
    )
    out = html_static._extract(html)
    assert "Real Content" in out
    assert "Body paragraph" in out
    assert "Hosting by" not in out
    assert "Previous Home Next" not in out
    assert "(c) 2026" not in out


def test_extract_preserves_mid_content_words_resembling_nav():
    """본문 중간의 'Previous'·'Hosting' 같은 단어는 살리고 끝부분만 제거."""
    html = (
        "<html><body><main>"
        "<p>Discussion of Previous concept here.</p>"
        "<p>Real content with Hosting and other words.</p>"
        "<p>Final paragraph.</p>"
        "<p>&lt;&lt;&lt; Previous   Home   Next &gt;&gt;&gt;</p>"
        "</main></body></html>"
    )
    out = html_static._extract(html)
    assert "Discussion of Previous concept" in out  # 중간은 유지
    assert "Real content with Hosting and other words" in out
    assert "Final paragraph" in out
    assert "Previous   Home   Next" not in out
