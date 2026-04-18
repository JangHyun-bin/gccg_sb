"""인터리브 batch 정렬 + 도메인 식별 헬퍼.

도메인 매핑 규칙 (Spec B):
- system: 과목 1의 1_1_* (운영체제)
- network: 과목 1의 1_2_* (네트워크)
- database: 과목 3 전체 (DB 이론·SQL·프로시저·성능)
- development: 나머지 (1_3_*, 2_*, 과목 2 전체)
"""
from __future__ import annotations

from typing import Literal
from itertools import zip_longest

DomainName = Literal["system", "network", "development", "database"]
DOMAINS: tuple[DomainName, ...] = ("system", "network", "development", "database")


def interleaved_order(subj_topics: dict[int, list[str]]) -> list[str]:
    """과목별 topic list → round-robin 인터리브 단일 list.

    예: {1: [a, b, c, d], 2: [x], 3: [y, z]} → [a, x, y, b, z, c, d]
    """
    cols = [subj_topics[k] for k in sorted(subj_topics.keys())]
    out: list[str] = []
    for row in zip_longest(*cols):
        for cell in row:
            if cell is not None:
                out.append(cell)
    return out


def make_batches(topics: list[str], size: int = 10) -> list[list[str]]:
    """topics → size 개 단위 batch list."""
    if size <= 0:
        raise ValueError(f"size 는 1 이상: got {size}")
    return [topics[i : i + size] for i in range(0, len(topics), size)]


def classify_domain(slug: str) -> DomainName:
    """주제 slug → 도메인.

    slug 형식: <과목번호>_<대영역>_<중영역>_<제목>
    """
    parts = slug.split("_", 3)
    if len(parts) < 3:
        raise ValueError(f"잘못된 slug: {slug!r}")
    subj = int(parts[0])
    dae = int(parts[1])

    # 과목 3 전체 = database
    if subj == 3:
        return "database"

    # 과목 1 분기 (대영역 기준)
    if subj == 1:
        if dae == 1:
            return "system"  # 1_1_* (운영체제)
        if dae == 2:
            return "network"  # 1_2_* (네트워크)
        return "development"  # 1_3_* (개발환경 등)

    # 과목 2 = 모두 development
    return "development"
