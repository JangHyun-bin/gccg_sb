"""sources_catalog.yaml 의 Pydantic 검증 모델.

Catalog → topic_slug → TopicCatalog → meta + sources[]
"""
from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

SourceType = Literal["pdf", "rfc", "html_static", "tta", "gfg"]


class SourceEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    type: SourceType
    ref: str | None = None  # Tier 1 로컬 파일 경로 (예: ref/ostep.pdf)
    url: str | None = None  # Tier 2~4 원격 URL
    pages: str | None = None  # PDF 페이지 범위 (예: "1-14", "5,7,9-12")
    sections_hint: list[str] | None = None  # 우선 섹션 표시 (선택)
    term: str | None = None  # TTA 용어 단일 검색어


class TopicMeta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    depth_tier: Literal["L1", "L2", "L3"] = "L3"
    primary_focus: str
    domain: Literal["system", "network", "development", "database"] | None = None


class CatalogSourceRef(BaseModel):
    """Catalog 의 source 참조: 단순 ref 문자열 또는 ref + override (pages/term/sections_hint).

    YAML 파싱 시 bare string (예: 'ostep_intro') 도 허용 — pydantic-core가 list 항목
    검증할 때도 동작하도록 model_validator(mode='before') 사용.
    """

    model_config = ConfigDict(extra="forbid")

    ref: str
    pages: str | None = None
    term: str | None = None
    sections_hint: list[str] | None = None

    @model_validator(mode="before")
    @classmethod
    def _accept_string(cls, value):
        if isinstance(value, str):
            return {"ref": value}
        return value


class TopicCatalog(BaseModel):
    model_config = ConfigDict(extra="forbid")

    meta: TopicMeta
    # POC 호환: sources(평면). 새 카탈로그는 use 사용 (Spec B Task 1).
    sources: list[SourceEntry] = Field(default_factory=list)
    use: list[CatalogSourceRef] = Field(default_factory=list)

    @model_validator(mode="after")
    def _exactly_one_form(self):
        if self.sources and self.use:
            raise ValueError(
                "TopicCatalog: sources(POC 평면)와 use(Spec B 신형) 동시 사용 금지. "
                "둘 중 하나만 사용."
            )
        return self


class Catalog(BaseModel):
    """루트 카탈로그. dict 형태의 yaml을 wrap."""

    model_config = ConfigDict(extra="forbid")

    topics: dict[str, TopicCatalog]


class SourceLibrary(BaseModel):
    """Library: id → SourceEntry."""

    model_config = ConfigDict(extra="forbid")

    sources: dict[str, SourceEntry]


def load_catalog(path: Path) -> Catalog:
    """YAML 파일을 읽어 Catalog 인스턴스로 검증·변환."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"카탈로그 루트는 dict여야 함: got {type(raw).__name__}")
    topics = {slug: TopicCatalog(**body) for slug, body in raw.items()}
    return Catalog(topics=topics)


def load_library(path: Path) -> SourceLibrary:
    """YAML 파일 → SourceLibrary."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"library 루트는 dict여야 함: got {type(raw).__name__}")
    sources = {}
    for sid, body in raw.items():
        if not isinstance(body, dict):
            raise ValueError(f"library entry {sid!r}: dict 필요")
        if "id" in body:
            raise ValueError(
                f"library entry {sid!r}: body 에 'id' 필드 사용 금지 (키가 곧 id)"
            )
        sources[sid] = SourceEntry(id=sid, **body)
    return SourceLibrary(sources=sources)


def resolve_catalog(topic: "TopicCatalog", library: SourceLibrary) -> list[SourceEntry]:
    """TopicCatalog.use[] 의 ref → SourceLibrary 에서 SourceEntry 찾아 override 적용."""
    expanded: list[SourceEntry] = []
    for ref in topic.use:
        if ref.ref not in library.sources:
            raise KeyError(f"library 에 ref 없음: {ref.ref}")
        base = library.sources[ref.ref]
        # override 필드만 덮어쓰기
        merged = base.model_copy(
            update={
                k: v
                for k, v in {
                    "pages": ref.pages,
                    "term": ref.term,
                    "sections_hint": ref.sections_hint,
                }.items()
                if v is not None
            }
        )
        expanded.append(merged)
    return expanded
