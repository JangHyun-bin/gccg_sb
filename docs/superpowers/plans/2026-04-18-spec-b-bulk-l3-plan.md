# Spec B — 정처산기 필기 70주제 L3 bulk 보강 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 정처산기 필기 69 세세항목 (1_1_1 제외, POC 완료) 을 외부 권위자료로 L3 깊이 보강. Phase 0 부트스트랩 (library + 70 catalog + 4 도메인 prompt) → Phase 1 7 batch 실행 → Phase 2 fixup → Phase 3 최종 측정.

**Architecture:** Library + Topic mapping yaml 분리 (DRY) + 도메인별 4종 §9 부록 템플릿. Controller (메인 세션)가 batch 단위 (10주제 인터리브) 로 subagent dispatch, 각 subagent는 도메인 prompt + raw_sources + 기존 .md 보고 §9 작성. 매 batch 종료 시 push + 사용자 sample review.

**Tech Stack:** 신규 의존성 없음. POC 인프라 (pdfplumber, pyyaml, pydantic, httpx, selectolax, pytest) 그대로 사용.

**Spec:** `docs/superpowers/specs/2026-04-18-spec-b-bulk-l3-design.md`

**Worktree:** None — 프로젝트 관행대로 main 직접. Phase 0/1/2/3 별 명시적 push 게이트.

---

## File Structure

### 신규 파일

| 경로 | 책임 |
|---|---|
| `scripts/schema.py` (확장) | `CatalogSourceRef` 모델 + library ref 검증 |
| `scripts/batch_helpers.py` | 인터리브 batch 구성, 도메인 식별 helper |
| `scripts/prompts/l3_system.md` | OS 도메인 (1_1_*) §9 prompt |
| `scripts/prompts/l3_network.md` | 네트워크 도메인 (1_2_*) §9 prompt |
| `scripts/prompts/l3_development.md` | 개발/언어/SE/보안 도메인 (40 topics) §9 prompt |
| `scripts/prompts/l3_database.md` | DB 도메인 (3_*) §9 prompt |
| `scripts/prompts/batch_procedure.md` | per-batch dispatch procedure (controller 참조용) |
| `work/sources_library.yaml` | ~30 sources 정의 |
| `work/review/SPEC_B_progress.md` | 70주제 status tracker |
| `work/review/SPEC_B_fixup_queue.md` | minor issue 누적 |
| `work/review/SPEC_B_실측.md` | Phase 3 산출물 |
| `tests/test_schema_library.py` | library ref 검증 테스트 |
| `tests/test_batch_helpers.py` | 인터리브 logic 테스트 |

### 수정 파일

| 경로 | 변경 |
|---|---|
| `work/sources_catalog.yaml` | POC 평면 → library refs 형식, 70 entries |
| `tests/test_schema.py` | CatalogSourceRef 회귀 테스트 추가 |
| 69 × `docs/정처산기/필기/<subject>/<slug>.md` | 각 §9 부록 추가 (Phase 1) |

### 산출물 (gitignored)

| 경로 | 내용 |
|---|---|
| `work/raw_sources/<69 slugs>/*.txt` | 각 주제 fetch 결과 |

---

## Phase 0 — Bootstrap (Tasks 1-9)

목표: per-batch 실행 가능한 인프라 일괄 완성. 사용자 review 게이트 후 Phase 1 진입.

---

### Task 1: schema.py 확장 — CatalogSourceRef + library validation

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/schema.py`
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_schema.py` (회귀 테스트 추가)
- Create: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_schema_library.py`

POC 카탈로그는 평면 `SourceEntry` 만 지원했음. Spec B의 library + catalog 구조를 위해 다음 추가:
- `SourceLibrary` 모델 (id → SourceEntry dict)
- `CatalogSourceRef` (library ref + 주제별 override)
- `Catalog.use[]` 필드가 string ref 또는 CatalogSourceRef 모두 허용
- `resolve_catalog(catalog, library)` 함수가 ref → 실제 SourceEntry로 expand

- [ ] **Step 1.1: 실패 테스트 작성**

`tests/test_schema_library.py`:

```python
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
```

- [ ] **Step 1.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema_library.py -v
```

Expected: ImportError (no `SourceLibrary`/`CatalogSourceRef`/`load_library`/`resolve_catalog`).

- [ ] **Step 1.3: schema.py 확장**

`/Users/janghyunbin/Desktop/gccg_sb/scripts/schema.py` 끝부분에 추가 + `TopicCatalog` 의 `sources` 필드를 `use: list[CatalogSourceRef]` 로 새로 정의 (POC 호환은 별도):

```python
class CatalogSourceRef(BaseModel):
    """Catalog 의 source 참조: 단순 ref 문자열 또는 ref + override (pages/term/sections_hint).

    Validator가 string과 dict 두 형태 모두 허용.
    """

    model_config = ConfigDict(extra="forbid")

    ref: str
    pages: str | None = None
    term: str | None = None
    sections_hint: list[str] | None = None

    @classmethod
    def model_validate(cls, value, *args, **kwargs):
        if isinstance(value, str):
            return cls(ref=value)
        return super().model_validate(value, *args, **kwargs)


class SourceLibrary(BaseModel):
    """Library: id → SourceEntry."""

    model_config = ConfigDict(extra="forbid")

    sources: dict[str, SourceEntry]


def load_library(path: Path) -> SourceLibrary:
    """YAML 파일 → SourceLibrary."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"library 루트는 dict여야 함: got {type(raw).__name__}")
    sources = {}
    for sid, body in raw.items():
        if not isinstance(body, dict):
            raise ValueError(f"library entry {sid!r}: dict 필요")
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
```

`TopicCatalog` 모델 변경:

```python
class TopicCatalog(BaseModel):
    model_config = ConfigDict(extra="forbid")

    meta: TopicMeta
    # POC 호환: sources(평면) — 점진 deprecate. 새 카탈로그는 use 사용.
    sources: list[SourceEntry] = Field(default_factory=list)
    use: list[CatalogSourceRef] = Field(default_factory=list)
```

(POC `sources` 필드 유지로 1_1_1_운영체제_개념 의 기존 카탈로그 호환. Spec B 새 카탈로그는 `use` 사용.)

- [ ] **Step 1.4: 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema_library.py tests/test_schema.py -v
```

Expected: 6 + 10 = 16 passed (10은 기존 schema 테스트).

- [ ] **Step 1.5: 전체 회귀**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v 2>&1 | tail -3
```

Expected: 53 passed (47 기존 + 6 신규).

- [ ] **Step 1.6: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/schema.py tests/test_schema_library.py tests/test_schema.py && git commit -m "$(cat <<'EOF'
Spec B Task 1: schema 확장 — CatalogSourceRef + SourceLibrary + resolve

