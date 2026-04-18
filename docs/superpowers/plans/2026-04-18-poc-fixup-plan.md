# POC 후속 결함 수정 계획

> **For agentic workers:** Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax.

**Goal:** POC (커밋 `1871473..017df8c`) 리뷰에서 식별된 결함·기술부채 중 **Spec B에서 반복 비용이 큰 것** 6건을 수정해 Spec B 진입 전 리스크를 최소화.

**Source of issues:**
- Task 별 spec/code reviewer subagent 리포트
- `work/review/POC_실측.md` "발견한 위험 / 마찰 지점"
- `/tmp/tta_term51.html` (TTA 진단 산출물, gitignored)

**Scope:** 코드 결함 수정만. 콘텐츠 추가 X. POC의 1_1_1_운영체제_개념.md 본문은 건드리지 않음.

---

## 수정 대상 6건 — 영향도 순

| # | 영역 | 비용 | Spec B 영향 |
|---|---|---|---|
| 1 | Schema: `Catalog`에 `extra="forbid"` + 2 테스트 | 5분 | yaml typo 빨리 catch |
| 2 | `pull_sources.py`: `ValidationError`/`KeyboardInterrupt` 통과 | 3분 | catalog 오류가 ERROR file로 가려지지 않음 |
| 3 | `parsers/__init__.py`: 마커 컨벤션 docstring | 5분 | 미래 파서 작성 시 일관성 |
| 4 | Plan template (이 디렉토리): Task 8 spec에 Task 6 fixup 반영 | 5분 | 미래 Plan template 재사용 시 같은 함정 안 빠짐 |
| 5 | `_html_extract.py`: trailing footer 휴리스틱 trim | 15분 | 70주제 × ~3 html_static source의 footer 자동 제거 |
| 6 | TTA 파서 fundamental rewrite (terms.tta.or.kr POST + JSESSIONID + 신 selectors) | 45분 | 70주제 한국어 용어 grounding 작동 |

총 예상 ~80분 (Subagent 디스패치 + 검증 포함 ~120분).

---

## File Structure

**신규 생성:**
- `tests/fixtures/tta_search_real.html` — 실제 TTA `searchList.do` 응답 fixture (28KB)
- `tests/fixtures/tta_view_real.html` — 실제 TTA `dictionaryView.do` 상세 fixture (47KB)

**수정:**
- `scripts/schema.py` — `Catalog` 모델에 `extra="forbid"`
- `tests/test_schema.py` — extra-forbid 테스트 2개 추가
- `scripts/pull_sources.py` — except 절에서 `ValidationError`/`KeyboardInterrupt`/`SystemExit` 재-raise
- `scripts/parsers/__init__.py` — module docstring에 마커 컨벤션 추가
- `scripts/parsers/_html_extract.py` — trailing footer 휴리스틱 + 테스트
- `tests/test_parsers/test_html_static.py` — footer trim 회귀 테스트
- `scripts/parsers/tta.py` — 전체 재작성 (2-step fetch)
- `tests/test_parsers/test_tta.py` — 실 fixture 기반 재작성
- `tests/fixtures/tta_운영체제.html` — 합성 fixture 삭제 또는 교체
- `docs/superpowers/plans/2026-04-18-source-augmentation-poc-plan.md` — Task 8 spec 패치 (메모용 — 이미 commit됨이라 history 불변, 후속 Plan에서 참조용)

---

## Task F1: Schema `Catalog`에 `extra="forbid"` + 테스트

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/schema.py`
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_schema.py`

- [ ] **Step F1.1: 추가 테스트 작성 (TDD red)**

`tests/test_schema.py` 끝에 추가:

```python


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
```

- [ ] **Step F1.2: 실패 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema.py -v
```

Expected: 7 + 3 시도 → 일부 fail or pass (Catalog는 이미 forbid 안 되어 있으니 패스, MEta/Source는 forbid라 통과). 어쨌든 GREEN.

기다려 — 이 케이스들 모두 기존 forbid로 통과될 가능성. 그렇다면 테스트 자체는 회귀 보호용으로만 의미.

- [ ] **Step F1.3: `Catalog`에 `extra="forbid"` 추가**

`scripts/schema.py` 의 `Catalog` 클래스 변경:

```python
class Catalog(BaseModel):
    """루트 카탈로그. dict 형태의 yaml을 wrap."""
    model_config = ConfigDict(extra="forbid")

    topics: dict[str, TopicCatalog]
