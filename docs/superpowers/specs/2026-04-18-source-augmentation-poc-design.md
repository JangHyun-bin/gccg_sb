# 정처산기 필기 L3 심화 — 소스 카탈로그·파서 POC 설계

**작성일**: 2026-04-18
**작성자**: 사용자 + Claude (Opus 4.7, 1M context) 브레인스토밍
**상위 야망**: 정처산기 필기 70 세세항목 전수를 외부 권위 자료로 L3 밀도까지 확장. 예상 총 기간 10~12개월. 본 스펙은 그중 **POC(인프라 + 첫 1개 세세항목)**만 커버한다. Bulk 69개는 POC 종료 후 별도 Spec B에서 계획.

---

## 1. Context

### 1.1 기존 상태
- repo `/Users/janghyunbin/Desktop/gccg_sb`, branch `main`
- Phase A~E 완료. 70개 세세항목 .md 파일이 `docs/정처산기/필기/{01,02,03}/`에 존재. 평균 6~11KB.
- 파이프라인: `extract → normalize → render → build_index → verify` (모두 파이썬, LLM 미사용)
- `verify.py`에 파일당 80KB 하드캡 존재 (`MAX_SIZE = 80 * 1024`).
- `ref/` 디렉토리에 교재 PDF 13종 존재(컴파일러·컴퓨터네트워크 등).

### 1.2 해결하려는 불만
리뷰·보강(Phase B~E)을 거쳤지만 사용자는 여전히 다음 세 가지를 느낌:
- **A (이론 피상)**: 원리·유도·매커니즘이 얕다
- **D (시각화 부족)**: 머릿속 그림이 안 그려진다
- **E (외부 대조 부재, 우선순위 1위)**: 내 노트가 맞는지 권위 있는 원전과 대조할 축이 없어 불안

### 1.3 핵심 설계 결정 (브레인스토밍 결과 — 전부 확정)
| 결정 | 값 |
|---|---|
| 주 목표 | **E (외부 권위 자료 대조·보강)** |
| 심화 깊이 표준 | **L3 — 주제당 5~8 소스 / 교재 PDF 해당 단원 번역 통합 / 신규 Mermaid 5개+ / 심화 박스 3~4 / 연습문제 3~5 / 역사 맥락 / 실무 함정 / 면접급 질문 / 추가 읽을거리** |
| 다이어그램 | **Mermaid** (TikZ·D2 기각). 사용자 선호는 "존나 많이" — 한 주제 최소 5개+ |
| 소스 Tier | **Tier 1 `ref/` 교재 + Tier 2 RFC·W3C·POSIX + Tier 3 공식 docs(PostgreSQL·Oracle·Linux man·OWASP·KISA·TTA) + Tier 4 GfG** (Wikipedia 기각) |
| 임베드 전략 | **β 인라인** (사이드카 X). 한 파일 = 한 주제 완결 |
| 80KB 하드캡 | **폐기**. 필요 시 soft warn만 (>500KB 등) |
| 파서 종류 | **5종** — PDF / RFC text / 정적 HTML / TTA / GfG |
| 외부 LLM API | **전면 금지**. 번역·요약·Mermaid 작성은 전부 Claude Code 세션 안에서 수동·서브에이전트 기반 |
| 진행 순서 | **Linear depth-first through all 70** — 한 주제 완성→다음. 70개 전수 thorough |
| 카탈로그 부트스트랩 | **C 하이브리드** — 1개 POC를 Claude 수기 초안 + 사용자 검증 → 바 확정 → 69개 Claude 일괄 생성 → 사용자 차분 검토 |

---

## 2. Goals / Non-Goals

