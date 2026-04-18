# Spec B — 정처산기 필기 70주제 L3 bulk 보강 설계

**작성일**: 2026-04-18
**작성자**: 사용자 + Claude (Opus 4.7, 1M context) 브레인스토밍
**선행 스펙**: `2026-04-18-source-augmentation-poc-design.md` + POC 실측 (`work/review/POC_실측.md`)
**상위 야망**: 정처산기 필기 70 세세항목 전수를 외부 권위자료로 L3 깊이 보강. POC에서 검증된 인프라 + 1주제 결과 (1_1_1_운영체제_개념 = 103KB / 11 Mermaid / 12 연습문제) 를 나머지 69주제에 적용.

---

## 1. Context

### 1.1 POC 종료 시점 상태 (commit `5ec5e09`)

- **인프라**: 5종 파서 (pdf/rfc/html_static/tta/gfg) + `_html_extract` 공통 헬퍼 (footer trim 포함) + `pull_sources.py` 오케스트레이터 + Pydantic 카탈로그 스키마
- **검증된 카탈로그**: `1_1_1_운영체제_개념` 8 sources, raw_sources 98KB, end-to-end 8/8 ✓
- **검증된 콘텐츠**: 1주제 ~54KB → 103KB (POC §9 부록 추가)
- **테스트**: 47 passing, verify 실패 0
- **TTA 정상화** (fixup F6): terms.tta.or.kr 2-step fetch
- **품질 gate**: `WARN_SIZE = 500KB`, frontmatter 필수 키, Mermaid 강제, ASCII 박스 금지

### 1.2 해결하려는 문제

POC 1주제 완성 → 69주제 분량 확장. 단순 반복이 아닌 이유:
- 카탈로그 70개 작성 비용 (POC 1개 5분 × 70 = 6h)
- 70개 카탈로그가 source 중복 (예: OSTEP가 OS 4주제에 모두 등장)
- 도메인별 (OS / 네트워크 / SE+Test / DB) 구조 차이로 단일 §9 템플릿 강제 시 부자연
- subagent quality drift (POC는 1주제 단발 — 70주제 연속에서 패턴 약화 가능)
- 사용자 review 부담 (매 주제 review = 70번)

### 1.3 핵심 설계 결정 (브레인스토밍 결과)

| 결정 | 값 | 근거 |
|---|---|---|
| 깊이 | **전 70주제 L3** (POC 동일 스펙) | 사용자 야심: "야심적으로" |
| 작업 순서 | **균형 인터리브** (과목 1·2·3 cycle) | 모의고사용 자료 빨리 확보, 도메인 source library 점진적 검증 |
| 카탈로그 아키텍처 | **Library + Topic mapping 분리** | 70주제 × 평균 4 공유 source = 280곳 중복 → 1곳으로 |
| 부트스트랩 | **Phase 0 일괄 (5h)** — library 30 sources + 70 catalog draft + 4 도메인 템플릿 + 사용자 일괄 review | 정처산기 출제기준이 closed-form (70 fixed) → 한 번에 전체 매핑 가능 |
| 실행 모드 | **최대한 연속 자동** (Claude가 작업, 사용자는 review) | 시간 cadence 무의미 — Claude가 작업 |
| 사용자 체크인 | **매 batch ~10주제 (7 batch)** + 자동 push | 잡일 줄임. drift는 sample review로 잡음 |
| 템플릿 | **도메인별 4종** (System / Network / Development / Database) | 정처산기 출제기준의 자연 도메인 분할. Security는 Development 변형 |
| TTA 사용 | **모든 한국어 grounding 필요한 주제에 적용** | F6 fixup으로 정상 작동 (1378자 substantive content) |

---

## 2. Goals / Non-Goals

### 2.1 Goals (이 스펙의 범위)

- G1. **Source library** (`work/sources_library.yaml`) ~30 sources, 4 Tier 분포 (T1 OSTEP+POSIX local / T2 RFC + 표준 + Linux man / T3 vendor docs / T4 GfG + TTA)
- G2. **Topic catalog** (`work/sources_catalog.yaml` 재구성) 70주제 × library 참조 mapping
- G3. **4 도메인 템플릿** + 4 subagent prompt template — `scripts/prompts/l3_<domain>.md`
- G4. **Phase 0 완료**: library + 70 catalog + 4 template draft + 사용자 일괄 승인
- G5. **Per-batch 자동 실행 7회** = 70주제 L3 완성본 git push
- G6. **품질 invariants** 모든 70주제에서 충족: 분량 80-150KB, Mermaid ≥5, source ≥5, 연습문제 +3-5

