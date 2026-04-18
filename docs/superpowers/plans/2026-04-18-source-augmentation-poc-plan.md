# 정처산기 필기 L3 심화 — 소스 보강 POC 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 정처산기 필기 `1_1_1_운영체제_개념`을 외부 권위자료(Tier 1~4)로 L3 심화하기 위한 인프라 5종 파서 + 카탈로그 + 오케스트레이터를 구축하고, POC 1건 (1_1_1) 완성본을 produce.

**Architecture:** YAML 카탈로그(세세항목 → 소스 N개 매핑) → 5종 파서(pdf/rfc/html_static/tta/gfg)가 각 소스에서 plain text 덤프 생성 → `work/raw_sources/<slug>/*.txt` 보존 → 사용자 세션이 raw 읽고 .md를 L3 수준으로 직접 편집(번역·Mermaid·심화박스). 외부 LLM API 미사용.

**Tech Stack:** Python 3.11+, uv, pydantic(신규), httpx(신규), selectolax(신규), pytest(신규), pdfplumber(기존), pyyaml(기존)

**Spec:** `docs/superpowers/specs/2026-04-18-source-augmentation-poc-design.md`

**Worktree:** None — 프로젝트 관행이 main 직접 작업이라 그대로 따름. Phase 단위 commit, push는 사용자 명시 시에만.

---

## Prerequisites — 사용자 확인 필요 (Open Questions)

POC 시작 전 결정. 미응답 시 기본값 적용. 카탈로그 작성(Task 10) 직전에 다시 확정.

| # | 질문 | 기본값 | 영향 |
|---|---|---|---|
| 1 | OS 교재 PDF (Tanenbaum/Silberschatz) `ref/`에 추가할지? | OSTEP만 URL fetch (오픈 라이선스) | Tier 1 약화. OSTEP+Linux man+POSIX+TTA+GfG 5소스로 L3 충족 가능 |
| 2 | TTA 조회 방식 | `https://word.tta.or.kr` 웹 스크레이프 | API 키 보유 시 .env 추가 |
| 3 | GfG 요청 속도 | `time.sleep(2)` 기본 | 차단 시 4초로 상향, User-Agent 변경 |
| 4 | 카탈로그 작성 참여도 | 스펙 명시 "C 하이브리드": Claude 초안 → 사용자 검토 | Task 10에서 yaml 초안 제시 후 승인 게이트 |

---

## File Structure

**신규 생성 (이 plan으로):**

| 경로 | 책임 |
|---|---|
| `scripts/schema.py` | Pydantic 모델: `SourceEntry`, `TopicCatalog`, `Catalog` + `load_catalog()` |
| `scripts/parsers/__init__.py` | `PARSERS: dict[str, Callable]` registry (pdf→pdf.parse 등) |
| `scripts/parsers/pdf.py` | PDF 페이지 범위 → 텍스트 (pdfplumber). 로컬 ref + URL 다운로드 둘 다 |
| `scripts/parsers/rfc.py` | RFC plain text 다운로드 + 섹션 hint 추출 |
| `scripts/parsers/html_static.py` | httpx + selectolax, `<main>`/`<article>` 추출 |
| `scripts/parsers/tta.py` | TTA 용어집 단일 term 조회 |
| `scripts/parsers/gfg.py` | GfG 페이지에서 광고·navbar 제거 후 본문 추출 |
| `scripts/pull_sources.py` | catalog + slug 인자 → 파서 dispatch → raw 덤프 |
| `work/sources_catalog.yaml` | 카탈로그 (POC: 1_1_1만) |
| `tests/__init__.py` | (빈 파일) |
| `tests/conftest.py` | `ROOT`, `FIXTURES` path fixture |
| `tests/fixtures/` | 파서 단위 테스트용 작은 fixture |
| `tests/test_verify_size.py` | verify.py 80KB 캡 제거 회귀 |
| `tests/test_schema.py` | Pydantic 검증 |
| `tests/test_parsers/` | 파서 5종 단위 테스트 |
| `tests/test_pull_sources.py` | 오케스트레이터 단위 테스트 (mock parsers) |

**수정:**

| 경로 | 변경 |
|---|---|
| `scripts/verify.py` | `MAX_SIZE = 80 * 1024` 제거, `WARN_SIZE = 500 * 1024` 도입, `check_file()`에 warn 리스트 추가 |
| `pyproject.toml` | `dependencies`에 `pydantic>=2.0`, `httpx>=0.27`, `selectolax>=0.3.21` 추가. `[dependency-groups] dev`에 `pytest>=8.0` |
| `Makefile` | `test`, `pull-sources` target 추가 |
| `docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md` | ~10KB → ~100~150KB L3 재작성 |

**산출물 (POC 종료 시):**

| 경로 | 내용 |
|---|---|
| `work/raw_sources/1_1_1_운영체제_개념/*.txt` | 5~8 소스 덤프 |
| `work/review/POC_실측.md` | 측정치 (파일 크기·세션 turn·Mermaid 수·번역 분량·소요 시간) |

---

## Task 1: 의존성 추가 + pytest 부트스트랩

**Files:**
- Modify: `pyproject.toml`
- Create: `tests/__init__.py`, `tests/conftest.py`, `tests/fixtures/.gitkeep`

- [ ] **Step 1.1: pyproject.toml에 의존성 추가**

`/Users/janghyunbin/Desktop/gccg_sb/pyproject.toml` 의 `dependencies` 배열 끝에 추가, 그리고 `[tool.uv]` 위에 `[dependency-groups]` 섹션 추가:

```toml
[project]
name = "gccg-sb"
version = "0.1.0"
description = "정처산기·독학사 컴공 시험 자료 파싱 → 구조화된 Markdown 파이프라인"
requires-python = ">=3.11"
dependencies = [
    "pdfplumber>=0.11.0",
    "pyyaml>=6.0",
    "typer>=0.12.0",
    "rich>=13.0.0",
    "pymupdf>=1.27.2.2",
    "ocrmac>=1.0.1",
    "beautifulsoup4>=4.14.3",
    "lxml>=6.0.4",
    "pydantic>=2.0",
    "httpx>=0.27",
    "selectolax>=0.3.21",
]

[dependency-groups]
dev = [
    "pytest>=8.0",
]

[tool.uv]
managed = true

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
```

- [ ] **Step 1.2: uv sync 실행**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv sync
```

Expected: `Resolved N packages` 로그, exit 0.

- [ ] **Step 1.3: tests 디렉토리 부트스트랩**

`tests/__init__.py` (빈 파일) 작성.

`tests/conftest.py`:

```python
"""pytest 공통 fixture."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"


@pytest.fixture
def root() -> Path:
    return ROOT


@pytest.fixture
def fixtures() -> Path:
    return FIXTURES
```

`tests/fixtures/.gitkeep` (빈 파일) 작성.

- [ ] **Step 1.4: pytest가 동작하는지 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest --version
```

Expected: `pytest 8.x.x` 출력.

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v
```

Expected: `no tests ran` 또는 `collected 0 items`, exit 0 (또는 exit 5 - "no tests collected"는 OK).

- [ ] **Step 1.5: Commit**

```bash
git add pyproject.toml uv.lock tests/__init__.py tests/conftest.py tests/fixtures/.gitkeep
git commit -m "$(cat <<'EOF'
POC Step 1: pytest 인프라 + pydantic/httpx/selectolax 의존성

- pyproject.toml: pydantic 2, httpx, selectolax, pytest dev group 추가
- tests/ 부트스트랩: conftest.py에 ROOT/FIXTURES fixture
- L3 심화 POC를 위한 사전 준비

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 2: verify.py — 80KB 하드캡 제거 + soft warn

**Files:**
- Modify: `scripts/verify.py:39, 113-115` (MAX_SIZE 정의 + 사용처)
- Create: `tests/test_verify_size.py`

- [ ] **Step 2.1: 실패하는 테스트 작성**

`tests/test_verify_size.py`:

```python
"""verify.py 파일 크기 정책 회귀 테스트.

POC 변경: 80KB 하드캡 제거 → 500KB soft warn.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from verify import check_file  # noqa: E402

VALID_FRONTMATTER = """---
title: x
subject: 정처산기
source: ref/x.pdf
---

## 학습 목표

- foo
- bar

"""


def _make_md(tmp_path: Path, body_chars: int) -> Path:
    p = tmp_path / "doc.md"
    p.write_text(VALID_FRONTMATTER + ("가" * body_chars), encoding="utf-8")
    return p


