"""scripts/schema.py — Library + CatalogSourceRef 검증."""
from pathlib import Path

import pytest
from pydantic import ValidationError

from schema import (
    Catalog,
    CatalogSourceRef,
    SourceEntry,
    SourceLibrary,
    TopicCatalog,
    TopicMeta,
    load_library,
    resolve_catalog,
)


def test_source_library_loads_from_yaml(tmp_path: Path):
    """library yaml → SourceLibrary 로드."""
    yaml_text = """
ostep_intro:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
  pages: "1-14"
linux_man_standards:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/standards.7.html
"""
    p = tmp_path / "lib.yaml"
    p.write_text(yaml_text, encoding="utf-8")
    lib = load_library(p)
    assert "ostep_intro" in lib.sources
    assert lib.sources["ostep_intro"].type == "pdf"
    assert lib.sources["linux_man_standards"].url.startswith("https://man7.org")


def test_catalog_source_ref_string_form():
    """use: ['ostep_intro'] 같은 문자열 ref."""
    ref = CatalogSourceRef.model_validate("ostep_intro")
    assert ref.ref == "ostep_intro"
    assert ref.pages is None
    assert ref.term is None


def test_catalog_source_ref_dict_form():
    """use: [{ref: 'tta_template', term: '운영체제'}] 같은 dict ref."""
    ref = CatalogSourceRef.model_validate({"ref": "tta_template", "term": "운영체제"})
    assert ref.ref == "tta_template"
    assert ref.term == "운영체제"


def test_resolve_catalog_expands_refs(tmp_path: Path):
    """ref → 실제 SourceEntry expand."""
    library = SourceLibrary(
        sources={
            "ostep_intro": SourceEntry(
                id="ostep_intro",
                type="pdf",
                url="https://x/intro.pdf",
                pages="1-14",
            ),
            "tta_template": SourceEntry(id="tta_template", type="tta"),
        }
    )
    topic = TopicCatalog(
        meta=TopicMeta(primary_focus="x"),
        use=[
            CatalogSourceRef(ref="ostep_intro"),
            CatalogSourceRef(ref="tta_template", term="운영체제"),
        ],
    )
    expanded = resolve_catalog(topic, library)
    assert len(expanded) == 2
    assert expanded[0].id == "ostep_intro"
    assert expanded[0].pages == "1-14"  # library 기본값 유지
    assert expanded[1].id == "tta_template"
    assert expanded[1].term == "운영체제"  # override 적용


def test_resolve_catalog_pages_override():
    """ref + pages override → library 기본값 무시."""
    library = SourceLibrary(
        sources={
            "ostep_intro": SourceEntry(
                id="ostep_intro", type="pdf", url="https://x/intro.pdf", pages="1-14"
            ),
        }
    )
    topic = TopicCatalog(
        meta=TopicMeta(primary_focus="x"),
        use=[CatalogSourceRef(ref="ostep_intro", pages="5-10")],
    )
    expanded = resolve_catalog(topic, library)
    assert expanded[0].pages == "5-10"


def test_resolve_catalog_unknown_ref_raises():
    library = SourceLibrary(sources={})
    topic = TopicCatalog(
        meta=TopicMeta(primary_focus="x"),
        use=[CatalogSourceRef(ref="nonexistent")],
    )
    with pytest.raises(KeyError, match="nonexistent"):
        resolve_catalog(topic, library)


def test_topic_catalog_loads_string_refs_from_yaml(tmp_path: Path):
    """C1 회귀: YAML 안 bare-string use 항목이 load_catalog 경로에서 작동."""
    from schema import load_catalog

    p = tmp_path / "cat.yaml"
    p.write_text(
        "topic_x:\n"
        "  meta: {primary_focus: 'x'}\n"
        "  use:\n"
        "    - ostep_intro\n"
        "    - {ref: tta_template, term: '커널'}\n",
        encoding="utf-8",
    )
    cat = load_catalog(p)
    refs = cat.topics["topic_x"].use
    assert refs[0].ref == "ostep_intro"
    assert refs[0].term is None
    assert refs[1].ref == "tta_template"
    assert refs[1].term == "커널"


def test_topic_catalog_rejects_both_sources_and_use():
    """I2: sources와 use 동시 populated → ValidationError."""
    with pytest.raises(ValidationError, match="동시 사용 금지"):
        TopicCatalog(
            meta=TopicMeta(primary_focus="x"),
            sources=[SourceEntry(id="a", type="pdf", url="https://x")],
            use=[CatalogSourceRef(ref="b")],
        )


def test_load_library_rejects_id_in_body(tmp_path: Path):
    """I1: yaml body 에 id 필드 있으면 명시적 ValueError."""
    p = tmp_path / "lib.yaml"
    p.write_text(
        "foo:\n  id: foo\n  type: pdf\n  url: https://x\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="'id' 필드 사용 금지"):
        load_library(p)