- SourceLibrary: id → SourceEntry dict (work/sources_library.yaml 검증)
- CatalogSourceRef: 문자열 ref 또는 dict ref(pages/term/sections_hint override)
- resolve_catalog(): TopicCatalog.use[] → 실제 SourceEntry 리스트로 expand
- TopicCatalog.use 필드 추가 (POC sources 호환 유지)
- 6 신규 테스트

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 2: batch_helpers.py — 인터리브 batch 구성

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/batch_helpers.py`
- Create: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_batch_helpers.py`

Controller가 70주제를 인터리브 순서로 정렬·batch 단위 (10) 로 분할.

- [ ] **Step 2.1: 실패 테스트 작성**

`tests/test_batch_helpers.py`:

```python
"""batch_helpers — 인터리브 정렬 + 도메인 식별."""
from batch_helpers import (
    DOMAIN_FOR_SLUG,
    classify_domain,
    interleaved_order,
    make_batches,
)


def test_interleave_round_robin_3_subjects():
    """과목 1·2·3 round-robin: 1_X, 2_X, 3_X, 1_X, ..."""
    subj_topics = {
        1: ["1_1_1", "1_1_2", "1_1_3"],
        2: ["2_1_1", "2_1_2"],
        3: ["3_1_1", "3_1_2", "3_1_3"],
    }
    out = interleaved_order(subj_topics)
    # 첫 3개는 1·2·3 각각
    assert out[:3] == ["1_1_1", "2_1_1", "3_1_1"]
    # 4번째는 1번 과목 다시
    assert out[3] == "1_1_2"
    # 전체 길이 = 합
    assert len(out) == 8


def test_interleave_handles_uneven_subjects():
    """과목 길이 다름 — 짧은 과목 끝나면 나머지로만."""
    subj_topics = {1: ["a", "b", "c", "d"], 2: ["x"], 3: ["y", "z"]}
    out = interleaved_order(subj_topics)
    # a, x, y, b, z, c, d (과목2 1개라 첫 cycle 후 끝, 과목3는 2개)
    assert out[:3] == ["a", "x", "y"]
    assert "d" in out
    assert len(out) == 7


def test_make_batches_default_10():
    topics = [f"t_{i}" for i in range(25)]
    batches = make_batches(topics, size=10)
    assert len(batches) == 3
    assert len(batches[0]) == 10
    assert len(batches[1]) == 10
    assert len(batches[2]) == 5


def test_classify_domain_system():
    assert classify_domain("1_1_1_운영체제_개념") == "system"
    assert classify_domain("1_1_4_쉘_스크립트") == "system"


def test_classify_domain_network():
    assert classify_domain("1_2_1_프로토콜") == "network"
    assert classify_domain("1_2_5_IP_주소_체계") == "network"


def test_classify_domain_database():
    assert classify_domain("3_1_1_데이터베이스_개념") == "database"
    assert classify_domain("3_2_4_인덱스") == "database"


def test_classify_domain_development_default():
    """과목 1의 1_3_*, 2_*, 3_3_* 및 과목 2 전체 = development."""
    assert classify_domain("1_3_2_개발도구_설치") == "development"
    assert classify_domain("2_1_1_설계_모델링_개념") == "development"
    assert classify_domain("2_4_1_보안_취약성_개념") == "development"  # 보안도 development variant
    assert classify_domain("3_3_1_프로시저_이해") == "database"  # 3_3은 DB 프로시저라 database
```

- [ ] **Step 2.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_batch_helpers.py -v
```

Expected: ImportError.

- [ ] **Step 2.3: batch_helpers.py 작성**

```python
"""인터리브 batch 정렬 + 도메인 식별 헬퍼.

도메인 매핑 규칙 (Spec B):
- system: 과목 1의 1_1_* (운영체제)
- network: 과목 1의 1_2_* (네트워크)
- database: 과목 3 전체 (DB 이론·SQL·프로시저·성능)
- development: 나머지 (1_3_*, 2_*, 과목 2 전체)
"""
from __future__ import annotations

from itertools import zip_longest

DomainName = str  # "system" | "network" | "development" | "database"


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
    jung = int(parts[2])

    # 과목 3 전체 = database
    if subj == 3:
        return "database"

    # 과목 1 분기
    if subj == 1:
        if dae == 1 and jung == 1:
            return "system"
        if dae == 1 and jung == 2:
            return "network"
        return "development"  # 1_1_3, 1_3_*, 2_*, 3_*

    # 과목 2 = 모두 development
    return "development"


# Outline 참조용 매핑 (Phase 0 catalog 작성 시 활용)
# 실제 70 slug 리스트는 catalog 작성 시 outline에서 추출 — 여기는 도메인 매핑 검증용 sample
DOMAIN_FOR_SLUG: dict[str, DomainName] = {}  # 비워둠 — 동적 사용 (classify_domain) 권장
```

- [ ] **Step 2.4: 통과 확인 + 회귀**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_batch_helpers.py tests/ -v 2>&1 | tail -3
```

Expected: 60 passed total (53 + 7 신규).

- [ ] **Step 2.5: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/batch_helpers.py tests/test_batch_helpers.py && git commit -m "$(cat <<'EOF'
Spec B Task 2: batch_helpers — 인터리브 정렬 + 도메인 식별

- interleaved_order(): round-robin 과목 1·2·3 cycle
- make_batches(topics, size=10): batch 분할
- classify_domain(slug): system/network/development/database 4종

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 3: sources_library.yaml — 30 sources

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/sources_library.yaml`
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/.gitignore` (이미 `!work/sources_catalog.yaml` 화이트리스트 → `!work/sources_library.yaml` 추가)

- [ ] **Step 3.1: .gitignore 화이트리스트 추가**

`/Users/janghyunbin/Desktop/gccg_sb/.gitignore` 의 `!work/sources_catalog.yaml` 줄 다음에 추가:

```
!work/sources_library.yaml
```

- [ ] **Step 3.2: library yaml 작성**

`/Users/janghyunbin/Desktop/gccg_sb/work/sources_library.yaml`:

```yaml
# Spec B — Source Library
# 70 정처산기 필기 주제에서 공유하는 외부 권위자료 30 sources.
# 각 source는 catalog의 use[] 에서 ref 로 참조.

# === Tier 1: OS·시스템 (OSTEP local-style) ===

ostep_intro:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
  pages: "1-14"

ostep_processes:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf
  pages: "1-12"

ostep_memory:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf
  pages: "1-15"

ostep_threads:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf
  pages: "1-14"

# === Tier 2: 표준 / RFC / POSIX ===

posix_intro:
  type: html_static
  url: https://pubs.opengroup.org/onlinepubs/9699919799/functions/V2_chap01.html

posix_threads:
  type: html_static
  url: https://pubs.opengroup.org/onlinepubs/9699919799/functions/V2_chap02_09.html

rfc_791_ipv4:
  type: rfc
  url: https://www.rfc-editor.org/rfc/rfc791.txt

rfc_793_tcp:
  type: rfc
  url: https://www.rfc-editor.org/rfc/rfc793.txt

rfc_768_udp:
  type: rfc
  url: https://www.rfc-editor.org/rfc/rfc768.txt

rfc_7230_http:
  type: rfc
  url: https://www.rfc-editor.org/rfc/rfc7230.txt

rfc_8200_ipv6:
  type: rfc
  url: https://www.rfc-editor.org/rfc/rfc8200.txt

# === Tier 3: Linux man pages ===

linux_man_standards:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/standards.7.html

linux_man_credentials:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/credentials.7.html

linux_man_capabilities:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/capabilities.7.html

linux_man_signal:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/signal.7.html

linux_man_pipe:
  type: html_static
  url: https://man7.org/linux/man-pages/man7/pipe.7.html

# === Tier 3: vendor docs (DB) ===

postgres_indexes:
  type: html_static
  url: https://www.postgresql.org/docs/current/indexes-types.html

postgres_explain:
  type: html_static
  url: https://www.postgresql.org/docs/current/using-explain.html

postgres_plpgsql:
  type: html_static
  url: https://www.postgresql.org/docs/current/plpgsql.html

postgres_transactions:
  type: html_static
  url: https://www.postgresql.org/docs/current/tutorial-transactions.html

postgres_normal_forms:
  type: html_static
  url: https://www.postgresql.org/docs/current/ddl-basics.html

# === Tier 3: 보안·웹·도구 ===

owasp_top10:
  type: html_static
  url: https://owasp.org/Top10/

mdn_html:
  type: html_static
  url: https://developer.mozilla.org/en-US/docs/Web/HTML

mdn_css:
  type: html_static
  url: https://developer.mozilla.org/en-US/docs/Web/CSS

mdn_js:
  type: html_static
  url: https://developer.mozilla.org/en-US/docs/Web/JavaScript

git_book:
  type: html_static
  url: https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control

refactoring_guru_patterns:
  type: html_static
  url: https://refactoring.guru/design-patterns

# === Tier 4: GfG ===

gfg_os_intro:
  type: gfg
  url: https://www.geeksforgeeks.org/introduction-of-operating-system-set-1/

gfg_kernel:
  type: gfg
  url: https://www.geeksforgeeks.org/kernel-in-operating-system/

gfg_db_intro:
  type: gfg
  url: https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/

gfg_sql_intro:
  type: gfg
  url: https://www.geeksforgeeks.org/sql-tutorial/

gfg_normalization:
  type: gfg
  url: https://www.geeksforgeeks.org/introduction-of-database-normalization/

gfg_indexing:
  type: gfg
  url: https://www.geeksforgeeks.org/indexing-in-databases-set-1/

gfg_oop:
  type: gfg
  url: https://www.geeksforgeeks.org/introduction-of-object-oriented-programming/

gfg_design_patterns:
  type: gfg
  url: https://www.geeksforgeeks.org/software-design-patterns/

gfg_tcp_ip:
  type: gfg
  url: https://www.geeksforgeeks.org/tcp-ip-model/

# === Tier 4: TTA template ===
# term은 catalog 안에서 주제마다 override

tta_template:
  type: tta
```

- [ ] **Step 3.3: schema 검증**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python -c "
import sys
sys.path.insert(0, 'scripts')
from pathlib import Path
from schema import load_library
lib = load_library(Path('work/sources_library.yaml'))
print(f'OK: {len(lib.sources)} sources')
for sid, s in lib.sources.items():
    print(f'  {sid} [{s.type}]')
"
```

Expected: `OK: 36 sources` (위 yaml의 정확한 개수).

- [ ] **Step 3.4: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add work/sources_library.yaml .gitignore && git commit -m "$(cat <<'EOF'
Spec B Task 3: sources_library.yaml — 36 sources, 4 Tier 분포

- T1 OSTEP × 4 (intro/processes/memory/threads)
- T2 POSIX × 2, RFC × 5 (791/768/793/7230/8200)
- T3 Linux man × 5, postgres docs × 5, OWASP/MDN × 4, git/refactoring guru × 2
- T4 GfG × 9 + TTA template

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 4: 70 catalog 재구성 — 1_1_1 + 69 신규

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/work/sources_catalog.yaml`

POC catalog 의 1_1_1 entry 를 신 형식 (`use:`) 으로 마이그레이션 + 69주제 신규 entry 작성.

> **이 task는 매우 길다 (70 entries × ~10줄 = 700줄 yaml). Subagent 활용 권장.**

- [ ] **Step 4.1: 70 slug 리스트 추출**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && find docs/정처산기/필기 -name "*.md" -not -name "_outline.md" | sed 's|.*/||;s|\.md$||' | sort -u > /tmp/spec_b_slugs.txt
wc -l /tmp/spec_b_slugs.txt
```

Expected: 70 lines.

- [ ] **Step 4.2: subagent dispatch — catalog 재작성**

> 메인 세션에서 subagent를 dispatch. 아래는 dispatch 시 사용할 prompt 골격.

Subagent prompt:

```
Spec B Task 4: 70 정처산기 필기 카탈로그 재작성.

배경: docs/superpowers/specs/2026-04-18-spec-b-bulk-l3-design.md §4.2 의 catalog 재구성 형식을 따라
70 주제 entry 를 work/sources_catalog.yaml 에 작성. 기존 1_1_1 entry는 신 형식 (use:) 으로 변경.

사용 가능 sources: work/sources_library.yaml 의 36 sources (id 그대로 ref).

각 주제 entry 형식:
<slug>:
  meta:
    depth_tier: L3
    domain: <system|network|development|database>  # batch_helpers.classify_domain
    primary_focus: "<주제 1줄 요약>"
  use:
    - <library_ref_1>
    - <library_ref_2>
    - { ref: <library_ref>, pages: "X-Y" }   # override 필요 시
    - { ref: tta_template, term: "<한국어 용어>" }   # TTA는 항상 dict + term

매핑 가이드라인:
- 모든 70 주제에 TTA template 1개 포함 (term은 주제 한국어 키워드)
- system 도메인 4 주제: ostep_*, linux_man_*, posix_intro, gfg_os_intro/kernel
- network 도메인 5 주제: rfc_*, gfg_tcp_ip, linux_man_*
- database 도메인 21 주제: postgres_*, gfg_db_*/sql/normalization/indexing
- development 도메인 40 주제: 도구별 적합한 source 매핑 (예: 1_3_2 개발도구설치 → git_book + 도구 docs)
- 각 주제 5-8 sources