def test_100kb_file_does_not_fail_size_check(tmp_path: Path) -> None:
    """80KB 캡이 제거되어 100KB 파일도 size 항목으로 실패하지 않아야 한다."""
    p = _make_md(tmp_path, 50_000)  # 한글 1자=3byte → 약 150KB
    issues, kind, warnings = check_file(p)
    assert all("크기" not in i and "size" not in i.lower() for i in issues), (
        f"size 관련 issue가 failure에 포함됨: {issues}"
    )


def test_above_warn_threshold_emits_warning(tmp_path: Path) -> None:
    """500KB(WARN_SIZE) 초과 시 warning 리스트에 항목이 추가돼야 한다."""
    p = _make_md(tmp_path, 200_000)  # 약 600KB
    issues, kind, warnings = check_file(p)
    assert any("크기" in w or "권장" in w for w in warnings), (
        f"size warning이 누락됨: warnings={warnings}"
    )


def test_below_warn_threshold_no_warning(tmp_path: Path) -> None:
    """100KB(WARN_SIZE 미만)는 warning 없음."""
    p = _make_md(tmp_path, 30_000)  # 약 90KB
    issues, kind, warnings = check_file(p)
    assert all("크기" not in w for w in warnings), (
        f"불필요한 size warning: {warnings}"
    )
```

- [ ] **Step 2.2: 테스트 실행 → 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_verify_size.py -v
```

Expected: 3개 테스트 모두 FAIL — `check_file`이 2-tuple을 반환하지만 테스트는 3-tuple unpack을 시도, 그리고 100KB 파일이 size로 fail.

- [ ] **Step 2.3: verify.py 수정 — MAX_SIZE 제거 + WARN_SIZE 도입**

`scripts/verify.py` 변경:

`MAX_SIZE = 80 * 1024` 줄을 다음으로 교체:

```python
WARN_SIZE = 500 * 1024  # soft warn (POC: 80KB 하드캡 폐기)
```

`_check_common()` 함수에서 다음 블록을 삭제:

```python
    # 파일 크기
    size = path.stat().st_size
    if size > MAX_SIZE:
        issues.append(f"파일 크기 {size} bytes > 상한 {MAX_SIZE}")
```

`check_file()` 함수의 시그니처와 본체를 변경:

```python
def check_file(path: Path) -> tuple[list[str], str, list[str]]:
    """파일 검증. (issues, kind, warnings) 반환. kind ∈ {'outline','detail','other'}.

    issues = 빌드 실패 사유 / warnings = soft warn (실패 아님).
    """
    raw = path.read_text(encoding="utf-8")
    fm, body, fm_issues = _parse_frontmatter(raw)

    if path.name == "_outline.md":
        kind = "outline"
    elif isinstance(fm, dict) and fm.get("slug"):
        kind = "detail"
    else:
        kind = "other"

    issues = list(fm_issues)
    issues += _check_common(fm, body, path, kind)
    if kind == "detail":
        issues += _check_detail(fm, body)

    warnings: list[str] = []
    size = path.stat().st_size
    if size > WARN_SIZE:
        warnings.append(f"파일 크기 {size} bytes > 권장 {WARN_SIZE} (soft warn)")

    return issues, kind, warnings
```

`main()` 함수의 호출부 업데이트:

```python
    for md in sorted(DOCS.rglob("*.md")):
        if md.name == "README.md":
            continue
        if "superpowers" in md.parts:
            continue
        total += 1
        issues, kind, warnings = check_file(md)
        by_kind[kind] = by_kind.get(kind, 0) + 1
        rel = md.relative_to(ROOT).as_posix()
        if issues:
            failed += 1
            console.print(f"[red]✗[/] [{kind}] {rel}")
            for i in issues:
                console.print(f"    · {i}")
        else:
            console.print(f"[green]✓[/] [{kind}] {rel}")
        for w in warnings:
            console.print(f"    [yellow]⚠[/] {w}")
```

- [ ] **Step 2.4: 테스트 재실행 → 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_verify_size.py -v
```

Expected: 3 passed.

- [ ] **Step 2.5: 기존 verify가 여전히 통과하는지 회귀 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/verify.py
```

Expected: 마지막 라인 `총 86 파일 ... 실패 0` (또는 비슷). 일부 파일에 yellow ⚠ size warn이 보일 수 있음 — 정상.

- [ ] **Step 2.6: Commit**

```bash
git add scripts/verify.py tests/test_verify_size.py
git commit -m "$(cat <<'EOF'
POC Step 2: verify.py 80KB 하드캡 폐기 → 500KB soft warn

- MAX_SIZE 제거, WARN_SIZE = 500KB
- check_file 반환 (issues, kind) → (issues, kind, warnings)
- main()이 yellow ⚠로 warn 출력, 빌드는 실패하지 않음
- L3 심화 콘텐츠(예상 100~150KB)를 수용하기 위함

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 3: scripts/schema.py — Pydantic 카탈로그 모델

**Files:**
- Create: `scripts/schema.py`
- Create: `tests/test_schema.py`

- [ ] **Step 3.1: 실패 테스트 작성**

`tests/test_schema.py`:

```python
"""scripts/schema.py — 카탈로그 Pydantic 모델 검증."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from pydantic import ValidationError  # noqa: E402

from schema import Catalog, SourceEntry, TopicCatalog, load_catalog  # noqa: E402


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
```

- [ ] **Step 3.2: 테스트 실행 → 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema.py -v
```

Expected: `ImportError: No module named 'schema'` 또는 collect error.

- [ ] **Step 3.3: scripts/schema.py 작성**

`scripts/schema.py`:

```python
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

    topics: dict[str, TopicCatalog]


def load_catalog(path: Path) -> Catalog:
    """YAML 파일을 읽어 Catalog 인스턴스로 검증·변환."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"카탈로그 루트는 dict여야 함: got {type(raw).__name__}")
    topics = {slug: TopicCatalog(**body) for slug, body in raw.items()}
    return Catalog(topics=topics)
```

- [ ] **Step 3.4: 테스트 재실행 → 통과**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema.py -v
```

Expected: 7 passed.

- [ ] **Step 3.5: Commit**

