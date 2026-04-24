---
title: "고급 SQL 작성"
subject: 정처산기
track: 실기
대영역: "SQL 활용"
대영역번호: 5
중영역: "고급 SQL 작성"
중영역번호: 2
slug: "5_2_고급_SQL_작성"
outline_path: "docs/정처산기/실기/정보처리실무.md"
수행준거수: 3
related_pilgi:
  - 2_2_1_집합연산자
  - 2_2_2_조인_서브쿼리
  - 2_2_3_뷰
  - 2_2_4_인덱스
related: []
prev: 5_1_기본_SQL_작성.md
next: 6_1_애플리케이션_테스트_수행.md
est_read_min: 35
word_count_target: 9000
tags: ["정처산기", "실기", "SQL", "고급SQL", "JOIN", "인덱스"]
status: generated
generated_by: claude-opus-4-7
generated_at: "2026-04-25"
---

## 학습 목표

- **인덱스(Index)** 의 개념(키·포인터·B-Tree/B+Tree·해시·비트맵·함수기반)과 **인덱스 종류 8종 — 클러스터드/비클러스터드·단일/복합(Composite)·유일(UNIQUE)/비유일·함수기반(Function-Based)·비트맵(Bitmap)·전문(Full-Text)** — 을 구분하고, `CREATE [UNIQUE] INDEX 인덱스명 ON 테이블 (컬럼[, 컬럼...])` · `DROP INDEX` · `ALTER INDEX ... REBUILD` · `EXPLAIN PLAN` 같은 **인덱스 DDL** 을 DBMS(Oracle · MySQL · PostgreSQL · SQL Server) 별로 실기 답안(10~20줄 블록) 으로 작성할 수 있다.
- 기존 테이블로부터 새 테이블을 파생하는 **CREATE TABLE AS SELECT (CTAS)** 와, 저장 프로시저 없이 질의 결과를 가상 테이블로 노출하는 **CREATE VIEW** 구문(`WITH CHECK OPTION` · `WITH READ ONLY` · `OR REPLACE` · `FORCE`) 을 작성할 수 있으며, **일반 뷰(Simple View) vs 복합 뷰(Complex View) vs 구체화 뷰(Materialized View)** 의 **DML 가능 여부 · 저장 여부 · 갱신 방식(`REFRESH FAST/COMPLETE/FORCE`)** 차이를 비교하고, 뷰 생성·수정·삭제 DDL 을 실기 답안으로 작성할 수 있다.
- **조인(Join) 7종 — INNER · LEFT OUTER · RIGHT OUTER · FULL OUTER · CROSS · SELF · NATURAL** — 을 `ON`/`USING`/`WHERE` 절로 구분해 작성하고, 카티션 곱(Cartesian Product) 해소·Oracle `(+)` 구식 문법과 ANSI JOIN 의 상호 변환을 수행할 수 있다.
- **서브쿼리(Subquery) 5종 — 단일행(Single-Row) · 다중행(Multi-Row) · 다중컬럼(Multi-Column) · 상관(Correlated) · 스칼라(Scalar)** — 을 위치(`SELECT`/`FROM`/`WHERE`/`HAVING`) 와 비교 연산자(`=`/`<`/`>` · `IN`/`NOT IN` · `EXISTS`/`NOT EXISTS` · `ANY`/`SOME`/`ALL`) 에 따라 선택하고, **`IN` vs `EXISTS` 성능 차이** · **NULL 취약성(`NOT IN` + NULL)** 을 실기 답안으로 설명할 수 있다.
- **집합연산자(Set Operator) 4종 — UNION · UNION ALL · INTERSECT · MINUS(Oracle) / EXCEPT(표준 · SQL Server · PostgreSQL)** — 의 **중복 제거 여부 · 컬럼 수·타입 호환 규칙 · 정렬 부가 비용** 을 구분하고, **UNION vs UNION ALL 선택 기준** 을 답안으로 작성할 수 있다.
- 고급 SQL 산출물 **4종(① CREATE INDEX + EXPLAIN, ② CTAS + CREATE VIEW, ③ 7종 JOIN + 5종 서브쿼리, ④ 4종 집합연산자)** 을 SQL 코드 블록으로 작성하고, 다음 단계 [6_1 애플리케이션 테스트 수행](/jeongcheosangi/silgi/6_1_애플리케이션_테스트_수행) 으로 이어지는 흐름을 설명할 수 있다.

## 관련 필기 개념

- [2_2_1 집합연산자](/jeongcheosangi/pilgi/2_2_1_집합연산자) — 합집합(UNION)·교집합(INTERSECT)·차집합(MINUS/EXCEPT)·중복 허용 합집합(UNION ALL)·카티션 곱(CROSS JOIN) 의 **관계 대수 정의**, **컬럼 수·타입 호환 규칙(Compatibility Rule)**, **UNION vs UNION ALL 의 중복 제거 비용(정렬/해시)**, **`ORDER BY` 는 마지막 쿼리에만 허용**, DBMS 별 지원 현황(Oracle: MINUS / 표준·SQL Server·PostgreSQL: EXCEPT / MySQL: INTERSECT·EXCEPT 8.0 부터 지원).
- [2_2_2 조인·서브쿼리](/jeongcheosangi/pilgi/2_2_2_조인_서브쿼리) — 조인 정의(두 테이블 공통 속성 결합), **INNER JOIN(내부·동등) / LEFT·RIGHT·FULL OUTER JOIN(외부) / CROSS JOIN(카티션) / SELF JOIN(자기참조) / NATURAL JOIN(동일 컬럼명 자동) / NON-EQUI JOIN(비동등)** 7종, `ON` vs `USING` vs `WHERE` 차이, Oracle 구식 `(+)` 외부 조인 문법 ↔ ANSI JOIN 변환, 서브쿼리 정의(내포 질의, Nested Query), **단일행 서브쿼리(비교 연산자: `=`/`<>`/`<`/`>`), 다중행 서브쿼리(`IN`/`ANY`/`SOME`/`ALL`/`EXISTS`), 다중컬럼 서브쿼리(`WHERE (a,b) IN (SELECT a,b ...)`), 상관 서브쿼리(외부 쿼리 컬럼 참조·행 단위 반복), 스칼라 서브쿼리(SELECT 절·단일 값)**, `EXISTS` vs `IN` 성능(EXISTS 는 존재 확인으로 첫 매치에서 중단), `NOT IN` + NULL 함정, WITH 절(CTE).
- [2_2_3 뷰(View)](/jeongcheosangi/pilgi/2_2_3_뷰) — 뷰 정의(가상 테이블·Virtual Table · 저장된 SELECT 문), `CREATE [OR REPLACE] [FORCE] VIEW 이름 AS SELECT ... [WITH CHECK OPTION] [WITH READ ONLY]`, **일반 뷰 vs 복합 뷰(JOIN·GROUP BY 포함 → DML 제한) vs 인라인 뷰(FROM 절의 서브쿼리) vs 구체화 뷰(Materialized View · 결과를 디스크에 저장 · `REFRESH` 필요)**, **뷰의 장점 3가지(독립성·보안·단순성)** 와 **제약 4가지(인덱스 생성 불가·ALTER 불가·DML 제약·성능 오버헤드)**, `DROP VIEW` · `USER_VIEWS` 데이터 사전.
- [2_2_4 인덱스(Index)](/jeongcheosangi/pilgi/2_2_4_인덱스) — 인덱스 정의(키·포인터 쌍의 보조 자료구조), **인덱스 종류** — 저장 구조(클러스터드·비클러스터드), 탐색 알고리즘(B-Tree·B+Tree·해시·비트맵), 키 구성(단일·복합·함수 기반·부분), 제약(유일·비유일), 대상(일반·전문), **B+Tree 구조(루트·브랜치·리프)** 와 $O(\log N)$ 탐색, 인덱스 설계 원칙(**선택도(Selectivity)·기수(Cardinality)·컬럼 순서·쓰기 빈도**), 복합 인덱스의 **선행 컬럼 원칙(Leading Column)**, `CREATE [UNIQUE] INDEX` / `DROP INDEX` / `ALTER INDEX ... REBUILD` / `EXPLAIN PLAN`, 인덱스 단점(쓰기 비용·저장 공간·통계 갱신).

> 이 토픽은 위 4개 필기 자료를 **기본서**로 전제합니다. 관계 대수·B+Tree 내부 구조·해시 조인 알고리즘·뷰의 독립성 이론은 필기에서 종결되었다고 보고, 본 토픽은 **"5_1 기본 SQL(한 테이블 CRUD) → 5_2 고급 SQL(다중 테이블·파생 객체)"** 관문(Gate) 에 해당하는 3가지 수행준거 — **(1) 인덱스 개념 + 생성 DDL, (2) 테이블/뷰 생성 DDL, (3) JOIN·서브쿼리·집합연산자로 2개 이상 테이블 조회 DML** — 에 집중합니다. 실기에서 **JOIN·서브쿼리는 거의 매회 출제** 되며, 특히 **INNER/LEFT JOIN 결합 조건 작성, EXISTS·IN 차이, UNION vs UNION ALL, 복합 인덱스 선행 컬럼 원칙** 이 빈출이므로 **정확한 문법 키워드(`INNER JOIN ... ON`, `LEFT OUTER JOIN`, `EXISTS (SELECT 1 ...)`, `UNION ALL`, `CREATE INDEX IDX_이름 ON 테이블(col1, col2)`, `CREATE VIEW ... WITH CHECK OPTION`)** 을 오탈자 0 수준으로 암기해야 합니다. 모르는 용어가 나오면 먼저 위 필기 링크를 다시 읽고 돌아오세요.

## 핵심 요약 치트시트 (시험 직전 1분 복기)

> 실기 시험장 입장 직전 마지막으로 훑어야 할 "고급 SQL 작성" 요약.

### 치트시트 A. 고급 SQL 3대 수행준거

| # | 수행준거 | 주요 명령어 | 주요 산출물 |
|---|---|---|---|
| ① | **인덱스** 개념 + 생성 DDL | `CREATE [UNIQUE] INDEX` · `DROP INDEX` · `EXPLAIN` | 인덱스 DDL 스크립트 |
| ② | **테이블/뷰 생성** DDL | `CREATE TABLE AS SELECT` (CTAS) · `CREATE [OR REPLACE] VIEW` | 뷰·파생 테이블 DDL |
| ③ | **2개 이상 테이블 조회** DML | `JOIN`(7종) · 서브쿼리(5종) · 집합연산자(4종) | 고급 SELECT 스크립트 |

암기 구호: **"인·뷰·조"**(인덱스·뷰/테이블·조회). 5_1 이 **한 테이블** 이면 5_2 는 **다중 테이블·파생 객체** 로, 실기에서 가장 긴 답안(20~40줄 SQL) 이 요구되는 영역이다.

### 치트시트 B. JOIN 7종 (실기 최빈출)

| JOIN 유형 | 정의 | 결과 집합 | SQL 예시 (핵심) |
|---|---|---|---|
| **INNER JOIN** | 양쪽 조건 만족 행만 | 교집합 | `A INNER JOIN B ON A.id=B.id` |
| **LEFT OUTER JOIN** | 왼쪽 전체 + 오른쪽 매칭 | 왼쪽 기준 | `A LEFT JOIN B ON ...` |
| **RIGHT OUTER JOIN** | 오른쪽 전체 + 왼쪽 매칭 | 오른쪽 기준 | `A RIGHT JOIN B ON ...` |
| **FULL OUTER JOIN** | 양쪽 모두 + NULL 채움 | 합집합 | `A FULL OUTER JOIN B ON ...` |
| **CROSS JOIN** | 카티션 곱(모든 조합) | N×M | `A CROSS JOIN B` |
| **SELF JOIN** | 자기 자신과 조인 | 계층·비교 | `EMP e1 JOIN EMP e2 ON e1.mgr=e2.empno` |
| **NATURAL JOIN** | 동일 컬럼명 자동 매칭 | 교집합(묵시적) | `A NATURAL JOIN B` |

암기 구호: **"I·L·R·F·C·S·N"**(Inner·Left·Right·Full·Cross·Self·Natural). 실기 단골: *"LEFT JOIN 과 INNER JOIN 의 결과 행 수 차이"* → LEFT 는 왼쪽 전체 유지, INNER 는 매칭만. 특히 **`ON` vs `WHERE` 위치에 따른 외부 조인 의미 변화** 주의.

### 치트시트 C. 서브쿼리 5종

| 유형 | 반환 | 비교 연산자 | SQL 예시 |
|---|---|---|---|
| **단일행(Single-Row)** | 1행 1값 | `=`·`<>`·`<`·`>`·`<=`·`>=` | `WHERE SAL > (SELECT AVG(SAL) FROM EMP)` |
| **다중행(Multi-Row)** | N행 1컬럼 | `IN`·`NOT IN`·`ANY`·`SOME`·`ALL`·`EXISTS`·`NOT EXISTS` | `WHERE DEPTNO IN (SELECT DEPTNO FROM DEPT WHERE LOC='SEOUL')` |
| **다중컬럼(Multi-Column)** | N행 M컬럼 | `(col1, col2) IN ((...))` | `WHERE (DEPTNO, JOB) IN (SELECT DEPTNO, JOB FROM EMP WHERE ...)` |
| **상관(Correlated)** | 외부 쿼리 참조 | `EXISTS`·비교 | `WHERE EXISTS (SELECT 1 FROM EMP e WHERE e.DEPTNO=d.DEPTNO)` |
| **스칼라(Scalar)** | 단일 값 (SELECT 절) | — | `SELECT e.ENAME, (SELECT DNAME FROM DEPT WHERE DEPTNO=e.DEPTNO) FROM EMP e` |

암기 구호: **"단·다행·다컬·상·스"**(단일행·다중행·다중컬럼·상관·스칼라). 최빈출: **`IN` vs `EXISTS`** — 의미는 비슷하지만 EXISTS 는 **첫 매치에서 중단** 해서 빠르며, `NOT IN` 은 **NULL 이 하나라도 있으면 전체 FALSE** 반환 함정(`NOT EXISTS` 로 대체해야 함).

### 치트시트 D. 집합연산자 4종

| 연산자 | 의미 | 중복 제거 | 정렬 비용 | DBMS |
|---|---|---|---|---|
| **UNION** | 합집합 | **있음** (정렬/해시 필요) | 높음 | 표준 모두 |
| **UNION ALL** | 합집합 (중복 유지) | **없음** | 낮음 (매우 빠름) | 표준 모두 |
| **INTERSECT** | 교집합 | 있음 | 높음 | Oracle·PostgreSQL·SQL Server·MySQL 8.0+ |
| **MINUS / EXCEPT** | 차집합 | 있음 | 높음 | **Oracle: MINUS / 표준·SQL Server·PG: EXCEPT** |

