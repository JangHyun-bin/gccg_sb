# L3 보강 프롬프트 — Database 도메인

대상 주제: 21 topics (s3/*) — DB 이론·SQL·프로시저·성능

## 컨텍스트 (controller가 주입)

- catalog_key: {catalog_key}                 # 예: s3/3_1_1_관계형_데이터베이스
- 파일 경로: docs/정처산기/필기/03_데이터베이스활용/{slug}.md
- raw_sources: work/raw_sources/{catalog_key_safe}/*.txt   # 이미 fetch 완료된 외부 자료
- catalog use[]: {use_list}                  # work/sources_catalog.yaml 의 해당 topic use[]
- library refs: work/sources_library.yaml   # tier·source URL·라이선스 메타

## 작업

기존 .md 끝 ("## 관련 항목" 섹션 직전) 에 다음 §9 부록을 **append-only** 로 추가한다.

```
## 9. 부록: 외부 권위자료 통합 (L3 보강)
```

기존 §1~§8 본문은 **절대 수정·삭제 금지**. 오직 새 §9 섹션 추가만 허용.

## §9 골격 (Database 도메인)

### 9.1 PostgreSQL / Oracle / ANSI SQL 핵심 발췌 (2~4 blocks)

raw_sources 에서 PostgreSQL Manual / Oracle Database Concepts / ANSI SQL 표준 / Use The Index Luke 등 주제와 가장 관련된 것 2~4개 발췌·번역.

각 블록 형식:

```
> **PostgreSQL Manual — Chapter 11 Indexes** (PostgreSQL 16 docs Ch 11 발췌·번역)
>
> [한국어 번역 — 2~5 문장]
>
> *원문: "..."*
```

또는:

```
> **Oracle Database Concepts — Transactions** (Oracle 19c Concepts Guide Ch 10 발췌·번역)
>
> [한국어 번역]
>
> *원문: "..."*
```

### 9.2 ANSI / ISO SQL 표준 단원 (1500-2500자)

다음을 합성하여 한 단원으로 작성:
- ANSI/ISO SQL 표준 진화 (SQL-86 → SQL-92 → SQL:1999 → SQL:2003 → SQL:2016)
- 주요 추가 기능 (SQL-92: outer join, SQL:1999: recursive CTE / trigger, SQL:2003: window function / MERGE, SQL:2016: JSON / row pattern matching)
- 표준 vs 벤더 확장 (PL/SQL · T-SQL · PL/pgSQL)
- ACID 트랜잭션 모델 (Codd 1981, ANSI SQL Isolation Levels)

### 9.3 정규화·인덱스·트랜잭션 비교 표

권장 비교 표 (5~8 행):
- PostgreSQL vs Oracle vs MySQL 차이 (트랜잭션·MVCC·Sequence·시퀀스/시리얼·NULL 처리)
- 또는 정규형 1NF~BCNF 비교 (조건·예시·이상 현상 제거)
- 또는 인덱스 종류 (B-Tree / Hash / GiST / GIN / BRIN) 비교
- 또는 SQL Isolation Level (READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE) 비교

GFM 표 형식. 표 위·아래 각 1~2 문장 설명 첨부.

### 9.4 신규 Mermaid 다이어그램 5개 (각 ### 9.4.X 헤딩 + 1~2 문단 설명)

권장 5종:

1. **ER → 릴레이션 변환** (`flowchart TD` 또는 `erDiagram`): 개체·관계·속성 → 테이블·컬럼·외래키
2. **정규화 단계** (`flowchart LR`): 비정규형 → 1NF → 2NF → 3NF → BCNF (각 단계별 제거되는 이상)
3. **B-Tree 인덱스 구조** (`flowchart TD`): 루트 노드 → 내부 노드 → 리프 노드 (포인터·키 분포)
4. **트랜잭션 ACID** (`sequenceDiagram`): BEGIN → SQL 실행 → COMMIT/ROLLBACK + 격리수준에 따른 동작
5. **EXPLAIN 흐름** (`flowchart TD`): SQL → 파서 → 옵티마이저 (Rule/Cost) → 실행계획 → Executor

라벨에 한국어 OK. 콜론·괄호 포함 시 큰따옴표 필수: `A["트랜잭션(Transaction)"]`.

### 9.5 심화 박스 3~4개 (각 `### 💡 심화: [주제]` 또는 `### 심화: [주제]`)

권장:
- NewSQL vs NoSQL (CockroachDB·Spanner vs MongoDB·Cassandra)
- MVCC (Multi-Version Concurrency Control) — Snapshot Isolation 구현
- 분산 트랜잭션 (2PC vs SAGA, BASE vs ACID)
- 통계·옵티마이저 (Cost-Based Optimizer, ANALYZE, pg_stat 또는 V$SQL)

### 9.6 추가 연습문제 3~5

각 문제는 출처 명시 필수. 도메인 특성상 다음 유형 권장:
- SQL 작성 1~2 (예: 다중 조인 + GROUP BY + HAVING, 윈도우 함수, 재귀 CTE)
- EXPLAIN 분석 1 (실행계획 → 인덱스 추천 또는 비효율 식별)
- 정규화 1 (비정규형 표 → 3NF 분해)

```
### 문제 N (4지선다 — PostgreSQL Manual 출처)
...본문 (SQL 또는 EXPLAIN 출력)...

① ...
② ...
③ ...
④ ...

**[정답]** ②
**해설:** ...
**근거:** PostgreSQL 16 Manual Ch 11.2 (Index Types)
```

### 9.7 추가 읽을거리 표

| 소스 | 형식 | 위치 |
|---|---|---|
| PostgreSQL 16 Documentation | Web | https://www.postgresql.org/docs/16/ |
| Oracle Database 19c Concepts | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/ |
| Use The Index, Luke! — A guide to SQL performance | Web | https://use-the-index-luke.com |
| ANSI SQL Standard (ISO/IEC 9075) | Spec | https://www.iso.org/standard/76583.html |
| ... (raw_sources 의 모든 source URL) | | |

## Invariants (모두 충족 필수 — 11개)

1. §9 부록 추가 후 파일 크기: **80~150 KB**
2. 신규 Mermaid 블록: **5개 이상** (§9.4 위주)
3. 외부 source 인용: **5개 이상** (각 인용에 출처 명시)
4. 신규 연습문제: **3~5개** (§9.6)
5. 모든 인용에 출처 명시 (`[PostgreSQL 16 Ch 11.2]`, `[Oracle 19c Concepts Ch 10]`, `[ANSI SQL:2016]`, ...)
6. 기존 §1~§8 본문은 **절대 수정·삭제 금지** — append only
7. Korean 서술체 ("~이다 / 한다 / 된다")
8. 영문 원어 병기 (예: "관계형 데이터베이스(Relational Database, RDB)")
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
wc -c docs/정처산기/필기/03_데이터베이스활용/{slug}.md         # 80,000 ~ 150,000
grep -c '^```mermaid' docs/.../{slug}.md                       # ≥ 11 (기존 6 + 신규 5)
grep -cE '^####? 문제 ' docs/.../{slug}.md                     # 기존 + 3~5
uv run python scripts/verify.py | grep '{slug}'                # ✓
uv run python scripts/verify.py | tail -1                      # 실패 0
```

## DoD (Definition of Done)

- `verify.py` ✓ + `build_index.py` ✓
- `git commit` (메시지: `Spec B {catalog_key}: L3 보강 — database ({size_kb} KB, {mermaid_n} mermaid)`)
- 보고: file size, mermaid count, exercise count, sources count, commit_sha