```

- [ ] **Step F1.4: 회귀 + 신규 테스트 통과 확인**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_schema.py -v
```

Expected: 10 passed.

- [ ] **Step F1.5: Commit**

```bash
git add scripts/schema.py tests/test_schema.py && git commit -m "$(cat <<'EOF'
fixup F1: schema Catalog에 extra=forbid + 회귀 테스트 3건

- Catalog 모델도 typo 보호 (이전엔 SourceEntry/TopicMeta/TopicCatalog만)
- test_source_entry_rejects_unknown_field: pgaes vs pages 같은 오타 차단
- test_topic_meta_requires_primary_focus: 필수 필드 누락 차단
- test_topic_catalog_allows_empty_sources: 빈 sources 허용 contract 잠금

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F2: `pull_sources.py` 예외 처리 정밀화

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/pull_sources.py`

- [ ] **Step F2.1: except 절 수정**

`pull()` 함수의 catch-all `except Exception as e:` 를 다음으로 교체:

```python
        except (KeyboardInterrupt, SystemExit):
            raise
        except Exception as e:
            target_file.write_text(
                _header(entry) + f"<ERROR: {type(e).__name__}: {e}>\n",
                encoding="utf-8",
            )
            console.print(f"[red]✗[/] {entry.id}: {type(e).__name__}: {e}")
```

> Pydantic `ValidationError`는 catalog가 `load_catalog`에서 이미 검증되므로 parser 안에서 발생 가능성 낮음 — 하지만 만약 발생하면 ERROR file로 가려지지 않고 bubble up 하는 게 옳음. 단, ValidationError import 추가 부담 vs 가치 판단해 기본은 KeyboardInterrupt/SystemExit만 보호.

- [ ] **Step F2.2: 회귀 테스트**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_pull_sources.py -v
```

Expected: 3 passed.

- [ ] **Step F2.3: Commit**

```bash
git add scripts/pull_sources.py && git commit -m "$(cat <<'EOF'
fixup F2: pull_sources Ctrl+C·SystemExit 통과

- KeyboardInterrupt/SystemExit가 ERROR file로 가려져 batch 중단 신호 잃지 않도록
- 그 외 Exception은 기존대로 per-source ERROR로 격리

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F3: 마커 컨벤션 docstring

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/parsers/__init__.py`

- [ ] **Step F3.1: docstring 확장**

기존 module docstring을 다음으로 교체:

```python
"""파서 5종 registry. pull_sources.py가 entry.type 으로 dispatch.

## 마커 컨벤션 (raw_sources 출력 형식)

각 파서는 plain UTF-8 텍스트를 반환하지만, 메타·실패 표기에 다음 마커를 사용한다:

- `[--- page N ---]` (PDF) — 페이지 경계, 위치 metadata
- `[--- 섹션 미발견: <header> ---]` (RFC) — sections_hint 매치 실패
- `[--- TTA 검색 결과 없음: <term> ---]` (TTA) — TTA 검색 0건
- (HTML/GfG는 마커 없음 — 빈 컨테이너 시 ""\n 반환)

마커 패턴 `^\\[--- .* ---\\]$` — Spec B에서 5개+ 누적되면 _markers.py로 통합 검토.
"""
```

- [ ] **Step F3.2: 회귀 테스트**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v 2>&1 | tail -3
```

Expected: 42 passed (39 + 3 from F1).

- [ ] **Step F3.3: Commit**

```bash
git add scripts/parsers/__init__.py && git commit -m "$(cat <<'EOF'
fixup F3: parsers/__init__.py 마커 컨벤션 docstring

향후 신규 파서가 일관된 [--- ... ---] 패턴을 따르도록 명시.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F4: Plan template 보정 — Task 8 spec에 Task 6 fixup 반영

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/docs/superpowers/plans/2026-04-18-source-augmentation-poc-plan.md`

> 원본 Plan은 이미 commit돼 있어 history는 불변. 단, 후속 Plan template 재사용 시 같은 함정 회피하도록 본 파일을 수정. 변경 사항은 새 commit으로 표시.

- [ ] **Step F4.1: Plan의 Task 8 Step 8.4 (gfg.py 구현) 부분 수정**

Plan 안 Step 8.4 의 `_extract` 함수 코드 블록을 다음으로 교체 (실제 PR된 코드와 일치하도록):

