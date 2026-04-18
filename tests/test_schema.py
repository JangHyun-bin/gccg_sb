"""scripts/schema.py — 카탈로그 Pydantic 모델 검증."""
from pathlib import Path

import pytest
from pydantic import ValidationError

from schema import Catalog, SourceEntry, TopicCatalog, TopicMeta, load_catalog


def test_source_entry_pdf_with_local_ref():
    s = SourceEntry(id="ostep_intro", type="pdf", ref="ref/ostep.pdf", pages="1-14")
    assert s.id == "ostep_intro"
    assert s.type == "pdf"
    assert s.ref == "ref/ostep.pdf"
    assert s.pages == "1-14"
    assert s.url is None


def test_source_entry_pdf_with_url():
    s = SourceEntry(
        id="ostep_intro",
        type="pdf",
        url="https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf",
        pages="1-14",
    )
    assert s.url.endswith(".pdf")
    assert s.ref is None


def test_source_entry_rejects_unknown_type():
    with pytest.raises(ValidationError):
        SourceEntry(id="x", type="word")


def test_source_entry_rfc():
    s = SourceEntry(id="rfc791", type="rfc", url="https://www.rfc-editor.org/rfc/rfc791.txt")
    assert s.type == "rfc"


def test_source_entry_tta_uses_term():
    s = SourceEntry(id="tta_os", type="tta", term="운영체제")
    assert s.term == "운영체제"


def test_load_catalog_from_yaml(tmp_path: Path):
    yaml_text = """
1_1_1_운영체제_개념:
  meta:
    depth_tier: L3
    primary_focus: "OS 정의·역할·발달사·커널 구조"
  sources:
    - id: ostep_intro
      type: pdf
      url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
      pages: "1-14"
    - id: linux_man_intro
      type: html_static
      url: https://man7.org/linux/man-pages/man7/standards.7.html
    - id: tta_운영체제
      type: tta
      term: 운영체제
"""
    p = tmp_path / "cat.yaml"
    p.write_text(yaml_text, encoding="utf-8")
    cat = load_catalog(p)
    assert "1_1_1_운영체제_개념" in cat.topics
    topic = cat.topics["1_1_1_운영체제_개념"]
    assert topic.meta.depth_tier == "L3"
    assert len(topic.sources) == 3
    assert topic.sources[0].type == "pdf"
    assert topic.sources[2].term == "운영체제"


def test_load_catalog_validation_error_on_bad_type(tmp_path: Path):
    yaml_text = """
1_1_1_x:
  meta:
    depth_tier: L3
    primary_focus: x
  sources:
    - id: bad
      type: invalid_type
      url: https://x
"""
    p = tmp_path / "cat.yaml"
    p.write_text(yaml_text, encoding="utf-8")
    with pytest.raises(ValidationError):
        load_catalog(p)


def test_source_entry_rejects_unknown_field():
    """typo 보호: SourceEntry에 정의 안 된 필드는 ValidationError."""
    with pytest.raises(ValidationError):
        SourceEntry(id="x", type="pdf", pgaes="1-14")  # typo: pgaes vs pages


def test_topic_meta_requires_primary_focus():
    """primary_focus 누락 시 ValidationError."""
    with pytest.raises(ValidationError):
        TopicMeta(depth_tier="L3")


def test_topic_catalog_allows_empty_sources():
    """sources 빈 리스트 허용 (default_factory)."""
    t = TopicCatalog(meta=TopicMeta(primary_focus="x"), sources=[])
    assert t.sources == []