암기 구호: **"U·UA·I·M/E"**. 실기 단골: *"UNION 과 UNION ALL 의 차이는?"* → **(1) 중복 제거 여부 (2) 정렬/해시 비용 (3) UNION ALL 이 성능상 우수**. 모든 집합연산자는 **컬럼 수 동일 + 데이터 타입 호환** 이 전제 조건이며, `ORDER BY` 는 **마지막 쿼리에만** 허용.

### 치트시트 E. 인덱스 종류 (실기 빈출)

| 분류 기준 | 종류 | 특징 | 적용 시점 |
|---|---|---|---|
| **저장 구조** | 클러스터드(Clustered) | 리프가 실제 데이터 · 테이블당 **1개** | PK 자동 (SQL Server/MySQL InnoDB) |
| " | 비클러스터드(Non-Clustered) | 리프가 포인터 · 여러 개 가능 | 보조 인덱스 |
| **탐색 알고리즘** | B-Tree / B+Tree | 범위 검색 · $O(\log N)$ | 기본 (대부분의 컬럼) |
| " | Hash | 등호 검색 · $O(1)$ · 범위 불가 | 메모리 DB·MySQL Memory 엔진 |
| " | Bitmap | 카디널리티 낮음 (성별·YN) · 읽기 전용 | DW/OLAP |
| **키 구성** | 단일(Single-Column) | 한 컬럼 | 단순 검색 |
| " | **복합(Composite)** | 2+ 컬럼 · **선행 컬럼 원칙** | `WHERE A=? AND B=?` |
| " | 함수 기반(Function-Based) | `UPPER(name)` 등 수식 | `WHERE UPPER(name)='KIM'` |
| **제약조건** | UNIQUE | 중복 금지 | PK/UNIQUE 자동 |
| " | 비유일(Non-Unique) | 기본 | 일반 인덱스 |

암기 구호: **"저·탐·키·제"**(저장구조·탐색알고리즘·키구성·제약조건). 복합 인덱스의 **선행 컬럼 원칙**: `CREATE INDEX IDX ON T(A, B)` 는 `WHERE A=? AND B=?`·`WHERE A=?` 에 사용되지만 **`WHERE B=?` 단독에는 쓰이지 않는다**.

### 치트시트 F. 뷰 vs 테이블 vs 구체화 뷰

| 관점 | **일반 테이블(Table)** | **일반 뷰(View)** | **구체화 뷰(Materialized View)** |
|---|---|---|---|
| 데이터 저장 | 실제 저장 | **가상 · 쿼리만 저장** | **실제 저장 (복사본)** |
| 갱신 방식 | INSERT/UPDATE/DELETE | 원본 테이블과 실시간 동기화 | `REFRESH FAST/COMPLETE/FORCE` 명시 |
| 인덱스 생성 | 가능 | **불가** | 가능 |
| DML 가능 | 항상 | 단순 뷰만 가능 (복합 뷰는 제약) | 일반적으로 불가 |
| 용도 | 원본 | **보안·독립성·단순화** | **집계 결과 캐시** · DW |
| 저장 공간 | 필요 | 0 (메타데이터만) | 원본 수준 |

암기 구호: **"뷰는 가상, 구뷰는 실제"**. 일반 뷰는 **복잡 뷰(JOIN·GROUP BY·DISTINCT·집계함수·UNION)** 이면 **DML 불가** (원본 테이블 어느 행을 갱신할지 불명확).

## 고급 SQL 작성 전체 흐름도 (Mermaid)

```mermaid
flowchart TB
    IN["입력<br/>5_1 기본 SQL 완료<br/>(테이블·제약조건·CRUD)"] --> STEP1["① 인덱스<br/>(수행준거 1)"]
    STEP1 --> S1A["CREATE INDEX<br/>(단일·복합·UNIQUE·함수기반)"]
    STEP1 --> S1B["B-Tree·Hash·Bitmap<br/>(탐색 알고리즘)"]
    STEP1 --> S1C["EXPLAIN PLAN<br/>(실행 계획)"]
    S1A --> STEP2
    S1B --> STEP2
    S1C --> STEP2
    STEP2["② 테이블/뷰 생성<br/>(수행준거 2)"]
    STEP2 --> S2A["CREATE TABLE AS SELECT<br/>(CTAS)"]
    STEP2 --> S2B["CREATE VIEW<br/>(WITH CHECK/READ ONLY)"]
    STEP2 --> S2C["CREATE MATERIALIZED VIEW<br/>(REFRESH)"]
    S2A --> STEP3
    S2B --> STEP3
    S2C --> STEP3
    STEP3["③ 2+ 테이블 조회<br/>(수행준거 3)"]
    STEP3 --> S3A["JOIN 7종<br/>(INNER·LEFT·RIGHT·FULL·CROSS·SELF·NATURAL)"]
    STEP3 --> S3B["서브쿼리 5종<br/>(단일·다중행·다중컬럼·상관·스칼라)"]
    STEP3 --> S3C["집합연산자 4종<br/>(UNION·UNION ALL·INTERSECT·MINUS/EXCEPT)"]
    S3A --> OUT
    S3B --> OUT
    S3C --> OUT
    OUT["산출물 4종<br/>①CREATE INDEX+EXPLAIN<br/>②CTAS+CREATE VIEW<br/>③JOIN+Subquery<br/>④집합연산자"] --> NEXT["다음 단계<br/>6_1 애플리케이션<br/>테스트 수행"]
```

## 수행준거별 답안 프레임워크

### 수행준거 1. 인덱스 개념 + 인덱스 생성 DDL 작성

수행준거 원문: *"인덱스의 개념을 이해하고 기준에 따라 인덱스를 생성하는 DDL(Data Definition Language) 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **약술형**: "인덱스(Index)의 정의와 2대 목적(검색 성능 향상·제약 조건 지원)을 기술하고, 인덱스가 있을 때와 없을 때의 시간 복잡도를 각각 쓰시오. (Full Table Scan: $O(N)$ · B+Tree Index Scan: $O(\log N)$ · Hash Index: $O(1)$)"
- **비교형**: "**B-Tree 인덱스** 와 **Hash 인덱스** 를 (1) 탐색 시간 (2) 지원 연산(등호·범위) (3) 적용 환경 3가지 관점에서 비교하시오."
- **코드 작성형**: "사원(EMP) 테이블의 `ENAME` 컬럼에 **유일 인덱스(UNIQUE Index)** 를 `IDX_EMP_ENAME` 이름으로 생성하고, `DEPTNO`+`JOB` **복합 인덱스(Composite Index)** 를 `IDX_EMP_DEPT_JOB` 이름으로 생성하는 DDL 을 작성하시오."
- **설계형**: "다음 WHERE 조건에 적합한 인덱스를 설계하시오. 복합 인덱스의 **컬럼 순서** 에 대한 근거도 함께 쓰시오. 조건: `WHERE DEPTNO = ? AND JOB = ? AND SAL > ?`"
- **단답형**: "(1) PK 에 자동으로 생성되는 인덱스 종류는? (`UNIQUE` 또는 `Clustered Index`) (2) 삭제 구문은? (`DROP INDEX`) (3) 재구축 구문은? (`ALTER INDEX ... REBUILD` Oracle / `OPTIMIZE TABLE` MySQL)"

#### 답안 프레임워크 (5단계 — "정·종·생·선·삭")

1. **정**(정의) — 인덱스는 테이블 컬럼 값과 해당 행의 물리적 위치(ROWID/CTID/PK) 를 정렬된 형태로 저장한 **보조 자료구조**. 책의 색인(Index)과 같은 원리로 검색을 가속한다. 1차 목적은 **검색 성능(Search Performance)**, 2차 목적은 **제약조건(UNIQUE/PK) 지원**.
2. **종**(종류) — **저장 구조**(클러스터드·비클러스터드), **탐색 알고리즘**(B-Tree·B+Tree·Hash·Bitmap), **키 구성**(단일·복합·함수기반·부분), **제약조건**(UNIQUE·비유일), **대상 데이터**(일반·전문/Full-Text) 5대 분류. 기본은 **B+Tree Non-Unique Non-Clustered**.
3. **생**(생성) — 기본 구문 `CREATE [UNIQUE] INDEX 인덱스명 ON 테이블명 (컬럼명 [ASC|DESC] [, 컬럼명...]);`. 함수 기반은 `ON T(UPPER(col))`, 비트맵은 `CREATE BITMAP INDEX`, 부분 인덱스는 `... WHERE 조건` (PostgreSQL).
4. **선**(설계 원칙) — **선택도(Selectivity)** 높은 컬럼(값이 다양한 컬럼 — 예: 주민번호) 이 인덱스 효과 큼. **기수(Cardinality)** = 고유 값의 수. **복합 인덱스는 선행 컬럼(Leading Column) 우선 적용**: `INDEX(A,B)` 는 `WHERE A=?`·`WHERE A=? AND B=?` 엔 유효하나 `WHERE B=?` 단독엔 사용 안 됨. **등호 조건 컬럼을 앞, 범위 조건 컬럼을 뒤**.
5. **삭**(삭제·재구축) — `DROP INDEX 인덱스명` (Oracle/MySQL/PostgreSQL), `DROP INDEX 인덱스명 ON 테이블명` (SQL Server), 재구축 `ALTER INDEX 인덱스명 REBUILD` (Oracle) / `REINDEX INDEX 인덱스명` (PostgreSQL) / `OPTIMIZE TABLE 테이블명` (MySQL). 단편화(Fragmentation) 해소 목적.

#### 채점 키워드

`Index(인덱스)` · `키(Key) + 포인터(Pointer)` · `보조 자료구조` · `B-Tree` · `B+Tree` · `Hash Index` · `Bitmap Index` · `Clustered Index` · `Non-Clustered Index` · `Unique Index` · `Non-Unique Index` · `Composite Index(복합 인덱스)` · `Function-Based Index(함수 기반 인덱스)` · `Full-Text Index(전문 인덱스)` · `선택도(Selectivity)` · `기수(Cardinality)` · `선행 컬럼 원칙(Leading Column)` · `CREATE [UNIQUE] INDEX` · `DROP INDEX` · `ALTER INDEX ... REBUILD` · `EXPLAIN PLAN` · `Full Table Scan` · `Index Range Scan` · `O(log N)` · `O(1)` · `ROWID` · `CTID` · `쓰기 비용 증가(Write Penalty)` · `저장 공간 소비`

#### 모범 답안

> **인덱스(Index)** 는 데이터베이스 테이블의 특정 **컬럼 값(Key)** 과 해당 행의 **물리적 위치(Pointer — ROWID, CTID, PK)** 를 정렬된 형태로 저장한 **보조 자료구조** 로, 책의 뒤쪽 색인(Index)처럼 원하는 값을 빠르게 찾도록 돕는다. 인덱스가 없으면 DBMS 는 **풀 테이블 스캔(Full Table Scan · $O(N)$)** 을 수행해야 하지만, 인덱스가 있으면 **B+Tree 탐색($O(\log N)$)** 또는 **Hash 탐색($O(1)$)** 으로 대폭 단축된다. 인덱스는 **저장 구조** 에 따라 **클러스터드(Clustered · 테이블당 1개 · 리프가 실제 데이터)** 와 **비클러스터드(Non-Clustered · 여러 개 · 리프가 포인터)** 로, **탐색 알고리즘** 에 따라 **B-Tree/B+Tree(범위 검색) · Hash(등호 전용) · Bitmap(카디널리티 낮은 컬럼 · DW)** 으로, **키 구성** 에 따라 **단일·복합(Composite)·함수 기반(Function-Based)** 으로, **제약조건** 에 따라 **UNIQUE·비유일** 로 분류된다. 생성 구문은 `CREATE [UNIQUE] INDEX 인덱스명 ON 테이블(컬럼1[, 컬럼2, ...]);` 이고, 삭제는 `DROP INDEX 인덱스명`, 재구축은 `ALTER INDEX 인덱스명 REBUILD` 이다. 설계 시에는 **선택도(Selectivity)** 가 높은 컬럼(값이 다양한 컬럼) 을 선택하고, **복합 인덱스는 선행 컬럼(Leading Column) 원칙** 에 따라 `WHERE` 절의 **등호 조건 컬럼을 앞**, **범위 조건 컬럼을 뒤** 에 배치하며, 인덱스는 쓰기(INSERT/UPDATE/DELETE) 시 함께 갱신되므로 **쓰기 비용(Write Penalty)** 과 **저장 공간** 을 고려해 "반드시 있어야 할 곳에만 최소한으로" 만드는 것이 실무 원칙이다.

#### 자주 나오는 오답 패턴

1. **"인덱스를 많이 만들수록 빠르다"** — 틀림. 읽기는 빨라지지만 쓰기(INSERT/UPDATE/DELETE) 시마다 모든 인덱스가 갱신되어 **쓰기 성능 저하**. 불필요한 인덱스는 오히려 해롭다.
2. **복합 인덱스 컬럼 순서 무관 주장** — 틀림. `INDEX(A, B)` 는 `WHERE A=?`·`WHERE A=? AND B=?` 에는 유효하지만 `WHERE B=?` 단독 조건엔 사용되지 않음(**선행 컬럼 원칙**).
3. **Hash 인덱스로 범위 검색** — 불가. Hash 는 등호(`=`) 만 지원하고 범위(`<`/`>`/`BETWEEN`) 는 **B-Tree/B+Tree** 만 지원.
4. **`WHERE UPPER(name) = 'KIM'` 에 일반 인덱스 사용 기대** — 함수로 가공하면 인덱스 **무효화**. `CREATE INDEX ON T(UPPER(name))` **함수 기반 인덱스** 가 필요.
5. **Bitmap 인덱스를 OLTP 에 사용** — 부적합. 비트맵은 INSERT/UPDATE 시 **락 경합** 이 크므로 읽기 중심의 **DW/OLAP** 에서만 사용.

#### 코드 예시 A — CREATE INDEX 기본 (단일·복합·UNIQUE)