### 2.1 Goals (이 스펙 A의 범위)
- G1. `verify.py`에서 80KB 하드캡 제거, soft warn 메커니즘 도입
- G2. `work/sources_catalog.yaml` 스키마 정의 (세세항목 ↔ 소스 매핑)
- G3. 파서 5종 구현, 각각 `scripts/parsers/` 하위에 위치. 입력 = catalog entry, 출력 = `work/raw_sources/<세세항목>/<source_id>.txt`
- G4. POC 대상 1개 세세항목(`1_1_1_운영체제_개념`)에 대해 end-to-end로 돌려 L3 수준 완성본 1건 생산
- G5. POC 결과에서 실측치(KB 증가량·작업 시간·번역 분량·Mermaid 개수·세션 턴 수) 기록. Spec B 작성 근거 축적.

### 2.2 Non-Goals (Spec B 또는 그 이후로 미룸)
- N1. 69개 세세항목 bulk 생산
- N2. 카탈로그 자동 생성 (69개 일괄)
- N3. 진척 자동 추적 대시보드
- N4. Wikipedia·JS-heavy site 대응 (Playwright 도입)
- N5. 번역 품질 검증 파이프라인 (신뢰 경계는 소스에서 끊기로 합의)
- N6. 논문·학회 자료 통합

---

## 3. Architecture

### 3.1 데이터 흐름

```mermaid
flowchart TD
  subgraph user["사용자 세션 (Claude Code)"]
    U1[주제 선언<br/>'1_1_1 가자']
    U2[catalog 엔트리 확인/편집]
    U6[.md 편집·번역·Mermaid 작성]
    U7[verify + commit]
  end

  subgraph det["Deterministic scripts (파이썬, API X)"]
    P1[pull_sources.py 실행]
    P2[파서 5종 dispatch]
    P3[raw 텍스트 dump]
  end

  subgraph data["데이터"]
    CAT["work/sources_catalog.yaml"]
    REF["ref/*.pdf"]
    WEB[("원격 소스<br/>RFC / docs / GfG / TTA")]
    RAW["work/raw_sources/1_1_1/*.txt"]
    MD["docs/정처산기/필기/01/1_1_1_*.md"]
  end

  U1 --> U2 --> P1
  CAT --> P1 --> P2
  P2 --> REF
  P2 --> WEB
  P2 --> P3 --> RAW
  RAW --> U6
  REF --> U6
  U6 --> MD --> U7
```

### 3.2 컴포넌트

| 컴포넌트 | 언어 | 위치 | 역할 |
|---|---|---|---|
| `verify.py` 패치 | Python | `scripts/verify.py` | `MAX_SIZE` 제거, `WARN_SIZE = 500*1024` soft warn 추가 |
| `sources_catalog.yaml` | YAML | `work/sources_catalog.yaml` | 세세항목 ↔ 소스 매핑. POC 시점엔 1_1_1만 포함 |
| `schema.py` | Python | `scripts/schema.py` | Pydantic 모델로 catalog 스키마 검증 |
| `pull_sources.py` | Python | `scripts/pull_sources.py` | catalog 주어지면 해당 주제의 소스 전부 pull |
| `parsers/pdf.py` | Python | `scripts/parsers/pdf.py` | PDF 특정 페이지 범위 텍스트 추출 (pdfplumber) |
| `parsers/rfc.py` | Python | `scripts/parsers/rfc.py` | RFC plaintext 다운로드 + 섹션 범위 추출 |
| `parsers/html_static.py` | Python | `scripts/parsers/html_static.py` | httpx + selectolax, main content 추출 (Readability 유사) |
| `parsers/tta.py` | Python | `scripts/parsers/tta.py` | TTA 용어집 단건 조회 |
| `parsers/gfg.py` | Python | `scripts/parsers/gfg.py` | GfG 특화 스크레이퍼 (광고·네비 제거) |
| raw 덤프 | filesystem | `work/raw_sources/<세세항목>/<source_id>.txt` | 원문 Unicode 텍스트 + 1줄 헤더(메타) |

### 3.3 외부 의존 추가
- `selectolax` (fast HTML parsing) — **신규**
- `httpx` (HTTP client) — **신규**
- `pyyaml` (기존)
- `pdfplumber` / `pymupdf` (기존)
- Pydantic (기존인지 확인 필요. 없으면 **신규**)
- **추가 없음** — Playwright·NLP·번역 API 일체 불요