### 2.2 Non-Goals (다음 스펙 또는 후속 작업)

- N1. **독학사 컴공 12 과목** 보강 (Spec C)
- N2. **정처산기 실기** 보강 (Spec D — 출제 형태가 다름)
- N3. **모바일 viewer UX 개선**
- N4. **자동 테스트 (시각/렌더 회귀)**
- N5. **CI/CD 파이프라인 자동화** (수동 Make 명령으로 충분)
- N6. **외부 LLM API 통합** — 스펙 A 결정 그대로 유지 (Claude Code 안 수동만)
- N7. **다국어 UI**

---

## 3. Architecture

### 3.1 전체 흐름

```mermaid
flowchart TD
  subgraph p0["Phase 0 — 일괄 부트스트랩 (~5h, 1 commit batch)"]
    L1[work/sources_library.yaml<br>30 sources, 4 Tier]
    L2[work/sources_catalog.yaml 재구성<br>70 topic × library refs]
    L3[scripts/prompts/l3_*.md<br>4 도메인 prompt]
    L4[사용자 일괄 review<br>승인 게이트]
    L1 --> L2 --> L3 --> L4
  end

  subgraph batch["Per-batch loop × 7 (~10h/batch)"]
    direction TB
    B1[batch 시작: 10주제 인터리브 선택<br>예: 1_1_2, 2_1_1, 3_1_1, 1_1_3, 2_1_2, ...]
    B2[Per-topic 병렬 dispatch<br>subagent: pull_sources → L3 편집 → verify → commit]
    B3[batch 종료<br>git push origin main<br>사용자 sample review 1-2개]
    B1 --> B2 --> B3
    B3 -.->|next| B1
  end

  p0 --> batch --> done[70주제 완성<br>~7MB 추가 콘텐츠]
```

### 3.2 컴포넌트

| 컴포넌트 | 위치 | 역할 |
|---|---|---|
| Source library | `work/sources_library.yaml` | 30 sources의 단일 정의 (id → type/url/metadata) |
| Topic catalog | `work/sources_catalog.yaml` (재구성) | 70 topic × library ref + 주제 특화 메타 (page range 등) |
| Schema (확장) | `scripts/schema.py` | `SourceLibrary` 모델 + Catalog 의 `use:` ref 검증 |
| Domain prompt | `scripts/prompts/l3_system.md`<br>`l3_network.md`<br>`l3_development.md`<br>`l3_database.md` | subagent에 줄 4종 L3 prompt template |
| Topic dispatcher | `scripts/dispatch_l3.py` (신규) | topic slug → 도메인 식별 → 적절한 prompt + subagent 호출 wrapping. 또는 controller가 직접 dispatch |
| Tracking | `work/review/SPEC_B_progress.md` | 70주제 status: pending / in_progress / completed / blocked |

### 3.3 외부 의존 추가

POC에서 사용한 deps 그대로 유지 (pydantic, httpx, selectolax, pdfplumber). **신규 0개**.

---

## 4. Source Library 설계

### 4.1 4 Tier 구성 (~30 sources)