```sql
-- 인덱스 코드 예시 A: 단일·복합·UNIQUE 인덱스 생성 (DBMS 공통)

-- 1) 단일 컬럼 인덱스 (Non-Unique, B+Tree 기본)
CREATE INDEX IDX_EMP_JOB ON EMP (JOB);
-- → WHERE JOB = 'MANAGER' 검색 가속

-- 2) UNIQUE 인덱스 (중복 금지 + 검색 가속)
CREATE UNIQUE INDEX IDX_EMP_EMAIL ON EMP (EMAIL);
-- → PK/UNIQUE 제약조건과 유사 효과 · 중복 INSERT 차단

-- 3) 복합 인덱스 (Composite · 선행 컬럼 원칙)
CREATE INDEX IDX_EMP_DEPT_JOB ON EMP (DEPTNO, JOB);
-- → WHERE DEPTNO = 10 AND JOB = 'CLERK'   → 사용 (양쪽 다)
-- → WHERE DEPTNO = 10                      → 사용 (선행 컬럼)
-- → WHERE JOB = 'CLERK'                    → 사용 안 됨 (선행 컬럼 없음)
-- → ORDER BY DEPTNO, JOB                   → 정렬에도 사용

-- 4) 정렬 방향 명시 (ASC/DESC)
CREATE INDEX IDX_EMP_HIRE_DESC ON EMP (HIREDATE DESC);
-- → 최근 입사자부터 찾을 때 유리

-- 5) 함수 기반 인덱스 (Function-Based Index)
CREATE INDEX IDX_EMP_UPPER_ENAME ON EMP (UPPER(ENAME));
-- → WHERE UPPER(ENAME) = 'SMITH'  → 인덱스 사용 가능
-- MySQL 8.0+ : CREATE INDEX IDX ON EMP ((UPPER(ENAME)));  -- 괄호 2겹 (표현식)

-- 6) 부분 인덱스 (Partial Index · PostgreSQL/SQL Server)
-- CREATE INDEX IDX_EMP_ACTIVE ON EMP (DEPTNO) WHERE STATUS = 'ACTIVE';
-- → 활성 사원만 인덱싱 → 크기 작고 빠름

-- 7) 삭제
DROP INDEX IDX_EMP_JOB;                       -- Oracle/MySQL/PostgreSQL
-- DROP INDEX IDX_EMP_JOB ON EMP;              -- SQL Server (ON 테이블 필요)

-- 8) 재구축 (단편화 해소)
ALTER INDEX IDX_EMP_DEPT_JOB REBUILD;         -- Oracle
-- REINDEX INDEX IDX_EMP_DEPT_JOB;             -- PostgreSQL
-- OPTIMIZE TABLE EMP;                         -- MySQL (테이블 단위)
-- ALTER INDEX IDX_EMP_DEPT_JOB ON EMP REBUILD; -- SQL Server
```

#### 코드 예시 B — 특수 인덱스 (Bitmap · Clustered · Covering)

```sql
-- 인덱스 코드 예시 B: 특수 인덱스 (DBMS 별 전용)

-- 1) 비트맵 인덱스 (Bitmap · Oracle DW 전용 · 카디널리티 낮음)
CREATE BITMAP INDEX IDX_EMP_GENDER ON EMP (GENDER);
-- → GENDER 는 'M'/'F' 두 값 → 비트맵(1/0) 으로 매우 작게 표현
-- → 주의: OLTP 환경 비권장 (락 경합 큼)

-- 2) 클러스터드 인덱스 (Clustered · SQL Server / MySQL InnoDB)
-- SQL Server: 명시적 생성
CREATE CLUSTERED INDEX IDX_EMP_EMPNO ON EMP (EMPNO);
-- → 테이블 데이터 자체를 EMPNO 순서로 정렬 저장 → 테이블당 1개
-- MySQL InnoDB: PK 가 자동으로 클러스터드 인덱스 됨 (명시 불가)

-- 3) 비클러스터드 인덱스 (Non-Clustered · SQL Server)
CREATE NONCLUSTERED INDEX IDX_EMP_SAL ON EMP (SAL);
-- → 리프가 포인터(클러스터 키 EMPNO) · 여러 개 가능

-- 4) 커버링 인덱스 (Covering Index / INCLUDE · SQL Server/PostgreSQL)
CREATE INDEX IDX_EMP_COVER ON EMP (DEPTNO) INCLUDE (ENAME, SAL);
-- → WHERE DEPTNO = 10 · SELECT ENAME, SAL 만 조회 시 테이블 접근 불필요
-- → 인덱스만으로 쿼리 완결 (Index-Only Scan)

-- 5) 전문 인덱스 (Full-Text Index · MySQL/PostgreSQL/SQL Server)
-- MySQL
CREATE FULLTEXT INDEX IDX_EMP_BIO ON EMP (BIO);
-- → SELECT * FROM EMP WHERE MATCH(BIO) AGAINST('developer');

-- 6) 실행 계획 확인 (EXPLAIN PLAN)
-- Oracle
EXPLAIN PLAN FOR
SELECT * FROM EMP WHERE DEPTNO = 10 AND JOB = 'CLERK';
SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
-- → INDEX RANGE SCAN / FULL TABLE SCAN / INDEX UNIQUE SCAN 확인

-- MySQL
-- EXPLAIN SELECT * FROM EMP WHERE DEPTNO = 10;
-- → type=ref/range/index/ALL 확인 (ALL = Full Scan 경고)

-- PostgreSQL
-- EXPLAIN ANALYZE SELECT * FROM EMP WHERE DEPTNO = 10;
-- → Seq Scan / Index Scan / Bitmap Index Scan 확인
```

#### 코드 예시 C — 인덱스 데이터 사전 조회

```sql
-- 인덱스 코드 예시 C: DBMS 별 인덱스 조회 (데이터 사전)

-- Oracle
SELECT INDEX_NAME, TABLE_NAME, UNIQUENESS, INDEX_TYPE
FROM   USER_INDEXES
WHERE  TABLE_NAME = 'EMP';

SELECT INDEX_NAME, COLUMN_NAME, COLUMN_POSITION
FROM   USER_IND_COLUMNS
WHERE  TABLE_NAME = 'EMP'
ORDER BY INDEX_NAME, COLUMN_POSITION;

-- MySQL / MariaDB
SHOW INDEX FROM EMP;
-- 또는
SELECT INDEX_NAME, COLUMN_NAME, SEQ_IN_INDEX, NON_UNIQUE, INDEX_TYPE
FROM   INFORMATION_SCHEMA.STATISTICS
WHERE  TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'EMP'
ORDER BY INDEX_NAME, SEQ_IN_INDEX;

-- PostgreSQL
SELECT indexname, indexdef
FROM   pg_indexes
WHERE  tablename = 'emp';

-- SQL Server
SELECT i.name AS IndexName, i.type_desc, c.name AS ColumnName, ic.key_ordinal
FROM   sys.indexes i
JOIN   sys.index_columns ic ON i.object_id = ic.object_id AND i.index_id = ic.index_id
JOIN   sys.columns c ON c.object_id = ic.object_id AND c.column_id = ic.column_id
WHERE  i.object_id = OBJECT_ID('EMP');
```

### 수행준거 2. 생성 테이블로 새 테이블·뷰 생성 DDL 작성

수행준거 원문: *"이미 만들어져 있는 테이블을 이용하여 새로운 테이블의 뷰(View)를 생성하는 DDL 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **코드 작성형**: "EMP 테이블에서 부서번호(DEPTNO)가 10인 사원만을 대상으로 `EMP_DEPT10` 이라는 **새 테이블** 을 **CTAS(Create Table As Select)** 로 생성하시오."
- **뷰 작성형**: "EMP 와 DEPT 테이블을 조인하여 사원번호·사원이름·부서이름을 보여주는 **뷰 `V_EMP_DEPT`** 를 생성하고, 이 뷰를 통해 수정된 데이터가 부서번호 조건(DEPTNO=10)을 만족하도록 **`WITH CHECK OPTION`** 을 적용하시오."
- **비교형**: "**일반 뷰(Simple View)** 와 **구체화 뷰(Materialized View)** 를 (1) 데이터 저장 여부 (2) 갱신 방식 (3) 적용 용도 3가지 관점에서 비교하시오."
- **옵션 설명형**: "`CREATE OR REPLACE VIEW` · `FORCE` · `WITH CHECK OPTION` · `WITH READ ONLY` 4개 옵션의 의미를 각각 1줄로 설명하시오."
- **제약 식별형**: "뷰에서 **DML 이 불가능한 경우** 4가지를 나열하시오. (복합 뷰: DISTINCT·집계 함수·GROUP BY·JOIN·UNION)"

#### 답안 프레임워크 (5단계 — "C·B·옵·갱·삭")

1. **C**(CTAS: CREATE TABLE AS SELECT) — `CREATE TABLE 새테이블 AS SELECT ... FROM 원본테이블 [WHERE ...];`. 구조 + 데이터 복사. **제약조건(NOT NULL 제외) 과 인덱스는 복사되지 않음** (Oracle/MySQL), 이후 `ALTER TABLE ... ADD CONSTRAINT` 로 재추가. 구조만 복사 시 `WHERE 1=0`.
2. **B**(뷰 생성: CREATE VIEW) — `CREATE [OR REPLACE] [FORCE|NOFORCE] VIEW 이름 [(별칭들)] AS SELECT ... [WITH CHECK OPTION [CONSTRAINT 이름]] [WITH READ ONLY];`. 뷰는 실제 데이터 저장 없이 **질의 정의(SELECT 문)만 저장** 되는 **가상 테이블(Virtual Table)**.
3. **옵**(옵션 4종) — `OR REPLACE`(존재 시 덮어쓰기, `DROP`+`CREATE` 대신), `FORCE`(참조 테이블이 없어도 뷰 생성 허용 · 이후 참조 해결), `WITH CHECK OPTION`(뷰를 통한 DML 시 뷰 WHERE 조건 위반 금지 — 예: `WHERE DEPTNO=10` 뷰에 `DEPTNO=20` UPDATE 차단), `WITH READ ONLY`(뷰를 통한 DML 전면 금지 — SELECT 만 허용).
4. **갱**(구체화 뷰: Materialized View) — `CREATE MATERIALIZED VIEW 이름 ... [REFRESH FAST|COMPLETE|FORCE ON COMMIT|ON DEMAND] AS SELECT ...`. **실제 데이터를 디스크에 저장** 하고 **REFRESH 명령으로 갱신**. 집계 결과 캐시·DW 용도. 일반 뷰 대비 **인덱스 생성 가능·성능 높음·저장공간 소비**.
5. **삭**(삭제) — `DROP VIEW 이름 [CASCADE CONSTRAINTS]` (참조하는 FK 있을 때 CASCADE). 뷰 정의 변경은 `CREATE OR REPLACE VIEW` 로 원자적(atomic) 갱신.

#### 채점 키워드

`CREATE TABLE AS SELECT (CTAS)` · `CREATE VIEW` · `가상 테이블(Virtual Table)` · `저장된 SELECT 문` · `OR REPLACE` · `FORCE / NOFORCE` · `WITH CHECK OPTION` · `WITH READ ONLY` · `Simple View(단순 뷰)` · `Complex View(복합 뷰)` · `Inline View` · `Materialized View(구체화 뷰)` · `REFRESH FAST / COMPLETE / FORCE` · `ON COMMIT / ON DEMAND` · `DROP VIEW` · `뷰의 장점 3가지 — 독립성·보안·단순성` · `뷰 DML 제약 — DISTINCT/집계/GROUP BY/JOIN/UNION` · `USER_VIEWS` · `INFORMATION_SCHEMA.VIEWS` · `WHERE 1=0 (구조만 복사)`

#### 모범 답안

> **CTAS(Create Table As Select)** 는 `CREATE TABLE 새테이블 AS SELECT ... FROM 원본테이블 [WHERE 조건]` 구문으로, **이미 존재하는 테이블의 구조·데이터를 복사해 새 테이블을 생성** 한다. `WHERE 1=0` 을 붙이면 구조만 복사되며, **NOT NULL 외의 제약조건과 인덱스·트리거는 복사되지 않으므로** 이후 `ALTER TABLE ... ADD CONSTRAINT` 와 `CREATE INDEX` 로 재추가해야 한다. **뷰(View)** 는 `CREATE [OR REPLACE] VIEW 이름 AS SELECT ...` 로 생성되는 **가상 테이블(Virtual Table)** 이며, 실제 데이터 없이 **질의 정의(SELECT 문)만 저장** 되고 조회 시점에 원본 테이블로 매번 재평가된다. 옵션으로 `OR REPLACE`(덮어쓰기), `FORCE`(참조 테이블 미존재해도 생성), `WITH CHECK OPTION`(뷰의 WHERE 조건을 위반하는 DML 차단), `WITH READ ONLY`(DML 전면 금지 — SELECT 전용) 4종이 있다. 뷰의 장점은 **(1) 데이터 독립성 — 원본 스키마 변경 영향 최소화, (2) 보안 — 민감 컬럼 은닉, (3) 단순성 — 복잡한 JOIN 을 단순 이름으로 재사용** 이며, 제약은 **복합 뷰(DISTINCT/집계/GROUP BY/JOIN/UNION 포함)는 DML 불가** · 인덱스 생성 불가 · ALTER VIEW 컬럼 추가 불가이다. **구체화 뷰(Materialized View)** 는 일반 뷰와 달리 **실제 데이터를 디스크에 저장** 하고 `REFRESH FAST`(증분 갱신) · `REFRESH COMPLETE`(전체 재계산) · `REFRESH FORCE`(FAST 가능 시 FAST, 아니면 COMPLETE) · `ON COMMIT` · `ON DEMAND` 중 하나로 갱신하며, 집계·조인 결과를 캐시하여 DW·OLAP 성능을 크게 높인다.

#### 자주 나오는 오답 패턴

1. **CTAS 로 제약조건이 함께 복사된다고 답변** — 틀림. **NOT NULL 외** 의 PK/FK/UNIQUE/CHECK 는 **복사되지 않음** (Oracle). 인덱스·트리거도 불복사. 수동 재생성 필요.
2. **`WITH CHECK OPTION` 과 `WITH READ ONLY` 혼동** — CHECK 는 **뷰 WHERE 조건을 위반하는 DML 만 차단**(조건 맞으면 DML 가능), READ ONLY 는 **모든 DML 차단** (SELECT 만).
3. **뷰에 인덱스 생성 시도** — 일반 뷰는 **저장된 데이터가 없으므로 인덱스 생성 불가**. 인덱스가 필요하면 **구체화 뷰** 또는 **인덱스드 뷰(SQL Server)** 를 사용.
4. **복합 뷰(GROUP BY 포함) 에 INSERT 시도** — 불가. 어느 원본 행을 갱신할지 불명확하기 때문. **단순 뷰(단일 테이블·집계 없음)만 DML 가능**.
5. **구체화 뷰를 `REFRESH` 없이 실시간 반영 기대** — 틀림. 구체화 뷰는 **명시적 REFRESH 시점까지 stale(과거 시점 데이터)**. `ON COMMIT` 옵션이 있어야 커밋 시점에 자동 갱신.

#### 코드 예시 D — CREATE TABLE AS SELECT (CTAS)

