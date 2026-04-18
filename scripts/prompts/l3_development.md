# L3 보강 프롬프트 — Development 도메인

대상 주제: 40 topics — 가장 광범위 (도구·언어·SE·OOP·테스트·UI·API·보안)

분포:
- s1/1_3_* (4): 개발환경, 도구설치, 라이브러리, 버전관리
- s1/2_*  (4): 설계 모델링·아키텍처·OOP·디자인패턴
- s1/3_* (11): IDE, 디버깅, 단위/통합테스트, 결함관리, UI/UX, 형상관리, 빌드, 배포
- s2/*   (21): 데이터타입·변수·연산자·언어 특성·라이브러리·UI 프레임워크·HTML/CSS/JS·보안·API

## 컨텍스트 (controller가 주입)

- catalog_key: {catalog_key}                 # 예: s2/2_2_1_변수와_상수
- 파일 경로: docs/정처산기/필기/{과목디렉토리}/{slug}.md
- raw_sources: work/raw_sources/{catalog_key_safe}/*.txt   # 이미 fetch 완료된 외부 자료
- catalog use[]: {use_list}                  # work/sources_catalog.yaml 의 해당 topic use[]
- library refs: work/sources_library.yaml   # tier·source URL·라이선스 메타

## 작업

기존 .md 끝 ("## 관련 항목" 섹션 직전) 에 다음 §9 부록을 **append-only** 로 추가한다.

```
## 9. 부록: 외부 권위자료 통합 (L3 보강)
```

기존 §1~§8 본문은 **절대 수정·삭제 금지**. 오직 새 §9 섹션 추가만 허용.

## §9 골격 (Development 도메인)

### 9.1 공식 spec / docs 핵심 발췌 (2~4 blocks)

raw_sources 에서 주제별로 적합한 공식 자료 발췌·번역. 권장:
- **언어 spec**: JLS (Java Language Specification), PEP (Python Enhancement Proposal), ECMAScript
- **웹 표준**: MDN (Mozilla Developer Network), HTML/CSS spec
- **보안**: OWASP Top 10 2021, OWASP Cheat Sheets
- **패턴·SE**: Refactoring Guru, Martin Fowler bliki, Clean Code 발췌
- **도구**: Maven docs, Gradle docs, Git docs, Docker docs

각 블록 형식:

```
> **MDN — Array.prototype.map()** (MDN Web Docs 발췌·번역)
>
> [한국어 번역 — 2~5 문장]
>
> *원문: "..."*
```

또는:

```
> **OWASP Top 10 2021 — A03 Injection** (owasp.org 발췌·번역)
>
> [한국어 번역]
>
> *원문: "..."*
```

### 9.2 표준·관용·Best Practice 단원 (1500-2500자)

주제에 따라 다음 중 적절한 것 합성:
- **OOP/SE**: SOLID 원칙, Clean Code 핵심 요약, GoF 23 패턴 분류
- **API**: REST 6 제약 (Fielding 박사 논문), HATEOAS, gRPC vs REST
- **보안**: OWASP Top 10 (2017 → 2021 변천), CWE Top 25
- **언어**: 언어별 코딩 컨벤션 (PEP 8, Google Style Guide, JSR-305)
- **빌드/CI**: Trunk-based vs GitFlow, CI/CD 12 factors

### 9.3 도구·언어·패턴 비교 표

권장 비교 표 (5~8 행):
- Maven vs Gradle (빌드 도구)
- JUnit 4 vs JUnit 5 vs TestNG (테스트 프레임워크)
- REST vs gRPC vs GraphQL (API 스타일)
- npm vs yarn vs pnpm (패키지 매니저)
- Java 8 vs 17 vs 21 (언어 진화) — 람다·스트림·레코드·virtual thread
- Python 2 vs 3 (print, str/bytes, async)

GFM 표 형식. 표 위·아래 각 1~2 문장 설명 첨부.

### 9.4 신규 Mermaid 다이어그램 5개 (각 ### 9.4.X 헤딩 + 1~2 문단 설명)

권장 5종 (주제에 맞춰 선택·각색):

1. **도구 사용 흐름** (`flowchart LR`): 예 — Maven build lifecycle (validate → compile → test → package → install → deploy) 또는 Git workflow (working dir → staging → local repo → remote)
2. **아키텍처 패턴** (`flowchart TD`): MVC / MVVM / Layered Architecture / Clean Architecture
3. **OOP 관계** (`classDiagram`): 상속(generalization) · 구성(composition) · 집합(aggregation) · 의존(dependency) · 실현(realization)
4. **CI/CD 파이프라인** (`flowchart LR`): commit → build → unit test → integration test → security scan → deploy staging → smoke test → deploy prod
5. **OWASP Top 10 매핑** (`flowchart TD`) 또는 도구 의존성 그래프 (`graph TD`)

라벨에 한국어 OK. 콜론·괄호 포함 시 큰따옴표 필수: `A["빌드(Build)"]`.

### 9.5 심화 박스 3~4개 (각 `### 💡 심화: [주제]` 또는 `### 심화: [주제]`)

권장:
- 도구 선택 가이드 (예: Maven vs Gradle 트레이드오프, npm vs yarn 락파일)
- 언어 진화 (예: Java 8 → 17 람다·스트림·sealed class, Python 2 → 3 print/async)
- SOLID 적용 사례 (전후 코드 비교)
- Pessimistic vs Optimistic concurrency (DB·메모리 동시성)
- TDD vs BDD (테스트 작성 철학)

### 9.6 추가 연습문제 3~5

각 문제는 출처 명시 필수. 도메인 특성상 다음 유형 권장:
- 코드 검토 1 (코드 스니펫 → 문제점 식별)
- 도구 출력 분석 1 (예: `mvn dependency:tree` 출력 해석, `git log --graph` 분석)
- 패턴 매칭 1 (예: 클래스 다이어그램 → GoF 패턴 식별)

```
### 문제 N (4지선다 — Refactoring Guru 출처)
...본문 (코드 스니펫 또는 클래스 다이어그램)...

① ...
② ...
③ ...
④ ...

**[정답]** ②
**해설:** ...
**근거:** Refactoring Guru — Singleton Pattern (refactoring.guru/design-patterns/singleton)
```

### 9.7 추가 읽을거리 표

| 소스 | 형식 | 위치 |
|---|---|---|
| MDN Web Docs | Web | https://developer.mozilla.org |
| OWASP Top 10 2021 | Web | https://owasp.org/Top10/ |
| Refactoring Guru — Design Patterns | Web | https://refactoring.guru/design-patterns |
| Java Language Specification (JLS) SE 17 | PDF/Web | https://docs.oracle.com/javase/specs/jls/se17/html/ |
| Python Enhancement Proposals (PEPs) | Web | https://peps.python.org |
| ... (raw_sources 의 모든 source URL) | | |

## Invariants (모두 충족 필수 — 11개)

1. §9 부록 추가 후 파일 크기: **80~150 KB**
2. 신규 Mermaid 블록: **5개 이상** (§9.4 위주)
3. 외부 source 인용: **5개 이상** (각 인용에 출처 명시)
4. 신규 연습문제: **3~5개** (§9.6)
5. 모든 인용에 출처 명시 (`[MDN — Array.map]`, `[OWASP Top 10 2021 — A03]`, `[Refactoring Guru — Singleton]`, ...)
6. 기존 §1~§8 본문은 **절대 수정·삭제 금지** — append only
7. Korean 서술체 ("~이다 / 한다 / 된다")
8. 영문 원어 병기 (예: "객체 지향 프로그래밍(Object-Oriented Programming, OOP)")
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
wc -c docs/정처산기/필기/{과목디렉토리}/{slug}.md              # 80,000 ~ 150,000
grep -c '^```mermaid' docs/.../{slug}.md                       # ≥ 11 (기존 6 + 신규 5)
grep -cE '^####? 문제 ' docs/.../{slug}.md                     # 기존 + 3~5
uv run python scripts/verify.py | grep '{slug}'                # ✓
uv run python scripts/verify.py | tail -1                      # 실패 0
```

## DoD (Definition of Done)

- `verify.py` ✓ + `build_index.py` ✓
- `git commit` (메시지: `Spec B {catalog_key}: L3 보강 — development ({size_kb} KB, {mermaid_n} mermaid)`)
- 보고: file size, mermaid count, exercise count, sources count, commit_sha