```bash
git add scripts/schema.py tests/test_schema.py
git commit -m "$(cat <<'EOF'
POC Step 3: scripts/schema.py — 카탈로그 Pydantic 모델

- SourceEntry: 5가지 type(pdf/rfc/html_static/tta/gfg) + ref/url/pages/term
- TopicMeta: depth_tier(L1~L3) + primary_focus
- Catalog.load_catalog(): YAML → 검증된 모델 트리

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 4: scripts/parsers/pdf.py — PDF 파서

**Files:**
- Create: `scripts/parsers/__init__.py`, `scripts/parsers/pdf.py`
- Create: `tests/test_parsers/__init__.py`, `tests/test_parsers/test_pdf.py`

PDF 파서는 두 모드 지원:
- 로컬 ref (entry.ref) → 직접 열기
- URL (entry.url) → httpx로 다운로드 후 임시 파일에서 열기

`pages` 인자: `"1-14"` `"5,7,9-12"` 같은 페이지 범위 파싱.

- [ ] **Step 4.1: 실패 테스트 작성**

`tests/test_parsers/__init__.py` (빈 파일).

`tests/test_parsers/test_pdf.py`:

```python
"""scripts/parsers/pdf.py — PDF 페이지 범위 추출."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import pdf as pdf_parser  # noqa: E402
from schema import SourceEntry  # noqa: E402


def test_parse_pages_arg_simple_range():
    assert pdf_parser._parse_pages("1-3") == [1, 2, 3]


def test_parse_pages_arg_single():
    assert pdf_parser._parse_pages("5") == [5]


def test_parse_pages_arg_mixed():
    assert pdf_parser._parse_pages("1,3,5-7") == [1, 3, 5, 6, 7]


def test_parse_pages_arg_none_returns_all_marker():
    # None을 넘기면 전체 페이지 의미. 호출자가 별도 처리.
    assert pdf_parser._parse_pages(None) is None


def test_parse_local_ref_pdf_extracts_text():
    """기존 정처산기 출제기준 PDF가 ref/에 있으니 fixture로 활용."""
    entry = SourceEntry(
        id="jcsg_p1",
        type="pdf",
        ref="ref/1-20260414202530682.pdf",
        pages="1",
    )
    text = pdf_parser.parse(entry, root=ROOT)
    assert len(text) > 100, f"page 1 텍스트가 비정상적으로 짧음: {len(text)}자"
    # 첫 페이지에 '정보처리산업기사' 가 있어야 함
    assert "정보처리산업기사" in text or "정보처리" in text


def test_parse_raises_when_neither_ref_nor_url():
    entry = SourceEntry(id="x", type="pdf")
    with pytest.raises(ValueError, match="ref|url"):
        pdf_parser.parse(entry, root=ROOT)
```

- [ ] **Step 4.2: 테스트 실행 → 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_pdf.py -v
```

Expected: ImportError 또는 ModuleNotFoundError.

- [ ] **Step 4.3: scripts/parsers/__init__.py 작성**

```python
"""파서 5종 registry. pull_sources.py가 entry.type 으로 dispatch."""
from __future__ import annotations

from typing import TYPE_CHECKING, Callable

from parsers import gfg, html_static, pdf, rfc, tta

if TYPE_CHECKING:
    from pathlib import Path

    from schema import SourceEntry

PARSERS: dict[str, Callable[["SourceEntry", "Path"], str]] = {
    "pdf": pdf.parse,
    "rfc": rfc.parse,
    "html_static": html_static.parse,
    "tta": tta.parse,
    "gfg": gfg.parse,
}
```

> 참고: 이 시점에 다른 파서 모듈(rfc/html_static/tta/gfg)은 아직 없으므로 import 에러가 난다. 이 task에서는 일단 placeholder를 만들어 두고, 후속 task에서 실제 파서를 채운다.

스텁 4개를 미리 만든다 (각각 빈 `parse()` 함수 + NotImplementedError):

`scripts/parsers/rfc.py`:

```python
"""RFC plain text 파서 (Task 5에서 구현)."""
from __future__ import annotations

from pathlib import Path

from schema import SourceEntry


def parse(entry: SourceEntry, root: Path) -> str:
    raise NotImplementedError("rfc parser: Task 5에서 구현")
```

동일 패턴으로 `html_static.py`, `tta.py`, `gfg.py` 스텁 작성 (Task 5/6/7/8에서 구현).

- [ ] **Step 4.4: scripts/parsers/pdf.py 작성**

```python
"""PDF 페이지 범위 → plain text. 로컬 ref + URL 다운로드 모두 지원."""
from __future__ import annotations

import tempfile
from pathlib import Path

import httpx
import pdfplumber

from schema import SourceEntry


def _parse_pages(spec: str | None) -> list[int] | None:
    """'1-14' / '5,7,9-12' / '5' / None → page index 리스트.

    None: 전체 페이지 의미 (caller에서 별도 처리).
    """
    if spec is None:
        return None
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = part.split("-", 1)
            pages.extend(range(int(lo), int(hi) + 1))
        else:
            pages.append(int(part))
    return pages


def _extract(pdf_path: Path, pages: list[int] | None) -> str:
    out: list[str] = []
    with pdfplumber.open(str(pdf_path)) as doc:
        if pages is None:
            page_iter = enumerate(doc.pages, start=1)
        else:
            page_iter = ((n, doc.pages[n - 1]) for n in pages if 1 <= n <= len(doc.pages))
        for n, page in page_iter:
            txt = page.extract_text() or ""
            out.append(f"\n[--- page {n} ---]\n{txt}")
    return "\n".join(out).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    """SourceEntry → 추출 텍스트.

    entry.ref 우선, 없으면 entry.url 다운로드 후 처리.
    """
    pages = _parse_pages(entry.pages)
    if entry.ref:
        pdf_path = root / entry.ref
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF ref 없음: {pdf_path}")
        return _extract(pdf_path, pages)
    if entry.url:
        with httpx.Client(timeout=60.0, follow_redirects=True) as client:
            resp = client.get(entry.url)
            resp.raise_for_status()
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(resp.content)
            tmp_path = Path(tmp.name)
        try:
            return _extract(tmp_path, pages)
        finally:
            tmp_path.unlink(missing_ok=True)
    raise ValueError(f"PDF entry {entry.id}: ref 또는 url 필요")
```

- [ ] **Step 4.5: 테스트 재실행 → 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_pdf.py -v
```

Expected: 6 passed (네트워크 호출 없음).

- [ ] **Step 4.6: Commit**

```bash
git add scripts/parsers/__init__.py scripts/parsers/pdf.py scripts/parsers/rfc.py scripts/parsers/html_static.py scripts/parsers/tta.py scripts/parsers/gfg.py tests/test_parsers/__init__.py tests/test_parsers/test_pdf.py
git commit -m "$(cat <<'EOF'
POC Step 4: parsers/pdf.py — PDF 페이지 범위 추출

- _parse_pages('1-14') → [1..14], '1,3,5-7' → [1,3,5,6,7]
- ref 우선, 없으면 url 다운로드 후 추출
- rfc/html_static/tta/gfg 스텁 추가 (후속 Task에서 구현)

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 5: scripts/parsers/rfc.py — RFC plain text 파서

RFC는 보통 `https://www.rfc-editor.org/rfc/rfcXXXX.txt` 의 plain text. 섹션 hint가 있으면 해당 섹션 헤더를 검색해 그 시작부터 다음 섹션 헤더 직전까지 추출. 없으면 전체.

**Files:**
- Modify: `scripts/parsers/rfc.py`
- Create: `tests/test_parsers/test_rfc.py`

- [ ] **Step 5.1: 실패 테스트 + fixture 작성**

`tests/fixtures/rfc_sample.txt` (실제 RFC 발췌):

```
Internet Engineering Task Force (IETF)               R. Fielding, Ed.
Request for Comments: 7230                                       Adobe
                                                          June 2014


   Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing


1.  Introduction

   The Hypertext Transfer Protocol (HTTP) is a stateless application-
   level request/response protocol that uses extensible semantics and
   self-descriptive message payloads.

2.  Architecture

   HTTP was created for the World Wide Web (WWW) architecture and has
   evolved over time to support the scalability needs of a worldwide
   hypertext system.

2.1.  Client/Server Messaging

   HTTP is a stateless request/response protocol that operates by
   exchanging messages across a reliable transport- or session-layer
   "connection".

3.  Message Format

   All HTTP/1.1 messages consist of a start-line followed by a sequence
   of octets in a format similar to the Internet Message Format.
```

`tests/test_parsers/test_rfc.py`:

```python
"""scripts/parsers/rfc.py — RFC plain text 추출 + 섹션 hint."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import rfc  # noqa: E402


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
```

- [ ] **Step 5.2: 테스트 실행 → 실패**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_rfc.py -v
```

Expected: AttributeError (`_extract_section`, `_assemble` 없음).

- [ ] **Step 5.3: scripts/parsers/rfc.py 구현**

```python
"""RFC plain text 다운로드 + 섹션 hint 추출."""
from __future__ import annotations

import re
from pathlib import Path

import httpx

from schema import SourceEntry

# 섹션 헤더 패턴: "1.", "2.1.", "10.5.3." 같은 dotted-number + 두 칸 공백 + 제목
# 들여쓰기 없는 라인 시작에서만 매칭
_SECTION_RE = re.compile(r"^(\d+(?:\.\d+)*\.)\s{1,4}(\S.*)$", re.MULTILINE)


def _extract_section(text: str, header: str) -> str | None:
    """`header` 와 정확히 일치하는 섹션을 다음 동등/상위 섹션 직전까지 추출."""
    m_target = re.search(
        r"^" + re.escape(header) + r"\s*$",
        text,
        re.MULTILINE,
    )
    if not m_target:
        return None
    start = m_target.start()

    # 동일 또는 상위 레벨의 다음 섹션 찾기
    target_dots = header.split(None, 1)[0].count(".")
    after = text[m_target.end():]
    for m in _SECTION_RE.finditer(after):
        dots = m.group(1).count(".")
        if dots <= target_dots:
            return text[start : m_target.end() + m.start()].rstrip() + "\n"
    return text[start:].rstrip() + "\n"


def _assemble(text: str, hints: list[str] | None) -> str:
    if not hints:
        return text
    parts: list[str] = []
    for h in hints:
        section = _extract_section(text, h)
        if section:
            parts.append(section)
        else:
            parts.append(f"[--- 섹션 미발견: {h} ---]\n")
    return "\n\n".join(parts)


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"RFC entry {entry.id}: url 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(entry.url, headers={"User-Agent": "gccg-sb/0.1 (study)"})
        resp.raise_for_status()
    text = resp.text
    return _assemble(text, entry.sections_hint)
```

- [ ] **Step 5.4: 테스트 재실행 → 통과**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_rfc.py -v
```

Expected: 5 passed.

- [ ] **Step 5.5: Commit**

```bash
git add scripts/parsers/rfc.py tests/test_parsers/test_rfc.py tests/fixtures/rfc_sample.txt
git commit -m "$(cat <<'EOF'
POC Step 5: parsers/rfc.py — RFC 섹션 hint 추출

- _extract_section('2.1.  Foo'): 동일/상위 레벨 섹션 직전까지
- _assemble: hints 없으면 전체, 있으면 섹션별로 합쳐 반환
- httpx로 RFC plain text 다운로드

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 6: scripts/parsers/html_static.py — 정적 HTML 파서

