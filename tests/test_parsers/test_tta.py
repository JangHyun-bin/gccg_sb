"""scripts/parsers/tta.py — TTA 용어집 단건 조회 (실 응답 기반)."""
from pathlib import Path

import pytest

from parsers import tta


def test_extract_search_first_result_title(fixtures: Path):
    """검색 결과 페이지의 첫 li에서 한국어/영문/약어 제목 추출."""
    html = (fixtures / "tta_search_real.html").read_text(encoding="utf-8")
    out = tta._extract_search(html, term="운영체제")
    assert "운영" in out and "체제" in out
    assert "Operating System" in out
    # word_seq 라인이 있어야 (다음 단계 detail fetch에 사용)
    assert "word_seq:" in out or "051045-3" in out


def test_extract_search_returns_marker_when_no_match():
    html = (
        "<html><body><div class='container'>"
        "<p class='search_title'>검색결과 <span class='tit_orange'>0건</span></p>"
        "<ul class='mb_35'></ul>"
        "</div></body></html>"
    )
    out = tta._extract_search(html, term="없는용어")
    assert "[--- TTA 검색 결과 없음:" in out


def test_extract_view_page_definition(fixtures: Path):
    """detail 페이지에서 본 정의 텍스트 추출."""
    html = (fixtures / "tta_view_real.html").read_text(encoding="utf-8")
    out = tta._extract_view(html)
    # 정의 본문에 운영체제 관련 핵심 키워드가 있어야
    assert "운영" in out or "운영 체제" in out
    # 카테고리 / 출처 라인
    assert "용어사전" in out or "TTA 정보통신용어사전" in out


def test_extract_word_seq_from_search():
    """검색 결과 첫 li에서 word_seq 추출."""
    html = """
    <html><body>
    <ul class="mb_35">
      <li><dl>
        <dt><a href="javascript:fn_dictionaryView('051045-3')"><b>운영 체제</b></a></dt>
        <dd>컴퓨터를 효율적으로 ...</dd>
      </dl></li>
    </ul>
    </body></html>
    """
    seq = tta._extract_word_seq(html)
    assert seq == "051045-3"


def test_extract_word_seq_returns_none_when_no_match():
    html = "<html><body><p>no results</p></body></html>"
    seq = tta._extract_word_seq(html)
    assert seq is None