```yaml
# work/sources_library.yaml (실제 생성될 구조 예시)

# === Tier 1: 로컬 PDF (저작권 명확, 빠른 fetch) ===
ostep_intro:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
  pages: "1-14"
  default_for_topics: ["1_1_1"]

ostep_processes:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf
  pages: "1-12"

ostep_memory:
  type: pdf
  url: https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf
  pages: "1-15"

# === Tier 2: 표준 / RFC / POSIX ===
posix_intro:
  type: html_static
  url: https://pubs.opengroup.org/onlinepubs/9699919799/functions/V2_chap01.html

rfc_791_ipv4: { type: rfc, url: https://www.rfc-editor.org/rfc/rfc791.txt }
rfc_793_tcp: { type: rfc, url: https://www.rfc-editor.org/rfc/rfc793.txt }
rfc_768_udp: { type: rfc, url: https://www.rfc-editor.org/rfc/rfc768.txt }
rfc_7230_http: { type: rfc, url: https://www.rfc-editor.org/rfc/rfc7230.txt }
rfc_8200_ipv6: { type: rfc, url: https://www.rfc-editor.org/rfc/rfc8200.txt }

linux_man_standards: { type: html_static, url: https://man7.org/linux/man-pages/man7/standards.7.html }
linux_man_credentials: { type: html_static, url: https://man7.org/linux/man-pages/man7/credentials.7.html }
linux_man_capabilities: { type: html_static, url: https://man7.org/linux/man-pages/man7/capabilities.7.html }

# === Tier 3: 공식 vendor docs ===
postgres_indexes: { type: html_static, url: https://www.postgresql.org/docs/current/indexes-types.html }
postgres_explain: { type: html_static, url: https://www.postgresql.org/docs/current/using-explain.html }
postgres_plpgsql: { type: html_static, url: https://www.postgresql.org/docs/current/plpgsql.html }
oracle_sql_ref: { type: html_static, url: https://docs.oracle.com/en/database/oracle/oracle-database/21/sqlrf/index.html }

owasp_top10: { type: html_static, url: https://owasp.org/Top10/ }
kisa_secure_coding: { type: html_static, url: https://www.kisa.or.kr/2060205 }

git_book: { type: html_static, url: https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control }
maven_pom: { type: html_static, url: https://maven.apache.org/pom.html }
docker_overview: { type: html_static, url: https://docs.docker.com/get-started/overview/ }

mdn_html: { type: html_static, url: https://developer.mozilla.org/en-US/docs/Web/HTML }
mdn_css: { type: html_static, url: https://developer.mozilla.org/en-US/docs/Web/CSS }
mdn_js: { type: html_static, url: https://developer.mozilla.org/en-US/docs/Web/JavaScript }

refactoring_guru_patterns: { type: html_static, url: https://refactoring.guru/design-patterns }

# === Tier 4: 교육 보조 ===
gfg_os_intro: { type: gfg, url: https://www.geeksforgeeks.org/introduction-of-operating-system-set-1/ }
gfg_kernel: { type: gfg, url: https://www.geeksforgeeks.org/kernel-in-operating-system/ }
gfg_db_intro: { type: gfg, url: https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/ }
# ... (도메인별 5-10개 추가)

# === TTA — term parameter라 query는 catalog에서 ===
tta_template:
  type: tta
  # term은 catalog 안에서 주제마다 지정
```

### 4.2 Catalog 재구성

```yaml
# work/sources_catalog.yaml (POC 평면 → library 참조형)

1_1_1_운영체제_개념:
  meta:
    depth_tier: L3
    domain: system
    primary_focus: "OS 정의·역할·발달사·커널 구조"
  use:
    - ostep_intro          # library ref
    - ostep_processes
    - linux_man_standards
    - linux_man_credentials
    - posix_intro
    - gfg_os_intro
    - gfg_kernel
    - { ref: tta_template, term: 운영체제 }   # inline term override

1_1_2_운영체제_종류_및_특징:
  meta:
    depth_tier: L3
    domain: system
    primary_focus: "RTOS·일괄/시분할/분산/모바일/임베디드 분류"
  use:
    - ostep_intro
    - { ref: gfg_os_intro, sections_hint: ["Types of Operating System"] }   # narrowed
    - { ref: tta_template, term: 실시간운영체제 }

# ... 나머지 68 주제 동일 패턴
```

스키마 변경 (Pydantic):

```python
class CatalogSourceRef(BaseModel):
    """Library ref + 주제별 override (page range, term, sections_hint)."""
    ref: str
    pages: str | None = None
    term: str | None = None
    sections_hint: list[str] | None = None

# Catalog source 는 두 가지 형태 허용:
#   - "ostep_intro" (string)              → library ref 그대로
#   - {ref: "tta_template", term: "X"}    → ref + override
```

### 4.3 Library 작성 비용 추정

- 30 sources × 평균 5분 (URL 확인 + 페이지 범위 결정) = 2.5h
- 4 Tier 분포 검토 + 누락 도메인 확인 = 30분
- 합계: **3h**

---

## 5. 4 도메인 템플릿

### 5.1 도메인 → 주제 매핑