방식: httpx로 페이지 다운 → selectolax로 `<main>`/`<article>`/`<div role="main">` 우선, 없으면 `<body>`. `<script>`, `<style>`, `<nav>`, `<footer>`, `<aside>` 제거 후 텍스트화.

**Files:**
- Modify: `scripts/parsers/html_static.py`
- Create: `tests/test_parsers/test_html_static.py`, `tests/fixtures/postgres_doc.html`

- [ ] **Step 6.1: fixture + 실패 테스트 작성**

`tests/fixtures/postgres_doc.html`:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Test Doc</title>
  <script>console.log('hi');</script>
  <style>body { color: red; }</style>
</head>
<body>
  <nav>Top Nav | Home | Docs</nav>
  <header>Header noise</header>
  <main>
    <article>
      <h1>Index Only Scan</h1>
      <p>An <em>index-only scan</em> is a query plan that satisfies a query
      using only the index, without visiting the heap. This is possible when
      every column required by the query is included in the index.</p>
      <pre>CREATE INDEX idx ON t(a) INCLUDE (b);</pre>
    </article>
  </main>
  <aside>Side panel</aside>
  <footer>(c) 2026</footer>
</body>
</html>
```

`tests/test_parsers/test_html_static.py`:

```python
"""scripts/parsers/html_static.py — 정적 HTML 본문 추출."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import html_static  # noqa: E402


def test_extract_main_strips_nav_aside_footer(fixtures: Path):
    html = (fixtures / "postgres_doc.html").read_text(encoding="utf-8")
    out = html_static._extract(html)
    assert "Index Only Scan" in out
    assert "index-only scan" in out
    assert "CREATE INDEX" in out
    # 노이즈 제거 확인
    assert "Top Nav" not in out
    assert "Side panel" not in out
    assert "(c) 2026" not in out
    assert "console.log" not in out


def test_extract_falls_back_to_body_when_no_main():
    html = "<html><body><p>just body</p></body></html>"
    out = html_static._extract(html)
    assert "just body" in out


def test_extract_preserves_code_blocks(fixtures: Path):
    html = (fixtures / "postgres_doc.html").read_text(encoding="utf-8")
    out = html_static._extract(html)
    # <pre> 블록은 코드라 행 분리 유지가 이상적이지만, 최소한 텍스트는 들어와야
    assert "CREATE INDEX idx ON t(a) INCLUDE (b);" in out
```

- [ ] **Step 6.2: 테스트 실행 → 실패**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_html_static.py -v
```

Expected: AttributeError 또는 NotImplementedError.

- [ ] **Step 6.3: scripts/parsers/html_static.py 구현**

```python
"""정적 HTML 페이지에서 본문 텍스트 추출 (Readability 유사한 단순 규칙)."""
from __future__ import annotations

from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

_NOISE_TAGS = ("script", "style", "nav", "footer", "aside", "header", "form", "noscript")
_MAIN_SELECTORS = ("main", "article", '[role="main"]', "#content", ".content", "body")


def _extract(html: str) -> str:
    tree = HTMLParser(html)
    # 노이즈 태그 통째 제거
    for tag in _NOISE_TAGS:
        for node in tree.css(tag):
            node.decompose()
    # 우선순위 셀렉터로 본문 컨테이너 선택
    container = None
    for sel in _MAIN_SELECTORS:
        nodes = tree.css(sel)
        if nodes:
            container = nodes[0]
            break
    if container is None:
        return ""
    # 텍스트 추출 + 단락 보존
    text = container.text(separator="\n", strip=True)
    # 4줄 이상 빈 줄 압축
    lines = [ln for ln in text.splitlines()]
    out: list[str] = []
    blank = 0
    for ln in lines:
        if not ln.strip():
            blank += 1
            if blank >= 2:
                continue
        else:
            blank = 0
        out.append(ln)
    return "\n".join(out).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"html_static entry {entry.id}: url 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={"User-Agent": "gccg-sb/0.1 (study; https://github.com/local)"},
        )
        resp.raise_for_status()
    return _extract(resp.text)
```

- [ ] **Step 6.4: 테스트 재실행 → 통과**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_html_static.py -v
```

Expected: 3 passed.

- [ ] **Step 6.5: Commit**

```bash
git add scripts/parsers/html_static.py tests/test_parsers/test_html_static.py tests/fixtures/postgres_doc.html
git commit -m "$(cat <<'EOF'
POC Step 6: parsers/html_static.py — 정적 HTML 본문 추출

- selectolax로 nav/footer/aside/script/style 제거
- main/article/[role=main]/#content/body 순으로 본문 컨테이너 선택
- 빈 줄 2연속 이상 압축

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 7: scripts/parsers/tta.py — TTA 용어집 단건 조회

TTA 용어집(`http://word.tta.or.kr`)은 `term=...` 쿼리 파라미터로 검색 결과 페이지를 반환. 결과 첫 항목의 정의 추출.

**Files:**
- Modify: `scripts/parsers/tta.py`
- Create: `tests/test_parsers/test_tta.py`, `tests/fixtures/tta_운영체제.html`

- [ ] **Step 7.1: fixture + 실패 테스트 작성**

`tests/fixtures/tta_운영체제.html` (실제 응답을 단순화한 합성 fixture):

```html
<!DOCTYPE html>
<html lang="ko">
<head><title>TTA 용어집 - 운영체제</title></head>
<body>
<div class="container">
  <h2>검색 결과</h2>
  <div class="word-result">
    <h3 class="word-title">운영체제 / Operating System / 運營體制</h3>
    <div class="word-definition">
      <p>컴퓨터 시스템의 자원을 효율적으로 관리하며,
      사용자가 컴퓨터를 편리하게 사용할 수 있도록 환경을 제공하는 시스템 소프트웨어.
      프로세스 관리, 메모리 관리, 파일 시스템, 입출력 제어 등을 담당한다.</p>
    </div>
    <div class="word-source">출처: TTA 정보통신용어사전</div>
  </div>
  <div class="word-result">
    <h3 class="word-title">운영체제 보안</h3>
    <div class="word-definition"><p>OS 단위의 보안 기능.</p></div>
  </div>
</div>
</body>
</html>
```

`tests/test_parsers/test_tta.py`:

```python
"""scripts/parsers/tta.py — TTA 용어집 단건 추출."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import tta  # noqa: E402


def test_extract_first_definition(fixtures: Path):
    html = (fixtures / "tta_운영체제.html").read_text(encoding="utf-8")
    out = tta._extract(html, term="운영체제")
    assert "운영체제" in out
    assert "Operating System" in out
    assert "프로세스 관리" in out
    # 두 번째 결과는 포함되지 않아야 (단건 조회)
    assert "OS 단위의 보안" not in out


def test_extract_returns_marker_when_no_match(fixtures: Path):
    html = "<html><body><p>no results</p></body></html>"
    out = tta._extract(html, term="없는용어")
    assert "[--- TTA 검색 결과 없음:" in out
```

- [ ] **Step 7.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_tta.py -v
```

Expected: NotImplementedError.

- [ ] **Step 7.3: scripts/parsers/tta.py 구현**

```python
"""TTA 정보통신용어사전(word.tta.or.kr) 단건 조회.

TTA 검색 페이지 응답에서 첫 번째 .word-result 의 title + definition 추출.
"""
from __future__ import annotations

from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

TTA_SEARCH_URL = "http://word.tta.or.kr/dictionary/dictionaryView.do"


def _extract(html: str, term: str) -> str:
    tree = HTMLParser(html)
    first = tree.css_first(".word-result")
    if first is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"
    title_node = first.css_first(".word-title")
    def_node = first.css_first(".word-definition")
    source_node = first.css_first(".word-source")

    parts: list[str] = []
    if title_node:
        parts.append(f"# {title_node.text(strip=True)}")
    if def_node:
        parts.append(def_node.text(separator="\n", strip=True))
    if source_node:
        parts.append(f"\n— {source_node.text(strip=True)}")
    return "\n\n".join(parts).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.term:
        raise ValueError(f"TTA entry {entry.id}: term 필요")
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            TTA_SEARCH_URL,
            params={"word_seq": "", "searchWord": entry.term},
            headers={"User-Agent": "gccg-sb/0.1 (study)"},
        )
        resp.raise_for_status()
    return _extract(resp.text, entry.term)
```

> **Note:** TTA 실제 응답 구조는 변동 가능. 실패 시 Task 11에서 fixture 갱신 + selector 조정.