```sql
-- 뷰/테이블 코드 예시 D: CTAS (Create Table As Select)

-- 1) 전체 복사 (구조 + 데이터)
CREATE TABLE EMP_BACKUP AS
SELECT * FROM EMP;
-- → 모든 행 복사 · 제약조건 (NOT NULL 외) 불복사 · 인덱스 불복사

-- 2) 조건 복사 (일부 행만)
CREATE TABLE EMP_DEPT10 AS
SELECT * FROM EMP WHERE DEPTNO = 10;

-- 3) 구조만 복사 (WHERE 1=0 트릭)
CREATE TABLE EMP_TEMPLATE AS
SELECT * FROM EMP WHERE 1 = 0;
-- → 0 행 · 컬럼만 · NOT NULL 복사됨

-- 4) 일부 컬럼만 + 별칭
CREATE TABLE EMP_SIMPLE AS
SELECT EMPNO, ENAME AS NAME, SAL AS SALARY
FROM   EMP
WHERE  SAL >= 3000;

-- 5) JOIN 결과로 테이블 생성
CREATE TABLE EMP_DEPT_JOINED AS
SELECT e.EMPNO, e.ENAME, e.SAL, d.DNAME, d.LOC
FROM   EMP e
JOIN   DEPT d ON e.DEPTNO = d.DEPTNO;

-- 6) 집계 결과로 테이블 생성 (요약 테이블)
CREATE TABLE DEPT_SUMMARY AS
SELECT DEPTNO, COUNT(*) AS EMP_CNT, AVG(SAL) AS AVG_SAL, SUM(SAL) AS SUM_SAL
FROM   EMP
GROUP BY DEPTNO;

-- 7) MySQL 문법 (동일 · CTAS 지원)
-- CREATE TABLE EMP_BACKUP AS SELECT * FROM EMP;
-- 또는 CREATE TABLE EMP_BACKUP LIKE EMP;  -- 구조만 복사 (인덱스 포함)
-- INSERT INTO EMP_BACKUP SELECT * FROM EMP;  -- 데이터 복사

-- 8) PostgreSQL 문법
-- CREATE TABLE EMP_BACKUP AS TABLE EMP;              -- 표준 SQL
-- CREATE TABLE EMP_BACKUP AS TABLE EMP WITH NO DATA; -- 구조만

-- 9) 복사 이후 제약조건·인덱스 재추가
ALTER TABLE EMP_BACKUP
    ADD CONSTRAINT PK_EMP_BACKUP PRIMARY KEY (EMPNO);
CREATE INDEX IDX_EMP_BACKUP_JOB ON EMP_BACKUP (JOB);
```

#### 코드 예시 E — CREATE VIEW (4종 옵션)

```sql
-- 뷰/테이블 코드 예시 E: CREATE VIEW + 옵션 4종

-- 1) 기본 뷰 (단순 뷰 · Simple View)
CREATE VIEW V_EMP_DEPT10 AS
SELECT EMPNO, ENAME, SAL
FROM   EMP
WHERE  DEPTNO = 10;
-- → SELECT * FROM V_EMP_DEPT10;  -- 가상 테이블처럼 조회
-- → INSERT/UPDATE/DELETE 가능 (단순 뷰)

-- 2) OR REPLACE — 존재 시 덮어쓰기 (DROP+CREATE 대체)
CREATE OR REPLACE VIEW V_EMP_DEPT10 AS
SELECT EMPNO, ENAME, SAL, JOB         -- JOB 컬럼 추가
FROM   EMP
WHERE  DEPTNO = 10;

-- 3) FORCE — 참조 테이블 없어도 뷰 생성 (Oracle)
CREATE FORCE VIEW V_FUTURE AS
SELECT * FROM TABLE_NOT_EXISTS_YET;     -- 테이블 없어도 생성
-- → 컴파일 오류 상태로 생성 · 나중에 테이블 만들어지면 사용 가능

-- 4) WITH CHECK OPTION — 뷰 WHERE 조건 위반 DML 차단
CREATE OR REPLACE VIEW V_EMP_DEPT10_CHECK AS
SELECT EMPNO, ENAME, SAL, DEPTNO
FROM   EMP
WHERE  DEPTNO = 10
WITH CHECK OPTION CONSTRAINT CK_V_EMP_DEPT10;

-- 통과: DEPTNO=10 으로 UPDATE
UPDATE V_EMP_DEPT10_CHECK SET SAL = 5000 WHERE EMPNO = 7369;

-- 차단: DEPTNO=20 으로 UPDATE 시도 → ORA-01402 오류
-- UPDATE V_EMP_DEPT10_CHECK SET DEPTNO = 20 WHERE EMPNO = 7369;

-- 5) WITH READ ONLY — 모든 DML 차단 (SELECT 만 허용)
CREATE OR REPLACE VIEW V_EMP_READONLY AS
SELECT EMPNO, ENAME, SAL FROM EMP
WITH READ ONLY;
-- → UPDATE/INSERT/DELETE 모두 ORA-42399 오류

-- 6) 별칭 지정 뷰 (집계 뷰 · 복합 뷰)
CREATE OR REPLACE VIEW V_DEPT_SUMMARY (DEPT_NO, EMP_COUNT, AVG_SALARY) AS
SELECT DEPTNO, COUNT(*), AVG(SAL)
FROM   EMP
GROUP BY DEPTNO;
-- → 별칭 필수 (집계/수식 결과의 컬럼명 명시)
-- → 복합 뷰 → INSERT/UPDATE/DELETE 불가 (GROUP BY 포함)

-- 7) JOIN 뷰 (복합 뷰)
CREATE OR REPLACE VIEW V_EMP_WITH_DEPT AS
SELECT e.EMPNO, e.ENAME, e.SAL, d.DNAME, d.LOC
FROM   EMP e
JOIN   DEPT d ON e.DEPTNO = d.DEPTNO;

-- 8) 뷰 삭제
DROP VIEW V_EMP_DEPT10;
-- DROP VIEW IF EXISTS V_EMP_DEPT10;  -- MySQL/PostgreSQL

-- 9) 뷰 정의 조회 (데이터 사전)
SELECT VIEW_NAME, TEXT FROM USER_VIEWS WHERE VIEW_NAME LIKE 'V_%';  -- Oracle
-- SELECT TABLE_NAME, VIEW_DEFINITION FROM INFORMATION_SCHEMA.VIEWS;  -- MySQL/PG
```

#### 코드 예시 F — Materialized View (구체화 뷰)

```sql
-- 뷰/테이블 코드 예시 F: 구체화 뷰 (Oracle 기준)

-- 1) 구체화 뷰 로그 (FAST REFRESH 전제 조건)
CREATE MATERIALIZED VIEW LOG ON EMP
WITH ROWID, PRIMARY KEY, SEQUENCE (SAL, DEPTNO)
INCLUDING NEW VALUES;

-- 2) 구체화 뷰 생성 (ON COMMIT · FAST REFRESH)
CREATE MATERIALIZED VIEW MV_DEPT_SUMMARY
BUILD IMMEDIATE                     -- 즉시 빌드 (DEFERRED 는 나중)
REFRESH FAST                        -- 증분 갱신 (FAST/COMPLETE/FORCE)
ON COMMIT                           -- 커밋 시점 자동 갱신 (또는 ON DEMAND)
ENABLE QUERY REWRITE                -- 옵티마이저가 자동 사용
AS
SELECT DEPTNO, COUNT(*) AS EMP_CNT, SUM(SAL) AS SUM_SAL
FROM   EMP
GROUP BY DEPTNO;

-- 3) 수동 REFRESH (ON DEMAND 뷰)
EXEC DBMS_MVIEW.REFRESH('MV_DEPT_SUMMARY', 'F');  -- Fast
EXEC DBMS_MVIEW.REFRESH('MV_DEPT_SUMMARY', 'C');  -- Complete
EXEC DBMS_MVIEW.REFRESH('MV_DEPT_SUMMARY', '?');  -- Force

-- 4) 구체화 뷰에 인덱스 생성 (일반 뷰와 달리 가능)
CREATE INDEX IDX_MV_DEPT ON MV_DEPT_SUMMARY (DEPTNO);

-- 5) 삭제
DROP MATERIALIZED VIEW MV_DEPT_SUMMARY;

-- 6) PostgreSQL 구체화 뷰
-- CREATE MATERIALIZED VIEW MV_DEPT_SUMMARY AS
-- SELECT DEPTNO, COUNT(*) FROM EMP GROUP BY DEPTNO
-- WITH DATA;
-- REFRESH MATERIALIZED VIEW MV_DEPT_SUMMARY;
-- REFRESH MATERIALIZED VIEW CONCURRENTLY MV_DEPT_SUMMARY;  -- 동시성 허용
```

### 수행준거 3. 조인·서브쿼리·집합연산자로 2개 이상 테이블 데이터 조회 DML 작성

수행준거 원문: *"복수의 테이블에 있는 데이터를 동시에 조회할 수 있는 DML(Data Manipulation Language) 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **JOIN 작성형**: "EMP 와 DEPT 테이블을 조인하여, **모든 부서** 의 부서이름과 사원수(없는 부서는 0)를 보여주는 SQL 을 **LEFT OUTER JOIN** 으로 작성하시오."
- **서브쿼리 작성형**: "전체 사원의 **평균 급여보다 많이 받는 사원** 의 `ENAME · SAL` 을 조회하시오. (단일행 서브쿼리)"
- **다중행 서브쿼리형**: "**부서 위치(LOC)가 'SEOUL' 또는 'BUSAN'인 부서** 에 소속된 사원의 이름과 부서번호를 조회하시오. (`IN` 사용)"
- **상관 서브쿼리형**: "각 부서별로, **자기 부서의 평균 급여보다 많이 받는 사원** 의 이름·부서번호를 조회하시오. (상관 서브쿼리)"
- **EXISTS 활용형**: "**사원이 한 명이라도 있는 부서** 의 정보만 조회하시오. (`EXISTS` 사용)"
- **집합연산자 작성형**: "부서번호 10의 사원 + 부서번호 20의 사원 + (중복 제거된) 전체를 `UNION` 으로 통합하는 SQL 을 작성하시오. `UNION ALL` 로 바꾸면 무엇이 달라지는지 설명하시오."
- **비교형**: "`INNER JOIN` 과 `LEFT OUTER JOIN` 의 결과 행 수 차이를 **샘플 데이터(EMP 4행 · DEPT 4행)** 로 예측하시오. `EXISTS` vs `IN` 의 동작/성능 차이를 기술하시오."

#### 답안 프레임워크 (5단계 — "J·S·Set·N·Tune")

1. **J**(JOIN 7종) — **INNER(교집합) · LEFT/RIGHT/FULL OUTER(한쪽·양쪽 전체) · CROSS(카티션) · SELF(자기참조) · NATURAL(동명 컬럼 자동)**. 결합 조건은 **`ON` 절에 명시**(ANSI 표준), Oracle 구식 `(+)` 는 외부 조인 표시(권장 X). `USING (col)` 은 양쪽 동명 컬럼 한 줄 표기.
2. **S**(서브쿼리 5종) — **단일행(`=`/`<`/`>` 등 1값 비교) · 다중행(`IN`/`ANY`/`ALL`/`EXISTS`) · 다중컬럼(`(a,b) IN (...)`) · 상관(외부 컬럼 참조) · 스칼라(SELECT 절에 위치)**. 위치는 `SELECT`/`FROM`/`WHERE`/`HAVING` 어디든 가능. FROM 절 서브쿼리는 **인라인 뷰(Inline View)**.
3. **Set**(집합연산자 4종) — **`UNION`(중복 제거 합) · `UNION ALL`(중복 유지 합) · `INTERSECT`(교집합) · `MINUS`(Oracle) / `EXCEPT`(표준·SQL Server·PG)(차집합)**. 전제 조건: **컬럼 수 동일 · 데이터 타입 호환 · `ORDER BY` 는 마지막 쿼리에만**.
4. **N**(NULL 함정) — `NULL` 은 **비교 불가** — `WHERE col = NULL` 은 항상 FALSE, `IS NULL`/`IS NOT NULL` 사용. **`NOT IN` + NULL 포함 서브쿼리** 는 **전체 FALSE** 반환(`NOT EXISTS` 로 대체). 외부 조인 결과의 NULL 컬럼은 `NVL`/`COALESCE` 로 기본값 처리.
5. **Tune**(튜닝) — **`EXISTS` 는 첫 매치에서 중단** 해 `IN` 보다 빠른 경우 많음(단 옵티마이저가 자동 변환하기도 함). **복합 인덱스의 선행 컬럼을 JOIN 키·WHERE 조건 앞에**. `SELECT *` 보다 필요한 컬럼만, `UNION` 보다 `UNION ALL` 우선.

#### 채점 키워드

`INNER JOIN` · `LEFT [OUTER] JOIN` · `RIGHT [OUTER] JOIN` · `FULL [OUTER] JOIN` · `CROSS JOIN` · `SELF JOIN` · `NATURAL JOIN` · `ON 절` · `USING 절` · `카티션 곱(Cartesian Product)` · `Oracle (+) 구식 외부 조인` · `서브쿼리(Subquery)` · `단일행 서브쿼리` · `다중행 서브쿼리` · `다중컬럼 서브쿼리` · `상관 서브쿼리(Correlated Subquery)` · `스칼라 서브쿼리(Scalar Subquery)` · `인라인 뷰(Inline View)` · `IN` · `NOT IN` · `EXISTS` · `NOT EXISTS` · `ANY / SOME` · `ALL` · `UNION` · `UNION ALL` · `INTERSECT` · `MINUS` · `EXCEPT` · `ORDER BY 는 마지막` · `NULL 비교 함정(IS NULL)` · `NOT IN + NULL → 전체 FALSE` · `WITH 절 (CTE)`

#### 모범 답안

> 2개 이상의 테이블에서 데이터를 조회하는 방식은 크게 **조인(JOIN) · 서브쿼리(Subquery) · 집합연산자(Set Operator)** 3가지이다. **조인 7종** 은 **INNER JOIN(양쪽 조건 매칭 행만 — 교집합) · LEFT OUTER JOIN(왼쪽 전체 + 오른쪽 매칭 · 불일치 NULL) · RIGHT OUTER JOIN(오른쪽 전체) · FULL OUTER JOIN(양쪽 모두 · 불일치 양쪽 NULL) · CROSS JOIN(카티션 곱) · SELF JOIN(자기참조 계층) · NATURAL JOIN(동일 컬럼명 자동 매칭)** 이며, 결합 조건은 ANSI 표준 **`ON` 절** 에 명시하고 Oracle 구식 `(+)` 표기는 가급적 피한다. **서브쿼리 5종** 은 **단일행(1값 비교 연산자 `=`/`<`/`>`) · 다중행(`IN`/`ANY`/`ALL`/`EXISTS`) · 다중컬럼(`(a,b) IN (...)`) · 상관(외부 쿼리 컬럼 참조 · 행 단위 반복 실행) · 스칼라(SELECT 절 · 단일 값)** 이고, 특히 **`EXISTS` 는 첫 매치에서 중단** 해 `IN` 보다 빠른 경우가 많으며 **`NOT IN` + NULL** 은 전체 FALSE 반환 함정이 있어 **`NOT EXISTS` 로 대체** 하는 것이 안전하다. **집합연산자 4종** 은 **`UNION`(중복 제거 합집합 — 정렬/해시 비용) · `UNION ALL`(중복 유지 · 빠름) · `INTERSECT`(교집합) · `MINUS`(Oracle) / `EXCEPT`(표준·SQL Server·PG) 차집합** 이며, 전제 조건으로 **컬럼 수 동일 · 데이터 타입 호환** 을 요구하고 **`ORDER BY` 는 마지막 쿼리에만** 허용한다. 실무 튜닝 원칙은 **(1) `UNION` 보다 `UNION ALL` 우선 고려 (2) `NOT IN` 은 `NOT EXISTS` 로 대체 (3) JOIN 키에 복합 인덱스 설계 (4) `SELECT *` 보다 필요한 컬럼만** 이다.

