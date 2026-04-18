"""sources_catalog.yaml 의 Pydantic 검증 모델.

Catalog → topic_slug → TopicCatalog → meta + sources[]
"""
from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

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


class TopicCatalog(BaseModel):
    model_config = ConfigDict(extra="forbid")

    meta: TopicMeta
    sources: list[SourceEntry] = Field(default_factory=list)


class Catalog(BaseModel):
    """루트 카탈로그. dict 형태의 yaml을 wrap."""

    model_config = ConfigDict(extra="forbid")

    topics: dict[str, TopicCatalog]


def load_catalog(path: Path) -> Catalog:
    """YAML 파일을 읽어 Catalog 인스턴스로 검증·변환."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"카탈로그 루트는 dict여야 함: got {type(raw).__name__}")
    topics = {slug: TopicCatalog(**body) for slug, body in raw.items()}
    return Catalog(topics=topics)