- [ ] **Step 7.4: 테스트 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_tta.py -v
```

Expected: 2 passed.

- [ ] **Step 7.5: Commit**

```bash
git add scripts/parsers/tta.py tests/test_parsers/test_tta.py tests/fixtures/tta_운영체제.html
git commit -m "$(cat <<'EOF'
POC Step 7: parsers/tta.py — TTA 용어집 단건 조회

- httpx로 word.tta.or.kr 검색 → selectolax로 첫 .word-result 추출
- title/definition/source 합쳐서 plain text 반환
- 실제 응답 구조 변경 시 Task 11에서 fixture 갱신

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 8: scripts/parsers/gfg.py — GeeksforGeeks 본문 파서

GfG는 `<article class="article-content">` 안에 본문, 다수의 `.GFG_AD_*`, `.three_dot_menu`, `.discuss-card` 등 노이즈 클래스가 산재. 빌트인 셀렉터에 GfG 특화 규칙 추가.

**Files:**
- Modify: `scripts/parsers/gfg.py`
- Create: `tests/test_parsers/test_gfg.py`, `tests/fixtures/gfg_os_intro.html`

- [ ] **Step 8.1: fixture + 실패 테스트 작성**

`tests/fixtures/gfg_os_intro.html`:

```html
<!DOCTYPE html>
<html>
<head><title>OS Intro - GfG</title>
<script>var ad = 1;</script>
</head>
<body>
<header class="header">Site nav</header>
<div class="GFG_AD_top">[광고]</div>
<article class="article-content">
  <h1>Introduction of Operating System</h1>
  <p>An <strong>Operating System (OS)</strong> is system software that manages
  computer hardware, software resources, and provides common services for
  computer programs.</p>
  <h2>Functions of an OS</h2>
  <ul>
    <li>Process Management</li>
    <li>Memory Management</li>
    <li>File System Management</li>
    <li>Device Management</li>
  </ul>
  <div class="GFG_AD_inline">[광고]</div>
  <h2>Types of OS</h2>
  <p>Batch, Time-Sharing, Distributed, Embedded, Real-Time.</p>
  <div class="three_dot_menu">…</div>
  <div class="discuss-card">Comment widget</div>
</article>
<footer>Footer noise</footer>
</body>
</html>
```

`tests/test_parsers/test_gfg.py`:

```python
"""scripts/parsers/gfg.py — GfG 본문 추출 + 광고/메뉴 제거."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import gfg  # noqa: E402


def test_extract_main_content(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "Introduction of Operating System" in out
    assert "Process Management" in out
    assert "Time-Sharing" in out


def test_extract_strips_ads_and_widgets(fixtures: Path):
    html = (fixtures / "gfg_os_intro.html").read_text(encoding="utf-8")
    out = gfg._extract(html)
    assert "[광고]" not in out
    assert "Comment widget" not in out
    assert "Site nav" not in out
    assert "Footer noise" not in out
```

- [ ] **Step 8.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_gfg.py -v
```

Expected: NotImplementedError.

- [ ] **Step 8.3: scripts/parsers/gfg.py 구현**

> **⚠️ Lesson learned (POC 회고, 2026-04-18 fixup F4 반영)**: 초기 plan은 `text(separator="\n")`을 사용했는데
> Task 6에서 인라인 element 단어 끊김 회귀가 발견됨. fixup으로 `_html_extract.py` 공통
> 헬퍼를 도입했고, gfg.py는 이를 사용하도록 변경됨. 아래 코드 블록은 fixup 반영본 (실제 commit `4a67542`).

```python
"""GeeksforGeeks 본문 추출. 사이트 특화 노이즈 클래스 제거.

실제 추출 로직은 parsers._html_extract.extract()로 위임. GfG 특화 셀렉터만 주입.

⚠️ Selector(article.article-content + GFG_AD_*/three_dot_menu/discuss-card)는
   합성 fixture 기준이며 실제 GfG HTML 구조와 다를 가능성 있음. Task 11에서 실 응답으로
   검증·보정.
"""
from __future__ import annotations

import os
import time
from pathlib import Path

import httpx

from parsers._html_extract import extract as _html_extract_text
from schema import SourceEntry

# GfG 특화 노이즈
_GFG_NOISE_SELECTORS = (
    "[class*='GFG_AD']",
    "[class*='ad-']",
    ".three_dot_menu",
    ".discuss-card",
    ".comments-main-container",
    ".bottom_post_container",
    ".article_bottom_text_container",
)

_GFG_CONTAINER_SELECTORS = (
    "article.article-content",
    "article",
    "body",
)

RATE_LIMIT_SECONDS = float(os.environ.get("GFG_RATE_LIMIT_SECONDS", "2.0"))


def _extract(html: str) -> str:
    return _html_extract_text(
        html,
        container_selectors=_GFG_CONTAINER_SELECTORS,
        extra_noise_selectors=_GFG_NOISE_SELECTORS,
    )


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.url:
        raise ValueError(f"gfg entry {entry.id}: url 필요")
    if RATE_LIMIT_SECONDS > 0:
        time.sleep(RATE_LIMIT_SECONDS)
    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        resp = client.get(
            entry.url,
            headers={
                # Cloudflare 통과 위해 일반 Chrome UA만 사용
                "User-Agent": (
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) "
                    "Version/17.0 Safari/605.1.15"
                ),
            },
        )
        resp.raise_for_status()
    return _extract(resp.text)
```

- [ ] **Step 8.4: 테스트 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_gfg.py -v
```

Expected: 2 passed.

- [ ] **Step 8.5: Commit**

```bash
git add scripts/parsers/gfg.py tests/test_parsers/test_gfg.py tests/fixtures/gfg_os_intro.html
git commit -m "$(cat <<'EOF'
POC Step 8: parsers/gfg.py — GfG 본문 추출 + 광고 제거

- GFG_AD_*, three_dot_menu, discuss-card, header/footer 제거
- article.article-content 우선, 없으면 fallback
- 1req/2sec sleep으로 rate limit 준수

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 9: scripts/pull_sources.py — 오케스트레이터

CLI: `uv run python scripts/pull_sources.py 1_1_1_운영체제_개념`. 주제 slug 받으면 카탈로그 로드 → 해당 topic의 sources를 순회하며 PARSERS dispatch → `work/raw_sources/<slug>/<source_id>.txt` 작성. 실패 시 해당 파일에 `<ERROR: ...>` 헤더로 기록 후 다음 소스로 진행.

**Files:**
- Create: `scripts/pull_sources.py`
- Create: `tests/test_pull_sources.py`

- [ ] **Step 9.1: 실패 테스트 작성**

`tests/test_pull_sources.py`:

```python
"""scripts/pull_sources.py — catalog dispatch + raw 덤프."""
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import pull_sources  # noqa: E402
from schema import Catalog, SourceEntry, TopicCatalog, TopicMeta  # noqa: E402


def _make_catalog(tmp_root: Path, sources: list[SourceEntry]) -> Path:
    """카탈로그 yaml을 임시 위치에 작성."""
    cat_path = tmp_root / "cat.yaml"
    body = "test_topic:\n  meta:\n    depth_tier: L3\n    primary_focus: x\n  sources:\n"
    for s in sources:
        body += f"    - id: {s.id}\n      type: {s.type}\n"
        if s.url:
            body += f"      url: {s.url}\n"
    cat_path.write_text(body, encoding="utf-8")
    return cat_path


def test_pull_writes_one_file_per_source(tmp_path: Path):
    cat_path = _make_catalog(
        tmp_path,
        [
            SourceEntry(id="src_a", type="rfc", url="https://x/a"),
            SourceEntry(id="src_b", type="html_static", url="https://x/b"),
        ],
    )
    out_dir = tmp_path / "raw"

    fake_parsers = {
        "rfc": lambda entry, root: f"FAKE_RFC_TEXT for {entry.id}",
        "html_static": lambda entry, root: f"FAKE_HTML_TEXT for {entry.id}",
    }
    with patch.object(pull_sources, "PARSERS", fake_parsers):
        pull_sources.pull("test_topic", cat_path, out_dir, root=tmp_path)

    topic_dir = out_dir / "test_topic"
    assert (topic_dir / "src_a.txt").exists()
    assert (topic_dir / "src_b.txt").exists()
    a_text = (topic_dir / "src_a.txt").read_text(encoding="utf-8")
    assert "FAKE_RFC_TEXT for src_a" in a_text
    # 첫 줄에 메타 헤더
    assert a_text.startswith("# src_a |")