| 도메인 | 해당 주제 | 주제 수 | 핵심 source |
|---|---|---:|---|
| **System** | 1_1_* (OS 4) | 4 | OSTEP, Linux man, POSIX, GfG OS, TTA |
| **Network** | 1_2_* (네트워크 5) | 5 | RFC, Linux man, Cisco docs (외부), GfG, TTA |
| **Development** | 1_3_*, 2_*, 3_3_* (개발환경/언어/SE/모듈/UI/API/보안/프로시저) | 40 | Java/Python docs, OWASP, Maven, Refactoring guru, MDN, Spring, GfG, TTA |
| **Database** | 3_1_*, 3_2_*, 3_4_* (DB 이론·SQL·인덱스·성능) | 21 | postgres/oracle/MySQL docs, ANSI SQL, Use the Index Luke, GfG DB, TTA |
| **합계** | | 70 | |

> Security는 Development 도메인 안에서 OWASP/KISA source가 우세한 변형 (2_4_1).

### 5.2 도메인별 §9 부록 구조

#### System Template (1_1_*)

```markdown
## 9. 부록: 외부 권위자료 통합 (L3 보강)
### 9.1 OSTEP/Linux man 핵심 발췌 번역 (4 blocks)
### 9.2 POSIX·표준화 단원
### 9.3 커널·시스템콜·자격 비교 표
### 9.4 신규 Mermaid 5: 부팅 흐름·시스템콜 dispatch·OS 분류·UNIX 계보·프로세스 자격
### 9.5 심화 박스 3-4: Monolithic vs Micro·POSIX 진화·RTOS·Container vs VM
### 9.6 추가 연습문제 3-5 (출처 명시)
### 9.7 추가 읽을거리 표
```

#### Network Template (1_2_*)

```markdown
## 9. 부록: 외부 권위자료 통합 (L3 보강)
### 9.1 RFC 핵심 발췌 번역 (RFC 791/793/2616 등 2-4 blocks)
### 9.2 IETF·ISO·IEEE 표준화 단원
### 9.3 프로토콜·계층·헤더 구조 비교 표
### 9.4 신규 Mermaid 5: OSI 계층 dispatch·TCP 3-way handshake·서브넷팅·NAT 변환·라우팅 트리
### 9.5 심화 박스 3-4: TCP vs UDP 선택 기준·CIDR 진화·NAT 유형·MTU/MSS·SDN/NFV
### 9.6 추가 연습문제 3-5 (서브넷 계산·헤더 분석)
### 9.7 추가 읽을거리 표
```

#### Development Template (1_3_*, 2_*, 3_3_*)

```markdown
## 9. 부록: 외부 권위자료 통합 (L3 보강)
### 9.1 공식 spec/docs 핵심 발췌 번역 (JLS/PEP/MDN/OWASP 등 2-4 blocks)
### 9.2 표준·관용·Best Practice 단원 (예: SOLID, Clean Code, REST 6 제약)
### 9.3 도구·언어·패턴 비교 표 (예: Maven vs Gradle, JUnit vs TestNG, REST vs gRPC)
### 9.4 신규 Mermaid 5: 도구 사용 흐름·아키텍처 패턴·OOP 관계·CI/CD 파이프라인·OWASP Top 10 매핑
### 9.5 심화 박스 3-4: 도구 선택 가이드·언어 진화 (Java 8→17 등)·SOLID 적용 사례·Pessimistic vs Optimistic
### 9.6 추가 연습문제 3-5 (코드 검토·도구 출력 분석)
### 9.7 추가 읽을거리 표
```

#### Database Template (3_1_*, 3_2_*, 3_4_*)

```markdown
## 9. 부록: 외부 권위자료 통합 (L3 보강)
### 9.1 PostgreSQL/Oracle/ANSI SQL 핵심 발췌 번역 (2-4 blocks)
### 9.2 ANSI/ISO SQL 표준 단원 (SQL-92/99/2003/2016)
### 9.3 정규화·인덱스·트랜잭션 비교 표 (Postgres vs Oracle vs MySQL 차이)
### 9.4 신규 Mermaid 5: ER → 릴레이션 변환·정규화 단계·B-Tree 인덱스 구조·트랜잭션 ACID·EXPLAIN 흐름
### 9.5 심화 박스 3-4: NewSQL vs NoSQL·MVCC·분산 트랜잭션 (2PC vs SAGA)·통계·옵티마이저
### 9.6 추가 연습문제 3-5 (SQL 작성·EXPLAIN 분석)
### 9.7 추가 읽을거리 표
```

### 5.3 4 도메인 prompt 파일

`scripts/prompts/l3_<domain>.md` 4개 작성. 각 파일 구조:

```markdown
# L3 보강 프롬프트 — <도메인>

## 컨텍스트
- 주제 slug: {slug}
- 출처: {source list from catalog}
- 기존 본문: docs/.../<slug>.md (기존 ~50KB, §1-§8 보존)

## 작업
다음 절차로 §9 부록을 추가하라:

1. {source list} 의 raw 파일을 work/raw_sources/{slug}/ 에서 모두 읽기
2. {도메인 §9 골격} 섹션 추가 (§9.1~§9.7)
3. 다음 invariants 충족:
   - 분량: §9 부록 추가 후 80-150KB
   - 신규 Mermaid: 5개 이상 (§9.4 위주)
   - 외부 source 인용: 5개 이상
   - 신규 연습문제: 3-5개 (출처 명시)
   - 모든 인용에 출처 명시 (`[OSTEP intro p.X]`, `[RFC 791 §3]`, ...)
4. 기존 §1-§8 본문은 절대 수정·삭제 금지 — append only

## 도메인 특화 가이드
{도메인별 Mermaid 후보 / 박스 토픽 / 비교표 패턴 등 상세}

## DoD
- verify.py 통과
- build_index.py regenerate
- git commit
```

prompt 4개 작성 비용: ~1.5h.

---

## 6. Per-topic Workflow

### 6.1 단일 주제 흐름 (POC 동일 + 자동화)

```mermaid
sequenceDiagram
    participant C as Controller
    participant D as Dispatcher
    participant SA as Subagent
    participant FS as Filesystem
    participant Net as Internet

    C->>D: dispatch_l3(slug)
    D->>D: catalog → use[] → library lookup
    D->>SA: subagent(slug, prompt=l3_<domain>.md)
    SA->>FS: pull_sources slug
    SA->>Net: fetch sources (~30s)
    Net-->>FS: raw_sources/<slug>/*.txt
    SA->>FS: read existing .md + raw_sources
    SA->>SA: §9 작성 (Mermaid·번역·박스·문제)
    SA->>FS: Edit + verify + build_index
    SA->>C: report (file size, mermaid count, ...)
    C->>C: invariant check (size 80-150KB, mermaid≥5)
    alt ok
        C->>FS: git commit
    else fail
        C->>C: escalate (BLOCKED)
    end
```

### 6.2 Per-topic 비용

| 단계 | 시간 | Claude turn |
|---|---|---|
| catalog → library resolve | 즉시 | 1 |
| pull_sources fetch | ~30s wall | 0 (파이썬 실행) |
| Subagent §9 편집 | ~30-50분 wall | ~17 |
| invariant 검증 + commit | ~1분 | 1 |
| **합계 / topic** | **~50분** | **~19** |

70 주제: ~58h wall clock + ~1330 turn.

---

## 7. Per-batch 운영

### 7.1 Batch 구성 (B 인터리브)

```python
# 의사코드 — controller가 batch 짤 때
SUBJECT_TOPICS = {
    1: [...28 OS/Network/SE topics],
    2: [...21 Language topics],
    3: [...21 DB topics],
}

# Round-robin 인터리브: 1, 2, 3, 1, 2, 3, ...
def make_batch(n: int = 10) -> list[str]:
    return list(itertools.islice(round_robin(SUBJECT_TOPICS), n))

# Batch 1: [1_1_2, 2_1_1, 3_1_1, 1_1_3, 2_1_2, 3_1_2, 1_1_4, 2_1_3, 3_1_3, 1_2_1]
# Batch 2: [2_1_4, 3_2_1, 1_2_2, 2_1_5, 3_2_2, 1_2_3, 2_2_1, 3_2_3, 1_2_4, 2_2_2]
# ...
```

### 7.2 Batch 실행

```mermaid
flowchart LR
    Start([batch N 시작]) --> Sel[10주제 선택<br>인터리브]
    Sel --> Loop[per-topic dispatch<br>순차]
    Loop --> Inv[invariant 체크]
    Inv -->|10/10 ok| Push[git push]
    Inv -->|어떤 주제 fail| Esc[사용자 escalate]
    Push --> Rep[사용자 report<br>spot check 1-2개]
    Rep --> Done([batch N+1])
```

### 7.3 Batch 단위 commit + push 정책

- 각 주제 완료 시 개별 commit (POC 패턴 동일)
- batch 종료 시 한 번에 push
- batch 실패 (어떤 주제 BLOCKED) 시 그동안 commit한 주제까지는 push, BLOCKED 주제는 별도 branch 또는 그냥 main에 일시 보류