#### 자주 나오는 오답 패턴

1. **INNER JOIN 과 LEFT JOIN 결과 동일 주장** — 틀림. **왼쪽 테이블에 일치 행이 없는 오른쪽 행** 은 INNER 에서 제외되지만 LEFT 에서는 NULL 채워 포함. 예: 사원 0명 부서는 INNER JOIN 결과에서 누락, LEFT JOIN 에서는 표시.
2. **`WHERE col = NULL` 로 NULL 비교** — NULL 은 `=` 로 비교 불가. **`IS NULL` / `IS NOT NULL`** 사용.
3. **`NOT IN (SELECT col FROM ...)` 에서 col 이 NULL 포함** — 전체 결과 **공집합(빈 결과)**. NULL 이 하나라도 있으면 `NOT IN` 은 UNKNOWN 으로 평가되어 모두 탈락. **`NOT EXISTS`** 로 대체.
4. **집합연산자 양쪽 컬럼 수 다름** — 오류. `SELECT a, b UNION SELECT c` → "query block has incorrect number of result columns" 오류. 양쪽 컬럼 수·타입 일치 필수.
5. **UNION 으로 중복 포함 합집합 기대** — UNION 은 **중복 제거**. 중복을 그대로 유지하려면 **UNION ALL**.
6. **외부 조인에서 `ON` 조건과 `WHERE` 조건 혼동** — `LEFT JOIN B ON A.id=B.id AND B.status='A'` 와 `LEFT JOIN B ON A.id=B.id WHERE B.status='A'` 는 결과 다름. WHERE 는 외부 조인 이후 필터라 NULL 행을 제거해 INNER JOIN 처럼 동작.

#### 코드 예시 G — INNER JOIN / USING / NATURAL JOIN

```sql
-- JOIN 코드 예시 G: INNER JOIN (표준 · USING · NATURAL)

-- 1) 표준 ANSI JOIN (ON 절) - 최권장
SELECT e.EMPNO, e.ENAME, d.DNAME, d.LOC
FROM   EMP e
INNER JOIN DEPT d ON e.DEPTNO = d.DEPTNO;
-- INNER 키워드 생략 가능: FROM EMP e JOIN DEPT d ON ...

-- 2) USING 절 (동일 컬럼명 한 줄 표기)
SELECT EMPNO, ENAME, DNAME, LOC
FROM   EMP JOIN DEPT USING (DEPTNO);
-- → USING 안에 쓴 컬럼은 테이블 별칭 붙이면 오류 (DEPTNO 단독 사용)

-- 3) NATURAL JOIN (동명 컬럼 자동 매칭 - 위험)
SELECT EMPNO, ENAME, DNAME
FROM   EMP NATURAL JOIN DEPT;
-- → EMP.DEPTNO = DEPT.DEPTNO 자동 매칭
-- → 주의: 의도치 않은 동명 컬럼(예: MGR_ID) 이 있으면 잘못 매칭됨 → 권장 X

-- 4) 구식 조인 (WHERE 절 · Oracle 구 표기)
SELECT e.EMPNO, e.ENAME, d.DNAME
FROM   EMP e, DEPT d
WHERE  e.DEPTNO = d.DEPTNO;
-- → 권장 X (ANSI JOIN 표준 사용)

-- 5) 3개 테이블 조인 (EMP + DEPT + SALGRADE)
SELECT e.ENAME, d.DNAME, s.GRADE
FROM   EMP e
JOIN   DEPT d     ON e.DEPTNO = d.DEPTNO
JOIN   SALGRADE s ON e.SAL BETWEEN s.LOSAL AND s.HISAL;
-- → 비동등 조인(BETWEEN) + 동등 조인 복합

-- 6) JOIN + WHERE + ORDER BY 종합
SELECT e.EMPNO, e.ENAME, e.SAL, d.DNAME
FROM   EMP e
JOIN   DEPT d ON e.DEPTNO = d.DEPTNO
WHERE  e.SAL >= 2000
   AND d.LOC = 'SEOUL'
ORDER BY e.SAL DESC;
```

#### 코드 예시 H — OUTER JOIN (LEFT / RIGHT / FULL)

```sql
-- JOIN 코드 예시 H: 외부 조인 3종

-- 1) LEFT OUTER JOIN (왼쪽 전체 유지)
SELECT d.DEPTNO, d.DNAME, e.EMPNO, e.ENAME
FROM   DEPT d
LEFT OUTER JOIN EMP e ON d.DEPTNO = e.DEPTNO
ORDER BY d.DEPTNO;
-- → 사원이 없는 부서도 표시 (EMPNO/ENAME 은 NULL)
-- → OUTER 키워드 생략 가능: LEFT JOIN

-- 2) LEFT JOIN + COUNT (부서별 사원 수 · 0 포함)
SELECT d.DEPTNO, d.DNAME, COUNT(e.EMPNO) AS EMP_CNT
FROM   DEPT d
LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO
GROUP BY d.DEPTNO, d.DNAME
ORDER BY d.DEPTNO;
-- → COUNT(e.EMPNO) 은 NULL 제외하므로 사원 없는 부서는 0

-- 3) RIGHT OUTER JOIN (오른쪽 전체 유지)
SELECT d.DNAME, e.ENAME
FROM   EMP e
RIGHT OUTER JOIN DEPT d ON e.DEPTNO = d.DEPTNO;
-- → DEPT 전체 + EMP 매칭 (LEFT 와 테이블 순서만 다름)

-- 4) FULL OUTER JOIN (양쪽 모두 유지)
SELECT d.DEPTNO AS D_NO, d.DNAME, e.EMPNO, e.ENAME
FROM   DEPT d
FULL OUTER JOIN EMP e ON d.DEPTNO = e.DEPTNO;
-- → 사원 없는 부서 + 부서 없는 사원 모두 표시
-- → MySQL 은 FULL OUTER JOIN 미지원 → LEFT JOIN UNION RIGHT JOIN 으로 구현

-- 5) MySQL 에서 FULL OUTER JOIN 흉내 (UNION)
-- SELECT d.DEPTNO, d.DNAME, e.EMPNO, e.ENAME
-- FROM DEPT d LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO
-- UNION
-- SELECT d.DEPTNO, d.DNAME, e.EMPNO, e.ENAME
-- FROM DEPT d RIGHT JOIN EMP e ON d.DEPTNO = e.DEPTNO;

-- 6) Oracle 구식 외부 조인 (+) — 권장 X · 문제에서 나올 수 있음
SELECT d.DNAME, e.ENAME
FROM   DEPT d, EMP e
WHERE  d.DEPTNO = e.DEPTNO(+);    -- EMP 쪽에 (+) → LEFT OUTER JOIN 효과 (DEPT 기준)

-- 7) ON 조건 vs WHERE 조건 함정 (외부 조인)
-- (A) ON 에 조건 추가 → 외부 조인 유지
SELECT d.DEPTNO, d.DNAME, e.EMPNO, e.ENAME
FROM   DEPT d
LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO AND e.JOB = 'MANAGER';
-- → MANAGER 없는 부서도 표시 (EMP 컬럼 NULL)

-- (B) WHERE 에 조건 → 외부 조인 무효화 (INNER JOIN 처럼)
-- SELECT ...
-- FROM DEPT d LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO
-- WHERE e.JOB = 'MANAGER';
-- → WHERE 가 NULL 행 제거 → MANAGER 있는 부서만
```

#### 코드 예시 I — CROSS / SELF JOIN

```sql
-- JOIN 코드 예시 I: CROSS · SELF JOIN

-- 1) CROSS JOIN (카티션 곱 · 모든 조합)
SELECT e.ENAME, d.DNAME
FROM   EMP e
CROSS JOIN DEPT d;
-- → EMP 14행 × DEPT 4행 = 56행
-- → 조인 조건 없음 · 모든 조합 · 실무에선 거의 안 쓰임 (생성된 달력 테이블 등에만 사용)

-- 2) 구식 CROSS JOIN (, 컴마 · 조건 없는 WHERE)
-- SELECT e.ENAME, d.DNAME FROM EMP e, DEPT d;
-- → 조건 빠뜨리면 사고: 100만 × 100만 = 1조 행 전개

-- 3) SELF JOIN — 상사 이름 찾기 (자기 참조 FK)
SELECT e.EMPNO, e.ENAME AS 사원, m.ENAME AS 상사
FROM   EMP e
LEFT JOIN EMP m ON e.MGR = m.EMPNO;
-- → 같은 EMP 테이블을 e(사원)·m(상사) 로 두 번 참조
-- → LEFT 로 PRESIDENT(상사 없음) 도 포함

-- 4) SELF JOIN — 같은 부서의 사원끼리 페어
SELECT e1.ENAME AS EMP1, e2.ENAME AS EMP2, e1.DEPTNO
FROM   EMP e1
JOIN   EMP e2 ON e1.DEPTNO = e2.DEPTNO
              AND e1.EMPNO < e2.EMPNO                -- 중복 페어 제거
ORDER BY e1.DEPTNO, e1.EMPNO;

-- 5) SELF JOIN — 계층 구조 탐색 (사원 - 상사 - 차상사)
SELECT e.ENAME AS 사원, m1.ENAME AS 상사, m2.ENAME AS 차상사
FROM   EMP e
LEFT JOIN EMP m1 ON e.MGR = m1.EMPNO
LEFT JOIN EMP m2 ON m1.MGR = m2.EMPNO;
```

#### 코드 예시 J — 서브쿼리 (단일행·다중행·다중컬럼)

```sql
-- 서브쿼리 코드 예시 J: 단일행·다중행·다중컬럼

-- 1) 단일행 서브쿼리 (전체 평균 급여보다 많이 받는 사원)
SELECT EMPNO, ENAME, SAL
FROM   EMP
WHERE  SAL > (SELECT AVG(SAL) FROM EMP);
-- → 서브쿼리가 단일 값(평균) 반환 → 비교 연산자 > 사용

-- 2) 단일행 서브쿼리 (SMITH 와 같은 부서에 소속된 사원)
SELECT EMPNO, ENAME, DEPTNO
FROM   EMP
WHERE  DEPTNO = (SELECT DEPTNO FROM EMP WHERE ENAME = 'SMITH');
-- → 서브쿼리 1행 1값 → = 사용
-- → 주의: SMITH 가 2명이면 "single-row subquery returns more than one row" 오류

-- 3) 다중행 서브쿼리 (IN) — 'SEOUL'/'BUSAN' 위치 부서의 사원
SELECT EMPNO, ENAME, DEPTNO
FROM   EMP
WHERE  DEPTNO IN (SELECT DEPTNO FROM DEPT WHERE LOC IN ('SEOUL', 'BUSAN'));

-- 4) 다중행 서브쿼리 (ANY / SOME) — 부서 30 사원 중 누구보다도 높은 급여
SELECT EMPNO, ENAME, SAL
FROM   EMP
WHERE  SAL > ANY (SELECT SAL FROM EMP WHERE DEPTNO = 30);
-- → 서브쿼리 결과 중 하나라도 초과하면 TRUE (최솟값보다 크면 OK)

-- 5) 다중행 서브쿼리 (ALL) — 부서 30 사원 모두보다 높은 급여
SELECT EMPNO, ENAME, SAL
FROM   EMP
WHERE  SAL > ALL (SELECT SAL FROM EMP WHERE DEPTNO = 30);
-- → 모두 초과 (최댓값보다 크면 OK)

-- 6) 다중컬럼 서브쿼리 (Pair-wise) — 부서·직무 조합이 SCOTT 과 동일한 사원
SELECT EMPNO, ENAME, DEPTNO, JOB
FROM   EMP
WHERE  (DEPTNO, JOB) = (SELECT DEPTNO, JOB FROM EMP WHERE ENAME = 'SCOTT');

-- 7) 다중컬럼 서브쿼리 (IN · 다수 조합)
SELECT EMPNO, ENAME, DEPTNO, SAL
FROM   EMP
WHERE  (DEPTNO, JOB) IN (SELECT DEPTNO, JOB FROM EMP WHERE SAL >= 5000);
-- → 부서+직무 조합이 "고액 연봉자 조합" 과 일치하는 사원 전체

-- 8) NOT IN 함정 - NULL 포함 시 전체 FALSE
SELECT EMPNO, ENAME FROM EMP
WHERE  EMPNO NOT IN (SELECT MGR FROM EMP);
-- → EMP.MGR 에 NULL 있으면 (PRESIDENT) → 결과 공집합 함정
-- → 안전한 버전:
SELECT EMPNO, ENAME FROM EMP
WHERE  EMPNO NOT IN (SELECT MGR FROM EMP WHERE MGR IS NOT NULL);
-- → 더 안전: NOT EXISTS 로 대체 (다음 예시 참조)
```

#### 코드 예시 K — 상관 서브쿼리 / EXISTS