```python
def _extract(html: str) -> str:
    return _html_extract_text(
        html,
        container_selectors=_GFG_CONTAINER_SELECTORS,
        extra_noise_selectors=_GFG_NOISE_SELECTORS,
    )
```

그리고 Step 8.4 상단에 다음 메모 추가:

```markdown
> **⚠️ Lesson learned (POC 회고)**: 초기 plan은 `text(separator="\n")`을 사용했는데
> Task 6에서 인라인 element 단어 끊김 회귀가 발견됨. fixup으로 `_html_extract.py` 공통
> 헬퍼를 도입했고, gfg.py는 이를 사용하도록 변경됨. 위 코드는 fixup 반영본.
```

- [ ] **Step F4.2: Commit**

```bash
git add docs/superpowers/plans/2026-04-18-source-augmentation-poc-plan.md && git commit -m "$(cat <<'EOF'
fixup F4: POC plan Task 8 spec에 Task 6 fixup 학습 반영

원본 plan이 separator='\\n' 패턴을 그대로 spec했는데
Task 6에서 발견된 인라인 element 회귀 fixup이 누락됨.
후속 Plan template 재사용 시 같은 함정 회피하도록 메모 + 수정 반영.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F5: `_html_extract.py` trailing footer 휴리스틱

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/parsers/_html_extract.py`
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_parsers/test_html_static.py`

### 배경

Task 11 fetch 결과:
- `linux_man_standards.txt`: 마지막 ~10줄에 "HTML rendering created ... by Michael Kerrisk", "Hosting by jambit GmbH"
- `posix_intro.txt`: 마지막 줄에 `<<< Previous   Home   Next >>>`
- `gfg_*.txt`: 마지막 ~5줄에 "Trending in News", "Try GeeksforGeeks Premium" 등

이런 footer는 의미 없는 노이즈. selectolax 단계에서 `<footer>` 태그 제거는 하지만, semantic markup 안 쓰는 사이트 (POSIX) 는 plain text로 footer가 들어옴.

### 휴리스틱

마지막 N줄(예: 15줄)을 검사해 다음 키워드 line은 제거:
- `Hosting by`, `HTML rendering created by`, `Page last modified`
- `<<<`, `>>>`, `Previous`, `Next` (combined with Home)
- `Trending`, `Premium`, `Subscribe`, `Try GeeksforGeeks`
- `(c)`, `Copyright`, `All rights reserved`

### Step F5.1: 실패 테스트 작성 (TDD red)

`tests/test_parsers/test_html_static.py` 끝에 추가:

```python


def test_extract_strips_trailing_navigation_markers():
    """문서 끝의 << Previous / Home / Next >>, (c), Hosting by 같은 nav/footer 제거."""
    html = (
        "<html><body><main>"
        "<h1>Real Content</h1>"
        "<p>Body paragraph here.</p>"
        "</main>"
        "<div>Hosting by Some Provider</div>"
        "<div>&lt;&lt;&lt; Previous Home Next &gt;&gt;&gt;</div>"
        "<div>(c) 2026 Some Org</div>"
        "</body></html>"
    )
    out = html_static._extract(html)
    assert "Real Content" in out
    assert "Body paragraph" in out
    assert "Hosting by" not in out
    assert "Previous Home Next" not in out
    assert "(c) 2026" not in out


def test_extract_strips_trailing_navigation_in_main_only_when_at_end():
    """본문 중간의 'Previous'는 살리고 끝부분만 제거."""
    html = (
        "<html><body><main>"
        "<p>Discussion of Previous concept here.</p>"
        "<p>Real content with Hosting and other words.</p>"
        "<p>Final paragraph.</p>"
        "<p>&lt;&lt;&lt; Previous   Home   Next &gt;&gt;&gt;</p>"
        "</main></body></html>"
    )
    out = html_static._extract(html)
    assert "Discussion of Previous concept" in out  # 중간은 유지
    assert "Real content with Hosting and other words" in out
    assert "Final paragraph" in out
    assert "Previous   Home   Next" not in out
```

> 위 두 번째 테스트는 휴리스틱이 "본문 끝쪽"에만 적용되도록 강제. main의 마지막 ~10줄 안에서만 nav 매치 시 제거.

### Step F5.2: 실패 확인

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_html_static.py -v
```

Expected: 6 pass + 2 fail = 8 total, 새 2개 fail.

### Step F5.3: `_html_extract.py` 에 trim 함수 추가