---

## 8. Tracking / Progress

### 8.1 `work/review/SPEC_B_progress.md`

자동 갱신 대상. controller가 batch 종료마다 업데이트.

```markdown
# Spec B 진척

마지막 업데이트: 2026-04-XX

## Phase 0
- [x] sources_library.yaml (30 sources)
- [x] catalog 재구성 (70 entries)
- [x] 4 domain prompts
- [x] 사용자 일괄 review

## Per-batch
- [x] batch 1 (10/10) — commits a1b2c3..d4e5f6, push 2026-04-19
- [x] batch 2 (10/10) — push 2026-04-21
- [ ] batch 3 (3/10 in progress)
- [ ] batch 4-7 pending

## Per-topic 상태 (70)
| slug | domain | status | size | mermaid | sources |
|---|---|---|---:|---:|---:|
| 1_1_1_운영체제_개념 | system | done (POC) | 103KB | 11 | 7 |
| 1_1_2_운영체제_종류 | system | in_progress | - | - | - |
| 1_1_3_운영체제_기본명령어 | system | pending | - | - | - |
| ... | | | | | |

## Failure log
- (없음)
```

### 8.2 Sample review 절차 (사용자)

batch 종료 시 controller가 사용자에게 다음 보고:

```markdown
Batch N 완료 (10/10 ✓):
- 1_1_2 (system, 95KB, 8 mermaid, 8 sources)
- 2_1_1 (development, 110KB, 6 mermaid, 6 sources)
- 3_1_1 (database, 102KB, 9 mermaid, 7 sources)
- ... 7 more

Sample review 권장: 위 중 무작위 1-2개 spot check.

다음 batch (N+1) 자동 시작 OK?
```

---

## 9. Failure Handling

| 시나리오 | 처리 |
|---|---|
| Source 1개 fetch 실패 (HTTP 4xx/5xx) | ERROR 마커로 raw 파일에 기록, 그 source 없이 진행 (POC와 동일). 5+ source 중 4개만 있어도 L3 invariant 충족 가능 |
| Source 50% 이상 실패 | 해당 주제 SKIP, fixup 큐에 추가, 다음 주제 진행 |
| 주제 완성본 < 60KB | invariant 미달, escalate. 사용자 결정 (force commit? source 추가? skip?) |
| 주제 완성본 > 250KB | 비정상 비대, escalate. 사용자 review 후 trim 또는 force commit |
| Subagent BLOCKED/NEEDS_CONTEXT | 즉시 escalate. batch 일시 정지 |
| Subagent self-detect 콘텐츠 부족 (DONE_WITH_CONCERNS) | 자동 fixup 1회 시도 (다른 source 추가 또는 prompt 강화). 그래도 미달 시 escalate |
| TTA term 검색 0건 | 마커 그대로 두고 진행. fixup 큐에 추가 |
| GfG Cloudflare 차단 (HTTP 403) | retry 1회. 또 차단 시 그 source 없이 진행 |
| Network timeout | retry 2회 (back-off 1초→3초). 그래도 fail 시 ERROR 기록 |
| verify.py 실패 (frontmatter 오류 등) | subagent에게 fixup dispatch. 2회 fail 시 escalate |

### 9.1 Fixup 큐 정책

batch 실행 중 발견한 minor issue (TTA 0건, GfG 1건 차단 등) 는 즉시 사용자에게 안 알리고 `work/review/SPEC_B_fixup_queue.md` 에 누적. batch 종료 시 사용자 보고에 포함. 모든 70주제 완료 후 한 번에 fixup 처리 — Spec B 종료 단계.

---

## 10. Risks & Mitigations

