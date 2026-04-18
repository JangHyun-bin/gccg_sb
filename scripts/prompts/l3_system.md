# L3 보강 프롬프트 — System (OS) 도메인

대상 주제: s1/1_1_* (4 주제) — 운영체제 개념·종류·기본명령어·쉘 스크립트

## 컨텍스트 (controller가 주입)

- catalog_key: {catalog_key}                 # 예: s1/1_1_1_운영체제_개념
- 파일 경로: docs/정처산기/필기/01_정보시스템기반기술/{slug}.md
- raw_sources: work/raw_sources/{catalog_key_safe}/*.txt   # 이미 fetch 완료된 외부 자료
- catalog use[]: {use_list}                  # work/sources_catalog.yaml 의 해당 topic use[]
- library refs: work/sources_library.yaml   # tier·source URL·라이선스 메타

## 작업

기존 .md 끝 ("## 관련 항목" 섹션 직전) 에 다음 §9 부록을 **append-only** 로 추가한다.

```
## 9. 부록: 외부 권위자료 통합 (L3 보강)
```

기존 §1~§8 본문은 **절대 수정·삭제 금지**. 오직 새 §9 섹션 추가만 허용.

## §9 골격 (System 도메인)

### 9.1 OSTEP·Linux man 핵심 발췌 번역 (4 blocks)

raw_sources 에서 OSTEP intro / processes / memory / threads 중 주제와 가장 관련된 것 4개 발췌·번역. Linux man (standards / credentials / signal / pipe / capabilities 등) 1~2개 추가 인용.

각 블록 형식:

```
> **OSTEP — {chapter title}** (intro.pdf p.X 발췌·번역)
>
> [한국어 번역 — 2~5 문장]
>
> *원문: "..."*
```

또는:

```
> **Linux man — standards(7)** (man-pages 발췌·번역)
>
> [한국어 번역]
>
> *원문: "..."*
```

### 9.2 POSIX·표준화 단원 (1500-2500자)

다음을 합성하여 한 단원으로 작성:
- POSIX 진화사 (POSIX.1-1988 → POSIX.1-2017)
- ISO C와의 관계
- "implementation-defined" / "undefined" / "unspecified" 구분
- Linux man 의 표준 분류 (V7, BSD, POSIX, SUS, ISO C)

### 9.3 커널·시스템콜·자격 비교 표

5 행 × 6 열 비교 표 권장 (Monolithic / Microkernel / Hybrid / Nanokernel / Exokernel × 설계 철학·크기·성능·신뢰성·확장성·대표 OS).

GFM 표 형식. 표 위·아래 각 1~2 문장 설명 첨부.

### 9.4 신규 Mermaid 다이어그램 5개 (각 ### 9.4.X 헤딩 + 1~2 문단 설명)

권장 5종:

1. **부팅 흐름** (`flowchart LR`): 전원 → BIOS/UEFI POST → 부트로더 → 커널 → init/systemd → 셸
2. **시스템 콜 dispatch** (`sequenceDiagram`): 사용자 → libc → INT 0x80 → 커널 trap → 핸들러
3. **OS 분류 트리** (`flowchart TD`): OS → 범용/RTOS/임베디드 → Unix-like / Windows / macOS
4. **UNIX 계보** (`flowchart TD`): AT&T Unix → BSD / SystemV / MINIX / Linux 분기
5. **프로세스 자격** (`classDiagram`): Real / Effective / Saved / Filesystem UID + groups + capabilities

라벨에 한국어 OK. 콜론·괄호 포함 시 큰따옴표 필수: `A["커널(Kernel)"]`.

### 9.5 심화 박스 3~4개 (각 `### 💡 심화: [주제]` 또는 `### 심화: [주제]`)

권장:
- Monolithic Kernel vs Microkernel (Tanenbaum-Torvalds 1990s 논쟁)
- POSIX 표준의 진화
- 실시간 OS 분류 (Hard / Soft RTOS, PREEMPT_RT)
- (선택) Container vs VM (namespaces / cgroups)

### 9.6 추가 연습문제 3~5

각 문제는 출처 명시 필수. 4지선다 위주, 약술형 1개 권장.

```
### 문제 N (4지선다 — OSTEP 출처)
...본문...

① ...
② ...
③ ...
④ ...

**[정답]** ②
**해설:** ...
**근거:** OSTEP intro.pdf p.7 (process abstraction)
```

### 9.7 추가 읽을거리 표

| 소스 | 형식 | 위치 |
|---|---|---|
| OSTEP — Introduction to Operating Systems | PDF | https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf |
| Linux man — standards(7) | man-page | https://man7.org/linux/man-pages/man7/standards.7.html |
| ... (raw_sources 의 모든 source URL) | | |

## Invariants (모두 충족 필수 — 11개)

1. §9 부록 추가 후 파일 크기: **80~150 KB**
2. 신규 Mermaid 블록: **5개 이상** (§9.4 위주)
3. 외부 source 인용: **5개 이상** (각 인용에 출처 명시)
4. 신규 연습문제: **3~5개** (§9.6)
5. 모든 인용에 출처 명시 (`[OSTEP intro p.X]`, `[RFC 791 §3]`, `[Linux man standards(7)]`, ...)
6. 기존 §1~§8 본문은 **절대 수정·삭제 금지** — append only
7. Korean 서술체 ("~이다 / 한다 / 된다")
8. 영문 원어 병기 (예: "운영체제(Operating System, OS)")
9. 코드 fence 짝수 (`grep -c '^```' ` 결과 짝수)
10. 새 헤딩 깊이 ≤ 4 (`####` 까지만)
11. 새 §9 섹션은 기존 "## 관련 항목" **직전**에 삽입

## 도구

- **Read**: 기존 .md + raw_sources 모두 읽기
- **Edit**: §9 추가 (기존 본문 절대 수정 금지)
- **Bash**: `verify.py` 통과 + `build_index.py` + `git commit`

## 자체 검증

작업 종료 직전 다음을 모두 확인:

```bash
wc -c docs/정처산기/필기/01_정보시스템기반기술/{slug}.md       # 80,000 ~ 150,000
grep -c '^```mermaid' docs/.../{slug}.md                       # ≥ 11 (기존 6 + 신규 5)
grep -cE '^####? 문제 ' docs/.../{slug}.md                     # 기존 + 3~5
uv run python scripts/verify.py | grep '{slug}'                # ✓
uv run python scripts/verify.py | tail -1                      # 실패 0
```

## DoD (Definition of Done)

- `verify.py` ✓ + `build_index.py` ✓
- `git commit` (메시지: `Spec B {catalog_key}: L3 보강 — system ({size_kb} KB, {mermaid_n} mermaid)`)
- 보고: file size, mermaid count, exercise count, sources count, commit_sha