def test_pull_records_error_for_failing_parser(tmp_path: Path):
    cat_path = _make_catalog(
        tmp_path,
        [
            SourceEntry(id="ok_src", type="rfc", url="https://x/a"),
            SourceEntry(id="bad_src", type="html_static", url="https://x/b"),
        ],
    )
    out_dir = tmp_path / "raw"

    def boom(entry, root):
        raise RuntimeError("network down")

    fake_parsers = {
        "rfc": lambda entry, root: "OK",
        "html_static": boom,
    }
    with patch.object(pull_sources, "PARSERS", fake_parsers):
        pull_sources.pull("test_topic", cat_path, out_dir, root=tmp_path)

    bad_text = (out_dir / "test_topic" / "bad_src.txt").read_text(encoding="utf-8")
    assert "<ERROR:" in bad_text
    assert "network down" in bad_text
    # ok 소스는 정상 작성되었는지
    ok_text = (out_dir / "test_topic" / "ok_src.txt").read_text(encoding="utf-8")
    assert "OK" in ok_text


def test_pull_unknown_topic_raises(tmp_path: Path):
    cat_path = _make_catalog(tmp_path, [SourceEntry(id="x", type="rfc", url="https://x")])
    with pytest.raises(KeyError):
        pull_sources.pull("nonexistent_topic", cat_path, tmp_path / "raw", root=tmp_path)
```

- [ ] **Step 9.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_pull_sources.py -v
```

Expected: ImportError.

- [ ] **Step 9.3: scripts/pull_sources.py 작성**

```python
"""주제 slug + 카탈로그 → 모든 소스 파서 dispatch + raw 덤프.

CLI:
    uv run python scripts/pull_sources.py 1_1_1_운영체제_개념
    uv run python scripts/pull_sources.py 1_1_1_운영체제_개념 --catalog work/sources_catalog.yaml
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

import typer
from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from parsers import PARSERS  # noqa: E402
from schema import SourceEntry, load_catalog  # noqa: E402

console = Console()
DEFAULT_CATALOG = ROOT / "work" / "sources_catalog.yaml"
DEFAULT_OUT = ROOT / "work" / "raw_sources"


def _header(entry: SourceEntry) -> str:
    target = entry.ref or entry.url or entry.term or "?"
    fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"# {entry.id} | {entry.type} | {target} | {fetched}\n"


def pull(topic_slug: str, catalog_path: Path, out_dir: Path, root: Path) -> None:
    """주제 slug에 해당하는 소스들을 모두 fetch해 out_dir/<topic_slug>/<id>.txt 로 저장."""
    catalog = load_catalog(catalog_path)
    if topic_slug not in catalog.topics:
        raise KeyError(f"topic 미존재: {topic_slug}. 카탈로그 보유: {list(catalog.topics)}")

    topic = catalog.topics[topic_slug]
    topic_dir = out_dir / topic_slug
    topic_dir.mkdir(parents=True, exist_ok=True)

    for entry in topic.sources:
        target_file = topic_dir / f"{entry.id}.txt"
        parser = PARSERS.get(entry.type)
        if parser is None:
            target_file.write_text(
                _header(entry) + f"<ERROR: 파서 미등록 type={entry.type}>\n",
                encoding="utf-8",
            )
            console.print(f"[red]✗[/] {entry.id}: 파서 미등록")
            continue
        try:
            text = parser(entry, root)
            target_file.write_text(_header(entry) + text, encoding="utf-8")
            console.print(f"[green]✓[/] {entry.id} → {target_file.relative_to(root)} ({len(text)}자)")
        except Exception as e:
            target_file.write_text(
                _header(entry) + f"<ERROR: {type(e).__name__}: {e}>\n",
                encoding="utf-8",
            )
            console.print(f"[red]✗[/] {entry.id}: {type(e).__name__}: {e}")


app = typer.Typer(add_completion=False)


@app.command()
def main(
    topic: str = typer.Argument(..., help="topic slug (예: 1_1_1_운영체제_개념)"),
    catalog: Path = typer.Option(DEFAULT_CATALOG, help="카탈로그 yaml 경로"),
    out: Path = typer.Option(DEFAULT_OUT, help="출력 디렉토리"),
) -> None:
    pull(topic, catalog, out, root=ROOT)


if __name__ == "__main__":
    app()
```

- [ ] **Step 9.4: 테스트 통과**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_pull_sources.py -v
```

Expected: 3 passed.

- [ ] **Step 9.5: 전체 테스트 한 번 회귀**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v
```

Expected: 모두 passed (≈ 26개).

- [ ] **Step 9.6: Commit**

```bash
git add scripts/pull_sources.py tests/test_pull_sources.py
git commit -m "$(cat <<'EOF'
POC Step 9: pull_sources.py — 오케스트레이터

- topic slug + 카탈로그 → 모든 source 파서 dispatch
- work/raw_sources/<slug>/<id>.txt 로 저장 (1줄 메타 헤더 + 본문)
- 실패 시 <ERROR: ...> 마커로 기록하고 다음 source 진행
- typer CLI: uv run python scripts/pull_sources.py 1_1_1_운영체제_개념

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 10: Makefile + 1_1_1 카탈로그 yaml 초안

**Files:**
- Modify: `Makefile`
- Create: `work/sources_catalog.yaml`
- Modify: `.gitignore` (work/* exclusion에 work/sources_catalog.yaml 예외 추가)

- [ ] **Step 10.1: Makefile 확장**

`/Users/janghyunbin/Desktop/gccg_sb/Makefile`을 다음으로 교체:

```makefile
.PHONY: setup extract normalize render-hwp render-textbook render-jeongcheosangi render index verify all clean test pull-sources

PY := uv run python

setup:
	uv sync

extract:
	$(PY) scripts/extract.py

normalize:
	$(PY) scripts/normalize.py

render-hwp:
	$(PY) scripts/render_hwp.py

render-textbook:
	$(PY) scripts/render_textbook.py

render-jeongcheosangi:
	$(PY) scripts/render_jeongcheosangi.py

render: render-jeongcheosangi render-hwp render-textbook

index:
	$(PY) scripts/build_index.py

verify:
	$(PY) scripts/verify.py

test:
	uv run pytest tests/ -v

pull-sources:
	@if [ -z "$(TOPIC)" ]; then echo "Usage: make pull-sources TOPIC=1_1_1_운영체제_개념"; exit 1; fi
	$(PY) scripts/pull_sources.py $(TOPIC)

all: extract normalize render index verify

clean:
	rm -rf work/raw work/normalized
