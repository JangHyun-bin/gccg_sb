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


def classify_domain(catalog_key: str) -> DomainName:
    """Catalog key → 도메인.

    Catalog key 형식: 's<과목번호>/<slug>'
        예: 's1/1_1_1_운영체제_개념', 's2/1_1_1_데이터_타입', 's3/1_1_1_데이터베이스_개념'

    slug 자체(`1_1_1_…`)는 과목 안에서만 unique이고 70 전체 unique 보장 안 됨.
    catalog yaml key 충돌 + 도메인 식별 모두를 위해 's<subject>/' prefix 필수.
    """
    if "/" not in catalog_key:
        raise ValueError(
            f"catalog_key는 's<subject>/<slug>' 형식이어야 함: got {catalog_key!r}"
        )
    subj_part, slug = catalog_key.split("/", 1)
    if not subj_part.startswith("s"):
        raise ValueError(
            f"subject prefix는 's' 시작이어야 함: got {subj_part!r}"
        )
    try:
        subj = int(subj_part[1:])
    except ValueError as e:
        raise ValueError(f"subject 번호 파싱 실패: {subj_part!r}") from e

    parts = slug.split("_", 3)
    if len(parts) < 3:
        raise ValueError(f"잘못된 slug: {slug!r}")
    dae = int(parts[0])
    jung = int(parts[1])

    # 과목 3 전체 = database
    if subj == 3:
        return "database"

    # 과목 1 분기 (대영역 1 + 중영역으로 system/network 구분)
    if subj == 1:
        if dae == 1 and jung == 1:
            return "system"  # 1_1_* (운영체제)
        if dae == 1 and jung == 2:
            return "network"  # 1_2_* (네트워크)
        return "development"  # 1_3_* (개발환경), 2_* (설계/OOP), 3_* (테스트/UI/배포)

    # 과목 2 = 모두 development
    return "development"


def slug_to_subject_dir(subject: int) -> str:
    """과목 번호 → docs 디렉토리 이름."""
    return {
        1: "01_정보시스템기반기술",
        2: "02_프로그래밍언어활용",
        3: "03_데이터베이스활용",
    }[subject]


def parse_catalog_key(catalog_key: str) -> tuple[int, str]:
    """'s1/1_1_1_운영체제_개념' → (1, '1_1_1_운영체제_개념')."""
    if "/" not in catalog_key:
        raise ValueError(f"catalog_key 형식 오류: {catalog_key!r}")
    subj_part, slug = catalog_key.split("/", 1)
    if not subj_part.startswith("s"):
        raise ValueError(f"subject prefix 오류: {subj_part!r}")
    return int(subj_part[1:]), slug