```sql
-- 서브쿼리 코드 예시 K: 상관 서브쿼리 · EXISTS

-- 1) 상관 서브쿼리 (Correlated) — 자기 부서 평균보다 많이 받는 사원
SELECT e1.EMPNO, e1.ENAME, e1.DEPTNO, e1.SAL
FROM   EMP e1
WHERE  e1.SAL > (
           SELECT AVG(e2.SAL)
           FROM   EMP e2
           WHERE  e2.DEPTNO = e1.DEPTNO                -- 외부 e1 참조 (상관!)
       );
-- → 행 단위로 외부 쿼리가 실행될 때마다 서브쿼리도 실행 → 행 수 N 번 반복

-- 2) EXISTS (비상관 · 존재 확인)
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  EXISTS (SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO);
-- → 사원이 한 명이라도 있는 부서만
-- → SELECT 1 은 관례 (어떤 값을 반환하든 존재만 확인)

-- 3) NOT EXISTS (존재하지 않는)
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  NOT EXISTS (SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO);
-- → 사원이 아무도 없는 부서 (NOT IN 함정 피함)

-- 4) EXISTS 의 첫 매치 중단 (성능 이점)
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  EXISTS (
           SELECT 1 FROM EMP e
           WHERE  e.DEPTNO = d.DEPTNO AND e.SAL > 3000
       );
-- → 조건 맞는 사원 1명만 찾으면 다음 부서로 넘어감 → IN 보다 빠를 수 있음

-- 5) IN vs EXISTS 비교 (동일 결과 · 성능 차이)
-- IN 버전
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  d.DEPTNO IN (SELECT DEPTNO FROM EMP);

-- EXISTS 버전 (동일 결과)
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  EXISTS (SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO);
-- → 현대 옵티마이저는 대부분 자동 변환하지만, 대용량에서 차이 날 수 있음
-- → 일반 원칙: 외부 쿼리가 크고 서브쿼리가 작으면 IN,
--             외부 쿼리가 작고 서브쿼리가 크면 EXISTS 가 유리

-- 6) 스칼라 서브쿼리 (SELECT 절)
SELECT e.EMPNO, e.ENAME,
       (SELECT d.DNAME FROM DEPT d WHERE d.DEPTNO = e.DEPTNO) AS DNAME,
       (SELECT COUNT(*) FROM EMP e2 WHERE e2.DEPTNO = e.DEPTNO) AS DEPT_SIZE
FROM   EMP e;
-- → SELECT 절 서브쿼리는 각 행마다 1번 실행 · 1행 1컬럼 반환 필수

-- 7) 인라인 뷰 (FROM 절 서브쿼리)
SELECT dept_agg.DEPTNO, dept_agg.AVG_SAL, d.DNAME
FROM   (SELECT DEPTNO, AVG(SAL) AS AVG_SAL FROM EMP GROUP BY DEPTNO) dept_agg
JOIN   DEPT d ON dept_agg.DEPTNO = d.DEPTNO
WHERE  dept_agg.AVG_SAL >= 2000;
-- → FROM 절 서브쿼리 = 인라인 뷰 = 임시 뷰

-- 8) WITH 절 (CTE · Common Table Expression)
WITH DEPT_AVG AS (
    SELECT DEPTNO, AVG(SAL) AS AVG_SAL
    FROM   EMP
    GROUP BY DEPTNO
)
SELECT e.EMPNO, e.ENAME, e.SAL, da.AVG_SAL
FROM   EMP e
JOIN   DEPT_AVG da ON e.DEPTNO = da.DEPTNO
WHERE  e.SAL > da.AVG_SAL;
-- → 인라인 뷰 대체 · 가독성 높음 · 여러 번 참조 가능
```

#### 코드 예시 L — 집합연산자 (UNION / UNION ALL / INTERSECT / MINUS)

```sql
-- 집합연산자 코드 예시 L: UNION · UNION ALL · INTERSECT · MINUS/EXCEPT

-- 1) UNION (중복 제거 합집합)
SELECT EMPNO, ENAME FROM EMP WHERE DEPTNO = 10
UNION
SELECT EMPNO, ENAME FROM EMP WHERE DEPTNO = 20
ORDER BY EMPNO;                  -- ORDER BY 는 마지막 쿼리에만 붙음
-- → 중복 제거 (정렬/해시 수행 → 비용 큼)

-- 2) UNION ALL (중복 유지 · 빠름)
SELECT EMPNO, ENAME FROM EMP WHERE DEPTNO = 10
UNION ALL
SELECT EMPNO, ENAME FROM EMP WHERE SAL >= 3000;
-- → 부서 10 + 고액자 = 중복 가능 (예: 부서 10 이면서 고액)

-- 3) INTERSECT (교집합)
SELECT EMPNO, ENAME FROM EMP WHERE DEPTNO = 10
INTERSECT
SELECT EMPNO, ENAME FROM EMP WHERE SAL >= 2500;
-- → 부서 10 AND 급여 2500 이상 (JOIN AND 로 바꿀 수 있음)
-- → MySQL: 8.0.31+ 부터 지원

-- 4) MINUS (Oracle 차집합)
SELECT DEPTNO FROM DEPT                -- 모든 부서
MINUS
SELECT DISTINCT DEPTNO FROM EMP;       -- 사원이 있는 부서
-- → 사원이 한 명도 없는 부서

-- 5) EXCEPT (표준 · SQL Server · PostgreSQL · MySQL 8.0+)
-- SELECT DEPTNO FROM DEPT
-- EXCEPT
-- SELECT DISTINCT DEPTNO FROM EMP;

-- 6) 타입 호환 규칙 (컬럼 수·타입 일치)
-- 오류: 컬럼 수 다름
-- SELECT EMPNO, ENAME FROM EMP UNION SELECT DEPTNO FROM DEPT;  -- ERROR

-- 올바른 사용: 같은 수·호환 타입
SELECT EMPNO AS ID, ENAME AS NAME, 'EMP' AS KIND FROM EMP
UNION ALL
SELECT DEPTNO,       DNAME,        'DEPT'        FROM DEPT
ORDER BY KIND, ID;
-- → 두 테이블을 "ID/NAME/KIND" 동일 스키마로 통합

-- 7) UNION vs UNION ALL 선택 기준
-- UNION     : 중복 제거 필요 · 소규모 결과
-- UNION ALL : 중복 허용 · 대규모 · 성능 우선 → 기본 선택

-- 8) 다중 쿼리 집합연산자 체인
SELECT EMPNO FROM EMP WHERE DEPTNO = 10
UNION
SELECT EMPNO FROM EMP WHERE JOB = 'CLERK'
MINUS
SELECT EMPNO FROM EMP WHERE SAL > 5000;
-- → 부서10 ∪ CLERK − 고액자 · 순서대로 평가 (위→아래)
```

#### 코드 예시 M — 종합 (JOIN + 서브쿼리 + 집합연산자)

```sql
-- 종합 코드 예시 M: JOIN + 서브쿼리 + 집합연산자 조합

-- 문제: 각 부서별 평균 급여보다 많이 받는 사원의 이름·부서명·급여,
--      단, 부서 이름이 'SALES' 또는 'RESEARCH' 인 부서에 한정하고,
--      결과를 급여 내림차순으로 정렬

-- 방법 1: 상관 서브쿼리 + JOIN
SELECT e.ENAME, d.DNAME, e.SAL
FROM   EMP e
JOIN   DEPT d ON e.DEPTNO = d.DEPTNO
WHERE  e.SAL > (SELECT AVG(e2.SAL) FROM EMP e2 WHERE e2.DEPTNO = e.DEPTNO)
   AND d.DNAME IN ('SALES', 'RESEARCH')
ORDER BY e.SAL DESC;

-- 방법 2: WITH 절 (CTE) 로 가독성 향상
WITH DEPT_AVG AS (
    SELECT DEPTNO, AVG(SAL) AS AVG_SAL FROM EMP GROUP BY DEPTNO
),
TARGET_DEPT AS (
    SELECT DEPTNO, DNAME FROM DEPT WHERE DNAME IN ('SALES', 'RESEARCH')
)
SELECT e.ENAME, td.DNAME, e.SAL
FROM   EMP e
JOIN   TARGET_DEPT td ON e.DEPTNO = td.DEPTNO
JOIN   DEPT_AVG    da ON e.DEPTNO = da.DEPTNO
WHERE  e.SAL > da.AVG_SAL
ORDER BY e.SAL DESC;

-- 방법 3: 집합연산자로 대체 (SALES 사원 ∪ RESEARCH 사원 후 필터)
SELECT e.ENAME, 'SALES' AS DNAME, e.SAL FROM EMP e
JOIN DEPT d ON e.DEPTNO = d.DEPTNO
WHERE d.DNAME = 'SALES'
  AND e.SAL > (SELECT AVG(SAL) FROM EMP WHERE DEPTNO = d.DEPTNO)
UNION ALL
SELECT e.ENAME, 'RESEARCH', e.SAL FROM EMP e
JOIN DEPT d ON e.DEPTNO = d.DEPTNO
WHERE d.DNAME = 'RESEARCH'
  AND e.SAL > (SELECT AVG(SAL) FROM EMP WHERE DEPTNO = d.DEPTNO)
ORDER BY SAL DESC;
```

## 기출·변형 문제

> **저작권 안내**: 본 문제는 실제 기출 문제의 직접 인용이 아니며, 공식 출제기준 수행준거 문장과 필기 자료 기반으로 **변형·합성** 한 학습용 문제입니다.

### 문제 1 (인덱스 생성 DDL — 코드 작성형)

**물음**: 다음 조건을 만족하는 인덱스를 생성하는 DDL 을 Oracle 기준으로 작성하시오.

- (1) `MEMBER` 테이블의 `EMAIL` 컬럼에 **중복을 허용하지 않는** 인덱스 `IDX_MEMBER_EMAIL` 생성
- (2) `ORDERS` 테이블의 `CUST_ID` + `ORDER_DATE` **복합 인덱스** `IDX_ORDERS_CUST_DATE` 생성 (ORDER_DATE 는 내림차순)
- (3) `MEMBER` 테이블의 `UPPER(NAME)` **함수 기반 인덱스** `IDX_MEMBER_NAME_UP` 생성

**모범답안**:

```sql
-- (1) UNIQUE 인덱스
CREATE UNIQUE INDEX IDX_MEMBER_EMAIL
    ON MEMBER (EMAIL);

-- (2) 복합 인덱스 (정렬 방향 명시)
CREATE INDEX IDX_ORDERS_CUST_DATE
    ON ORDERS (CUST_ID, ORDER_DATE DESC);

-- (3) 함수 기반 인덱스
CREATE INDEX IDX_MEMBER_NAME_UP
    ON MEMBER (UPPER(NAME));
```

**채점 키워드**: `CREATE UNIQUE INDEX`, `복합 인덱스 컬럼 순서`, `DESC 정렬`, `함수 기반 인덱스 UPPER()`, 인덱스명 네이밍 관례(`IDX_테이블_컬럼`)

**해설**: (1) **UNIQUE 인덱스** 는 인덱스와 UNIQUE 제약조건을 동시에 제공해, 이메일 중복 INSERT 를 차단한다. (2) 복합 인덱스는 **선행 컬럼 원칙**에 따라 `WHERE CUST_ID = ?` 또는 `WHERE CUST_ID = ? AND ORDER_DATE = ?` 에 사용 가능하다. `ORDER_DATE DESC` 는 "최근 주문부터" 조회가 많을 때 유리. (3) 함수 기반 인덱스는 `WHERE UPPER(NAME) = 'KIM'` 같은 수식 조건에 사용. 필기 `2_2_4_인덱스` 의 복합 인덱스 · 함수 기반 인덱스 절 참조.

**출처**: 공식 출제기준 5-2 수행준거 1 기반 변형 / 필기 `2_2_4_인덱스` 기반.

### 문제 2 (JOIN 작성 + 결과 해석)

**물음**: 부서 테이블(`DEPT(DEPTNO, DNAME)` 4행) 과 사원 테이블(`EMP(EMPNO, ENAME, DEPTNO)` 10행) 이 있을 때, **모든 부서 (사원이 없는 부서 포함) 의 이름과 해당 부서의 사원 수** 를 출력하는 SQL 을 작성하시오. 단, 사원이 없는 부서는 `EMP_CNT` 를 **0** 으로 표시해야 한다.

**모범답안**:

```sql
SELECT d.DEPTNO, d.DNAME, COUNT(e.EMPNO) AS EMP_CNT
FROM   DEPT d
LEFT OUTER JOIN EMP e ON d.DEPTNO = e.DEPTNO
GROUP BY d.DEPTNO, d.DNAME
ORDER BY d.DEPTNO;
```

**채점 키워드**: `LEFT OUTER JOIN`, `COUNT(e.EMPNO)`(NULL 제외해서 0 나옴), `GROUP BY d.DEPTNO, d.DNAME`, `ORDER BY`, 외부 조인 필요성

**해설**: **INNER JOIN 을 쓰면 사원이 없는 부서는 결과에서 누락** 된다. `LEFT OUTER JOIN` 으로 DEPT 전체를 유지하고, 사원이 없으면 `e.EMPNO = NULL` 이 된다. `COUNT(e.EMPNO)` 는 NULL 을 제외하므로 **0 이 올바르게 나온다**. 만약 `COUNT(*)` 로 쓰면 NULL 행도 1로 세어 **항상 최소 1** 이 되는 함정이 있다. 필기 `2_2_2_조인_서브쿼리` 의 OUTER JOIN 절 참조.

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_2_조인_서브쿼리` 기반.

### 문제 3 (서브쿼리 — 평균 급여 비교)

**물음**: 자신이 속한 **부서의 평균 급여보다 많이 받는 사원** 의 사원번호, 이름, 부서번호, 급여를 조회하는 SQL 을 **상관 서브쿼리** 로 작성하시오.

**모범답안**:

```sql
SELECT e1.EMPNO, e1.ENAME, e1.DEPTNO, e1.SAL
FROM   EMP e1
WHERE  e1.SAL > (
           SELECT AVG(e2.SAL)
           FROM   EMP e2
           WHERE  e2.DEPTNO = e1.DEPTNO    -- 외부 e1 참조 (상관)
       )
ORDER BY e1.DEPTNO, e1.SAL DESC;
```

**채점 키워드**: `상관 서브쿼리(Correlated Subquery)`, `외부 쿼리 컬럼 참조`, `행 단위 반복 실행`, `AVG(SAL)`, `e1/e2 별칭 구분`

**해설**: **전체 평균** 이 아닌 **각 사원이 속한 부서의 평균** 과 비교해야 하므로, 서브쿼리가 **외부 쿼리의 현재 행(`e1.DEPTNO`)** 을 참조하는 **상관 서브쿼리** 가 필요하다. 외부 쿼리 각 행마다 서브쿼리가 재평가되어, 해당 사원의 부서 평균을 계산한다. WITH 절(CTE) 로도 동일 효과 가능(`WITH DEPT_AVG AS (SELECT DEPTNO, AVG(SAL) FROM EMP GROUP BY DEPTNO)`). 필기 `2_2_2_조인_서브쿼리` 상관 서브쿼리 절 참조.

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_2_조인_서브쿼리` 기반.

### 문제 4 (EXISTS vs IN 비교 — 약술형)

**물음**: 다음 두 SQL 은 결과가 동일하지만 내부 동작이 다르다. **`EXISTS`** 와 **`IN`** 의 동작·성능 차이를 3가지 관점에서 설명하시오.

```sql
-- (A) IN
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  d.DEPTNO IN (SELECT DEPTNO FROM EMP);

-- (B) EXISTS
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  EXISTS (SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO);
```

**모범답안**:

1. **동작 방식**: `IN` 은 서브쿼리 결과를 **집합으로 만든 후** 외부 쿼리의 값이 그 집합에 속하는지 비교한다. `EXISTS` 는 **외부 쿼리 각 행마다** 서브쿼리를 실행해 **일치 행이 존재하는지만 확인** 하며, **첫 번째 매치에서 즉시 중단(short-circuit)** 한다.
2. **성능**: 외부 쿼리가 작고 서브쿼리가 크면 **`EXISTS` 가 유리** (첫 매치 중단). 외부 쿼리가 크고 서브쿼리가 작으면 `IN` 이 유리(해시 조인으로 처리). 현대 옵티마이저는 상당수 자동 변환한다.
3. **NULL 취약성**: `NOT IN` 은 서브쿼리 결과에 **NULL 이 하나라도 있으면 전체 FALSE** 를 반환해 결과가 공집합이 되는 함정이 있다. `NOT EXISTS` 는 NULL 안전하다. 따라서 NULL 가능 컬럼 비교 시 **`NOT EXISTS` 사용이 권장** 된다.

**채점 키워드**: `집합 비교 vs 존재 확인`, `short-circuit(첫 매치 중단)`, `NULL 취약성`, `NOT IN → NOT EXISTS 대체`, `옵티마이저 자동 변환`

**해설**: 실기에서 가장 빈출되는 서브쿼리 비교 문제. 필기 `2_2_2_조인_서브쿼리` 의 `EXISTS` vs `IN` 절이 정확한 근거. 특히 **`NOT IN + NULL → 공집합 함정**" 은 실무 버그의 단골 원인으로, 면접·구술 평가에서도 자주 묻는 포인트.

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_2_조인_서브쿼리` 기반.

### 문제 5 (UNION vs UNION ALL — 비교형)

**물음**: 다음 두 SQL 의 결과 **행 수** 와 **성능 차이** 를 설명하시오. 샘플 데이터는 `EMP_2020` 5행, `EMP_2021` 7행, 중복 사원(양쪽에 모두 존재) 3명이다.

```sql
-- (A) UNION
SELECT EMPNO, ENAME FROM EMP_2020
UNION
SELECT EMPNO, ENAME FROM EMP_2021;

-- (B) UNION ALL
SELECT EMPNO, ENAME FROM EMP_2020
UNION ALL
SELECT EMPNO, ENAME FROM EMP_2021;
```

**모범답안**:

- **(A) UNION 결과 행 수**: `5 + 7 − 3(중복) = 9행`. **중복 제거** 를 위해 DBMS 가 **정렬(Sort) 또는 해시(Hash) 연산** 을 수행하므로 대용량에서 비용이 크다.
- **(B) UNION ALL 결과 행 수**: `5 + 7 = 12행`. 중복 그대로 유지. 별도 정렬/해시 없이 **단순 결합** 이므로 매우 빠르다.
- **선택 기준**: 비즈니스 요구상 중복이 의미 있거나(감사 로그 통합 등), 논리적으로 중복이 없다고 확신하는 경우(부서 10 사원 + 부서 20 사원) 에는 **`UNION ALL` 을 기본** 으로 쓴다. `UNION` 은 **명시적으로 중복 제거가 필요** 할 때만.

**채점 키워드**: `중복 제거 여부`, `정렬/해시 비용`, `UNION ALL 이 성능 우수`, `행 수 계산(5+7−3=9 / 5+7=12)`, 선택 기준

**해설**: 실기 단골 비교형 문제. 필기 `2_2_1_집합연산자` 의 UNION/UNION ALL 절이 근거. 대용량 DW 에서 **`UNION ALL + GROUP BY`** 로 중복 제거하는 패턴도 빈출(해시 방식이 더 빠른 경우).

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_1_집합연산자` 기반.

### 문제 6 (CTAS + VIEW 생성)

**물음**: 다음 두 과제를 수행하는 DDL 을 작성하시오.

- (1) EMP 테이블에서 `SAL >= 3000` 인 고액 연봉자만 뽑아 새 테이블 `EMP_HIGH` 를 **CTAS** 로 생성 (구조·데이터 복사)
- (2) EMP 와 DEPT 를 조인해 `EMPNO · ENAME · DNAME · SAL` 을 보여주는 뷰 `V_EMP_DEPT` 를 생성하되, 이 뷰를 통한 DML 을 **전면 차단**

**모범답안**:

```sql
-- (1) CTAS
CREATE TABLE EMP_HIGH AS
SELECT EMPNO, ENAME, SAL, DEPTNO
FROM   EMP
WHERE  SAL >= 3000;

-- 제약조건은 복사되지 않으므로 PK 재추가
ALTER TABLE EMP_HIGH ADD CONSTRAINT PK_EMP_HIGH PRIMARY KEY (EMPNO);

-- (2) 조회 전용 뷰
CREATE OR REPLACE VIEW V_EMP_DEPT AS
SELECT e.EMPNO, e.ENAME, d.DNAME, e.SAL
FROM   EMP e
JOIN   DEPT d ON e.DEPTNO = d.DEPTNO
WITH READ ONLY;
```

**채점 키워드**: `CREATE TABLE ... AS SELECT (CTAS)`, `제약조건 재추가`, `CREATE OR REPLACE VIEW`, `JOIN ON`, `WITH READ ONLY`, 뷰의 복합 뷰 성격

**해설**: CTAS 는 **NOT NULL 외 제약조건·인덱스가 복사되지 않으므로** `ALTER` 로 수동 재추가해야 한다. `WITH READ ONLY` 는 모든 DML 을 차단해 **조회 전용 뷰** 로 고정시킨다 — `WITH CHECK OPTION` 과 달리 UPDATE/INSERT/DELETE 자체가 불가능. JOIN 이 포함된 **복합 뷰** 라 DML 도 원래 제약이 있지만, 명시적으로 READ ONLY 를 붙여 의도를 문서화하는 것이 좋다. 필기 `2_2_3_뷰` 절 참조.

**출처**: 공식 출제기준 5-2 수행준거 2 기반 변형 / 필기 `2_2_3_뷰` 기반.

### 문제 7 (복합 인덱스 설계 — 설계 논리형)

**물음**: 다음 자주 실행되는 쿼리를 위해 `ORDERS` 테이블에 **복합 인덱스** 1개를 설계하시오. 컬럼 순서와 근거도 함께 설명하시오.

```sql
-- 자주 실행되는 쿼리
SELECT * FROM ORDERS
WHERE  CUST_ID = ?
   AND STATUS = 'PAID'
   AND ORDER_DATE >= ?;
```

**모범답안**:

```sql
CREATE INDEX IDX_ORDERS_CUST_STATUS_DATE
    ON ORDERS (CUST_ID, STATUS, ORDER_DATE);
```

**컬럼 순서 근거**:

1. **`CUST_ID` 먼저**: 고객별 조회가 가장 변별력 높은 조건(선택도 Selectivity 최고). 대부분 단일 고객이 전체의 극히 일부만 차지.
2. **`STATUS` 두 번째**: 등호 조건(`= 'PAID'`). 등호 조건 컬럼은 범위 조건 앞에 두는 것이 원칙.
3. **`ORDER_DATE` 마지막**: **범위 조건**(`>= ?`). 범위 조건은 가장 뒤에. 범위 조건 뒤의 컬럼은 인덱스에서 활용되지 않으므로(범위 이후는 정렬만) **범위 컬럼은 항상 최후미**.

**채점 키워드**: `선행 컬럼 원칙(Leading Column)`, `선택도(Selectivity)`, `등호 조건 우선 · 범위 조건 최후`, `CUST_ID → STATUS → ORDER_DATE 순서`, 복합 인덱스 설계

**해설**: 복합 인덱스 설계의 **3대 원칙** — (1) 선택도 높은 컬럼 우선, (2) 등호 조건 앞 · 범위 조건 뒤, (3) ORDER BY 에서도 사용될 순서 고려. 필기 `2_2_4_인덱스` 의 설계 원칙 절 참조. 만약 순서를 `(ORDER_DATE, CUST_ID, STATUS)` 로 두면 `WHERE CUST_ID = ?` 단독 조건에는 인덱스 활용이 불가능해 효율이 떨어진다.

**출처**: 공식 출제기준 5-2 수행준거 1 기반 변형 / 필기 `2_2_4_인덱스` 기반.

### 문제 8 (ON 조건 vs WHERE 조건 — 외부 조인 함정)

**물음**: 다음 두 SQL 의 결과 차이를 샘플로 설명하시오. `DEPT` 4개(10, 20, 30, 40), `EMP` 14행 중 MANAGER 는 3명(부서 10, 20, 30 에 각 1명, 부서 40 은 사원 없음).

```sql
-- (A) ON 조건
SELECT d.DEPTNO, d.DNAME, e.ENAME
FROM   DEPT d
LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO AND e.JOB = 'MANAGER';

-- (B) WHERE 조건
SELECT d.DEPTNO, d.DNAME, e.ENAME
FROM   DEPT d
LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO
WHERE  e.JOB = 'MANAGER';
```

**모범답안**:

- **(A) ON 조건**: `DEPT` 전체 4행 유지 + MANAGER 가 있는 부서 3개는 이름 채워짐, MANAGER 없는 부서 40 은 `ENAME = NULL`. **결과: 4행** (10 KING, 20 JONES, 30 BLAKE, 40 NULL — 예시).
- **(B) WHERE 조건**: `LEFT JOIN` 후에 `WHERE e.JOB = 'MANAGER'` 로 필터하므로, `e.JOB = NULL` 인 부서 40 이 **탈락** → **INNER JOIN 과 동일 결과**. **결과: 3행**.
- **핵심**: `LEFT OUTER JOIN` 의 **외부 테이블 조건은 반드시 `ON` 절에** 써야 외부 조인 효과가 유지된다. `WHERE` 에 쓰면 NULL 행이 제거되어 사실상 INNER JOIN 이 된다.

**채점 키워드**: `ON 조건 vs WHERE 조건`, `외부 조인의 NULL 보존`, `WHERE 의 NULL 제거 효과`, `LEFT JOIN → INNER JOIN 퇴행`, 샘플 행 계산

**해설**: 실기 단골 함정. 외부 조인을 쓰는 이유는 **"오른쪽 테이블이 없어도 왼쪽은 유지"** 인데, `WHERE e.COL = ?` 조건은 오른쪽 컬럼 NULL 을 FALSE 로 판정해 전부 걸러낸다. **외부 테이블(오른쪽)** 의 조건은 `ON` 절에, **내부 테이블(왼쪽)** 의 조건은 `WHERE` 절에 쓰는 것이 원칙. 필기 `2_2_2_조인_서브쿼리` 의 ON vs WHERE 절 참조.

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_2_조인_서브쿼리` 기반.

### 문제 9 (MINUS 로 누락 데이터 찾기)

**물음**: 모든 부서 중에서 **사원이 한 명도 배정되지 않은 부서** 의 부서번호와 부서명을 구하는 SQL 을 **집합연산자(MINUS 또는 EXCEPT)** 와 **NOT EXISTS** 2가지 방법으로 작성하시오.

**모범답안**:

```sql
-- 방법 1: MINUS (Oracle) / EXCEPT (표준)
SELECT DEPTNO, DNAME FROM DEPT
WHERE DEPTNO IN (
    SELECT DEPTNO FROM DEPT
    MINUS
    SELECT DISTINCT DEPTNO FROM EMP
);
-- 간단 버전 (MINUS 결과만)
-- SELECT DEPTNO FROM DEPT MINUS SELECT DISTINCT DEPTNO FROM EMP;

-- 방법 2: NOT EXISTS (NULL 안전)
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  NOT EXISTS (
           SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO
       );

-- 방법 3 (참고): NOT IN — NULL 함정 주의
-- SELECT DEPTNO, DNAME FROM DEPT
-- WHERE DEPTNO NOT IN (SELECT DEPTNO FROM EMP WHERE DEPTNO IS NOT NULL);
```

**채점 키워드**: `MINUS` / `EXCEPT`, `NOT EXISTS`, `NULL 안전성`, `NOT IN 함정 인식`, 대체 표현 가능

**해설**: 세 방법은 기본 의미는 같으나, **`NOT IN`** 은 서브쿼리 결과에 NULL 이 있으면 전체 공집합이 되는 함정 때문에 실무에선 **`NOT EXISTS`** 또는 **`MINUS/EXCEPT`** 가 안전하다. `MINUS` 는 Oracle 전용, 표준·SQL Server·PostgreSQL·MySQL 8.0+ 에선 `EXCEPT`. 필기 `2_2_1_집합연산자`, `2_2_2_조인_서브쿼리` 참조.

**출처**: 공식 출제기준 5-2 수행준거 3 기반 변형 / 필기 `2_2_1_집합연산자` + `2_2_2_조인_서브쿼리` 기반.

### 문제 10 (뷰 활용 + WITH CHECK OPTION)

**물음**: 부서 10 의 사원만 조회·수정할 수 있는 뷰 `V_EMP_10` 을 생성하시오. 이 뷰를 통해 다른 부서(예: `DEPTNO = 20`) 로 `UPDATE` 를 시도하면 차단되어야 한다.

**모범답안**:

```sql
CREATE OR REPLACE VIEW V_EMP_10 AS
SELECT EMPNO, ENAME, JOB, SAL, DEPTNO
FROM   EMP
WHERE  DEPTNO = 10
WITH CHECK OPTION CONSTRAINT CK_V_EMP_10;

-- 테스트
-- 통과: 같은 부서 내 수정
UPDATE V_EMP_10 SET SAL = 5000 WHERE EMPNO = 7839;
-- 차단: 다른 부서로 수정 시도 → ORA-01402
-- UPDATE V_EMP_10 SET DEPTNO = 20 WHERE EMPNO = 7839;
-- 차단: 다른 부서 사원 신규 INSERT → ORA-01402
-- INSERT INTO V_EMP_10 (EMPNO, ENAME, DEPTNO) VALUES (9999, 'NEW', 20);
```

**채점 키워드**: `CREATE OR REPLACE VIEW`, `WITH CHECK OPTION`, `CONSTRAINT 이름`, `ORA-01402`, 뷰 WHERE 조건 유지

**해설**: `WITH CHECK OPTION` 은 **뷰의 WHERE 조건을 위반하는 DML 을 차단** 한다. 즉 `DEPTNO = 10` 으로 정의된 뷰에서는 INSERT/UPDATE 후에도 여전히 `DEPTNO = 10` 을 만족해야 한다. 이를 통해 데이터 영역을 뷰 단위로 **파티셔닝(Partitioning)** 하는 효과를 얻을 수 있다. `WITH READ ONLY` 와 달리 **조건 맞는 DML 은 여전히 허용**. 필기 `2_2_3_뷰` 참조.

**출처**: 공식 출제기준 5-2 수행준거 2 기반 변형 / 필기 `2_2_3_뷰` 기반.

## 키워드 체크리스트