```

- [ ] **Step 10.2: .gitignore에 카탈로그·POC_실측은 commit, raw_sources는 무시 추가**

`/Users/janghyunbin/Desktop/gccg_sb/.gitignore` 의 `work/*` 다음 줄에 `!work/sources_catalog.yaml` 추가. 또 `!work/review/` 옆에 `!work/POC_실측.md` 같은 commit 대상이 있으면 명시적 화이트리스트.

`.gitignore`:

```
.venv/
__pycache__/
*.pyc
*.pyo
.DS_Store
work/*
!work/review/
!work/sources_catalog.yaml
.env
.ruff_cache/
uv.lock
```

> **참고:** `work/raw_sources/` 는 의도적으로 gitignore. 큰 raw 덤프는 repo에 들어가지 않음. `POC_실측.md` 는 `work/review/POC_실측.md` 로 작성 → 자동 화이트리스트.

- [ ] **Step 10.3: work/sources_catalog.yaml 초안 작성**

> **사용자 확인 게이트:** Open Question #1 (Tanenbaum/Silberschatz PDF 보유 여부) 에 따라 sources 구성 변경. 이 step은 사용자 응답 후 진행.
>
> **기본값(OS 교재 PDF 없음):** OSTEP intro chapter URL fetch + Linux man + GfG OS intro + TTA 운영체제 + GfG 프로세스 추가 = 5소스.
>
> **Tanenbaum 보유 시:** ref/Modern_Operating_Systems.pdf 추가 → Tier 1 강화.

기본값 카탈로그 초안:

```yaml
# 정처산기 필기 L3 심화 카탈로그
# POC: 1_1_1_운영체제_개념 만 포함. Spec B에서 69개 bulk 추가.

1_1_1_운영체제_개념:
  meta:
    depth_tier: L3
    primary_focus: "OS 정의·역할·발달사·커널 구조·시스템 콜·프로세스 모델"
  sources:
    - id: ostep_intro
      type: pdf
      url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
      pages: "1-14"
    - id: ostep_processes
      type: pdf
      url: https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf
      pages: "1-12"
    - id: linux_man_standards
      type: html_static
      url: https://man7.org/linux/man-pages/man7/standards.7.html
    - id: linux_man_credentials
      type: html_static
      url: https://man7.org/linux/man-pages/man7/credentials.7.html
    - id: tta_운영체제
      type: tta
      term: 운영체제
    - id: gfg_os_intro
      type: gfg
      url: https://www.geeksforgeeks.org/introduction-of-operating-system-set-1/
    - id: gfg_kernel
      type: gfg
      url: https://www.geeksforgeeks.org/kernel-in-operating-system/
    - id: posix_intro
      type: html_static
      url: https://pubs.opengroup.org/onlinepubs/9699919799/functions/V2_chap01.html
```

8개 소스 (스펙 5.2 요건 5~8개 만족).

- [ ] **Step 10.4: 카탈로그 검증 (schema 통과)**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python -c "
import sys
from pathlib import Path
sys.path.insert(0, 'scripts')
from schema import load_catalog
cat = load_catalog(Path('work/sources_catalog.yaml'))
print(f'OK: {len(cat.topics)} topic(s)')
for slug, t in cat.topics.items():
    print(f'  {slug}: {len(t.sources)} sources, depth={t.meta.depth_tier}')
"
```

Expected: `OK: 1 topic(s)` + `1_1_1_운영체제_개념: 8 sources, depth=L3`.

- [ ] **Step 10.5: Commit**

```bash
git add Makefile .gitignore work/sources_catalog.yaml
git commit -m "$(cat <<'EOF'
POC Step 10: 1_1_1 카탈로그 초안 + Makefile test/pull-sources target

- work/sources_catalog.yaml: 8소스 (OSTEP×2, linux man×2, TTA, GfG×2, POSIX)
- Tanenbaum 미보유 가정. 보유 시 Tier 1로 추가
- Makefile: make test, make pull-sources TOPIC=...
- .gitignore: catalog는 commit, raw_sources/는 무시

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task 11: 1_1_1 raw 덤프 생성 + 검수

이 단계는 네트워크 의존이라 실패 시 재시도 / 카탈로그 수정 / 파서 보정 루프를 돌 수 있음.

- [ ] **Step 11.1: pull_sources 실행**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/pull_sources.py 1_1_1_운영체제_개념
```

Expected: 8개 소스 각각 `[green]✓[/]` 또는 `[red]✗[/]` 라인 출력.

- [ ] **Step 11.2: 산출물 확인**

```bash
ls -la /Users/janghyunbin/Desktop/gccg_sb/work/raw_sources/1_1_1_운영체제_개념/ && wc -l /Users/janghyunbin/Desktop/gccg_sb/work/raw_sources/1_1_1_운영체제_개념/*.txt
```

Expected: 8개 .txt 파일, 각 100~5000줄 정도.

- [ ] **Step 11.3: 실패한 소스 진단·수정**

각 `<ERROR: ...>` 헤더가 있는 파일을 열어 원인 확인:
- HTTP 4xx/5xx → URL 갱신 또는 User-Agent 변경
- selector 불일치 → 실제 응답 fetch 후 fixture 갱신, 파서 selector 보정
- TTA 응답 구조 변경 시 `tests/fixtures/tta_운영체제.html` 갱신 + `tta._extract` selector 보정 + 테스트 재실행

각 수정마다:
```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/ -v
```
다시 실행해 회귀 없음 확인.

- [ ] **Step 11.4: 모든 소스 정상 또는 실패 사유 명시 후 Commit**

```bash
git add tests/  # fixture/selector 변경 있을 경우
git commit -m "$(cat <<'EOF'
POC Step 11: 1_1_1 raw 덤프 생성 + 파서 실응답 대응

- (수정한 selector·fixture가 있다면 여기에 1줄 요약)
- work/raw_sources/1_1_1_운영체제_개념/ 8개 덤프 생성
  (gitignored — 결과물 측정은 POC_실측.md에 기록)

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

> raw_sources는 gitignore라 실제 .txt는 commit되지 않음. 측정치만 POC_실측.md에서 추적.

---

## Task 12: 1_1_1.md L3 재작성

스펙 5.2 요건:
- 5~8 소스 인용
- 핵심 번역 블록 2~4개 (OSTEP 위주)
- 신규 Mermaid 5개+: 커널 모드 전환·프로세스 상태·시스템 호출 dispatch·부팅 흐름·OS 분류
- 심화 박스 3~4: Monolithic vs Microkernel·Unix 계보·RTOS 분류
- 연습문제 3~5 (출제 패턴 + 근거 페이지 번호)
- 역사 맥락 / 실무 함정 / 면접급 질문 / 추가 읽을거리 블록

기존 ~10KB → 목표 ~100~150KB. 80KB 캡 제거됐으니 가능. WARN_SIZE 500KB 미만이면 warn 없음.

> **이 task는 본질적으로 콘텐츠 작업이라 단계별 사전 정의가 어렵다. 다음 sub-step은 가이드라인이며, 실제 진행은 raw 덤프를 보면서 결정.**

- [ ] **Step 12.1: 기존 본문 + raw 덤프 정독**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && wc -c docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md && ls work/raw_sources/1_1_1_운영체제_개념/
```

Read 도구로:
1. 기존 `docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md` 전체
2. `work/raw_sources/1_1_1_운영체제_개념/` 8개 .txt 전부

머릿속에 통합 구조 정리.

- [ ] **Step 12.2: 통합 outline draft (별도 메모)**

새로 들어갈 섹션을 outline 형태로 정리 (이 plan에 적지 말고 working memory):
- §1.1 정의 강화: TTA + GfG + OSTEP 합성
- §2.x 발달사: GfG 시대별 + Unix 계보 박스
- §3.x 커널 구조: 신규 Mermaid 1 (커널/사용자 모드), Mermaid 2 (시스템 콜 dispatch)
- §4.x 분류: 신규 Mermaid 3 (OS 분류 트리), Monolithic vs Microkernel 박스
- §5.x 프로세스: 신규 Mermaid 4 (프로세스 상태), OSTEP 번역 블록 1
- §6.x 부팅: 신규 Mermaid 5 (부팅 흐름)
- §7.x 시험 포인트 강화 (출제 패턴 추적)
- §8.x 연습 문제 3~5 추가 (정답 + 근거 출처/페이지)
- §9 역사 맥락
- §10 실무 함정
- §11 면접급 질문
- §12 추가 읽을거리 (소스 카탈로그 8개를 출처별 분류)

- [ ] **Step 12.3: 새 §1.1 정의·§2 배경 작성 (TTA + GfG + OSTEP 합성)**

Edit으로 기존 본문에 추가. 각 인용 끝에 `[출처: ostep_intro p.3]` 형식의 inline footnote.

- [ ] **Step 12.4: 신규 Mermaid 5개 작성·삽입**

각 다이어그램은 ` ```mermaid ` fenced. 라벨에 한국어 OK, 콜론·괄호는 큰따옴표.

다이어그램 1 — 사용자/커널 모드 전환 (`stateDiagram-v2`):

```mermaid
stateDiagram-v2
    [*] --> User
    User --> Kernel: 시스템 콜 / 인터럽트 / 예외
    Kernel --> User: 처리 완료 (iret)
    Kernel --> Kernel: 컨텍스트 스위치
```

(나머지 4개도 같은 패턴. 실제 콘텐츠 작성 시 결정.)

- [ ] **Step 12.5: OSTEP 번역 블록 2~4개 추가**

각 블록 형식:

```markdown
> **OSTEP — A Dialogue on the Book** (intro.pdf p.2 발췌·번역)
>
> 운영체제는 ... [번역문]
>
> *원문: "The operating system, in some sense, is the lowest-level..."*
```

- [ ] **Step 12.6: 심화 박스 3~4개**

```markdown
### 💡 심화: Monolithic Kernel vs Microkernel

| 항목 | Monolithic | Microkernel |
|---|---|---|
| 대표 OS | Linux, FreeBSD | QNX, MINIX, seL4 |
| ... | ... | ... |

요약: ...
```

- [ ] **Step 12.7: 연습문제 3~5개 추가 (각 문제에 근거 출처·페이지)**

기존 5문제 → 8~10문제. 추가 분량은 모두 외부 소스 근거 명시.

- [ ] **Step 12.8: §9~§12 부록 블록 작성**

역사 맥락·실무 함정·면접급 질문·추가 읽을거리.

- [ ] **Step 12.9: §12 추가 읽을거리에 카탈로그 8소스 list**

```markdown
## 추가 읽을거리

| 소스 | 위치 |
|---|---|
| OSTEP — Introduction to Operating Systems | https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf |
| OSTEP — Processes (CPU intro) | https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf |
| Linux man — standards(7) | https://man7.org/linux/man-pages/man7/standards.7.html |
| Linux man — credentials(7) | https://man7.org/linux/man-pages/man7/credentials.7.html |
| TTA 정보통신용어사전 — 운영체제 | http://word.tta.or.kr |
| GfG — Introduction of OS | https://www.geeksforgeeks.org/introduction-of-operating-system-set-1/ |
| GfG — Kernel in OS | https://www.geeksforgeeks.org/kernel-in-operating-system/ |
| POSIX — Base Definitions ch.1 | https://pubs.opengroup.org/onlinepubs/9699919799/ |
```

- [ ] **Step 12.10: verify 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/verify.py 2>&1 | grep "1_1_1\|총\|실패"
```

Expected: `✓ [detail] docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md` (size warn은 OK), 그리고 `실패 0`.

- [ ] **Step 12.11: 인덱스 재생성**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/build_index.py
```

Expected: `✓ docs/index.json + README.md 생성 · 문서 N개`.

- [ ] **Step 12.12: Commit**

```bash
git add docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md docs/index.json docs/README.md
git commit -m "$(cat <<'EOF'
POC Step 12: 1_1_1_운영체제_개념 L3 심화 완성

- 기존 ~10KB → ~XXX KB (외부 권위자료 8소스 통합)
- 신규 Mermaid 5: 커널 모드 전환·프로세스 상태·시스템 콜·부팅·분류
- OSTEP 번역 블록 N개, 심화 박스 N개, 연습문제 +N개
- 추가 읽을거리에 카탈로그 8소스 출처 list

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

> commit 메시지의 XXX/N은 실제 측정치로 교체.

---

## Task 13: verify + 실측 기록 + 최종 확인

스펙 5.3 실측 항목 + DoD 체크리스트.

**Files:**
- Create: `work/review/POC_실측.md`

- [ ] **Step 13.1: 측정치 수집**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && \
  echo "최종 파일 크기 (bytes):" && \
  wc -c docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md && \
  echo "최종 파일 글자 수 (공백제외):" && \
  python3 -c "import re; print(len(re.sub(r'\s', '', open('docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md', encoding='utf-8').read())))" && \
  echo "raw 덤프 합계:" && \
  du -sh work/raw_sources/1_1_1_운영체제_개념/ && \
  echo "Mermaid 블록 수:" && \
  grep -c '^```mermaid' docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md && \
  echo "연습 문제 수:" && \
  grep -c '^### 문제' docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md
```

값 메모.

- [ ] **Step 13.2: work/review/POC_실측.md 작성**

```markdown
# POC 실측 — 1_1_1_운영체제_개념 L3 심화

**작성일**: 2026-04-XX (POC 종료일)
**대상 파일**: `docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md`
**스펙**: `docs/superpowers/specs/2026-04-18-source-augmentation-poc-design.md`

## 측정치

| 항목 | 값 | 비고 |
|---|---:|---|
| 최종 파일 크기 | XXX KB | 시작 ~10KB → 약 XX배 |
| 최종 글자 수 (공백제외) | XX,XXX 자 | |
| raw 덤프 합계 크기 | XXX KB | work/raw_sources/1_1_1_*/  |
| 사용 소스 개수 | 8 | 스펙 요건 5~8 충족 |
| Mermaid 블록 수 | N | 스펙 요건 ≥5 |
| 연습 문제 수 | N | 스펙 요건 3~5 추가 (기존 5 → 8~10) |
| Claude Code 세션 turn 수 | 약 XX | Task 11~12 합산 |
| 번역 한국어 분량 | 약 X,XXX 자 | OSTEP 발췌 합 |
| 사용자 검토 시간 | 약 X 시간 | (선택) |