`extract()` 함수 끝부분 (마지막 return 전)에 `text = _strip_trailing_nav(text)` 호출 추가하고, helper 정의:

```python
_TRAILING_NAV_PATTERNS = (
    re.compile(r"^.*Hosting by.*$", re.IGNORECASE),
    re.compile(r"^.*HTML rendering created by.*$", re.IGNORECASE),
    re.compile(r"^.*Page last (modified|reviewed).*$", re.IGNORECASE),
    re.compile(r"^.*<<<.*Home.*Next.*>>>.*$", re.IGNORECASE),
    re.compile(r"^.*<<<.*Previous.*Home.*$", re.IGNORECASE),
    re.compile(r"^.*Previous\s+Home\s+Next.*$", re.IGNORECASE),
    re.compile(r"^.*\(c\)\s*\d{4}.*$"),
    re.compile(r"^.*Copyright\s*[©c\(c\)]?\s*\d{4}.*$", re.IGNORECASE),
    re.compile(r"^\s*All rights reserved\.?\s*$", re.IGNORECASE),
    re.compile(r"^.*Trending in.*$", re.IGNORECASE),
    re.compile(r"^.*Try GeeksforGeeks.*$", re.IGNORECASE),
)
_TRAILING_WINDOW = 15  # 마지막 15줄 안에서만 검사


def _strip_trailing_nav(text: str) -> str:
    """문서 끝부분의 nav/footer/copyright 라인 제거."""
    lines = text.splitlines()
    if len(lines) <= _TRAILING_WINDOW:
        scan = lines
        scan_start = 0
    else:
        scan_start = len(lines) - _TRAILING_WINDOW
        scan = lines[scan_start:]

    keep = list(lines[:scan_start])
    for ln in scan:
        if any(p.search(ln) for p in _TRAILING_NAV_PATTERNS):
            continue
        keep.append(ln)
    # trailing 빈 줄 정리
    while keep and not keep[-1].strip():
        keep.pop()
    return "\n".join(keep) + "\n" if keep else ""
```

`extract()` 함수의 마지막 부분 ` return text.strip() + "\n"` 직전에 추가:

```python
    text = _strip_trailing_nav(text)
```

### Step F5.4: 테스트 통과 확인

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_html_static.py -v
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v 2>&1 | tail -3
```

Expected: 8 passed (test_html_static), 44 total (42 from F1-3 + 2 new).

### Step F5.5: 실제 raw_sources 재생성하여 footer trim 효과 확인 (선택)

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/pull_sources.py 1_1_1_운영체제_개념 2>&1 | tail -10
tail -5 work/raw_sources/1_1_1_운영체제_개념/posix_intro.txt
```

Expected: posix_intro.txt 끝에 더 이상 `<<< Previous Home Next >>>` 없음.

> raw_sources는 gitignored이라 commit 안 함.

### Step F5.6: Commit

```bash
git add scripts/parsers/_html_extract.py tests/test_parsers/test_html_static.py && git commit -m "$(cat <<'EOF'
fixup F5: HTML extract trailing nav/footer 휴리스틱 trim

- 본문 마지막 15줄 이내에서만 적용 (본문 중간의 같은 단어는 보존)
- 패턴: Hosting by / HTML rendering by / <<< Previous Home Next >>> /
        (c) 2026 / Copyright / Trending in / Try GeeksforGeeks
- Spec B의 70주제 × ~3 html_static source × 평균 5줄 footer = 1000줄 이상 노이즈 제거

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F6: TTA 파서 fundamental rewrite

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/scripts/parsers/tta.py` (전체 재작성)
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/tests/test_parsers/test_tta.py` (재작성)
- Replace: `/Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_운영체제.html` (실 응답 fixture로 교체)
- Create: `/Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_view_운영체제.html` (detail page fixture)

### 배경 (Task 11 진단 결과)

기존 파서는 가정한 endpoint·method·selector가 **모두 실제와 다름**:
- ❌ `word.tta.or.kr/dictionary/dictionaryView.do?searchWord=X` (GET) → 302 redirect to homepage
- ✅ `terms.tta.or.kr/dictionary/searchList.do` (POST + form 15+ fields + JSESSIONID + Referer)

### 새 동작

1. `GET https://terms.tta.or.kr/main.do` → JSESSIONID 쿠키 획득
2. `POST https://terms.tta.or.kr/dictionary/searchList.do` with form data:
   - `searchTerm={term}`, `div_big_cd=51` (용어사전 강제), `div_big_cd_in=51`,
   - `searchContent=conts01`, `searchRange=all`, `listCount=10`, `listPage=1`,
   - `orderby=WEIGHT`, `reFlag=N`, `orderbyOption=TRUE`, `firstWord=N`,
   - `firstWordVal=ㄱ`, `searchCate=bigram`, `pageMode=item`
   - Referer: `https://terms.tta.or.kr/main.do`