---

## 4. 카탈로그 스키마

`work/sources_catalog.yaml`:

```yaml
# 루트는 세세항목 slug → 소스 목록
"1_1_1_운영체제_개념":
  meta:
    depth_tier: L3
    primary_focus: "OS 정의·역할·발달사·커널 구조"
  sources:
    - id: tanenbaum_mos_ch1
      type: pdf                              # 파서 선택 키
      ref: ref/Modern_Operating_Systems.pdf  # Tier 1 — 로컬 PDF
      pages: "1-50"
      sections_hint:                         # 추출 시 우선 섹션 표시 (선택)
        - "1.1 What is an Operating System?"
        - "1.2 History of Operating Systems"
    - id: ostep_intro
      type: pdf
      url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf  # Tier 2 — CC허용 PDF
      pages: "1-14"
    - id: linux_man_intro
      type: html_static
      url: https://man7.org/linux/man-pages/man7/standards.7.html
    - id: tta_운영체제
      type: tta
      term: "운영체제"
    - id: gfg_os_intro
      type: gfg
      url: https://www.geeksforgeeks.org/introduction-of-operating-system-set-1/
```

Pydantic 모델로 검증.

### 4.1 pull_sources 동작
```
python scripts/pull_sources.py 1_1_1
→ catalog 로드 → 1_1_1 엔트리 읽기
→ 각 source 에 맞는 parser dispatch
→ work/raw_sources/1_1_1/<source_id>.txt 기록
  첫 줄에 메타(`# <id> | <type> | <url_or_ref> | <fetched_at>`)
→ 실패·미구현 소스는 해당 파일에 `<ERROR: ...>` 헤더로 기록하고 계속 진행
```

### 4.2 파서 계약
```python
def parse(entry: SourceEntry) -> str:
    """
    주어진 catalog entry를 파싱해 plain UTF-8 텍스트 반환.
    실패 시 예외 raise. caller가 잡아서 err 파일에 기록.
    """
```

각 파서는 독립 파일·독립 테스트.

---

## 5. POC 대상 — `1_1_1_운영체제_개념`

### 5.1 선정 이유
- 1번 과목 1번 대영역 1번 중영역 1번 세세항목. 시작점으로 자연스러움
- OS는 외부 소스(Tanenbaum·OSTEP·GfG·TTA)가 풍부해 L3 목표 달성 가능성 높음
- Mermaid 기회 풍부 — 커널 구조·시스템 콜 흐름·부팅 시퀀스·프로세스 상태
- 번역 양이 한 세션 안에 처리 가능한 규모

### 5.2 기대 산출물
- `docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md` — 기존 ~10KB → **L3 완성본 ~100~150KB**
- 요구 조건:
  - 5~8 소스 인용
  - Tanenbaum/OSTEP 해당 단원 핵심 번역 블록 2~4개
  - 신규 Mermaid 최소 5개 (커널 모드 전환 / 프로세스 상태 / 시스템 호출 dispatch / 부팅 흐름 / 타입 분류)
  - 심화 박스 3~4 (Monolithic vs Microkernel 논쟁·Unix 계보·실시간 OS 분류 등)
  - 연습문제 3~5 (출제 패턴 + 근거 페이지 번호 부착)
  - 역사 맥락 / 실무 함정 / 면접급 질문 / 추가 읽을거리 블록
- `work/raw_sources/1_1_1/` 에 원문 덤프 전부 보존

### 5.3 실측 수집 항목
- 최종 파일 크기
- raw 덤프 크기 합계
- Claude Code 세션 turn 수 (대략)
- Mermaid 블록 수
- 번역 한국어 분량(자 수)
- 사용자 검토 시간(선택)
→ Spec B 작성의 근거로 `work/review/POC_실측.md`에 기록

---

## 6. 단계 (POC 본체)

```mermaid
flowchart LR
  S0[0. verify.py<br/>80KB 캡 제거] --> S1[1. schema 정의<br/>+ yaml 뼈대]
  S1 --> S2[2. 파서 5종 구현]
  S2 --> S3[3. pull_sources.py]
  S3 --> S4[4. 1_1_1 카탈로그<br/>수기 작성]
  S4 --> S5[5. raw 덤프 생성·검수]
  S5 --> S6[6. 1_1_1.md<br/>L3 편집]
  S6 --> S7[7. verify + 실측 기록]
  S7 --> S8[8. commit + 스펙 B 작성 준비]