## 진단 — Spec B 작성 입력

### Open Questions 해소

| # | 결과 |
|---|---|
| 1 | OS 교재 PDF 보유 여부: (Y/N) — Tanenbaum 사용 여부 |
| 2 | TTA 조회 방식: 웹 스크레이프 ✓ / 차단 등 이슈 무 / 유 |
| 3 | GfG 요청 속도: 1req/2sec 충분 / 부족 |
| 4 | 카탈로그 작성 참여도: Claude 초안 → 사용자 검토 패턴 효과적 / 비효율 |

### 70개 bulk 작업 외삽

- 1주제 L3 1건 = X 시간
- 70주제 단순 외삽 = X * 70 = N 시간 = M 주
- Spec B에서 다음 의사결정 필요:
  - L3 → L2 다운그레이드 여부
  - 병렬 sub-agent 활용 여부 + 검토 비용
  - 월별 마일스톤 분해

### 발견한 위험 / 마찰 지점

- (실측 중 발견된 issue를 자유롭게 기록)
- (예: GfG 수퍼-소스로 인용시 페이지가 자주 바뀜)
- (예: TTA 셀렉터 변동성)
- (예: OSTEP PDF 다운로드 latency)

## DoD 체크리스트 (스펙 10절)

- [x] verify.py 80KB 하드캡 제거, soft warn 동작 확인 (Task 2)
- [x] sources_catalog.yaml 스키마 정의 + 검증 통과 (Task 3, 10)
- [x] 파서 5종 각각 최소 1개 소스로 성공적 raw 덤프 생성 (Task 11)
- [x] work/raw_sources/1_1_1/에 5~8개 덤프 파일 존재 (Task 11)
- [x] 1_1_1_운영체제_개념.md L3 완성본 (스펙 5.2 조건 만족) (Task 12)
- [x] make verify 통과 (Task 12.10)
- [x] work/review/POC_실측.md 작성 (이 문서)
- [x] git commit 연속 커밋 (Task 1~13)
```

값을 실측치로 채움.

- [ ] **Step 13.3: 최종 회귀 — 모든 테스트 + verify 통과**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v && uv run python scripts/verify.py
```

Expected: pytest 모두 PASS, verify 실패 0.

- [ ] **Step 13.4: Commit**

```bash
git add work/review/POC_실측.md
git commit -m "$(cat <<'EOF'
POC Step 13: 실측 기록 + DoD 체크 — POC 종료

- work/review/POC_실측.md: 파일 크기·세션 turn·Mermaid 수·번역 분량
- DoD 8항목 모두 만족
- Spec B (69개 bulk) 작성을 위한 외삽 데이터 확보

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

- [ ] **Step 13.5: 사용자 push 결정 게이트**

```bash
git log --oneline -15
```

Push는 사용자 명시 후. 13개 커밋이 main 위에 쌓였음을 보고하고 push 여부 확인.

---

## Self-Review 결과

**Spec coverage:**
- G1 (verify.py 80KB 캡 제거) → Task 2 ✓
- G2 (yaml 스키마) → Task 3 ✓
- G3 (파서 5종) → Task 4~8 ✓
- G4 (POC 1_1_1 end-to-end) → Task 10~12 ✓
- G5 (실측 기록) → Task 13 ✓

**Risks (스펙 7절) 매핑:**
- Tanenbaum 부재 → Prerequisites #1로 명시, 기본값 OSTEP 사용 plan 반영
- GfG 차단 → Task 8에 sleep + UA 설정, Task 11에 selector 보정 루프
- TTA 셀렉터 변동 → Task 7에 fixture 갱신 절차, Task 11에 보정 단계
- HTML 추출 정확도 → Task 11.3이 명시적 조정 단계
- 1주가 3주 걸림 → Task 13의 Spec B 외삽으로 추적
- 80KB 제거 후 모바일 UX → §12.1에서 ## 목차 블록 수동 추가 (12.2 outline에 포함)
- verify.py 다른 규칙 회귀 → Task 2.5가 명시적 회귀 확인

**Placeholder scan:**
- "TBD"/"TODO"/"implement later" 검색 → 없음
- "fill in details" → 없음
- Task 12는 콘텐츠 작업이라 일부 단계가 가이드라인 형태이지만, 각 단계별 도구·산출물·검증 명령은 명시됨

**Type consistency:**
- `check_file()` 시그니처: Task 2에서 `(issues, kind, warnings)` 3-tuple로 변경, Task 2 모든 호출자 동시 업데이트
- `parse(entry, root) -> str` 5종 파서 모두 동일 시그니처
- `PARSERS: dict[str, Callable]` registry는 Task 4에서 정의, Task 9에서 dispatch

---

## 실행 옵션

**Plan 완료 후 사용자에게 두 가지 선택 제시:**

1. **Subagent-Driven (권장)** — Task별 fresh subagent dispatch, two-stage review, 병렬 가능한 task는 동시 진행 (Task 4~8 파서 5종은 서로 독립)

2. **Inline Execution** — 현재 세션에서 순차 실행, checkpoint별 사용자 검토

Task 12 (L3 콘텐츠 편집)는 본질적으로 메인 세션 수동 작업이라 inline 권장. Task 1~11은 어느 모드든 가능.