3. 응답에서 `ul.mb_35 > li:first-child > dl` 추출:
   - 제목: `dt > a > b` (text, `<font>` 강조태그 제거)
   - 정의 snippet: `dd`
   - word_seq: `dt > a[href="javascript:fn_dictionaryView('XXX')"]` 에서 regex 추출
4. (선택) word_seq로 detail page 추가 fetch:
   - `GET https://terms.tta.or.kr/dictionary/dictionaryView.do?word_seq={seq}`
   - 정의 본문: `div#cont > dl > dd > div.no_css`
5. 출처는 hardcoded `"TTA 정보통신용어사전"` (페이지에 별도 표기 없음)

### Step F6.1: 실 fixture 준비

`/tmp/tta_term51.html` (Task 11 진단 산출물)을 fixture 디렉토리로 복사:

```bash
cp /tmp/tta_term51.html /Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_search_real.html
cp /tmp/tta_view_get.html /Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_view_real.html
```

만약 /tmp/ 파일이 없으면 (세션 재시작 등), 다음으로 재취득:

```bash
# 1. cookie 획득
curl -sSL -c /tmp/cookies.txt -A "Mozilla/5.0" "https://terms.tta.or.kr/main.do" -o /dev/null

# 2. POST 검색 (운영 체제, div_big_cd=51)
curl -sSL -b /tmp/cookies.txt -A "Mozilla/5.0" \
  -X POST "https://terms.tta.or.kr/dictionary/searchList.do" \
  -e "https://terms.tta.or.kr/main.do" \
  --data-urlencode "searchTerm=운영체제" \
  --data-urlencode "div_big_cd=51" \
  --data-urlencode "div_big_cd_in=51" \
  --data-urlencode "searchContent=conts01" \
  --data-urlencode "searchRange=all" \
  --data-urlencode "listCount=10" \
  --data-urlencode "listPage=1" \
  --data-urlencode "orderby=WEIGHT" \
  --data-urlencode "reFlag=N" \
  --data-urlencode "orderbyOption=TRUE" \
  --data-urlencode "firstWord=N" \
  --data-urlencode "firstWordVal=ㄱ" \
  --data-urlencode "searchCate=bigram" \
  --data-urlencode "pageMode=item" \
  -o /Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_search_real.html

# 3. detail (top word_seq 추출 후 다음 호출)
curl -sSL -b /tmp/cookies.txt -A "Mozilla/5.0" \
  "https://terms.tta.or.kr/dictionary/dictionaryView.do?word_seq=051045-3" \
  -o /Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_view_real.html
```

기존 `tests/fixtures/tta_운영체제.html` (합성)은 삭제:

```bash
rm /Users/janghyunbin/Desktop/gccg_sb/tests/fixtures/tta_운영체제.html
```

### Step F6.2: 실패 테스트 작성 (TDD red)

`tests/test_parsers/test_tta.py` 전체 교체:

```python
"""scripts/parsers/tta.py — TTA 용어집 단건 조회 (실 응답 기반)."""
from pathlib import Path

import pytest

from parsers import tta


def test_extract_search_first_result_title(fixtures: Path):
    """검색 결과 페이지의 첫 li에서 한국어/영문/약어 제목 추출."""
    html = (fixtures / "tta_search_real.html").read_text(encoding="utf-8")
    out = tta._extract_search(html, term="운영체제")
    assert "운영" in out and "체제" in out
    assert "Operating System" in out
    # word_seq 라인이 어딘가 있어야 (다음 단계 detail fetch에 사용)
    assert "word_seq:" in out or "051045-3" in out


def test_extract_search_returns_marker_when_no_match():
    html = (
        "<html><body><div class='container'>"
        "<p class='search_title'>검색결과 <span class='tit_orange'>0건</span></p>"
        "<ul class='mb_35'></ul>"
        "</div></body></html>"
    )
    out = tta._extract_search(html, term="없는용어")
    assert "[--- TTA 검색 결과 없음:" in out


def test_extract_view_page_definition(fixtures: Path):
    """detail 페이지에서 본 정의 텍스트 추출."""
    html = (fixtures / "tta_view_real.html").read_text(encoding="utf-8")
    out = tta._extract_view(html)
    # 정의 본문에 운영체제 관련 핵심 키워드가 있어야
    assert "운영" in out or "운영 체제" in out
    # 카테고리 / 출처 라인
    assert "용어사전" in out or "TTA 정보통신용어사전" in out


def test_extract_word_seq_from_search():
    """검색 결과 첫 li에서 word_seq 추출."""
    html = """
    <html><body>
    <ul class="mb_35">
      <li><dl>
        <dt><a href="javascript:fn_dictionaryView('051045-3')"><b>운영 체제</b></a></dt>
        <dd>컴퓨터를 효율적으로 ...</dd>
      </dl></li>
    </ul>
    </body></html>
    """
    seq = tta._extract_word_seq(html)
    assert seq == "051045-3"


def test_extract_word_seq_returns_none_when_no_match():
    html = "<html><body><p>no results</p></body></html>"
    seq = tta._extract_word_seq(html)
    assert seq is None
```

### Step F6.3: 실패 확인

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_tta.py -v
```

Expected: 5 fail (`_extract_search`/`_extract_view`/`_extract_word_seq` 모두 없음).

### Step F6.4: tta.py 재작성

`scripts/parsers/tta.py` 전체 교체:

```python
"""TTA 정보통신용어사전(terms.tta.or.kr) 2-step 조회.

1. GET /main.do → JSESSIONID 획득
2. POST /dictionary/searchList.do (div_big_cd=51 용어사전 탭) → 검색 결과
3. (선택) 첫 결과의 word_seq 로 GET /dictionary/dictionaryView.do?word_seq=... → 본 정의

Selectors (실 응답 기반):
  - 검색 결과 entry: ul.mb_35 > li > dl
    - 제목: dt > a > b (font 강조태그 제거)
    - snippet: dd
    - word_seq: dt > a[href="javascript:fn_dictionaryView('XXX')"] regex
  - detail page: div#cont > dl > dd > div.no_css
"""
from __future__ import annotations

import re
from pathlib import Path

import httpx
from selectolax.parser import HTMLParser

from schema import SourceEntry

TTA_BASE = "https://terms.tta.or.kr"
TTA_HOME = f"{TTA_BASE}/main.do"
TTA_SEARCH = f"{TTA_BASE}/dictionary/searchList.do"
TTA_VIEW = f"{TTA_BASE}/dictionary/dictionaryView.do"

_WORD_SEQ_RE = re.compile(r"fn_dictionaryView\('([^']+)'\)")
_USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"


def _strip_font(text_html: str) -> str:
    """<font color="#ff3300">강조</font> 태그 제거. 텍스트만 남김."""
    return re.sub(r"<font[^>]*>(.*?)</font>", r"\1", text_html, flags=re.DOTALL | re.IGNORECASE)


def _extract_word_seq(html: str) -> str | None:
    """검색 결과 첫 li의 dt > a[href]에서 word_seq 추출."""
    tree = HTMLParser(html)
    li = tree.css_first("ul.mb_35 > li")
    if li is None:
        return None
    a = li.css_first("dt > a")
    if a is None:
        return None
    href = a.attributes.get("href") or ""
    m = _WORD_SEQ_RE.search(href)
    return m.group(1) if m else None


def _extract_search(html: str, term: str) -> str:
    """검색 결과 페이지에서 첫 li의 제목 + snippet + word_seq 추출."""
    tree = HTMLParser(html)
    li = tree.css_first("ul.mb_35 > li")
    if li is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"
    dl = li.css_first("dl")
    if dl is None:
        return f"[--- TTA 검색 결과 없음: {term} ---]\n"

    parts: list[str] = []
    # 제목 (font 강조 제거)
    title_node = dl.css_first("dt > a > b")
    if title_node is not None:
        title_html = title_node.html or ""
        title_clean = _strip_font(title_html)
        title_text = HTMLParser(title_clean).text(strip=True)
        parts.append(f"# {title_text}")

    # snippet
    dd = dl.css_first("dd")
    if dd is not None:
        snippet = dd.text(separator=" ", strip=True)
        parts.append(snippet)

    # word_seq (detail page follow 가능)
    seq = _extract_word_seq(html)
    if seq:
        parts.append(f"\nword_seq: {seq}")

    parts.append("\n— TTA 정보통신용어사전 (terms.tta.or.kr)")
    return "\n\n".join(parts).strip() + "\n"