```

각 단계별 상세는 Plan 문서(별도)에서 쓴다. 본 스펙은 What/Why, Plan은 How/When.

---

## 7. Risks & Mitigations

| 위험 | 영향 | 완화 |
|---|---|---|
| Tanenbaum PDF를 `ref/`에 아직 없음 | 차단 | POC 전 사용자가 PDF 준비. 없을 시 OSTEP만으로 대체 진행 (OSTEP는 무료·허용 라이선스) |
| GfG 스크레이프 차단/rate-limit | 지연 | User-Agent 설정·요청 간 sleep 1~2초·실패 시 재시도 3회. 실패해도 다른 소스로 계속 |
| HTML main content 추출 정확도 낮음 | 번역 품질 하락 | 발견 시 해당 파서에 site-specific rule 추가 (PostgreSQL·GfG는 구조가 안정적이라 규칙 기반 가능) |
| L3 1개 생산이 1주가 아니라 3주 걸림 | 시간 압박 | POC는 명시적으로 **시간 무관 완성 우선**. 결과가 3주면 Spec B에서 L3→L2로 기준 재조정 트리거 |
| 80KB 캡 제거 후 모바일 뷰어에서 스크롤 지옥 | UX 저하 | `build_index.py`에서 생성되는 `README.md`에 TOC 강화. 각 세세항목 본문에 `## 목차` 블록 의무화 |
| `verify.py` 다른 규칙도 흔들릴 가능성 | 회귀 | 패치는 `MAX_SIZE` 줄만 건드리고 나머지 규칙(Frontmatter·Mermaid·depth) 유지 |

---

## 8. Open Questions (사용자 확인 요청)

1. **Tanenbaum·Silberschatz·OSTEP PDF 구비 상태?** — `ref/`에 넣을 수 있는지.
2. **TTA 조회 방식** — 웹 스크레이프만 허용? API 키 있으면 사용?
3. **GfG 요청 속도** — 1건/2초가 충분한지, 혹은 하루 분할 필요한지.
4. **POC 1_1_1 카탈로그 수기 작성 시 사용자 참여도** — Claude가 완전 초안 후 사용자 훑기? 또는 사용자가 직접 URL/페이지 지정?

---

## 9. Spec B 연결

POC 완료 시:
- `work/review/POC_실측.md` 실측
- 본 스펙 "8. Open Questions" 해소
- 69개 bulk 작업을 위한 **Spec B** 작성 (이 스펙의 후속으로 별도 커밋)
- Spec B는 대략: 카탈로그 일괄 생성·검토 프로세스 / per-topic 작업 템플릿 / 진척 추적 / 월별 마일스톤 / 번아웃 방지 장치

---

## 10. Definition of Done (본 스펙 A)

이 스펙의 구현 완료 기준:
- [ ] `verify.py`에서 80KB 하드캡 제거, soft warn 동작 확인
- [ ] `sources_catalog.yaml` 스키마 정의 + 검증 통과
- [ ] 파서 5종 각각 최소 1개 소스로 성공적 raw 덤프 생성
- [ ] `work/raw_sources/1_1_1/` 에 5~8개 덤프 파일 존재
- [ ] `1_1_1_운영체제_개념.md` L3 완성본 (위 5.2 조건 만족)
- [ ] `make verify` 통과
- [ ] `work/review/POC_실측.md` 작성
- [ ] git commit 단일 PR 혹은 연속 커밋
