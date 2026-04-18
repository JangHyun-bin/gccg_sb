"""scripts/parsers/pdf.py — PDF 페이지 범위 추출."""
from pathlib import Path

import pytest

from parsers import pdf as pdf_parser
from schema import SourceEntry


def test_parse_pages_arg_simple_range():
    assert pdf_parser._parse_pages("1-3") == [1, 2, 3]


def test_parse_pages_arg_single():
    assert pdf_parser._parse_pages("5") == [5]


def test_parse_pages_arg_mixed():
    assert pdf_parser._parse_pages("1,3,5-7") == [1, 3, 5, 6, 7]


def test_parse_pages_arg_none_returns_all_marker():
    # None을 넘기면 전체 페이지 의미. 호출자가 별도 처리.
    assert pdf_parser._parse_pages(None) is None


def test_parse_local_ref_pdf_extracts_text(root: Path):
    """기존 정처산기 출제기준 PDF가 ref/에 있으니 fixture로 활용."""
    entry = SourceEntry(
        id="jcsg_p1",
        type="pdf",
        ref="ref/1-20260414202530682.pdf",
        pages="1",
    )
    text = pdf_parser.parse(entry, root=root)
    assert len(text) > 100, f"page 1 텍스트가 비정상적으로 짧음: {len(text)}자"
    # 첫 페이지에 '정보처리산업기사' 가 있어야 함
    assert "정보처리산업기사" in text or "정보처리" in text


def test_parse_raises_when_neither_ref_nor_url(root: Path):
    entry = SourceEntry(id="x", type="pdf")
    with pytest.raises(ValueError, match="ref|url"):
        pdf_parser.parse(entry, root=root)


def test_parse_pages_rejects_empty_part():
    with pytest.raises(ValueError, match="빈 페이지 항목"):
        pdf_parser._parse_pages("5,")


def test_parse_pages_rejects_reversed_range():
    with pytest.raises(ValueError, match="잘못된 페이지 범위"):
        pdf_parser._parse_pages("5-3")


def test_parse_pages_rejects_zero():
    with pytest.raises(ValueError, match="1 이상"):
        pdf_parser._parse_pages("0")


def test_parse_out_of_range_raises_indexerror(root: Path):
    """존재하지 않는 페이지를 지정하면 IndexError 발생."""
    entry = SourceEntry(
        id="bad_page",
        type="pdf",
        ref="ref/1-20260414202530682.pdf",
        pages="9999",
    )
    with pytest.raises(IndexError, match="범위 초과"):
        pdf_parser.parse(entry, root=root)