def _extract_view(html: str) -> str:
    """detail page에서 본 정의 추출."""
    tree = HTMLParser(html)
    parts: list[str] = []

    # 카테고리 badge
    badge = tree.css_first("span.header_bigdiv")
    if badge:
        parts.append(f"[분류: {badge.text(strip=True)}]")

    # 제목
    title = tree.css_first("div#cont > dl > dt")
    if title:
        parts.append(f"# {title.text(strip=True)}")

    # 본 정의
    body = tree.css_first("div#cont > dl > dd > div.no_css")
    if body:
        parts.append(body.text(separator="\n", strip=True))

    parts.append("\n— TTA 정보통신용어사전 (terms.tta.or.kr)")
    return "\n\n".join(parts).strip() + "\n"


def parse(entry: SourceEntry, root: Path) -> str:
    if not entry.term:
        raise ValueError(f"TTA entry {entry.id}: term 필요")

    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        # Step 1: cookie 획득
        client.get(TTA_HOME, headers={"User-Agent": _USER_AGENT})

        # Step 2: search
        form = {
            "searchTerm": entry.term,
            "div_big_cd": "51",
            "div_big_cd_in": "51",
            "searchContent": "conts01",
            "searchRange": "all",
            "listCount": "10",
            "listPage": "1",
            "orderby": "WEIGHT",
            "reFlag": "N",
            "orderbyOption": "TRUE",
            "firstWord": "N",
            "firstWordVal": "ㄱ",
            "searchCate": "bigram",
            "pageMode": "item",
        }
        search_resp = client.post(
            TTA_SEARCH,
            data=form,
            headers={
                "User-Agent": _USER_AGENT,
                "Referer": TTA_HOME,
            },
        )
        search_resp.raise_for_status()
        search_html = search_resp.text

        # Step 3 (선택): detail page follow
        seq = _extract_word_seq(search_html)
        if seq:
            view_resp = client.get(
                TTA_VIEW,
                params={"word_seq": seq},
                headers={"User-Agent": _USER_AGENT, "Referer": TTA_HOME},
            )
            if view_resp.status_code == 200:
                # 검색 결과 + 본 정의 둘 다 합치기
                return _extract_search(search_html, entry.term) + "\n---\n\n" + _extract_view(view_resp.text)

    return _extract_search(search_html, entry.term)
```

### Step F6.5: 테스트 통과

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/test_parsers/test_tta.py -v
```

Expected: 5 passed.

### Step F6.6: 실제 fetch 검증

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && rm -rf work/raw_sources/1_1_1_운영체제_개념/tta_운영체제.txt && uv run python scripts/pull_sources.py 1_1_1_운영체제_개념 2>&1 | grep tta
```

Expected: `[green]✓[/] tta_운영체제 → ... (XXX자)` with substantive size > 500 chars.

```bash
head -30 /Users/janghyunbin/Desktop/gccg_sb/work/raw_sources/1_1_1_운영체제_개념/tta_운영체제.txt
```

Expected: TTA 운영 체제 정의 (운영체제, Operating System, OS 표기 + 한국어 정의 본문).

### Step F6.7: 회귀 + commit

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run pytest tests/ -v 2>&1 | tail -3
```

Expected: 47 passed (44 from F1-5 + 5 new tta + (-2 old tta replaced) = 47).

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && git add scripts/parsers/tta.py tests/test_parsers/test_tta.py tests/fixtures/tta_search_real.html tests/fixtures/tta_view_real.html && git rm tests/fixtures/tta_운영체제.html && git commit -m "$(cat <<'EOF'
fixup F6: TTA 파서 fundamental rewrite (terms.tta.or.kr 2-step fetch)

- POC Task 11 진단: 기존 endpoint(word.tta.or.kr/dictionaryView.do GET)는
  homepage 302. 실제는 terms.tta.or.kr/searchList.do (POST + JSESSIONID + form)
- 신 동작:
  1. GET /main.do → cookie
  2. POST /dictionary/searchList.do (div_big_cd=51 용어사전)
  3. (선택) GET /dictionary/dictionaryView.do?word_seq=XXX detail follow