70 slug 리스트는 /tmp/spec_b_slugs.txt 참조.

작성 후:
1. uv run python -c "from pathlib import Path; import sys; sys.path.insert(0,'scripts');
   from schema import load_catalog, load_library, resolve_catalog;
   cat = load_catalog(Path('work/sources_catalog.yaml'));
   lib = load_library(Path('work/sources_library.yaml'));
   for slug, t in cat.topics.items():
     resolve_catalog(t, lib)  # KeyError 시 ref 오타
   print(f'OK: {len(cat.topics)} topics, all refs valid')"

2. git add work/sources_catalog.yaml && git commit
```

> 이 task의 실제 yaml 작성은 subagent가 outline 보고 매핑. 매핑 결정이 700줄 yaml로 너무 커서 plan에 직접 적지 않음.

- [ ] **Step 4.3: schema validation 통과 확인**

(위 prompt step 1 명령)

Expected: `OK: 70 topics, all refs valid`.

- [ ] **Step 4.4: 사용자 sample review**

10주제 무작위 spot check:

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && shuf -n 10 /tmp/spec_b_slugs.txt | while read slug; do
  echo "=== $slug ==="
  awk -v s="$slug" '$0 ~ "^"s":" {found=1; next} found && /^[a-z0-9_]+:/ {exit} found {print}' work/sources_catalog.yaml | head -15
done
```

각 주제 마다 source 5+개 + tta_template 포함 + 도메인 적절한지 확인.

- [ ] **Step 4.5: Commit (subagent 가 이미 commit 했으면 skip)**

---

### Task 5: scripts/prompts/l3_system.md

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_system.md`

OS 도메인 (1_1_*) 4주제용 §9 prompt template.

- [ ] **Step 5.1: prompt 작성**

```markdown
# L3 보강 프롬프트 — System (OS) 도메인

## 컨텍스트

