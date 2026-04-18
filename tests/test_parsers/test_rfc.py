"""scripts/parsers/rfc.py — RFC plain text 추출 + 섹션 hint."""
from pathlib import Path

from parsers import rfc


def test_extract_section_finds_named_section(fixtures: Path):
    text = (fixtures / "rfc_sample.txt").read_text(encoding="utf-8")
    out = rfc._extract_section(text, "2.  Architecture")
    assert out is not None
    assert "World Wide Web" in out
    # 다음 섹션(2.1) 직전까지만
    assert "Client/Server" not in out


def test_extract_section_subsection(fixtures: Path):
    text = (fixtures / "rfc_sample.txt").read_text(encoding="utf-8")
    out = rfc._extract_section(text, "2.1.  Client/Server Messaging")
    assert out is not None
    assert "stateless request/response" in out


def test_extract_section_returns_none_on_miss(fixtures: Path):
    text = (fixtures / "rfc_sample.txt").read_text(encoding="utf-8")
    out = rfc._extract_section(text, "99.  Nonexistent")
    assert out is None


def test_assemble_with_hints(fixtures: Path):
    text = (fixtures / "rfc_sample.txt").read_text(encoding="utf-8")
    out = rfc._assemble(text, ["1.  Introduction", "2.1.  Client/Server Messaging"])
    assert "stateless application" in out
    assert "stateless request/response" in out


def test_assemble_no_hints_returns_full(fixtures: Path):
    text = (fixtures / "rfc_sample.txt").read_text(encoding="utf-8")
    out = rfc._assemble(text, None)
    assert out == text