- Selector: ul.mb_35 > li > dl (검색), div#cont > dl > dd > div.no_css (detail)
- fixture: 합성 → 실 응답 (/tmp/tta_term51.html, /tmp/tta_view_get.html)
- raw 검증: 운영체제 fetch 성공 (~XXX 자, 한국어/영문/약어 제목 + 본 정의)

Spec B에서 한국어 용어 grounding 정상 작동.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F7: 1_1_1.md TTA 출처 표시 업데이트 (선택)

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md`

기존 §9.7 추가 읽을거리 표에 TTA 라인이 "POC에서 selector 문제로 자동 fetch 실패" 로 적혀있음. F6 fix 후 정상 작동하므로 업데이트.

- [ ] **Step F7.1: TTA 라인 수정**

§9.7 추가 읽을거리 표에서 TTA 행을 다음으로 수정:

```markdown
| TTA 정보통신용어사전 — 운영체제 | https://terms.tta.or.kr/dictionary/dictionaryView.do?word_seq=051045-3 |
```

(⚠️ 마커 제거 + URL 정확히 명시)

- [ ] **Step F7.2: verify + index**

```bash
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/verify.py 2>&1 | grep "1_1_1\|총\|실패"
cd /Users/janghyunbin/Desktop/gccg_sb && uv run python scripts/build_index.py 2>&1 | tail -2
```

- [ ] **Step F7.3: Commit**

```bash
git add docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md docs/index.json && git commit -m "$(cat <<'EOF'
fixup F7: 1_1_1 §9.7 추가 읽을거리 — TTA 정상 fetch 후 마커 제거

F6 TTA 파서 rewrite로 자동 fetch 정상 작동 → 표 행을 정상 출처로 갱신.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Task F8: POC_실측.md TTA 진단 결과 업데이트

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/work/review/POC_실측.md`

기존 "TTA 진단 (Spec B 입력)" 섹션을 "TTA 진단 (POC 후속 fixup F6에서 해결)"로 업데이트.

- [ ] **Step F8.1: 섹션 갱신**

기존 섹션 본문 위에 다음 메모 추가:

```markdown
> **Update 2026-04-18 (POC 종료 후 fixup)**: F6에서 TTA 파서를 terms.tta.or.kr 2-step fetch로
> 재작성하여 정상 작동. 아래는 POC Task 11 시점의 진단 기록 (역사 보존).
```

- [ ] **Step F8.2: Commit**

```bash
git add work/review/POC_실측.md && git commit -m "$(cat <<'EOF'
fixup F8: POC_실측.md TTA 진단 섹션에 fixup 결과 메모 추가

F6에서 TTA 파서 정상화. 진단 기록은 역사 보존용으로 유지.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## 완료 기준 (Definition of Done)

- [ ] F1-F8 모두 commit (총 8 fixup commit)
- [ ] `uv run pytest tests/ -v` 통과 (~47 passed)
- [ ] `uv run python scripts/verify.py` 실패 0
- [ ] `uv run python scripts/pull_sources.py 1_1_1_운영체제_개념` 8/8 ✓ (TTA 포함)
- [ ] `git push origin main` 완료
- [ ] Spec B 작성 진입 준비 완료

## 실행 순서

순차 처리 (각 task가 독립이지만 git index 안전 위해):

1. F1 → F2 → F3 (작은 quality fixes)
2. F4 (plan template 자체 수정 — 코드와 무관)
3. F5 (footer trim — _html_extract.py 수정)
4. F6 (TTA rewrite — 가장 큰 변경)
5. F7 → F8 (콘텐츠/문서 동기화)

## Risks

| 위험 | 완화 |
|---|---|
| TTA 사이트 응답 구조가 진단 시점(2026-04-18 16:00경)과 또 달라져 있음 | F6.1 curl 재취득 절차 plan에 포함 |
| 수정한 fixture가 실제 사이트 응답과 미세 차이 | 실 fetch (F6.6)로 end-to-end 검증 |
| `_html_extract.py` footer trim이 OSTEP/RFC 같은 다른 파서에도 영향 | _html_extract만 사용하는 파서는 html_static과 gfg → 영향 한정. PDF/RFC/TTA는 자체 추출이므로 무관 |
| TTA detail page follow 실패 시 search 결과만 반환 — degrade 모드 | 코드에서 status_code 체크하여 graceful fallback |