- 주제 slug: {slug}
- 도메인: system
- 기존 본문: docs/정처산기/필기/01_정보시스템기반기술/{slug}.md (기존 ~30-50KB, §1-§8 보존)
- raw_sources: work/raw_sources/{slug}/*.txt (이미 fetch 완료된 외부 자료)

## 작업

기존 .md 끝 (관련 항목 섹션 직전) 에 `## 9. 부록: 외부 권위자료 통합 (L3 보강)` 추가.

## §9 골격 (System 도메인)

### 9.1 OSTEP·Linux man 핵심 발췌 번역 (4 blocks)

각 블록 형식:
> **OSTEP — {chapter title}** (intro.pdf p.X 발췌·번역)
>
> [한국어 번역]
>
> *원문: "..."*

OSTEP intro / processes / memory / threads 중 주제와 가장 관련된 것 4개 발췌.
Linux man (standards / credentials / signal 등) 1-2개 인용 추가.

### 9.2 POSIX·표준화 단원 (1500-2500자)

다음 합성:
- POSIX 진화사 (POSIX.1-1988 → POSIX.1-2017)
- ISO C와의 관계
- "implementation-defined" / "undefined" / "unspecified" 구분
- Linux man의 표준 분류 (V7, BSD, POSIX, SUS, ISO C)

### 9.3 커널·시스템콜·자격 비교 표

5 행 × 6 열 비교 표 권장 (Monolithic/Micro/Hybrid/Nano/Exo × 설계 철학·크기·성능·신뢰성·확장성·대표 OS).

### 9.4 신규 Mermaid 다이어그램 5개

각 다이어그램 위에 `### 9.4.X` 헤딩 + 1-2 문단 설명. 권장 다이어그램:
1. 부팅 흐름 (`flowchart LR`): 전원 → BIOS/UEFI → 부트로더 → 커널 → init/systemd → 셸
2. 시스템 콜 dispatch (`sequenceDiagram`): 사용자 → libc → INT 0x80 → 커널 trap → 핸들러
3. OS 분류 트리 (`flowchart TD`): OS → 범용/RTOS/임베디드 → Unix-like / Windows / macOS
4. UNIX 계보 (`flowchart TD`): AT&T Unix → BSD/SystemV/MINIX/Linux 계보
5. 프로세스 자격 (`classDiagram`): Real/Effective/Saved/Filesystem UID + groups + capabilities

라벨에 한국어 OK, 콜론·괄호 포함 시 큰따옴표.

### 9.5 심화 박스 3-4개

각 박스 형식:
### 💡 심화: [주제]

[2-4 단락 깊이 있는 설명]

권장 주제:
- Monolithic Kernel vs Microkernel (Tanenbaum-Torvalds 1990s 논쟁)
- POSIX 표준의 진화
- 실시간 OS 분류 (Hard/Soft RTOS, PREEMPT_RT)
- (선택) Container vs VM (namespaces/cgroups)

### 9.6 추가 연습 문제 3-5

각 문제 출처 명시 형식:
### 문제 N (4지선다 — OSTEP 출처)
...
**[정답]** ②
**해설:** ...
**근거:** OSTEP intro.pdf p.7 (process abstraction)

### 9.7 추가 읽을거리 표

| 소스 | 형식 | 위치 |
|---|---|---|
| OSTEP — Introduction to Operating Systems | PDF | https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf |
| ... (raw_sources에서 fetch한 모든 source) | | |

## 품질 invariants (모두 충족 필수)

1. §9 부록 추가 후 파일 크기: **80-150KB**
2. 신규 Mermaid 블록: **5개 이상**
3. 외부 source 인용: **5개 이상** (각 인용에 출처 명시)
4. 신규 연습문제: **3-5개**
5. 모든 인용에 출처 명시 (`[OSTEP intro p.X]`, `[Linux man standards(7)]`, `[POSIX § 1.2]`, ...)
6. 기존 §1-§8 본문은 절대 수정·삭제 금지 — append only
7. Korean 서술체 ("~이다/한다/된다")
8. 영문 원어 병기 ("운영체제(Operating System, OS)")
9. 코드 fence 짝수 (`grep -c '^```' file.md` 결과 짝수)
10. 새 헤딩 깊이 ≤ 4 (`####` 까지)

## 도구

- Read 도구로 기존 .md + raw_sources 모두 읽기
- Edit 도구로 §9 추가
- Bash 로 verify.py 통과 + build_index.py + git commit

## 자체 검증

작업 후:
- wc -c 결과가 80,000-150,000 사이?
- grep -c '^```mermaid' 결과 ≥ 5 ?
- grep -c '^####? 문제 ' 결과 기존 + 3-5 ?
- uv run python scripts/verify.py — 해당 파일 ✓ + 실패 0?

## DoD

verify ✓ + build_index ✓ + git commit (메시지: `Spec B {slug}: L3 보강 — system (X KB, N mermaid)`)
```

- [ ] **Step 5.2: 검증**

```bash
ls -la /Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_system.md && wc -l /Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_system.md
```

Expected: 100+ 줄.

- [ ] **Step 5.3: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/prompts/l3_system.md && git commit -m "Spec B Task 5: l3_system.md prompt — OS 도메인 §9 골격 + invariants

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

### Task 6: scripts/prompts/l3_network.md

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_network.md`

Network 도메인 (1_2_*) 5주제 prompt.

- [ ] **Step 6.1: 작성**

내용은 Task 5와 같은 구조이지만 도메인 특화 다음 변경:

- **§9.1**: RFC 핵심 발췌 번역 (RFC 791/793/7230 등 2-4 blocks, 영문 → 한국어)
- **§9.2**: IETF·ISO·IEEE 표준화 (OSI 7계층, TCP/IP 4계층)
- **§9.3**: 프로토콜·계층·헤더 비교 표 (TCP/UDP/HTTP/IP 헤더 필드)
- **§9.4 권장 Mermaid 5**:
  1. OSI 7계층 (`flowchart TD`): 응용·표현·세션·전송·네트워크·데이터링크·물리
  2. TCP 3-way handshake (`sequenceDiagram`): SYN → SYN-ACK → ACK
  3. 서브넷팅 (`flowchart`): /24 → /26 분할
  4. NAT 변환 (`sequenceDiagram`): 내부 PC ↔ NAT ↔ 외부 서버
  5. 라우팅 트리 또는 IPv6 주소 유형
- **§9.5 권장 박스**:
  - TCP vs UDP 선택 기준
  - CIDR 진화 (classful → CIDR)
  - NAT 유형 (Static / Dynamic / PAT)
  - MTU/MSS·단편화
- **§9.6 권장 문제**: 서브넷 계산 1, 헤더 분석 1, RFC 인용 1

나머지 invariants·DoD·도구는 Task 5 동일.

> Subagent 작성 시 Task 5의 prompt 파일을 base로 복사 후 위 도메인 특화 부분만 변경. 직접 작성 절약.

- [ ] **Step 6.2: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/prompts/l3_network.md && git commit -m "Spec B Task 6: l3_network.md prompt — Network 도메인 (RFC 발췌·OSI 다이어그램)

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

### Task 7: scripts/prompts/l3_development.md

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_development.md`

Development 도메인 (40 주제) — 가장 광범위. 도구·언어·SE·OOP·테스트·UI·API·보안 모두 포함.

- [ ] **Step 7.1: 작성**

Task 5 base + 다음 도메인 특화:

- **§9.1**: 공식 spec/docs 발췌 (JLS / PEP / MDN / OWASP 등 — 주제에 따라 4 blocks)
- **§9.2**: 표준·관용·Best Practice (예: SOLID, Clean Code, REST 6 제약, OWASP Top 10)
- **§9.3**: 도구·언어·패턴 비교 표 (Maven vs Gradle / JUnit vs TestNG / REST vs gRPC)
- **§9.4 권장 Mermaid 5**:
  1. 도구 사용 흐름 (예: Maven build lifecycle)
  2. 아키텍처 패턴 (예: MVC, MVVM)
  3. OOP 관계 (`classDiagram`)
  4. CI/CD 파이프라인 (`flowchart LR`)
  5. OWASP Top 10 매핑 또는 도구 의존성 그래프
- **§9.5 권장 박스**:
  - 도구 선택 가이드
  - 언어 진화 (예: Java 8 → 17, Python 2 → 3)
  - SOLID 적용 사례
  - Pessimistic vs Optimistic
- **§9.6 권장 문제**: 코드 검토 1, 도구 출력 분석 1, 패턴 매칭 1

> 이 prompt는 40 주제에 적용되므로 가장 일반화된 형태로 작성. 주제별 적합한 source는 catalog 의 use[] 가 결정.

- [ ] **Step 7.2: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/prompts/l3_development.md && git commit -m "Spec B Task 7: l3_development.md prompt — Development 도메인 (40 주제)

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

### Task 8: scripts/prompts/l3_database.md

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/l3_database.md`

Database 도메인 (21 주제) prompt.

- [ ] **Step 8.1: 작성**

Task 5 base + DB 특화:

- **§9.1**: PostgreSQL/Oracle/ANSI SQL spec 발췌 (2-4 blocks)
- **§9.2**: ANSI/ISO SQL 표준 (SQL-92/99/2003/2016 진화)
- **§9.3**: postgres vs Oracle vs MySQL 차이 (정규화·인덱스·트랜잭션 구문)
- **§9.4 권장 Mermaid 5**:
  1. ER → 릴레이션 변환 (`flowchart`)
  2. 정규화 단계 (`flowchart LR`): 1NF → 2NF → 3NF → BCNF
  3. B-Tree 인덱스 구조 (`flowchart TD`)
  4. 트랜잭션 ACID (`sequenceDiagram`)
  5. EXPLAIN 흐름 (`flowchart`)
- **§9.5 권장 박스**:
  - NewSQL vs NoSQL
  - MVCC (snapshot isolation)
  - 분산 트랜잭션 (2PC vs SAGA)
  - 통계·옵티마이저
- **§9.6 권장 문제**: SQL 작성 1-2, EXPLAIN 분석 1, 정규화 1

- [ ] **Step 8.2: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/prompts/l3_database.md && git commit -m "Spec B Task 8: l3_database.md prompt — Database 도메인 (21 주제)

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

### Task 9: batch procedure 문서 + progress.md 초기화

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/scripts/prompts/batch_procedure.md`
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_progress.md`
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_fixup_queue.md`

- [ ] **Step 9.1: batch_procedure.md 작성**

```markdown
# Per-batch dispatch procedure (controller 참조용)

각 Phase 1 batch task (Task 11-17)에서 controller가 따라야 할 절차.

## 입력
- batch_topics: 10 주제 slug list (인터리브 순)
- library: work/sources_library.yaml
- catalog: work/sources_catalog.yaml

## 절차 (per topic, 순차)

1. **Domain 식별**: `classify_domain(slug)` → "system" / "network" / "development" / "database"
2. **Catalog resolve**: catalog → topic.use → library 매핑 → SourceEntry list
3. **pull_sources 실행**:
   ```bash
   uv run python scripts/pull_sources.py {slug}
   ```
   결과: work/raw_sources/{slug}/*.txt
4. **Subagent dispatch** (general-purpose):
   prompt = scripts/prompts/l3_<domain>.md 본문 + 다음 컨텍스트:
   ```
   slug: {slug}
   파일 경로: docs/정처산기/필기/<subject_dir>/{slug}.md
   raw_sources 경로: work/raw_sources/{slug}/
   ```
5. **Invariant 체크** (subagent report 받은 후):
   ```bash
   wc -c docs/정처산기/필기/<subject_dir>/{slug}.md   # 80000-150000
   grep -c '^```mermaid' docs/.../{slug}.md            # ≥ 5 신규 (기존 + 5)
   grep -c '^####? 문제 ' docs/.../{slug}.md           # 기존 + 3-5
   uv run python scripts/verify.py 2>&1 | grep "{slug}"  # ✓
   ```
6. **Commit** (subagent가 이미 했으면 skip):
   ```bash
   git commit -m "Spec B {slug}: L3 보강 — {domain} ({size_kb} KB, {mermaid_n} mermaid)"
   ```
7. **Progress 업데이트**: SPEC_B_progress.md 의 해당 row → done + size + mermaid + sources

## Batch 종료

8. **Push**:
   ```bash
   git push origin main
   ```
9. **Build_index 재생성**:
   ```bash
   uv run python scripts/build_index.py
   git add docs/index.json docs/README.md && git commit -m "Spec B batch N: index 재생성" && git push
   ```
10. **사용자 report**:
    ```
    Batch N 완료 (10/10 ✓):
    - {slug}: ({domain}, {size}KB, {mermaid} mermaid, {sources} sources)
    - ...
    
    Sample review 권장: 무작위 1-2개 spot check.
    
    다음 batch 자동 시작 OK?
    ```

## 실패 처리

- Source 1개 fetch fail → 진행 (POC 패턴)
- 50% 이상 fail → 해당 주제 SKIP, fixup_queue 추가
- 완성본 < 60KB → escalate (사용자 결정)
- 완성본 > 250KB → escalate
- Subagent BLOCKED → 즉시 사용자
- TTA 0건 → marker 그대로, fixup_queue
- GfG 403 → retry 1회, 그래도 fail시 그 source 없이 진행
```

- [ ] **Step 9.2: SPEC_B_progress.md 초기화**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && cat > work/review/SPEC_B_progress.md << 'EOF'
# Spec B 진척

마지막 업데이트: 2026-04-18 (초기화)

## Phase 0
- [x] sources_library.yaml (36 sources)
- [x] catalog 재구성 (70 entries)
- [x] 4 domain prompts
- [x] batch procedure
- [x] schema + batch_helpers
- [ ] 사용자 일괄 review (Task 10)

## Per-batch
- [ ] batch 1 (0/10) — Task 11
- [ ] batch 2 (0/10) — Task 12
- [ ] batch 3 (0/10) — Task 13
- [ ] batch 4 (0/10) — Task 14
- [ ] batch 5 (0/10) — Task 15
- [ ] batch 6 (0/10) — Task 16
- [ ] batch 7 (0/10) — Task 17

## Per-topic 상태 (70)

| slug | domain | status | size_kb | mermaid | sources |
|---|---|---|---:|---:|---:|
| 1_1_1_운영체제_개념 | system | done (POC) | 103 | 11 | 7 |
| (Phase 0 후 70 row 자동 생성) | | pending | - | - | - |

## Fixup queue
- (fixup_queue.md 참조)

## Failure log
- (없음)
EOF
```

- [ ] **Step 9.3: SPEC_B_fixup_queue.md 초기화**

```bash
cat > /Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_fixup_queue.md << 'EOF'
# Spec B Fixup Queue

batch 진행 중 발견한 minor issue 누적. Phase 2에서 일괄 처리.

| 발생 batch | slug | 문제 | 시도한 해결 |
|---|---|---|---|
| (없음) | | | |
EOF
```

- [ ] **Step 9.4: Commit**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/prompts/batch_procedure.md work/review/SPEC_B_progress.md work/review/SPEC_B_fixup_queue.md && git commit -m "$(cat <<'EOF'
Spec B Task 9: batch procedure + progress/fixup tracking 초기화

- scripts/prompts/batch_procedure.md: per-batch dispatch 절차 (controller 참조)
- work/review/SPEC_B_progress.md: 70 topic status tracker
- work/review/SPEC_B_fixup_queue.md: minor issue 큐

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 10: Phase 0 사용자 review 게이트 + push

**Files:**
- (no new — 이전 commit 들 push 만)

- [ ] **Step 10.1: Phase 0 전체 회귀 + 검증**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && \
  uv run pytest tests/ -v 2>&1 | tail -3 && \
  uv run python scripts/verify.py 2>&1 | tail -3 && \
  uv run python -c "
import sys
sys.path.insert(0, 'scripts')
from pathlib import Path
from schema import load_catalog, load_library, resolve_catalog
cat = load_catalog(Path('work/sources_catalog.yaml'))
lib = load_library(Path('work/sources_library.yaml'))
print(f'OK: {len(cat.topics)} topics, {len(lib.sources)} library sources')
for slug, t in cat.topics.items():
  expanded = resolve_catalog(t, lib)
  if not (5 <= len(expanded) <= 10):
    print(f'  WARN: {slug} has {len(expanded)} sources (out of 5-10)')
"
```

Expected:
- pytest: 60 passed
- verify: 실패 0
- Schema validation: 70 topics, 36 sources, 모든 entry 5-10 sources

- [ ] **Step 10.2: Push**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git push origin main
```

- [ ] **Step 10.3: 사용자 review report**

다음을 사용자에게 제시:

```
Spec B Phase 0 완료. Push 완료.

산출물:
- work/sources_library.yaml: 36 sources, 4 Tier
- work/sources_catalog.yaml: 70 topics × library refs
- scripts/prompts/l3_{system,network,development,database}.md: 4 도메인 prompt
- scripts/prompts/batch_procedure.md: per-batch dispatch 절차
- work/review/SPEC_B_progress.md, SPEC_B_fixup_queue.md: tracking

Phase 1 (7 batch × 10주제 자동 실행) 시작 OK?
```

> 사용자 승인 후 Task 11 (batch 1) 시작.

---

## Phase 1 — Per-batch 실행 (Tasks 11-17)

각 batch task의 절차는 모두 `scripts/prompts/batch_procedure.md` 와 동일. 차이점은 **batch 의 10 주제 list** 만.

70 주제를 인터리브 정렬한 결과 (controller가 Task 2의 `interleaved_order` + `make_batches` 로 산출):

> 정확한 batch 구성은 Phase 0 종료 시 controller가 `batch_helpers.py` 로 산출한 결과를 사용. 아래는 예시 (실제 outline 기준 산출).

```python
# 예시 batch 구성 (인터리브 round-robin):
# 과목 1: 28 주제, 과목 2: 21, 과목 3: 21
# 라운드별 [1, 2, 3] cycle, 짧은 과목 끝나면 남은 과목으로
# Batch 1 (10): [1_1_1, 2_1_1, 3_1_1, 1_1_2, 2_1_2, 3_1_2, 1_1_3, 2_1_3, 3_1_3, 1_1_4]
# 단 1_1_1은 POC 완료 → Batch 1 실제는 1_1_2부터 시작
```

> **POC 완료된 1_1_1 은 모든 batch 에서 제외.** 69 주제만 분배.

---

### Task 11: Batch 1 — 10 topics

**Files:** (subagent들이 동적으로 수정)

- [ ] **Step 11.1: Batch 1 topic list 산출**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python -c "
import sys
sys.path.insert(0, 'scripts')
from batch_helpers import interleaved_order, make_batches

# outline.md 들에서 slug 추출 (Phase 0 Task 4 산출 활용)
import subprocess
result = subprocess.run(
    ['find', 'docs/정처산기/필기', '-name', '*.md', '-not', '-name', '_outline.md'],
    capture_output=True, text=True
)
all_slugs = sorted([
    line.rsplit('/', 1)[-1].removesuffix('.md')
    for line in result.stdout.strip().split('\n')
])
# POC 완료 1_1_1 제외
all_slugs = [s for s in all_slugs if not s.startswith('1_1_1_운영체제')]

# 과목 번호로 분류
subj_topics = {1: [], 2: [], 3: []}
for s in all_slugs:
    subj = int(s.split('_')[0])
    subj_topics[subj].append(s)

# 인터리브
ordered = interleaved_order(subj_topics)
batches = make_batches(ordered, size=10)
print(f'총 {len(ordered)} 주제, {len(batches)} batch')
for i, b in enumerate(batches, 1):
    print(f'Batch {i} ({len(b)}):')
    for s in b:
        print(f'  {s}')
"
```

Expected: 7 batches (10+10+10+10+10+10+9 = 69 또는 비슷한 분포).

- [ ] **Step 11.2: Batch 1 실행 (controller 직접)**

각 주제마다 (10 회 반복):

1. `uv run python scripts/pull_sources.py {slug}`
2. domain = `classify_domain(slug)` 결과
3. `prompt = scripts/prompts/l3_{domain}.md` 읽기
4. Subagent dispatch:
   ```
   description: "L3 보강: {slug}"
   subagent_type: "general-purpose"
   prompt: 
     {l3_<domain>.md 본문}
     
     ## 컨텍스트 주입
     - slug: {slug}
     - 파일: {full_path}
     - raw_sources: work/raw_sources/{slug}/
     
     ## 보고
     완료 시: size, mermaid_count, exercise_count, sources_count, commit_sha
   ```
5. Subagent report 받음
6. Invariant 체크 (size 80-150KB, mermaid≥5, exercise +3-5)
7. PASS 시 다음 주제, FAIL 시 escalate

- [ ] **Step 11.3: Batch 1 push + index 재생성**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && \
  uv run python scripts/build_index.py && \
  git add docs/index.json docs/README.md && \
  git commit -m "Spec B batch 1: index 재생성

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>" && \
  git push origin main
```

- [ ] **Step 11.4: Progress 업데이트 + 사용자 report**

`work/review/SPEC_B_progress.md` 의 batch 1 row 업데이트 (commit 포함). 사용자에게 batch 1 완료 보고.

---

### Task 12: Batch 2 — 다음 10 topics

> 절차는 Task 11 동일. topic list만 batch_helpers 산출 결과의 batch 2 사용. 

- [ ] **Step 12.1**: Task 11과 동일 절차 + batch 2 topics
- [ ] **Step 12.2**: push + index
- [ ] **Step 12.3**: progress + report

---

### Task 13-17: Batch 3-7

> Task 12와 정확히 동일 패턴. batch_helpers 산출 결과의 해당 batch topics 사용.

- [ ] **Task 13**: Batch 3
- [ ] **Task 14**: Batch 4
- [ ] **Task 15**: Batch 5
- [ ] **Task 16**: Batch 6
- [ ] **Task 17**: Batch 7 (마지막 — 9 또는 10 주제, 70개 끝)

각 task 종료 후 push + 사용자 report.

---

## Phase 2 — Fixup queue 일괄 처리 (Task 18)

### Task 18: Minor issue 일괄 해결

**Files:** 동적 (fixup queue 결과에 따라)

- [ ] **Step 18.1: Fixup queue 검토**

```bash
cat /Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_fixup_queue.md
```

각 항목별 분류:
- TTA term 미발견 → 다른 한국어 검색어 시도
- GfG 차단 → KISA/MDN 대체 source
- < 90KB 주제 → source 추가 fetch + 재dispatch
- 기타

- [ ] **Step 18.2: 항목별 처리**

각 fixup 항목마다:
1. 진단
2. 해결 (catalog 수정 / parser 수정 / 콘텐츠 추가)
3. 재 dispatch (필요 시)
4. verify
5. commit (`Spec B fixup: {slug} {issue_brief}`)

- [ ] **Step 18.3: Push + progress 업데이트**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git push origin main
```

`SPEC_B_progress.md` 의 fixup queue row 모두 처리됨 표시.

---

## Phase 3 — 최종 verify + 측정 (Task 19)

### Task 19: SPEC_B_실측.md 작성 + DoD 체크

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_실측.md`

- [ ] **Step 19.1: 측정치 수집**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && \
  echo "=== 70 주제 파일 크기 분포 ===" && \
  find docs/정처산기/필기 -name "*.md" -not -name "_outline.md" -exec wc -c {} \; | \
    awk '{sum+=$1; if (min==""||$1<min) min=$1; if ($1>max) max=$1; n++} END {print "총", sum/1024, "KB,", n, "파일"; print "평균:", sum/n/1024, "KB"; print "min:", min/1024, "KB, max:", max/1024, "KB"}' && \
  echo "" && \
  echo "=== Mermaid 총 ===" && \
  find docs/정처산기/필기 -name "*.md" -not -name "_outline.md" -exec grep -c '^```mermaid' {} \; | awk '{sum+=$1} END {print sum}' && \
  echo "" && \
  echo "=== 연습문제 총 ===" && \
  find docs/정처산기/필기 -name "*.md" -not -name "_outline.md" -exec grep -cE '^####? 문제 ' {} \; | awk '{sum+=$1} END {print sum}' && \
  echo "" && \
  echo "=== Test ===" && \
  uv run pytest tests/ 2>&1 | tail -3 && \
  echo "" && \
  echo "=== verify ===" && \
  uv run python scripts/verify.py 2>&1 | tail -3
```

- [ ] **Step 19.2: SPEC_B_실측.md 작성**

```markdown
# Spec B 실측 — 70 주제 L3 보강

**작성일**: 2026-XX-XX
**대상**: docs/정처산기/필기 (70 세세항목)

## 측정치

| 항목 | 값 | 비고 |
|---|---:|---|
| 총 파일 크기 | XXX MB | 시작 ~3MB → +Y MB 증가 |
| 평균 KB/topic | XXX KB | 목표 80-150 |
| 최소·최대 KB | min XXX / max XXX | 모두 invariant 통과 |
| 총 Mermaid | XXX | (POC 70개 → +700) |
| 총 연습문제 | XXX | (POC 350개 → +280) |
| Phase 0 비용 | ~5h | 추정과 일치 |
| Phase 1 비용 | ~70h | (실측 batch wall clock 합) |
| Phase 2 비용 | ~Xh | (fixup) |
| 총 commit | XXX | Phase 0 + Phase 1 + Phase 2 |

## DoD 체크 (스펙 §13)

- [x] sources_library.yaml 30+ sources, schema 통과
- [x] sources_catalog.yaml 70 topics × library refs
- [x] scripts/prompts/l3_*.md 4 도메인 prompt
- [x] schema library ref 검증
- [x] 70주제 모두 §9 부록 추가, 모두 80-150KB, verify ✓
- [x] 7 batch × 10주제 모두 push
- [x] SPEC_B_progress.md 70/70 done
- [x] SPEC_B_실측.md 작성 (이 문서)
- [x] Fixup queue 처리 완료

## 학습 / Spec C 입력

- (실측 중 발견 사항 기록)
- 도메인별 어려움 (특정 도메인이 source 부족 등)
- prompt 개선점 (특정 prompt가 quality 낮음 등)
- Spec C (독학사) 에 재사용 가능한 source library 비율
```

- [ ] **Step 19.3: 최종 commit + push**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add work/review/SPEC_B_실측.md && git commit -m "$(cat <<'EOF'
Spec B Task 19: 70주제 L3 보강 완성 — 실측 + DoD 체크

- 70/70 주제 §9 부록 완성, 모두 verify ✓
- 평균 X KB/topic, 총 Y MB 추가 콘텐츠
- 총 Z Mermaid, W 연습문제 증가
- Spec B DoD 9항목 모두 충족

Spec C (독학사) 진입 준비 완료.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)" && git push origin main
```

- [ ] **Step 19.4: 사용자 종료 보고**

```
Spec B 완료. 70주제 모두 L3 보강 푸시.

요약:
- 총 콘텐츠: ~XXMB (+Y MB)
- Mermaid: 총 ZZZ (시작 70 → +YYY)
- 연습문제: 총 WWW (+VVV)
- 모든 invariants 충족, verify 실패 0

다음 단계 옵션:
1. Spec C 작성 (독학사 컴공 12 과목)
2. Spec D 작성 (정처산기 실기)
3. 모바일 viewer dogfooding
4. 잠시 휴식
```

---

## Self-Review

### Spec coverage 체크

| Spec §  | 요구사항 | 매핑 task |
|---|---|---|
| §3.2 컴포넌트 — Schema 확장 | Task 1 ✓ |
| §3.2 — Library yaml | Task 3 ✓ |
| §3.2 — Catalog 재구성 | Task 4 ✓ |
| §3.2 — Domain prompts × 4 | Tasks 5-8 ✓ |
| §3.2 — batch_procedure (controller-driven) | Task 9 ✓ (script 대신 procedure doc) |
| §3.2 — Tracking | Task 9 (progress.md, fixup_queue) ✓ |
| §4 Source Library 30+ sources | Task 3 (36 sources) ✓ |
| §5 4 도메인 템플릿 | Tasks 5-8 ✓ |
| §6 Per-topic workflow | batch_procedure.md (Task 9) + Phase 1 tasks ✓ |
| §7 Per-batch 운영 — 7 batch | Tasks 11-17 ✓ |
| §8 Tracking | Task 9 progress.md, batch 종료 시 update (각 batch task) ✓ |
| §9 Failure handling | batch_procedure.md "실패 처리" 섹션 + fixup_queue ✓ |
| §11 Phase 분해 (0/1/2/3) | Tasks 1-10 / 11-17 / 18 / 19 ✓ |
| §13 DoD | Task 19 체크 ✓ |

### Placeholder scan

- "TBD"/"TODO"/"implement later": 없음
- "fill in details": 없음
- "Similar to Task N": Tasks 12-17 의 절차는 Task 11과 동일 — but procedure가 별도 문서 (`batch_procedure.md`) 로 추출되었고 각 batch task는 단지 topic list만 다름. 명시적 "Task 11 참조" 라기보다 "shared procedure" 구조라 plan 무결성 유지.
- "appropriate error handling": batch_procedure.md 의 "실패 처리" 섹션에 구체적 케이스별 명시 ✓

### Type consistency

- `CatalogSourceRef` (Task 1) → 모든 catalog 정의 (Task 4) 에서 사용
- `classify_domain` (Task 2) → batch_procedure.md 와 controller logic 에서 사용
- `interleaved_order`, `make_batches` (Task 2) → batch task 11.1 step 에서 사용
- 도메인 이름 4종 ("system"/"network"/"development"/"database") → schema, batch_helpers, catalog meta, prompt 파일명 모두 동일

### 발견된 gap → 수정

(none — self-review 통과)

---

## Execution Handoff

**Plan complete and saved to `docs/superpowers/plans/2026-04-18-spec-b-bulk-l3-plan.md`. Two execution options:**

**1. Subagent-Driven (recommended)** — Tasks 1-9 (Phase 0) 각각 fresh subagent, two-stage review. Tasks 11-17 (batch 실행) 은 controller가 직접 실행 (Phase 1 본질이 nested subagent dispatch라 inline 자동).

**2. Inline Execution** — 전 task 메인 세션 순차 실행.

Phase 0 (Tasks 1-9) 은 **Subagent-Driven** 자연스러움 (각 task 1-2 파일).
Phase 1 (Tasks 11-17) 은 **반드시 controller-driven** (각 batch가 10 sub-subagent dispatch라 nested).
Phase 2/3 (Tasks 18-19) 은 controller 직접 실행 효율적.

추천: **Subagent-Driven for Phase 0, controller-driven for Phase 1/2/3.**