| 키워드 | 한 줄 정의 (10자 이내) |
|---|---|
| Index | 키+포인터 보조 구조 |
| B-Tree | 균형 트리, 범위 가능 |
| B+Tree | 리프 연결 리스트 |
| Hash Index | 등호만 O(1) |
| Bitmap Index | 저카디널 DW 용 |
| Clustered Index | 리프=데이터, 1개 |
| Non-Clustered | 리프=포인터, 다수 |
| Unique Index | 중복 금지 |
| Composite Index | 복합 컬럼 인덱스 |
| Function-Based | 수식 기반 인덱스 |
| Full-Text Index | 전문 검색 인덱스 |
| Partial Index | 조건부 인덱스 |
| Selectivity | 선택도(값 다양성) |
| Cardinality | 기수(고유값 수) |
| Leading Column | 선행 컬럼 원칙 |
| Full Table Scan | 전체 테이블 훑기 |
| Index Range Scan | 인덱스 범위 스캔 |
| Index Unique Scan | 유일 인덱스 1행 |
| EXPLAIN PLAN | 실행 계획 확인 |
| CREATE INDEX | 인덱스 생성 |
| DROP INDEX | 인덱스 삭제 |
| ALTER INDEX REBUILD | 재구축 |
| Write Penalty | 쓰기 비용 증가 |
| View | 가상 테이블 |
| Simple View | 단순 뷰, DML 가능 |
| Complex View | 복합 뷰, DML 제약 |
| Inline View | FROM 절 서브쿼리 |
| Materialized View | 구체화 뷰(저장) |
| REFRESH | 구체화 뷰 갱신 |
| REFRESH FAST | 증분 갱신 |
| REFRESH COMPLETE | 전체 재계산 |
| ON COMMIT | 커밋 시 자동 갱신 |
| ON DEMAND | 수동 갱신 |
| CTAS | CREATE TABLE AS SELECT |
| CREATE VIEW | 뷰 생성 DDL |
| OR REPLACE | 덮어쓰기 옵션 |
| FORCE | 참조 미존재 허용 |
| WITH CHECK OPTION | 조건 위반 DML 차단 |
| WITH READ ONLY | DML 전면 차단 |
| DROP VIEW | 뷰 삭제 |
| JOIN | 두 테이블 결합 |
| INNER JOIN | 교집합 조인 |
| LEFT OUTER JOIN | 왼쪽 전체 유지 |
| RIGHT OUTER JOIN | 오른쪽 전체 유지 |
| FULL OUTER JOIN | 양쪽 모두 유지 |
| CROSS JOIN | 카티션 곱 |
| SELF JOIN | 자기 참조 |
| NATURAL JOIN | 동명 컬럼 자동 |
| ON | 조인 조건 절 |
| USING | 동명 컬럼 한 줄 |
| Equi-Join | 동등 조인(=) |
| Non-Equi Join | 비동등 조인 |
| Oracle (+) | 구식 외부 조인 |
| Cartesian Product | 카티션 곱 |
| Nested Loop Join | 중첩 반복 조인 |
| Sort Merge Join | 정렬 병합 조인 |
| Hash Join | 해시 조인 |
| Subquery | 서브쿼리(내포) |
| Single-Row Subquery | 단일행 서브쿼리 |
| Multi-Row Subquery | 다중행 서브쿼리 |
| Multi-Column Subquery | 다중컬럼 서브쿼리 |
| Correlated Subquery | 상관 서브쿼리 |
| Scalar Subquery | 스칼라 서브쿼리 |
| IN | 다중행 포함 연산 |
| NOT IN | 다중행 비포함 |
| EXISTS | 존재 확인 |
| NOT EXISTS | 존재 부정 |
| ANY / SOME | 하나라도 만족 |
| ALL | 모두 만족 |
| WITH 절 | CTE · 공통 테이블 |
| CTE | Common Table Expr |
| UNION | 합집합 중복 제거 |
| UNION ALL | 합집합 중복 유지 |
| INTERSECT | 교집합 |
| MINUS | 차집합(Oracle) |
| EXCEPT | 차집합(표준) |
| NULL 비교 | IS NULL 사용 |
| NOT IN 함정 | NULL 시 공집합 |
| NVL / COALESCE | NULL → 기본값 |
| Semi-Join | 세미 조인(EXISTS) |
| Anti-Join | 안티 조인(NOT EXISTS) |
| Pair-wise 비교 | 다중컬럼 동시 비교 |
| USER_INDEXES | Oracle 인덱스 사전 |
| USER_VIEWS | Oracle 뷰 사전 |
| INFORMATION_SCHEMA | 표준 카탈로그 |
| pg_indexes | PostgreSQL 인덱스 |
| SHOW INDEX | MySQL 인덱스 조회 |
| sys.indexes | SQL Server 인덱스 |
| Fragmentation | 단편화 |
| OPTIMIZE TABLE | MySQL 재구축 |
| REINDEX | PostgreSQL 재구축 |
| Query Rewrite | 옵티마이저 재작성 |
| INCLUDE 컬럼 | 커버링 인덱스 |
| Covering Index | 인덱스만 스캔 |
| Index-Only Scan | 테이블 미접근 |
| 타입 호환 | 집합연산 전제 |
| ORDER BY 마지막 | 집합연산 규칙 |
| 뷰 독립성 | 스키마 변경 격리 |
| 뷰 보안 | 컬럼 은닉 |
| 뷰 단순성 | 재사용 가능 |

## 연습문제

### 연습문제 1 (인덱스 DDL 기본)

`CUSTOMER` 테이블의 `PHONE` 컬럼에 **비유일 인덱스** `IDX_CUST_PHONE` 을, `EMAIL` 컬럼에 **유일 인덱스** `UK_CUST_EMAIL` 을 생성하는 DDL 을 작성하시오.

<details>
<summary>정답 보기</summary>

```sql
CREATE INDEX IDX_CUST_PHONE ON CUSTOMER (PHONE);

CREATE UNIQUE INDEX UK_CUST_EMAIL ON CUSTOMER (EMAIL);
```

**채점 키워드**: `CREATE INDEX` (비유일 기본), `CREATE UNIQUE INDEX`, 네이밍 관례 `IDX_` / `UK_`

</details>

### 연습문제 2 (INNER JOIN 기본)

EMP 와 DEPT 를 조인해 사원번호, 사원이름, 부서이름을 부서이름 오름차순으로 조회하는 SQL 을 작성하시오. INNER JOIN 사용.

<details>
<summary>정답 보기</summary>

```sql
SELECT e.EMPNO, e.ENAME, d.DNAME
FROM   EMP e
INNER JOIN DEPT d ON e.DEPTNO = d.DEPTNO
ORDER BY d.DNAME ASC;
```

**채점 키워드**: `INNER JOIN ... ON`, `ORDER BY ... ASC`, 별칭 `e`/`d`

</details>

### 연습문제 3 (서브쿼리 + 집계)

각 부서별 **최고 급여자** 의 사원번호·이름·급여·부서번호를 조회하시오. (다중컬럼 서브쿼리 활용)

<details>
<summary>정답 보기</summary>

```sql
SELECT EMPNO, ENAME, SAL, DEPTNO
FROM   EMP
WHERE  (DEPTNO, SAL) IN (
           SELECT DEPTNO, MAX(SAL)
           FROM   EMP
           GROUP BY DEPTNO
       )
ORDER BY DEPTNO;
```

**채점 키워드**: `(DEPTNO, SAL) IN (...)` 다중컬럼, `GROUP BY + MAX(SAL)`, 부서별 최고

**설명**: 부서별 MAX 만 뽑으면 사원 식별이 안 되므로 **다중컬럼 `IN`** 으로 `(DEPTNO, MAX(SAL))` 조합이 맞는 행을 원본에서 찾아낸다. 공동 1위가 있으면 모두 반환.

</details>

### 연습문제 4 (LEFT JOIN + COUNT — 0 포함)

`CATEGORY(ID, NAME)` 4개, `PRODUCT(ID, NAME, CATEGORY_ID)` 10개가 있을 때, 카테고리별 상품 수를 **0 포함** 출력하시오.

<details>
<summary>정답 보기</summary>

```sql
SELECT c.ID, c.NAME, COUNT(p.ID) AS PRODUCT_CNT
FROM   CATEGORY c
LEFT JOIN PRODUCT p ON c.ID = p.CATEGORY_ID
GROUP BY c.ID, c.NAME
ORDER BY c.ID;
```

**채점 키워드**: `LEFT JOIN`, `COUNT(p.ID)` (NULL 제외 → 0), `GROUP BY c.ID, c.NAME`

**함정**: `COUNT(*)` 사용 시 상품 없는 카테고리도 1 로 계산됨(LEFT JOIN 으로 NULL 한 행이 남으므로). **`COUNT(p.ID)`** 처럼 **오른쪽 테이블의 NULL 불가 컬럼** 을 세야 0 이 나온다.

</details>

### 연습문제 5 (EXISTS · 존재하는 부서만)

사원이 **한 명 이상 배정된 부서** 의 부서번호·부서이름만 조회하시오. `EXISTS` 를 사용하시오.

<details>
<summary>정답 보기</summary>

```sql
SELECT d.DEPTNO, d.DNAME
FROM   DEPT d
WHERE  EXISTS (
           SELECT 1 FROM EMP e WHERE e.DEPTNO = d.DEPTNO
       )
ORDER BY d.DEPTNO;
```

**채점 키워드**: `EXISTS (SELECT 1 ...)`, `상관 서브쿼리 (e.DEPTNO = d.DEPTNO)`, 존재 확인

**대체**: `WHERE d.DEPTNO IN (SELECT DISTINCT DEPTNO FROM EMP)` 도 같은 결과. 옵티마이저가 대부분 상호 변환.

</details>

### 연습문제 6 (UNION vs UNION ALL 판단)

다음 시나리오 각각에 대해 `UNION` 과 `UNION ALL` 중 무엇을 써야 하는지 답하시오.

- (1) 올해(2026) 주문 + 작년(2025) 주문을 통합 조회 — 연도가 겹치지 않음
- (2) 부서 10 사원 + 급여 5000 이상 사원 — 중복 가능성 있음, 중복 제거 원함
- (3) 감사 로그 A 시스템 + B 시스템 — 같은 이벤트가 양쪽에 기록될 수 있고, **모두 봐야 함**
- (4) 이번 분기 주문 통계 + 작년 동분기 주문 통계 — 기수 레이블 컬럼으로 구분

<details>
<summary>정답 보기</summary>

| # | 시나리오 | 선택 | 근거 |
|---|---|---|---|
| (1) | 연도별 주문 통합 | **UNION ALL** | 연도가 겹치지 않으므로 중복 없음 → UNION 불필요 |
| (2) | 부서10 + 고액자 (중복 제거) | **UNION** | 중복 명시 제거 필요 |
| (3) | 감사 로그 양쪽 모두 표시 | **UNION ALL** | 중복도 데이터로서 의미 있음 (로그는 유실 금지) |
| (4) | 분기 레이블 붙인 통계 | **UNION ALL** | 레이블 컬럼으로 구분하므로 중복 없음 |

**채점 키워드**: 논리적 중복 가능성 판단, 성능(UNION ALL 우선), 감사/로그 도메인 특성

</details>

### 연습문제 7 (복합 인덱스 설계)

다음 쿼리들이 빈번할 때 `LOGS(USER_ID, EVENT_TYPE, EVENT_TS)` 테이블에 어떤 복합 인덱스 하나를 설계해야 모두 활용될까?

```sql
-- Q1: WHERE USER_ID = ? AND EVENT_TYPE = ?
-- Q2: WHERE USER_ID = ?
-- Q3: WHERE USER_ID = ? AND EVENT_TS >= ?
```

<details>
<summary>정답 보기</summary>

```sql
CREATE INDEX IDX_LOGS_USER_TYPE_TS
    ON LOGS (USER_ID, EVENT_TYPE, EVENT_TS);
```

**활용 여부**:

- Q1 (`USER_ID + EVENT_TYPE`): **활용 OK** — 선행 2컬럼 모두 사용
- Q2 (`USER_ID` 단독): **활용 OK** — 선행 컬럼만 사용해도 인덱스 범위 스캔
- Q3 (`USER_ID + EVENT_TS >=`): **활용 부분 OK** — `USER_ID` 까지 인덱스 사용, `EVENT_TS` 는 중간에 `EVENT_TYPE` 이 있어 활용 안 됨(선행 컬럼 건너뜀 불가)

**최적 해**: Q3 가 많다면 `(USER_ID, EVENT_TS, EVENT_TYPE)` 순서가 더 나을 수 있음. 그러나 단일 인덱스 설계 제약이 있으면 **가장 자주 실행되는 쿼리에 맞춰 선행 컬럼 결정** 이 원칙.

**채점 키워드**: 선행 컬럼 원칙, 건너뛴 컬럼 활용 불가, 복합 인덱스 ↔ 쿼리 패턴 매핑

</details>

### 연습문제 8 (종합 — JOIN + 서브쿼리 + 뷰)

(1) EMP 와 DEPT 를 LEFT JOIN 해 모든 부서의 `DEPTNO · DNAME · EMP_CNT · AVG_SAL` 을 보여주는 **뷰 `V_DEPT_STAT`** 를 생성하시오. (2) 그 뷰에서 `EMP_CNT >= 2` 인 부서만 조회하는 SQL 을 작성하시오. (3) 사원이 0명인 부서의 `DEPTNO` 만 **MINUS** 로 구하시오.

<details>
<summary>정답 보기</summary>

```sql
-- (1) 뷰 생성
CREATE OR REPLACE VIEW V_DEPT_STAT AS
SELECT d.DEPTNO,
       d.DNAME,
       COUNT(e.EMPNO) AS EMP_CNT,
       NVL(AVG(e.SAL), 0) AS AVG_SAL
FROM   DEPT d
LEFT JOIN EMP e ON d.DEPTNO = e.DEPTNO
GROUP BY d.DEPTNO, d.DNAME;

-- (2) 뷰 조회
SELECT DEPTNO, DNAME, EMP_CNT, AVG_SAL
FROM   V_DEPT_STAT
WHERE  EMP_CNT >= 2
ORDER BY EMP_CNT DESC;

-- (3) 사원 없는 부서 번호 (MINUS)
SELECT DEPTNO FROM DEPT
MINUS
SELECT DISTINCT DEPTNO FROM EMP;
```

**채점 키워드**: `CREATE OR REPLACE VIEW`, `LEFT JOIN`, `COUNT(e.EMPNO)` NULL 제외, `NVL(AVG, 0)`, `MINUS`, 복합 뷰(GROUP BY 포함)

**설명**: 뷰 `V_DEPT_STAT` 는 GROUP BY 를 포함한 **복합 뷰** 라 DML 불가지만, **SELECT 재사용** 측면에서 매우 유용하다. `NVL(AVG(e.SAL), 0)` 는 사원 없는 부서의 NULL 을 0 으로 대체(MySQL 은 `IFNULL` 또는 `COALESCE`). 사원 없는 부서는 방법 2 (EMP_CNT = 0) 로도 구할 수 있으나, MINUS 가 더 직관적이고 DISTINCT 효과도 자동 포함.

</details>