| 위험 | 영향 | 완화 |
|---|---|---|
| 70 카탈로그 review 부담이 5h 이상 (Phase 0) | 사용자 burnout, Phase 0 미완 | catalog draft를 도메인별 4개 chunk로 split. 각 chunk 1-1.5h review |
| Quality drift (1_1_1은 좋았지만 30번째 주제는 prompt 가이드라인 무시) | 일관성 깨짐 | batch 종료 시 sample review (10중 1-2개). 첫 batch 후 prompt 미세 조정 |
| 도메인별 source 부족 (예: 보안 2_4_1 OWASP만으론 부족) | L3 invariant 미달 | Phase 0 review 시 도메인별 source 5개 이상 확보 검증 |
| RFC 너무 길어 raw 덤프가 1MB+ | subagent 컨텍스트 초과 | sections_hint 강제 사용. 첫 5만자 자르기 fallback |
| TTA가 모든 한국어 용어 cover 못 함 (예: Spring 같은 영어 술어) | 한국어 grounding 약화 | TTA 0건 marker 허용. 영어 술어는 한국어 번역 필요 X |
| Cloudflare/anti-bot이 GfG 70주제 일괄 fetch를 차단 | source 손실 | rate limit 2초 (POC 그대로). batch별 지연 (~10주제 × 2초 = 20초 OK). 차단 발생 시 IP 변경 또는 GfG 제거 |
| 70주제 수많은 commit이 git history 어지럽힘 | 탐색 어려움 | commit message 규칙: `Spec B {slug}: L3 보강 — {domain} (X KB, N mermaid)` |
| Subagent dispatch 비용 (1330 turn) | 토큰 사용 ↑ | 각 dispatch context 정밀 관리. raw_sources 안 바뀌면 1번만 fetch |
| 사용자 멈춤 / 다른 일 발생 | 진척 정체 | progress.md가 single source of truth. 언제든 재개 가능 |

---

## 11. Spec B Phase 분해

### Phase 0 — 부트스트랩 (~5h)

1. `work/sources_library.yaml` 작성 (30 sources)
2. `work/sources_catalog.yaml` 재구성 (70 topics × library refs)
3. `scripts/prompts/l3_{system,network,development,database}.md` 4 작성
4. `scripts/schema.py` 확장 (`CatalogSourceRef`, library validation)
5. `scripts/dispatch_l3.py` 신규 (또는 기존 pull_sources 확장 — controller 결정)
6. 사용자 일괄 review + 승인

### Phase 1 — Per-batch 실행 (~70h, 7 batch × 10h)

각 batch:
1. controller가 인터리브 logic으로 10주제 선정
2. 각 주제별 subagent dispatch (순차)
3. invariant 체크 + commit
4. batch 종료 시 push + 사용자 report

### Phase 2 — Fixup 일괄 처리 (~3h)

`SPEC_B_fixup_queue.md` 누적된 minor issue 일괄 해결:
- TTA 0건이었던 주제들에 대안 source 추가
- GfG 차단된 주제들에 KISA/MDN 대체
- < 90KB 였던 주제들 source 추가 fetch

### Phase 3 — 최종 verify + 측정 (~1h)

- 전 70주제 verify.py
- index 재생성
- `work/review/SPEC_B_실측.md` 작성 (총 콘텐츠 크기, 평균 KB/topic, 총 mermaid, 총 연습문제, 평균 source 수, 실패 source list)

총 합계: **~80h wall clock**, **~1500 Claude turn**

---

## 12. Open Questions

POC 후 결정이 모두 끝났음. 추가 미정 사항 없음.

(Phase 0 review 단계에서 사용자가 catalog/template draft를 보고 추가 조정 요청할 수 있음 — 그건 정상 process.)

---

## 13. Definition of Done

이 스펙의 구현 완료 기준:

- [ ] `work/sources_library.yaml` 30+ sources, schema 통과
- [ ] `work/sources_catalog.yaml` 70 topics × library refs
- [ ] `scripts/prompts/l3_*.md` 4 도메인 prompt
- [ ] `scripts/schema.py` library ref 검증
- [ ] 70주제 모두 §9 부록 추가됨, 모두 80-150KB, 모두 verify.py ✓
- [ ] 7 batch × 10주제 모두 git push됨
- [ ] `work/review/SPEC_B_progress.md` 70/70 done
- [ ] `work/review/SPEC_B_실측.md` 작성
- [ ] Fixup queue 처리 완료
- [ ] (선택) `work/review/SPEC_B_회고.md` — 70주제 작업 통한 새 학습/위험/spec C 입력

---

## 14. Spec C/D 연결

Spec B 종료 시:
- **Spec C** — 독학사 컴공 12 과목 보강. Spec B의 source library 70% 이상 재사용 가능 (postgres docs, OSTEP 등 재활용). 도메인 템플릿도 일부 재사용.
- **Spec D** — 정처산기 실기 보강. 출제 형태가 필답형이라 다른 spec 필요 (코드 작성·테이블 분석·SQL 작성 등 hands-on 위주).

본 스펙 종료가 다음 야망의 발판.
