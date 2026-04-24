---
title: "기본 SQL 작성"
subject: 정처산기
track: 실기
대영역: "SQL 활용"
대영역번호: 5
중영역: "기본 SQL 작성"
중영역번호: 1
slug: "5_1_기본_SQL_작성"
outline_path: "docs/정처산기/실기/정보처리실무.md"
수행준거수: 4
related_pilgi:
  - 2_1_1_DDL_Data_Definition_Language
  - 2_1_2_DML_Data_Manipulation_Language
  - 2_1_3_DCL_Data_Control_Language
  - 2_1_4_TCL_Transaction_Control_Language
related: []
prev: 4_3_라이브러리_활용.md
next: 5_2_고급_SQL_작성.md
est_read_min: 32
word_count_target: 8000
tags: ["정처산기", "실기", "SQL", "기본SQL"]
status: generated
generated_by: claude-opus-4-7
generated_at: "2026-04-25"
---

## 학습 목표

- **DDL(Data Definition Language)** — `CREATE` · `ALTER` · `DROP` · `TRUNCATE` · `RENAME` — 을 사용해 테이블(Table)의 구조를 정의·변경·삭제하고, **제약조건(Constraint) 6종 — PRIMARY KEY · FOREIGN KEY · UNIQUE · NOT NULL · CHECK · DEFAULT** — 을 테이블 생성 시점 또는 `ALTER TABLE ... ADD CONSTRAINT` 로 추가하는 SQL 을 실기 답안 블록(10~30줄) 으로 작성할 수 있다.
- **DML(Data Manipulation Language)** — `SELECT · INSERT · UPDATE · DELETE` — 을 사용해 한 개 테이블에 대해 데이터를 삽입·수정·삭제·조회하며, `SELECT` 의 6대 절(`SELECT · FROM · WHERE · GROUP BY · HAVING · ORDER BY`) 의 **논리적 처리 순서(FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY)** 를 근거로 조건식 · 집계 · 정렬이 적용된 SQL 을 작성할 수 있다.
- **DCL(Data Control Language)** 의 `GRANT · REVOKE` 와 **TCL(Transaction Control Language)** 의 `COMMIT · ROLLBACK · SAVEPOINT · SET TRANSACTION` 을 구분하여, 권한 부여·회수와 트랜잭션 완료·취소를 실기 단답형/코드 작성형으로 답안 작성할 수 있다.
- **데이터 사전(Data Dictionary) / 시스템 카탈로그(System Catalog)** — **Oracle `USER_TABLES` · `USER_TAB_COLUMNS` · `USER_CONSTRAINTS`**, **표준/MySQL/PostgreSQL `INFORMATION_SCHEMA.TABLES` · `COLUMNS` · `TABLE_CONSTRAINTS`**, **SQL Server `sys.tables` · `sys.columns`** — 을 조회해 테이블 목록·컬럼 구조·제약조건을 확인하는 SQL 을 DBMS 별로 작성할 수 있다.
- 기본 SQL 산출물 **5종(① CREATE TABLE 스크립트 + 제약조건, ② ALTER TABLE 변경 이력, ③ SELECT/INSERT/UPDATE/DELETE 세트, ④ GRANT/REVOKE + COMMIT/ROLLBACK/SAVEPOINT 블록, ⑤ 데이터 사전 조회)** 을 실기 답안 코드 블록(20+ 개) 으로 작성하고, 다음 단계 [5_2 고급 SQL 작성](/jeongcheosangi/silgi/5_2_고급_SQL_작성) (JOIN·서브쿼리·인덱스·뷰) 으로 이어지는 흐름을 설명할 수 있다.

## 관련 필기 개념

- [2_1_1 DDL(Data Definition Language)](/jeongcheosangi/pilgi/2_1_1_DDL_Data_Definition_Language) — DDL 정의·대상 객체(Table·View·Index·Sequence·Synonym·User), `CREATE`/`ALTER`/`DROP`/`RENAME`/`TRUNCATE` 5대 명령, 컬럼 선언 문법(`컬럼명 데이터타입 [제약조건]`), **제약조건 6종**: PRIMARY KEY(Entity 무결성), FOREIGN KEY(참조 무결성·`ON DELETE CASCADE`/`SET NULL`/`NO ACTION`·`ON UPDATE`), UNIQUE(유일성), NOT NULL(NULL 금지), CHECK(도메인 무결성·`CHECK (age >= 0)`), DEFAULT(기본값), **`DROP` vs `TRUNCATE` vs `DELETE`** 3종 비교(구조·데이터·로그·Rollback 가능 여부), DDL 의 **묵시적 커밋(Implicit Commit)**, `ALTER TABLE ADD/MODIFY/DROP COLUMN`, 시스템 카탈로그(Data Dictionary) 자동 갱신.
- [2_1_2 DML(Data Manipulation Language)](/jeongcheosangi/pilgi/2_1_2_DML_Data_Manipulation_Language) — DML 정의(데이터 조작), 4대 명령(`SELECT`/`INSERT`/`UPDATE`/`DELETE`), **SELECT 6대 절과 논리적 처리 순서(FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY)**, `WHERE` 조건식(비교·`BETWEEN A AND B`·`IN (...)`·`LIKE '%_'`·`IS NULL`·논리 `AND`/`OR`/`NOT`), `GROUP BY` + 집계함수(`COUNT`·`SUM`·`AVG`·`MAX`·`MIN`), `HAVING`(집계 결과 필터), `ORDER BY ... ASC/DESC`, `DISTINCT`, `INSERT INTO ... VALUES (...)` / `INSERT INTO ... SELECT ...`, `UPDATE ... SET ... WHERE`, `DELETE FROM ... WHERE`, NULL 처리(`IS NULL`/`IS NOT NULL`·`NVL`·`COALESCE`).
- [2_1_3 DCL(Data Control Language)](/jeongcheosangi/pilgi/2_1_3_DCL_Data_Control_Language) — DCL 정의(권한 제어), `GRANT 권한 ON 객체 TO 사용자 [WITH GRANT OPTION]`, `REVOKE 권한 ON 객체 FROM 사용자`, 시스템 권한(`CREATE SESSION`·`CREATE TABLE`) vs 객체 권한(`SELECT`·`INSERT`·`UPDATE`·`DELETE`·`ALL PRIVILEGES`), 역할(Role) 기반 접근 제어(RBAC), `PUBLIC` 모든 사용자, `WITH GRANT OPTION`(재부여 허용), 권한 회수 시 `CASCADE` 전파, 일부 교재는 DCL 에 TCL 도 포함시킴(Oracle 식 분류).
- [2_1_4 TCL(Transaction Control Language)](/jeongcheosangi/pilgi/2_1_4_TCL_Transaction_Control_Language) — TCL 정의(트랜잭션 제어), 트랜잭션 ACID(원자성·일관성·고립성·지속성), `COMMIT`(영구 반영)·`ROLLBACK`(취소)·`SAVEPOINT name`(중간 지점)·`ROLLBACK TO SAVEPOINT name`(해당 지점까지만 취소)·`SET TRANSACTION`(격리 수준 설정: READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE), DDL 의 묵시적 커밋으로 인한 함정, AUTOCOMMIT 모드 on/off.

> 이 토픽은 위 4개 필기 자료를 **기본서**로 전제합니다. SQL 의 정의·역사(1970 Codd, 1986 SQL-86, 1992 SQL-92, 1999 SQL:1999) · 관계 모델·집합 연산 개념은 필기에서 종결되었다고 보고, 본 토픽은 **"4_3 라이브러리 활용 완료 → 데이터베이스에 실제 SQL 문장을 작성"** 관문(Gate) 에 해당하는 4가지 수행준거 — **(1) DDL 로 테이블 구조·제약조건 정의, (2) DML 로 한 개 테이블에 CRUD, (3) DCL/TCL 로 권한·트랜잭션 제어, (4) 데이터 사전 조회** — 에 집중합니다. 실기에서 **SQL 작성은 거의 매회 출제** 되고, 공란 채우기(fill-in-the-blank) 형태로 `CREATE TABLE ... ___ KEY (id)`, `SELECT * FROM emp WHERE sal > ___`, `GRANT ___ ON emp TO scott`, `ROLLBACK ___ SAVEPOINT sp1` 같은 키워드 복원이 주류이므로, **정확한 문법 키워드(`PRIMARY KEY`, `FOREIGN KEY ... REFERENCES`, `ON DELETE CASCADE`, `GROUP BY`, `HAVING`, `GRANT ... WITH GRANT OPTION`, `ROLLBACK TO SAVEPOINT`)** 를 무결성·오탈자 0 수준으로 암기해야 합니다. 모르는 용어가 나오면 먼저 위 필기 링크를 다시 읽고 돌아오세요.

## 핵심 요약 치트시트 (시험 직전 1분 복기)

> 실기 시험장 입장 직전 마지막으로 훑어야 할 "기본 SQL 작성" 요약.

### 치트시트 A. 기본 SQL 4대 수행준거

| # | 수행준거 | 명령어 | 주요 산출물 |
|---|---|---|---|
| ① | **DDL — 구조/제약조건** | `CREATE` · `ALTER` · `DROP` · `TRUNCATE` · `RENAME` | CREATE TABLE 스크립트 |
| ② | **DML — 한 테이블 CRUD** | `SELECT` · `INSERT` · `UPDATE` · `DELETE` | SELECT/INSERT/UPDATE/DELETE 세트 |
| ③ | **DCL/TCL — 권한/트랜잭션** | `GRANT` · `REVOKE` / `COMMIT` · `ROLLBACK` · `SAVEPOINT` | 권한·트랜잭션 블록 |
| ④ | **데이터 사전 조회** | `USER_TABLES` · `INFORMATION_SCHEMA` · `sys.tables` | 카탈로그 조회 SQL |

암기 구호: **"D·M·C·사"**(DDL·DML·DCL/TCL·데이터사전). 정처산기 실기의 5대영역(SQL 활용)은 먼저 **기본(5_1) → 고급(5_2)** 2단계로 전개되며, 본 5_1 은 **한 개 테이블** 수준의 SQL 을 완전히 마스터하는 것이 목표이다.

### 치트시트 B. SQL 명령어 분류 (최빈출)

| 분류 | 풀네임 | 명령어 | 커밋 성격 | 대상 |
|---|---|---|---|---|
| **DDL** | Data Definition Language | `CREATE` · `ALTER` · `DROP` · `TRUNCATE` · `RENAME` | **묵시적 커밋(Auto-commit)** | 스키마(객체 구조) |
| **DML** | Data Manipulation Language | `SELECT` · `INSERT` · `UPDATE` · `DELETE` | 명시적 `COMMIT`/`ROLLBACK` 필요 | 레코드(데이터) |
| **DCL** | Data Control Language | `GRANT` · `REVOKE` | 묵시적 커밋 | 권한 |
| **TCL** | Transaction Control Language | `COMMIT` · `ROLLBACK` · `SAVEPOINT` · `SET TRANSACTION` | — (커밋 자체가 명령) | 트랜잭션 |

암기 구호: **"정(DDL)·조(DML)·제(DCL)·트(TCL)"**. 일부 교재는 **DCL 에 TCL 을 포함** 시키므로 시험 보기에 `DCL: GRANT/REVOKE/COMMIT/ROLLBACK` 이 나와도 틀린 답으로 단정 말 것.

### 치트시트 C. 제약조건(Constraint) 6종 (실기 최빈출)

| 제약조건 | 역할 | 특징 | SQL 예시 |
|---|---|---|---|
| **PRIMARY KEY** | 기본키 — 행 고유 식별 | **UNIQUE + NOT NULL** 자동 | `id INT PRIMARY KEY` |
| **FOREIGN KEY** | 외래키 — 참조 무결성 | 다른 테이블 PK/UNIQUE 참조 | `FOREIGN KEY (dept_id) REFERENCES dept(id)` |
| **UNIQUE** | 유일값 | NULL 은 중복 허용(DBMS 별 차이) | `email VARCHAR(100) UNIQUE` |
| **NOT NULL** | NULL 금지 | NULL 입력 차단 | `name VARCHAR(50) NOT NULL` |
| **CHECK** | 도메인 무결성 — 값 범위 제한 | 조건식 | `CHECK (age >= 0 AND age <= 150)` |
| **DEFAULT** | 기본값 | INSERT 시 값 생략 시 적용 | `status VARCHAR(20) DEFAULT 'ACTIVE'` |

암기 구호: **"P·F·U·N·C·D"**(PK·FK·UNIQUE·NOT NULL·CHECK·DEFAULT). 공식 출제기준에서 **"제약조건을 생성·삭제·수정"** 이 명시되므로 **`ALTER TABLE emp ADD CONSTRAINT pk_emp PRIMARY KEY (empno)`** 같은 추가·이름 부여 문법도 필수.

### 치트시트 D. SELECT 6대 절 + 논리적 처리 순서 (실기 핵심)

| 작성 순서 | SELECT 절 | 논리 순서 | 역할 |
|---|---|---|---|
| 1 | `SELECT 컬럼목록` | **5** | 컬럼 투영(Projection) |
| 2 | `FROM 테이블` | **1** | 소스 테이블 |
| 3 | `WHERE 행조건` | **2** | 행 필터(집계 전) |
| 4 | `GROUP BY 컬럼` | **3** | 그룹화 |
| 5 | `HAVING 그룹조건` | **4** | 그룹 필터(집계 후) |
| 6 | `ORDER BY 컬럼 [ASC|DESC]` | **6** | 정렬(맨 마지막) |

암기 구호: **"F·W·G·H·S·O"**(FROM·WHERE·GROUP BY·HAVING·SELECT·ORDER BY) — 작성 순서와 다름. **`WHERE` 에는 집계함수 불가, `HAVING` 에는 집계함수 가능** 이 단골 함정.

### 치트시트 E. DROP · TRUNCATE · DELETE 비교 (실기 단골)

| 관점 | `DROP TABLE` | `TRUNCATE TABLE` | `DELETE FROM` |
|---|---|---|---|
| **대상** | 테이블 구조 + 데이터 | 데이터만 (구조 유지) | 데이터만 (구조 유지) |
| **분류** | DDL | DDL (일부 DML 분류) | DML |
| **WHERE 절** | 불가 | 불가 (전체) | 가능 (선택 삭제) |
| **로그 기록** | 최소 | 최소 (메타데이터만) | 행 단위 UNDO 로그 |
| **Rollback** | 불가 (묵시적 커밋) | 불가 (묵시적 커밋) | **가능 (COMMIT 전까지)** |
| **속도** | 매우 빠름 | 매우 빠름 | 느림 (트리거 발동) |
| **Auto-Increment** | 제거됨 | **1 로 초기화** | 유지 |
| **트리거** | 미발동 | 미발동 | **발동** |

암기 구호: **"드·트·델 = 구조·속도·트리거"**. 실기 약술형 단골: *"DELETE 와 TRUNCATE 의 차이 3가지"* → **(1) 분류(DML vs DDL) (2) Rollback 가능 여부 (3) WHERE 절 사용 여부**.

### 치트시트 F. 데이터 사전 DBMS 별 비교

| 목적 | Oracle | MySQL / PostgreSQL (표준) | SQL Server |
|---|---|---|---|
| **테이블 목록** | `USER_TABLES`, `ALL_TABLES`, `DBA_TABLES` | `INFORMATION_SCHEMA.TABLES` | `sys.tables`, `INFORMATION_SCHEMA.TABLES` |
| **컬럼 목록** | `USER_TAB_COLUMNS` | `INFORMATION_SCHEMA.COLUMNS` | `sys.columns`, `INFORMATION_SCHEMA.COLUMNS` |
| **제약조건** | `USER_CONSTRAINTS`, `USER_CONS_COLUMNS` | `INFORMATION_SCHEMA.TABLE_CONSTRAINTS` | `sys.check_constraints`, `sys.foreign_keys` |
| **인덱스** | `USER_INDEXES`, `USER_IND_COLUMNS` | `INFORMATION_SCHEMA.STATISTICS` | `sys.indexes` |
| **뷰** | `USER_VIEWS` | `INFORMATION_SCHEMA.VIEWS` | `sys.views` |
| **사용자/권한** | `USER_USERS`, `USER_TAB_PRIVS`, `DBA_ROLE_PRIVS` | `mysql.user`, `INFORMATION_SCHEMA.USER_PRIVILEGES` | `sys.database_principals` |

암기 구호: **"O = USER_*, MySQL/PG = INFORMATION_SCHEMA, SQL Server = sys.*"** 3대 분기.

## 기본 SQL 작성 전체 흐름도 (Mermaid)

```mermaid
flowchart TB
    IN["입력<br/>4_3 라이브러리 활용 산출물<br/>(언어·라이브러리·매니페스트)"] --> STEP1["① DDL<br/>(수행준거 1)"]
    STEP1 --> S1A["CREATE TABLE<br/>(컬럼 + 제약조건 6종)"]
    STEP1 --> S1B["ALTER TABLE<br/>(ADD/MODIFY/DROP COLUMN)"]
    STEP1 --> S1C["DROP · TRUNCATE · RENAME"]
    S1A --> STEP2
    S1B --> STEP2
    S1C --> STEP2
    STEP2["② DML<br/>(수행준거 2)"]
    STEP2 --> S2A["SELECT<br/>(WHERE·GROUP BY·HAVING·ORDER BY)"]
    STEP2 --> S2B["INSERT<br/>(VALUES / SELECT)"]
    STEP2 --> S2C["UPDATE<br/>(SET · WHERE)"]
    STEP2 --> S2D["DELETE<br/>(WHERE)"]
    S2A --> STEP3
    S2B --> STEP3
    S2C --> STEP3
    S2D --> STEP3
    STEP3["③ DCL + TCL<br/>(수행준거 3)"]
    STEP3 --> S3A["GRANT / REVOKE<br/>(권한·WITH GRANT OPTION)"]
    STEP3 --> S3B["COMMIT / ROLLBACK<br/>(트랜잭션 완료·취소)"]
    STEP3 --> S3C["SAVEPOINT<br/>(ROLLBACK TO SAVEPOINT)"]
    S3A --> STEP4
    S3B --> STEP4
    S3C --> STEP4
    STEP4["④ 데이터 사전 조회<br/>(수행준거 4)"]
    STEP4 --> S4A["Oracle USER_TABLES"]
    STEP4 --> S4B["MySQL INFORMATION_SCHEMA"]
    STEP4 --> S4C["SQL Server sys.tables"]
    S4A --> OUT
    S4B --> OUT
    S4C --> OUT
    OUT["산출물 5종<br/>①CREATE ②ALTER ③CRUD<br/>④GRANT/ROLLBACK ⑤사전조회"] --> NEXT["다음 단계<br/>5_2 고급 SQL 작성<br/>(JOIN·서브쿼리·인덱스·뷰)"]
```

## 수행준거별 답안 프레임워크

### 수행준거 1. DDL(CREATE/ALTER/DROP/TRUNCATE/RENAME) 명령문 작성

수행준거 원문: *"테이블의 구조와 제약조건을 생성, 삭제하고 수정하는 DDL(Data Definition Language) 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **코드 작성형**: "사원(EMP) 테이블을 생성하시오. 컬럼은 `EMPNO`(숫자 4자리, **기본키**), `ENAME`(문자 20, **NOT NULL**), `HIREDATE`(날짜, **기본값 오늘**), `SAL`(숫자, **0 이상 CHECK**), `DEPTNO`(숫자, **부서 DEPT.DEPTNO 참조**) 이다."
- **단답형**: "(1) 컬럼을 추가하는 DDL 구문 키워드는? (`ALTER TABLE ... ADD`) (2) 테이블 구조와 데이터 모두 삭제? (`DROP TABLE`) (3) 데이터만 지우되 **Auto-commit + 빠름**? (`TRUNCATE TABLE`) (4) 테이블 이름 변경? (`RENAME OLD TO NEW` 또는 `ALTER TABLE ... RENAME TO ...`)"
- **비교형**: "`DROP` · `TRUNCATE` · `DELETE` 의 차이를 **대상 · Rollback 가능성 · WHERE 사용 여부** 3가지 관점에서 기술하시오."
- **제약조건 추가형**: "이미 생성된 EMP 테이블에 `JOB` 컬럼(VARCHAR2(9)) 을 추가하고, **기본키 제약조건(이름: PK_EMP)** 을 `EMPNO` 컬럼에 부여하는 `ALTER` 문을 작성하시오."
- **수정/삭제형**: "EMP 테이블의 `SAL` 컬럼 타입을 `NUMBER(7,2)` 로 **변경** 하고, `COMM` 컬럼을 **삭제** 하시오. (Oracle / MySQL 각각)"

#### 답안 프레임워크 (5단계 — "정·컬·제·변·삭")

1. **정**(정의: CREATE TABLE) — `CREATE TABLE 테이블명 ( 컬럼1 타입1 [제약조건], 컬럼2 타입2, ..., [테이블 제약조건] );` 구조. 컬럼 레벨(단일 컬럼) vs 테이블 레벨(복합키 가능) 제약조건 구분.
2. **컬**(컬럼 + 데이터 타입) — 숫자(`NUMBER(p,s)` · `INT` · `DECIMAL(p,s)`), 문자(`CHAR(n)` 고정 · `VARCHAR(n)` · `VARCHAR2(n)` Oracle), 날짜(`DATE` · `TIMESTAMP`), LOB(`CLOB` · `BLOB`), 불린(`BOOLEAN` — Oracle 에는 SQL 수준 없음).
3. **제**(제약조건 6종 + 이름) — **PK · FK · UNIQUE · NOT NULL · CHECK · DEFAULT**. `CONSTRAINT 이름 ...` 으로 이름 부여 → 이후 `ALTER TABLE ... DROP CONSTRAINT 이름` 으로 삭제. FK 는 `ON DELETE CASCADE`/`SET NULL`/`NO ACTION` 참조 동작 지정.
4. **변**(ALTER TABLE 3대 패턴) — **컬럼 추가**: `ALTER TABLE T ADD (col TYPE [constraint])`, **컬럼 수정**: Oracle `ALTER TABLE T MODIFY (col NEW_TYPE)`, MySQL `ALTER TABLE T MODIFY COLUMN col NEW_TYPE` 또는 `CHANGE COLUMN old new NEW_TYPE`, **컬럼 삭제**: `ALTER TABLE T DROP COLUMN col`. **제약조건 추가**: `ALTER TABLE T ADD CONSTRAINT 이름 ...`, **삭제**: `ALTER TABLE T DROP CONSTRAINT 이름`.
5. **삭**(DROP/TRUNCATE/RENAME) — `DROP TABLE T [CASCADE CONSTRAINTS]` (참조 FK 도 삭제), `TRUNCATE TABLE T` (데이터만 삭제, **auto-commit**, rollback 불가), `RENAME OLD TO NEW` (Oracle) / `ALTER TABLE OLD RENAME TO NEW` (표준/MySQL/PostgreSQL).

#### 채점 키워드

`DDL(Data Definition Language)` · `CREATE TABLE` · `ALTER TABLE` · `DROP TABLE` · `TRUNCATE TABLE` · `RENAME` · `CASCADE CONSTRAINTS` · `PRIMARY KEY` · `FOREIGN KEY` · `REFERENCES` · `ON DELETE CASCADE` · `ON DELETE SET NULL` · `ON DELETE NO ACTION` · `UNIQUE` · `NOT NULL` · `CHECK` · `DEFAULT` · `CONSTRAINT 이름` · `ADD COLUMN` · `MODIFY COLUMN` (Oracle) · `ALTER COLUMN` (SQL Server) · `CHANGE COLUMN` (MySQL) · `DROP COLUMN` · `NUMBER(p,s)` · `VARCHAR2(n)` · `CHAR(n)` · `DATE` · `묵시적 커밋(Implicit Commit)` · `Entity 무결성` · `참조 무결성` · `도메인 무결성`

#### 모범 답안

> **DDL(Data Definition Language)** 은 데이터베이스 객체의 **구조(Structure)** 를 **정의·변경·삭제** 하는 SQL 명령어 집합이며, 실기 핵심 명령어는 `CREATE · ALTER · DROP · TRUNCATE · RENAME` 5종이다. `CREATE TABLE 테이블명 (컬럼 타입 [제약조건], ...)` 로 테이블을 생성할 때 **제약조건 6종 — PRIMARY KEY(기본키, Entity 무결성) · FOREIGN KEY ... REFERENCES ...(외래키, 참조 무결성) · UNIQUE(유일성) · NOT NULL(NULL 금지) · CHECK(조건식, 도메인 무결성) · DEFAULT(기본값)** — 을 함께 선언한다. 외래키는 `ON DELETE CASCADE`(부모 삭제 시 자식 동반 삭제) / `SET NULL`(자식 NULL 처리) / `NO ACTION`(기본, 참조 거부) 중 하나로 참조 동작을 지정한다. `ALTER TABLE` 은 **컬럼 추가(`ADD`) · 수정(`MODIFY`/`CHANGE`/`ALTER COLUMN`) · 삭제(`DROP COLUMN`)** 와 **제약조건 추가·삭제(`ADD/DROP CONSTRAINT 이름`)** 의 구조 변경을 담당한다. `DROP TABLE` 은 테이블 구조와 데이터를 모두 제거하되 참조 FK 가 있으면 `CASCADE CONSTRAINTS` 옵션이 필요하고, `TRUNCATE TABLE` 은 구조는 남기고 데이터만 빠르게 제거하며 **묵시적 커밋(Implicit Commit)** 이 발생해 `ROLLBACK` 이 불가능하다. `RENAME` 은 Oracle 전용(`RENAME old TO new`), 표준은 `ALTER TABLE old RENAME TO new` 이다.

#### 자주 나오는 오답 패턴

1. **`TRUNCATE` 를 `ROLLBACK` 으로 복구 시도** — TRUNCATE 는 DDL 로 분류되어 **묵시적 커밋**, 이후 `ROLLBACK` 은 **"롤백할 트랜잭션 없음"** 으로 무효. 복구 불가.
2. **`DELETE` 와 `DROP` 혼동** — DELETE 는 DML(행만 삭제 · WHERE 가능 · Rollback 가능), DROP 은 DDL(테이블 자체 삭제 · 즉시 커밋).
3. **FK 제약조건 없이 `DROP TABLE` 시도** — 다른 테이블이 참조하고 있으면 `CASCADE CONSTRAINTS` 없이는 오류. `DROP TABLE DEPT CASCADE CONSTRAINTS` 로 참조 FK 자동 삭제.
4. **컬럼 추가 시 `MODIFY` 사용** — 추가는 `ADD`, 수정은 `MODIFY`. 혼동 빈출.
5. **`CHECK (age > 0)` 을 `WHERE age > 0` 로 작성** — CHECK 는 제약조건, WHERE 는 DML 조건절. DDL 에서는 `CHECK` 만 사용.

#### 코드 예시 A — CREATE TABLE (모든 제약조건 6종)

```sql
-- DDL 코드 예시 A: 제약조건 6종을 모두 적용한 테이블 생성
-- Oracle 기준 (MySQL 주석 병기)

-- 부모 테이블: 부서(DEPT)
CREATE TABLE DEPT (
    DEPTNO   NUMBER(2)        PRIMARY KEY,            -- ① PK (컬럼 레벨)
    DNAME    VARCHAR2(20)     NOT NULL UNIQUE,        -- ② NOT NULL + ③ UNIQUE
    LOC      VARCHAR2(30)     DEFAULT 'SEOUL'         -- ④ DEFAULT
);

-- 자식 테이블: 사원(EMP) - 모든 제약조건 적용
CREATE TABLE EMP (
    EMPNO     NUMBER(4),
    ENAME     VARCHAR2(20)    NOT NULL,                                  -- NOT NULL
    JOB       VARCHAR2(10),
    SAL       NUMBER(7, 2)    DEFAULT 0,                                 -- DEFAULT
    COMM      NUMBER(7, 2),
    HIREDATE  DATE            DEFAULT SYSDATE,                           -- 기본값: 오늘
    DEPTNO    NUMBER(2),
    EMAIL     VARCHAR2(50),
    -- ⑤ 테이블 레벨 제약조건 (이름 부여 - 이후 DROP 가능)
    CONSTRAINT PK_EMP        PRIMARY KEY (EMPNO),                        -- PK
    CONSTRAINT UK_EMP_EMAIL  UNIQUE (EMAIL),                             -- UNIQUE
    CONSTRAINT CK_EMP_SAL    CHECK (SAL >= 0 AND SAL <= 99999.99),       -- ⑥ CHECK
    CONSTRAINT FK_EMP_DEPT   FOREIGN KEY (DEPTNO)                        -- FK
                             REFERENCES DEPT (DEPTNO)
                             ON DELETE SET NULL                          -- 참조 동작
);

-- MySQL 버전 (타입 차이)
-- CREATE TABLE EMP (
--     EMPNO    INT AUTO_INCREMENT PRIMARY KEY,
--     ENAME    VARCHAR(20) NOT NULL,
--     SAL      DECIMAL(7,2) DEFAULT 0 CHECK (SAL >= 0),
--     HIREDATE DATE DEFAULT (CURRENT_DATE),
--     DEPTNO   INT,
--     FOREIGN KEY (DEPTNO) REFERENCES DEPT(DEPTNO) ON DELETE SET NULL
-- ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

#### 코드 예시 B — ALTER TABLE 4대 패턴 (ADD / MODIFY / DROP COLUMN / 제약조건)

```sql
-- DDL 코드 예시 B: ALTER TABLE 4대 패턴 (실기 단골)

-- 1) 컬럼 추가 (ADD COLUMN)
ALTER TABLE EMP ADD (MGR NUMBER(4));                     -- Oracle
-- ALTER TABLE EMP ADD COLUMN MGR INT;                    -- MySQL/PostgreSQL
-- ALTER TABLE EMP ADD MGR INT;                           -- SQL Server

-- 2) 컬럼 타입 수정 (MODIFY / CHANGE / ALTER COLUMN — DBMS 별 차이)
ALTER TABLE EMP MODIFY (SAL NUMBER(9, 2));                            -- Oracle
-- ALTER TABLE EMP MODIFY COLUMN SAL DECIMAL(9, 2);                    -- MySQL
-- ALTER TABLE EMP CHANGE COLUMN SAL SALARY DECIMAL(9, 2);             -- MySQL (이름도 변경)
-- ALTER TABLE EMP ALTER COLUMN SAL DECIMAL(9, 2);                     -- SQL Server/PostgreSQL

-- 3) 컬럼 삭제 (DROP COLUMN)
ALTER TABLE EMP DROP COLUMN COMM;                        -- 표준/Oracle/MySQL 공통

-- 4) 제약조건 추가 (ADD CONSTRAINT)
ALTER TABLE EMP
    ADD CONSTRAINT FK_EMP_MGR FOREIGN KEY (MGR)
    REFERENCES EMP(EMPNO);                                -- 자기 참조 FK (계층)

ALTER TABLE EMP
    ADD CONSTRAINT CK_EMP_JOB CHECK (JOB IN ('CLERK','SALESMAN','MANAGER','ANALYST','PRESIDENT'));

-- 5) 제약조건 삭제 (DROP CONSTRAINT)
ALTER TABLE EMP DROP CONSTRAINT CK_EMP_JOB;

-- 6) 제약조건 비활성화/활성화 (Oracle 전용)
ALTER TABLE EMP DISABLE CONSTRAINT FK_EMP_DEPT;
ALTER TABLE EMP ENABLE  CONSTRAINT FK_EMP_DEPT;

-- 7) NOT NULL 추가/제거
ALTER TABLE EMP MODIFY (EMAIL NOT NULL);                  -- Oracle
-- ALTER TABLE EMP ALTER COLUMN EMAIL SET NOT NULL;       -- PostgreSQL

-- 8) 컬럼 이름 변경 (RENAME COLUMN)
ALTER TABLE EMP RENAME COLUMN ENAME TO EMP_NAME;          -- Oracle/PostgreSQL
```

#### 코드 예시 C — DROP / TRUNCATE / RENAME

```sql
-- DDL 코드 예시 C: 삭제·초기화·이름변경

-- 1) DROP TABLE (테이블 구조 + 데이터 완전 제거)
DROP TABLE EMP;                                            -- 단순 삭제 (FK 없으면 성공)
DROP TABLE DEPT CASCADE CONSTRAINTS;                       -- 참조 FK 도 함께 삭제
-- DROP TABLE IF EXISTS EMP;                                -- MySQL/PostgreSQL — 존재하면 삭제
-- DROP TABLE EMP PURGE;                                    -- Oracle — 휴지통(Recycle Bin) 거치지 않고 즉시 삭제

-- 2) TRUNCATE TABLE (데이터만 삭제, 구조 유지, 묵시적 커밋)
TRUNCATE TABLE EMP;                                        -- 모든 행 즉시 삭제, AUTO_INCREMENT 초기화
-- TRUNCATE TABLE EMP REUSE STORAGE;                        -- Oracle — 디스크 블록 유지(재사용)
-- TRUNCATE TABLE EMP DROP STORAGE;                         -- Oracle — 디스크 블록 해제(기본)

-- 3) RENAME (테이블 이름 변경)
RENAME EMP TO EMPLOYEE;                                    -- Oracle 전용
ALTER TABLE EMP RENAME TO EMPLOYEE;                        -- 표준/MySQL/PostgreSQL
-- RENAME TABLE EMP TO EMPLOYEE, DEPT TO DEPARTMENT;        -- MySQL 전용 (복수)

-- 4) DROP 후 복구 시도 (불가능 — 묵시적 커밋)
DROP TABLE EMP;
ROLLBACK;           -- 무효. DDL 은 이미 커밋됨.
-- 복구 방법: Oracle FLASHBACK TABLE EMP TO BEFORE DROP; (Recycle Bin 활성 시만)
```

#### 코드 예시 D — 제약조건 위반 시나리오 (CHECK / FK / UNIQUE / NOT NULL)

```sql
-- DDL 코드 예시 D: 각 제약조건이 실제로 차단하는 시나리오

-- ① PRIMARY KEY 위반 (중복 또는 NULL)
INSERT INTO EMP (EMPNO, ENAME) VALUES (1001, '홍길동');
INSERT INTO EMP (EMPNO, ENAME) VALUES (1001, '김철수');
-- ORA-00001: unique constraint (SCOTT.PK_EMP) violated
INSERT INTO EMP (EMPNO, ENAME) VALUES (NULL, '이영희');
-- ORA-01400: cannot insert NULL into ("SCOTT"."EMP"."EMPNO")

-- ② NOT NULL 위반
INSERT INTO EMP (EMPNO, ENAME) VALUES (1002, NULL);
-- ORA-01400: cannot insert NULL into ("SCOTT"."EMP"."ENAME")

-- ③ UNIQUE 위반
INSERT INTO EMP (EMPNO, ENAME, EMAIL) VALUES (1003, 'A', 'a@x.com');
INSERT INTO EMP (EMPNO, ENAME, EMAIL) VALUES (1004, 'B', 'a@x.com');
-- ORA-00001: unique constraint (SCOTT.UK_EMP_EMAIL) violated

-- ④ CHECK 위반
INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (1005, 'C', -100);
-- ORA-02290: check constraint (SCOTT.CK_EMP_SAL) violated

-- ⑤ FOREIGN KEY 위반 (부모에 없는 DEPTNO)
INSERT INTO EMP (EMPNO, ENAME, DEPTNO) VALUES (1006, 'D', 99);
-- ORA-02291: integrity constraint (SCOTT.FK_EMP_DEPT) violated - parent key not found

-- ⑥ FK ON DELETE SET NULL 동작 확인
DELETE FROM DEPT WHERE DEPTNO = 10;   -- DEPT 행 삭제
-- EMP 의 DEPTNO=10 인 행들은 NULL 로 자동 업데이트 (SET NULL 정의 때문)
```

### 수행준거 2. DML(SELECT/INSERT/UPDATE/DELETE) 명령문 작성

수행준거 원문: *"한 개의 테이블에 대해 데이터를 삽입, 수정, 삭제하고 행을 조회하는 DML(Data Manipulation Language) 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **SELECT 작성형**: "EMP 테이블에서 `SAL` 이 **3000 이상** 인 사원의 `EMPNO`, `ENAME`, `SAL` 을 **급여 내림차순** 으로 조회하시오."
- **집계형**: "DEPT 별 사원 수와 평균 급여를 구하되, **평균 급여가 2500 이상** 인 부서만 출력하시오. (`GROUP BY` + `HAVING`)"
- **INSERT/UPDATE/DELETE 세트**: "(1) 사원 `(1007, '김실기', 3500, 10)` 을 추가. (2) 10번 부서 모든 사원 급여를 10% 인상. (3) SAL 이 NULL 인 사원 삭제."
- **LIKE/BETWEEN/IN 형**: "이름이 `김` 으로 시작하고 급여가 1500~3000 사이이며 직무가 `CLERK, SALESMAN, ANALYST` 중 하나인 사원 조회."
- **NULL 처리형**: "COMM(커미션)이 NULL 인 사원과 NULL 이 아닌 사원을 각각 조회하고, 합산 시 NULL 은 0으로 처리."

#### 답안 프레임워크 (5단계 — "조·삽·수·삭·논")

1. **조**(SELECT 6대 절) — `SELECT 컬럼 FROM 테이블 [WHERE 조건] [GROUP BY 컬럼] [HAVING 그룹조건] [ORDER BY 컬럼 ASC|DESC]`. **논리 순서 FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY** 이므로 `WHERE` 에서는 `SELECT` 의 alias 사용 불가(일부 DBMS 만 `ORDER BY` 에서 허용).
2. **삽**(INSERT 2형) — `INSERT INTO T (col1, col2) VALUES (val1, val2)` (명시형, 권장) / `INSERT INTO T VALUES (val1, val2, ...)` (전체 컬럼) / `INSERT INTO T (col) SELECT ... FROM ...` (복사형). 복수 행 `INSERT INTO T VALUES (...),(...),(...)` (MySQL/PostgreSQL) 또는 `INSERT ALL INTO ... SELECT * FROM DUAL` (Oracle).
3. **수**(UPDATE) — `UPDATE T SET col1 = val1, col2 = val2 WHERE 조건`. **`WHERE` 누락 시 전체 행 업데이트** (대참사) — 시험에서도 `WHERE` 명시 필수.
4. **삭**(DELETE) — `DELETE FROM T WHERE 조건`. **`WHERE` 누락 시 전체 행 삭제**. `TRUNCATE` 와 달리 `COMMIT` 전까지 `ROLLBACK` 가능.
5. **논**(논리 연산·NULL·LIKE) — `AND`/`OR`/`NOT`, `BETWEEN A AND B` (A 이상 B 이하 — **끝값 포함**), `IN (...)`, `LIKE '김%'`(접두), `LIKE '%김%'`(포함), `LIKE '_김%'`(한 글자 다음), `IS NULL`/`IS NOT NULL` (= NULL 은 항상 UNKNOWN), `NVL(col, 0)`(Oracle) / `COALESCE(col, 0)`(표준) / `IFNULL(col, 0)`(MySQL).

#### 채점 키워드

`DML(Data Manipulation Language)` · `SELECT` · `INSERT` · `UPDATE` · `DELETE` · `FROM` · `WHERE` · `GROUP BY` · `HAVING` · `ORDER BY ASC|DESC` · `DISTINCT` · `AS alias` · `AND / OR / NOT` · `BETWEEN A AND B` · `IN (...)` · `LIKE '%_'` · `IS NULL / IS NOT NULL` · `NVL(col, 0)` · `COALESCE` · `IFNULL` · `COUNT(*)` · `SUM` · `AVG` · `MAX` · `MIN` · `UCASE / LCASE` · `SUBSTR` · `INSERT INTO ... VALUES` · `INSERT INTO ... SELECT` · `UPDATE ... SET ... WHERE` · `DELETE FROM ... WHERE` · `SYSDATE` · `논리적 처리 순서 FROM→WHERE→GROUP BY→HAVING→SELECT→ORDER BY`

#### 모범 답안

> **DML(Data Manipulation Language)** 은 **데이터(Row)** 를 조회·삽입·수정·삭제하는 4대 명령(`SELECT · INSERT · UPDATE · DELETE`) 이며, DDL 과 달리 `COMMIT` 전까지 `ROLLBACK` 으로 되돌릴 수 있다. **`SELECT`** 는 6대 절 — `SELECT · FROM · WHERE · GROUP BY · HAVING · ORDER BY` — 로 구성되며 **작성 순서와 논리적 처리 순서가 다르다**: 실제 평가는 **FROM(소스) → WHERE(행 필터) → GROUP BY(그룹화) → HAVING(그룹 필터) → SELECT(투영) → ORDER BY(정렬)** 순서로 진행된다. 따라서 **`WHERE` 에는 집계함수(`COUNT·SUM·AVG·MAX·MIN`) 를 쓸 수 없고, `HAVING` 에는 가능** 하다. 조건식은 비교(`= < > <= >=`), 범위(`BETWEEN A AND B` — 양끝 포함), 집합(`IN (list)`), 패턴(`LIKE '%_'` — `%` 0개 이상 문자, `_` 단일 문자), NULL(`IS NULL / IS NOT NULL`) 로 작성하며, `AND · OR · NOT` 으로 결합한다. **`INSERT`** 는 `VALUES` 명시형과 `SELECT` 복사형 2가지, **`UPDATE`** 는 `SET col=val [,..] WHERE` 로 부분 수정(WHERE 누락 시 전체 행), **`DELETE`** 는 `DELETE FROM T WHERE 조건` 으로 행 삭제(`TRUNCATE` 와 달리 `COMMIT` 전 `ROLLBACK` 가능). NULL 은 연산 결과도 NULL 이므로 `NVL`(Oracle) · `COALESCE`(표준) · `IFNULL`(MySQL) 로 치환해야 집계에 포함된다.

#### 자주 나오는 오답 패턴

1. **`WHERE` 절에 집계함수 사용** — `WHERE AVG(SAL) > 2000` 오류. 집계 조건은 **`HAVING` 절**.
2. **NULL 비교에 `=` 사용** — `WHERE COMM = NULL` 은 항상 UNKNOWN(결과 없음). `IS NULL` 만 유효.
3. **`UPDATE` / `DELETE` 의 `WHERE` 누락** — 전체 행 변경/삭제 대참사. 시험 답안에도 반드시 `WHERE` 를 포함하거나, 전체 대상임을 명시.
4. **`BETWEEN` 의 경계 착각** — `BETWEEN 1000 AND 2000` 은 **양끝 포함** (1000, 2000 포함). `< · >` 와 다름.
5. **`ORDER BY` 기본 정렬 방향 오인** — `ASC`(오름차순) 이 기본. `DESC` 는 명시 필요. 복수 컬럼 `ORDER BY col1 DESC, col2 ASC`.
6. **`INSERT INTO T VALUES (...)` 에서 컬럼 순서 불일치** — 테이블 정의 순서와 맞지 않으면 타입 오류. 가급적 `INSERT INTO T (col1, col2) VALUES (...)` 명시형 사용.

#### 코드 예시 E — SELECT 종합 (WHERE · GROUP BY · HAVING · ORDER BY)

```sql
-- DML 코드 예시 E: SELECT 6대 절 모두 포함

-- 1) 기본 SELECT (전체 컬럼)
SELECT * FROM EMP;

-- 2) 특정 컬럼 + 별칭(AS)
SELECT EMPNO AS "사번", ENAME AS "이름", SAL * 12 AS "연봉"
FROM EMP;

-- 3) WHERE + 비교 + AND/OR
SELECT ENAME, SAL, DEPTNO
FROM EMP
WHERE SAL >= 3000 AND DEPTNO = 10;

-- 4) WHERE + BETWEEN / IN / LIKE / IS NULL
SELECT ENAME, JOB, SAL
FROM EMP
WHERE SAL BETWEEN 1500 AND 3000                     -- 양끝 포함
  AND JOB IN ('CLERK', 'SALESMAN', 'ANALYST')
  AND ENAME LIKE '김%'                              -- '김' 으로 시작
  AND COMM IS NULL;                                 -- NULL 비교는 IS NULL

-- 5) DISTINCT (중복 제거)
SELECT DISTINCT JOB FROM EMP;
SELECT DISTINCT JOB, DEPTNO FROM EMP;                -- 복수 컬럼 조합으로 중복 제거

-- 6) GROUP BY + 집계함수 + HAVING
SELECT DEPTNO,
       COUNT(*)      AS 사원수,
       SUM(SAL)      AS 총급여,
       AVG(SAL)      AS 평균급여,
       MAX(SAL)      AS 최고급여,
       MIN(SAL)      AS 최저급여
FROM EMP
WHERE SAL IS NOT NULL                                -- 행 필터 (집계 전)
GROUP BY DEPTNO
HAVING AVG(SAL) >= 2500                              -- 그룹 필터 (집계 후)
ORDER BY 평균급여 DESC;                              -- 마지막: 정렬

-- 7) NULL 처리 함수
SELECT ENAME,
       SAL,
       COMM,
       NVL(COMM, 0)           AS 커미션_Oracle,
       COALESCE(COMM, 0)      AS 커미션_표준,
       SAL + NVL(COMM, 0)     AS 총수당
FROM EMP;

-- 8) LIKE 와일드카드 패턴
SELECT ENAME FROM EMP WHERE ENAME LIKE '김%';         -- 김으로 시작
SELECT ENAME FROM EMP WHERE ENAME LIKE '%길동';       -- 길동으로 끝
SELECT ENAME FROM EMP WHERE ENAME LIKE '%민%';        -- 민 포함
SELECT ENAME FROM EMP WHERE ENAME LIKE '_길동';        -- 한 글자 + 길동 (3자)

-- 9) ORDER BY 다중 컬럼
SELECT DEPTNO, SAL, ENAME
FROM EMP
ORDER BY DEPTNO ASC, SAL DESC;                       -- 부서 오름, 급여 내림

-- 10) LIMIT / ROWNUM (상위 N행 - DBMS 별)
-- Oracle
SELECT * FROM EMP WHERE ROWNUM <= 5;
-- Oracle 12c+ / 표준
SELECT * FROM EMP ORDER BY SAL DESC FETCH FIRST 5 ROWS ONLY;
-- MySQL / PostgreSQL
SELECT * FROM EMP ORDER BY SAL DESC LIMIT 5;
-- SQL Server
SELECT TOP 5 * FROM EMP ORDER BY SAL DESC;
```

#### 코드 예시 F — INSERT 4가지 형식

```sql
-- DML 코드 예시 F: INSERT 4형

-- 1) 기본: 전체 컬럼 (순서 주의 - 권장하지 않음)
INSERT INTO EMP VALUES (1007, '김실기', 'CLERK', NULL, 3500, NULL, SYSDATE, 10, 'test@x.com');

-- 2) 컬럼 명시형 (권장) - 순서 무관, 생략된 컬럼은 DEFAULT 또는 NULL
INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO)
VALUES (1008, '이실기', 2800, 20);

-- 3) 복수 행 삽입
-- MySQL / PostgreSQL / SQL Server
INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES
    (1009, '박A', 2000, 10),
    (1010, '박B', 2500, 20),
    (1011, '박C', 3000, 30);

-- Oracle 복수 행 (INSERT ALL)
INSERT ALL
    INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES (1012, '최A', 2000, 10)
    INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES (1013, '최B', 2500, 20)
SELECT 1 FROM DUAL;

-- 4) SELECT 기반 INSERT (다른 테이블에서 복사)
CREATE TABLE EMP_BACKUP AS SELECT * FROM EMP WHERE 1 = 0;  -- 구조만 복사
INSERT INTO EMP_BACKUP (EMPNO, ENAME, SAL, DEPTNO)
SELECT EMPNO, ENAME, SAL, DEPTNO
FROM EMP
WHERE SAL >= 3000;                                    -- 조건 맞는 행 복사

-- 5) DEFAULT 활용
INSERT INTO EMP (EMPNO, ENAME, DEPTNO) VALUES (1014, '신입', 10);
-- SAL 은 DEFAULT 0, HIREDATE 는 SYSDATE 자동 입력
```

#### 코드 예시 G — UPDATE 5가지 시나리오

```sql
-- DML 코드 예시 G: UPDATE

-- 1) 단일 행 수정
UPDATE EMP
SET SAL = 3800, JOB = 'MANAGER'
WHERE EMPNO = 1007;

-- 2) 조건 기반 다중 행 수정 (10번 부서 10% 인상)
UPDATE EMP
SET SAL = SAL * 1.1
WHERE DEPTNO = 10;

-- 3) 복수 컬럼 동시 수정
UPDATE EMP
SET SAL     = SAL + 500,
    COMM    = NVL(COMM, 0) + 200,
    HIREDATE = SYSDATE
WHERE JOB = 'SALESMAN';

-- 4) 서브쿼리 기반 수정 (해당 부서 평균 이하인 사원 20% 인상)
UPDATE EMP
SET SAL = SAL * 1.2
WHERE SAL < (SELECT AVG(SAL) FROM EMP);

-- 5) CASE 식 활용
UPDATE EMP
SET SAL = CASE
    WHEN DEPTNO = 10 THEN SAL * 1.15
    WHEN DEPTNO = 20 THEN SAL * 1.10
    WHEN DEPTNO = 30 THEN SAL * 1.05
    ELSE SAL
END;

-- 6) WHERE 누락 = 전체 행 변경 (위험!)
-- UPDATE EMP SET SAL = 0;                              -- 절대 금지
```

#### 코드 예시 H — DELETE 시나리오 + Rollback 복구

```sql
-- DML 코드 예시 H: DELETE

-- 1) 조건부 삭제 (WHERE 필수)
DELETE FROM EMP
WHERE EMPNO = 1007;

-- 2) NULL 조건 삭제
DELETE FROM EMP
WHERE COMM IS NULL
  AND JOB = 'CLERK';

-- 3) 서브쿼리 조건 (부서 평균 이하)
DELETE FROM EMP
WHERE SAL < (SELECT AVG(SAL) FROM EMP WHERE DEPTNO = 30)
  AND DEPTNO = 30;

-- 4) 전체 행 삭제 (구조는 유지)
DELETE FROM EMP;                                      -- WHERE 없음 = 전체
-- 동일 효과지만 속도 빠름 (단, Rollback 불가)
-- TRUNCATE TABLE EMP;

-- 5) Rollback 로 되돌리기 (DELETE 는 가능, TRUNCATE 는 불가)
DELETE FROM EMP WHERE DEPTNO = 10;                    -- 일부 삭제
SELECT COUNT(*) FROM EMP WHERE DEPTNO = 10;           -- 0
ROLLBACK;                                             -- 복구
SELECT COUNT(*) FROM EMP WHERE DEPTNO = 10;           -- 원래대로
```

### 수행준거 3. DCL(GRANT/REVOKE) 및 TCL(COMMIT/ROLLBACK/SAVEPOINT) 명령문 작성

수행준거 원문: *"업무단위인 트랜잭션의 완료와 취소를 위한 DCL(Data Control Language) 명령문을 작성할 수 있다."* (출제기준 상 TCL 도 포함됨)

#### 예상 출제 형태

- **GRANT/REVOKE 작성형**: "사용자 `SCOTT` 에게 `EMP` 테이블의 **`SELECT`, `INSERT` 권한** 을 다른 사용자에게 재부여할 수 있는 옵션과 함께 부여하시오. 이후 재부여 옵션만 회수하시오."
- **SAVEPOINT 작성형**: "트랜잭션 내에서 사원 2명을 INSERT 한 후 `SP1` 세이브포인트 설정, 추가로 1명 삭제한 뒤 `SP1` 지점까지만 롤백하시오."
- **COMMIT/ROLLBACK 판단형**: "DDL 실행 직후 ROLLBACK 을 하면 결과는? (**아무 효과 없음 — 묵시적 커밋 이미 발생**)"
- **권한 분류형**: "시스템 권한과 객체 권한을 구분하고 각각 3개씩 예시."
- **격리 수준형**: "SET TRANSACTION ISOLATION LEVEL 의 4단계를 낮은 순으로 열거."

#### 답안 프레임워크 (5단계 — "권·부·회·트·격")

1. **권**(권한 2종) — **시스템 권한(System Privilege)**: DB 객체 생성·관리(`CREATE SESSION`, `CREATE TABLE`, `CREATE VIEW`, `CREATE USER`). **객체 권한(Object Privilege)**: 특정 객체에 대한 조작(`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES`, `ALTER`, `INDEX`, `EXECUTE`, `ALL PRIVILEGES`). **역할(Role)**: 권한 묶음(`CONNECT`, `RESOURCE`, `DBA`).
2. **부**(GRANT) — `GRANT 권한목록 ON 객체 TO 사용자|역할|PUBLIC [WITH GRANT OPTION]`. `WITH GRANT OPTION` 은 **재부여 권한** 포함. `PUBLIC` 은 모든 사용자.
3. **회**(REVOKE) — `REVOKE 권한 ON 객체 FROM 사용자 [CASCADE CONSTRAINTS]`. `WITH GRANT OPTION` 으로 전파된 권한은 `CASCADE` 로 연쇄 회수.
4. **트**(TCL 3대) — `COMMIT` 트랜잭션 영구 반영, `ROLLBACK` 트랜잭션 전체 취소, `SAVEPOINT name` 중간 지점 + `ROLLBACK TO SAVEPOINT name` 해당 지점까지만 취소 (그 이후 변경만 취소).
5. **격**(격리 수준 4단계) — `SET TRANSACTION ISOLATION LEVEL [READ UNCOMMITTED | READ COMMITTED | REPEATABLE READ | SERIALIZABLE]`. 기본값: Oracle `READ COMMITTED`, MySQL `REPEATABLE READ`, PostgreSQL `READ COMMITTED`, SQL Server `READ COMMITTED`.

#### 채점 키워드

`DCL(Data Control Language)` · `GRANT` · `REVOKE` · `ON 객체 TO 사용자` · `WITH GRANT OPTION` · `PUBLIC` · `시스템 권한(CREATE SESSION/TABLE)` · `객체 권한(SELECT/INSERT/UPDATE/DELETE/REFERENCES)` · `ALL PRIVILEGES` · `역할(Role) CONNECT/RESOURCE/DBA` · `CASCADE` · `TCL(Transaction Control Language)` · `COMMIT` · `ROLLBACK` · `SAVEPOINT name` · `ROLLBACK TO SAVEPOINT name` · `SET TRANSACTION` · `ACID(원자성·일관성·고립성·지속성)` · `READ UNCOMMITTED` · `READ COMMITTED` · `REPEATABLE READ` · `SERIALIZABLE` · `묵시적 커밋` · `AUTOCOMMIT`

#### 모범 답안

> **DCL(Data Control Language)** 은 데이터베이스 객체에 대한 **권한(Privilege)** 을 부여·회수하는 `GRANT · REVOKE` 2대 명령으로 구성된다. 문법은 `GRANT 권한목록 ON 객체 TO 사용자 [WITH GRANT OPTION]` / `REVOKE 권한목록 ON 객체 FROM 사용자` 이며, `WITH GRANT OPTION` 은 수령자가 제3의 사용자에게 **재부여(re-grant)** 할 수 있게 해준다. 권한은 **시스템 권한(`CREATE SESSION`, `CREATE TABLE`, `CREATE VIEW`)** 과 **객체 권한(`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES`, `ALL PRIVILEGES`)** 으로 구분되며, 여러 권한을 묶은 **역할(Role — `CONNECT`, `RESOURCE`, `DBA`)** 도 함께 부여·회수된다. **TCL(Transaction Control Language)** 은 트랜잭션의 **완료·취소** 를 제어하며, `COMMIT` 은 모든 DML 변경을 영구 반영, `ROLLBACK` 은 가장 최근 `COMMIT` 이후의 모든 변경을 취소한다. `SAVEPOINT name` 으로 중간 지점을 설정하면 `ROLLBACK TO SAVEPOINT name` 으로 **해당 지점 이후의 변경만 선택적으로 취소** 할 수 있어(그 이전 변경은 보존) 긴 트랜잭션의 부분 롤백에 유용하다. **DDL 과 DCL 은 묵시적 커밋(Implicit Commit)** 을 동반하므로 이후 `ROLLBACK` 은 효력이 없고, 격리 수준은 `SET TRANSACTION ISOLATION LEVEL` 로 **READ UNCOMMITTED → READ COMMITTED → REPEATABLE READ → SERIALIZABLE** 4단계를 지정한다.

#### 자주 나오는 오답 패턴

1. **`GRANT SELECT ON EMP FROM SCOTT`** — `TO` 가 맞음. `REVOKE` 만 `FROM` 사용. 단어 혼동 빈출.
2. **`SAVEPOINT` 설정 후 `COMMIT` 했더니 `ROLLBACK TO SAVEPOINT` 작동 안 함** — `COMMIT` 은 모든 `SAVEPOINT` 를 삭제. 이후 부분 롤백 불가.
3. **DDL 실행 후 `ROLLBACK` 으로 복구 시도** — DDL 은 **묵시적 커밋**. `ROLLBACK` 은 직전 `COMMIT` 이후를 대상이므로 효과 없음.
4. **`REVOKE ... CASCADE`** — 대부분의 DBMS 에서 `REVOKE` 는 기본적으로 `WITH GRANT OPTION` 으로 전파된 권한을 **자동 연쇄 회수** (Oracle). MySQL 은 `CASCADE` 명시 필요.
5. **`ALL PRIVILEGES` 를 모든 객체에 부여** — `ALL PRIVILEGES ON EMP TO SCOTT` 는 **EMP 한정**. 모든 객체는 `ALL PRIVILEGES ON ... TO SCOTT` 을 각 객체마다 부여하거나 스키마 전체는 DBMS 별 다른 구문 사용.

#### 코드 예시 I — GRANT / REVOKE 종합

```sql
-- DCL 코드 예시 I: GRANT / REVOKE

-- 1) 단일 권한 부여
GRANT SELECT ON EMP TO SCOTT;

-- 2) 복수 권한 부여 + WITH GRANT OPTION (재부여 허용)
GRANT SELECT, INSERT, UPDATE, DELETE
ON EMP
TO SCOTT, HR
WITH GRANT OPTION;

-- 3) 모든 권한 부여
GRANT ALL PRIVILEGES ON EMP TO HR;
-- 표준 축약형
GRANT ALL ON EMP TO HR;

-- 4) PUBLIC (모든 사용자)
GRANT SELECT ON EMP TO PUBLIC;

-- 5) 시스템 권한
GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW TO SCOTT;
GRANT CREATE USER TO ADMIN_USER;

-- 6) 역할(Role) 생성 및 부여
CREATE ROLE hr_readonly;
GRANT SELECT ON EMP  TO hr_readonly;
GRANT SELECT ON DEPT TO hr_readonly;
GRANT hr_readonly TO SCOTT, HR;                     -- 역할로 묶어서 부여

-- 7) 권한 회수 (REVOKE - FROM 사용)
REVOKE INSERT, UPDATE ON EMP FROM SCOTT;

-- 8) 모든 권한 회수
REVOKE ALL PRIVILEGES ON EMP FROM HR;

-- 9) 역할 회수
REVOKE hr_readonly FROM SCOTT;

-- 10) WITH GRANT OPTION 만 회수 (일부 DBMS)
-- PostgreSQL: REVOKE GRANT OPTION FOR SELECT ON EMP FROM SCOTT;

-- 11) 사용자 생성 + 연결 권한 부여 (Oracle)
CREATE USER test_user IDENTIFIED BY "Password!123";
GRANT CREATE SESSION TO test_user;
GRANT CONNECT, RESOURCE TO test_user;                -- 역할 기반

-- 12) 컬럼 레벨 권한 (표준/PostgreSQL)
GRANT UPDATE (SAL, COMM) ON EMP TO SCOTT;            -- SAL, COMM 컬럼만 UPDATE 허용
```

#### 코드 예시 J — COMMIT / ROLLBACK / SAVEPOINT 시나리오

```sql
-- TCL 코드 예시 J: COMMIT / ROLLBACK / SAVEPOINT

-- 전제: AUTOCOMMIT OFF (수동 트랜잭션)
-- Oracle 기본: OFF, MySQL CLI 기본: ON (SET AUTOCOMMIT = 0 으로 끔)

-- 시나리오 A: 기본 COMMIT / ROLLBACK
INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES (2001, '트랜A', 3000, 10);
INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES (2002, '트랜B', 3000, 10);
COMMIT;                                              -- 2001, 2002 영구 반영

INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO) VALUES (2003, '트랜C', 3000, 10);
ROLLBACK;                                            -- 2003 취소 (2001, 2002 는 이미 COMMIT)
SELECT EMPNO FROM EMP WHERE EMPNO IN (2001, 2002, 2003);
-- 결과: 2001, 2002 (2003 없음)

-- 시나리오 B: SAVEPOINT + ROLLBACK TO SAVEPOINT (부분 롤백)
INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (3001, '세이브A', 1000);
SAVEPOINT SP1;                                       -- ① 첫 세이브포인트

INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (3002, '세이브B', 2000);
SAVEPOINT SP2;                                       -- ② 두 번째 세이브포인트

INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (3003, '세이브C', 3000);
DELETE FROM EMP WHERE EMPNO = 3001;                  -- 위험: 3001 삭제 시도

ROLLBACK TO SAVEPOINT SP2;                           -- SP2 이후만 취소 (3003, DELETE 3001)
-- 현재 상태: 3001, 3002 는 여전히 존재, 3003 없음

ROLLBACK TO SAVEPOINT SP1;                           -- SP1 이후만 취소 (3002 도 없어짐)
-- 현재 상태: 3001 만 존재 (삽입된 상태)

COMMIT;                                              -- 3001 최종 반영

-- 시나리오 C: DDL 묵시적 커밋 함정
INSERT INTO EMP (EMPNO, ENAME) VALUES (4001, '함정A');
CREATE TABLE TEMP_LOG (MSG VARCHAR2(100));           -- DDL → 이 시점에 묵시적 COMMIT
ROLLBACK;                                            -- 효과 없음. 4001 이미 영구 저장됨.

-- 시나리오 D: 격리 수준 설정 (SET TRANSACTION)
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;        -- 최고 격리
SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;    -- 최저 (Dirty Read 허용)

-- 시나리오 E: READ ONLY 트랜잭션
SET TRANSACTION READ ONLY;                            -- 조회 전용, INSERT/UPDATE/DELETE 불가
SELECT * FROM EMP;
COMMIT;                                               -- READ ONLY 는 COMMIT 로 종료
```

#### 코드 예시 K — GRANT OPTION 전파 및 CASCADE 회수

```sql
-- DCL 코드 예시 K: WITH GRANT OPTION 전파 및 CASCADE 회수

-- 1) DBA 가 SCOTT 에게 SELECT + WITH GRANT OPTION
GRANT SELECT ON EMP TO SCOTT WITH GRANT OPTION;

-- 2) SCOTT 이 다시 HR 에게 SELECT 부여 (재부여)
GRANT SELECT ON SCOTT.EMP TO HR;

-- 3) 이 상태에서 DBA 가 SCOTT 의 권한 회수
REVOKE SELECT ON EMP FROM SCOTT;
-- Oracle: 기본적으로 HR 의 권한도 연쇄 회수 (REVOKE 는 자동 CASCADE)
-- MySQL: CASCADE 옵션 명시 필요 (MySQL 8+)
-- SQL Server: REVOKE SELECT ON EMP FROM SCOTT CASCADE;

-- 4) WITH GRANT OPTION 만 회수 (권한은 유지, 재부여권만 제거 — PostgreSQL)
-- REVOKE GRANT OPTION FOR SELECT ON EMP FROM SCOTT;

-- 5) 권한 확인 (Oracle 데이터 사전)
SELECT GRANTEE, PRIVILEGE, GRANTABLE
FROM USER_TAB_PRIVS
WHERE TABLE_NAME = 'EMP';
```

### 수행준거 4. 데이터 사전(Data Dictionary) 조회 명령문 작성

수행준거 원문: *"생성된 테이블의 목록, 테이블의 구조와 제약조건을 파악하기 위해 데이터사전을 조회하는 명령문을 작성할 수 있다."*

#### 예상 출제 형태

- **Oracle 단답형**: "현재 사용자가 소유한 모든 테이블 목록을 조회하는 Oracle 데이터 사전 뷰는? (`USER_TABLES`)"
- **작성형**: "`EMP` 테이블의 **컬럼 이름 · 데이터 타입 · 길이 · NULL 허용 여부** 를 조회하는 SQL 을 **Oracle, MySQL, SQL Server** 3가지로 작성하시오."
- **제약조건 조회형**: "`EMP` 테이블의 모든 제약조건(PK/FK/CHECK/UNIQUE) 과 그 조건식을 조회하는 Oracle SQL 을 작성하시오."
- **분류형**: "Oracle 에서 `USER_*`, `ALL_*`, `DBA_*` 3가지 접두어의 차이를 설명하시오."
- **표준 INFORMATION_SCHEMA 형**: "ISO 표준 INFORMATION_SCHEMA 에서 **테이블 목록 · 컬럼 · 제약조건** 을 조회하는 3개 뷰 이름은?"

#### 답안 프레임워크 (4단계 — "오·표·SS·용")

1. **오**(Oracle `USER_*`/`ALL_*`/`DBA_*`) — **`USER_*`**: 현재 사용자 소유 객체(본인 것), **`ALL_*`**: 현재 사용자가 접근 가능한 모든 객체(본인 + 권한 받은 것), **`DBA_*`**: DB 전체 객체(DBA 권한 필요).
2. **표**(표준/MySQL/PostgreSQL `INFORMATION_SCHEMA`) — ISO/IEC 9075 표준. `INFORMATION_SCHEMA.TABLES · COLUMNS · TABLE_CONSTRAINTS · KEY_COLUMN_USAGE · CHECK_CONSTRAINTS · VIEWS · ROUTINES`.
3. **SS**(SQL Server `sys.*` + INFORMATION_SCHEMA 병행) — `sys.tables · sys.columns · sys.check_constraints · sys.foreign_keys · sys.indexes · sys.views · sys.database_principals`.
4. **용**(용도별 쿼리) — 테이블 목록, 컬럼 스펙, 제약조건 목록, 인덱스 목록, 뷰 정의, 권한 조회 등 5~6가지 표준 패턴을 암기.

#### 채점 키워드

`데이터 사전(Data Dictionary)` · `시스템 카탈로그(System Catalog)` · `USER_TABLES` · `USER_TAB_COLUMNS` · `USER_CONSTRAINTS` · `USER_CONS_COLUMNS` · `USER_INDEXES` · `USER_VIEWS` · `USER_TAB_PRIVS` · `ALL_TABLES` · `DBA_TABLES` · `INFORMATION_SCHEMA.TABLES` · `INFORMATION_SCHEMA.COLUMNS` · `INFORMATION_SCHEMA.TABLE_CONSTRAINTS` · `INFORMATION_SCHEMA.KEY_COLUMN_USAGE` · `INFORMATION_SCHEMA.CHECK_CONSTRAINTS` · `sys.tables` · `sys.columns` · `sys.foreign_keys` · `sys.check_constraints` · `DESCRIBE / DESC` · `SHOW TABLES` · `SHOW COLUMNS FROM` · `PRAGMA table_info (SQLite)` · `메타데이터(Metadata)`

#### 모범 답안

> **데이터 사전(Data Dictionary) 또는 시스템 카탈로그(System Catalog)** 는 DBMS 가 관리하는 **스키마 메타데이터** — 테이블 · 컬럼 · 제약조건 · 인덱스 · 뷰 · 사용자 · 권한 등 — 를 저장하는 읽기 전용 시스템 뷰의 집합으로, DDL 이 실행될 때 자동 갱신된다. Oracle 은 접두어 **`USER_*`(본인 소유) · `ALL_*`(접근 가능) · `DBA_*`(전체 DB — DBA 권한 필요)** 3단계 계층으로 제공하며, 대표 뷰는 `USER_TABLES`(테이블 목록) · `USER_TAB_COLUMNS`(컬럼 정의) · `USER_CONSTRAINTS`(제약조건) · `USER_CONS_COLUMNS`(제약조건의 대상 컬럼) · `USER_INDEXES`(인덱스) · `USER_VIEWS`(뷰 정의) 이다. MySQL · PostgreSQL · 표준 SQL(ISO/IEC 9075) 은 **`INFORMATION_SCHEMA`** 를 사용하며 `INFORMATION_SCHEMA.TABLES · COLUMNS · TABLE_CONSTRAINTS · KEY_COLUMN_USAGE · CHECK_CONSTRAINTS · VIEWS` 가 공통으로 존재한다. SQL Server 는 `sys.tables · sys.columns · sys.foreign_keys · sys.check_constraints · sys.indexes · sys.views` 의 `sys.*` 카탈로그 뷰를 제공하되 `INFORMATION_SCHEMA` 도 병행 지원한다. 실무적으로는 **DBMS 공통 작업(스키마 마이그레이션, ORM Reverse Engineering, 자동 문서화)** 은 `INFORMATION_SCHEMA` 로, **DBMS 특화 기능(파티셔닝, 통계)** 은 네이티브 카탈로그(`USER_*` / `sys.*`)로 조회한다.

#### 자주 나오는 오답 패턴

1. **`SELECT * FROM TABLES`** — 표준은 `INFORMATION_SCHEMA.TABLES`, Oracle 은 `USER_TABLES`. 스키마 접두어 누락 단골.
2. **`DESCRIBE EMP` 를 SQL 표준으로 혼동** — `DESCRIBE`/`DESC` 는 Oracle SQL*Plus, MySQL 확장. 표준 ANSI SQL 에는 없음. 표준 방법은 `INFORMATION_SCHEMA.COLUMNS` 조회.
3. **`USER_TABLES` 에 다른 사용자 테이블도 있을 것** — `USER_TABLES` 는 **본인 소유만**. 다른 사용자 것은 `ALL_TABLES` 또는 `DBA_TABLES`.
4. **`INFORMATION_SCHEMA` 가 Oracle 에도 있다고 착각** — Oracle 은 `INFORMATION_SCHEMA` 가 없고 `USER_*`/`ALL_*`/`DBA_*` 만 사용. (단, 최신 버전에서 일부 호환 뷰 존재.)

#### 코드 예시 L — Oracle 데이터 사전 조회

```sql
-- 데이터 사전 코드 예시 L: Oracle USER_* / ALL_* / DBA_*

-- 1) 현재 사용자의 테이블 목록
SELECT TABLE_NAME, TABLESPACE_NAME, NUM_ROWS
FROM USER_TABLES
ORDER BY TABLE_NAME;

-- 2) EMP 테이블의 컬럼 목록 (이름·타입·길이·NULL 허용)
SELECT COLUMN_NAME, DATA_TYPE, DATA_LENGTH, DATA_PRECISION, DATA_SCALE, NULLABLE, DATA_DEFAULT
FROM USER_TAB_COLUMNS
WHERE TABLE_NAME = 'EMP'
ORDER BY COLUMN_ID;

-- 3) EMP 테이블의 모든 제약조건
--    CONSTRAINT_TYPE: P=PK, R=FK, U=UNIQUE, C=CHECK(NOT NULL 포함), O=READ ONLY View, V=Check Option
SELECT CONSTRAINT_NAME, CONSTRAINT_TYPE, SEARCH_CONDITION, R_CONSTRAINT_NAME, STATUS
FROM USER_CONSTRAINTS
WHERE TABLE_NAME = 'EMP';

-- 4) 제약조건별 컬럼 매핑 (복합키 등)
SELECT UC.TABLE_NAME, UC.CONSTRAINT_NAME, UC.CONSTRAINT_TYPE, UCC.COLUMN_NAME, UCC.POSITION
FROM USER_CONSTRAINTS UC
JOIN USER_CONS_COLUMNS UCC
  ON UC.CONSTRAINT_NAME = UCC.CONSTRAINT_NAME
WHERE UC.TABLE_NAME = 'EMP'
ORDER BY UC.CONSTRAINT_NAME, UCC.POSITION;

-- 5) 인덱스 목록
SELECT INDEX_NAME, TABLE_NAME, UNIQUENESS, STATUS
FROM USER_INDEXES
WHERE TABLE_NAME = 'EMP';

-- 6) 뷰 정의 조회
SELECT VIEW_NAME, TEXT FROM USER_VIEWS WHERE VIEW_NAME = 'V_EMP_SUMMARY';

-- 7) 내가 부여받거나 부여한 객체 권한
SELECT GRANTOR, GRANTEE, TABLE_NAME, PRIVILEGE, GRANTABLE
FROM USER_TAB_PRIVS
WHERE TABLE_NAME = 'EMP';

-- 8) 현재 사용자의 시스템 권한
SELECT * FROM USER_SYS_PRIVS;

-- 9) 현재 사용자의 역할
SELECT * FROM USER_ROLE_PRIVS;

-- 10) 접근 가능한 모든 테이블 (ALL_* — 소유자 포함)
SELECT OWNER, TABLE_NAME FROM ALL_TABLES ORDER BY OWNER, TABLE_NAME;

-- 11) DB 전체 테이블 (DBA 권한 필요)
-- SELECT OWNER, TABLE_NAME FROM DBA_TABLES ORDER BY OWNER;

-- 12) SQL*Plus 확장 (데이터 사전 아니지만 실기 단골)
-- DESC EMP;                                          -- 컬럼 구조 요약
-- DESCRIBE EMP;                                      -- 동일
```

#### 코드 예시 M — MySQL / PostgreSQL INFORMATION_SCHEMA

```sql
-- 데이터 사전 코드 예시 M: 표준 INFORMATION_SCHEMA (MySQL / PostgreSQL 공통)

-- 1) 현재 DB 의 테이블 목록
SELECT TABLE_NAME, TABLE_TYPE, TABLE_ROWS
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_SCHEMA = DATABASE()                       -- MySQL
-- WHERE TABLE_SCHEMA = CURRENT_SCHEMA()              -- PostgreSQL
  AND TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;

-- 2) EMP 테이블 컬럼 스펙
SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH,
       IS_NULLABLE, COLUMN_DEFAULT, ORDINAL_POSITION
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME = 'EMP'
ORDER BY ORDINAL_POSITION;

-- 3) 제약조건 목록
SELECT CONSTRAINT_NAME, CONSTRAINT_TYPE
FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'EMP';

-- 4) 제약조건 + 대상 컬럼 (복합키, FK)
SELECT KCU.CONSTRAINT_NAME, KCU.COLUMN_NAME, KCU.REFERENCED_TABLE_NAME, KCU.REFERENCED_COLUMN_NAME
FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE KCU
WHERE KCU.TABLE_SCHEMA = DATABASE() AND KCU.TABLE_NAME = 'EMP';

-- 5) CHECK 제약조건 (MySQL 8+, PostgreSQL)
SELECT CONSTRAINT_NAME, CHECK_CLAUSE
FROM INFORMATION_SCHEMA.CHECK_CONSTRAINTS
WHERE CONSTRAINT_SCHEMA = DATABASE();

-- 6) 인덱스 (MySQL 은 STATISTICS 사용)
SELECT INDEX_NAME, COLUMN_NAME, NON_UNIQUE, INDEX_TYPE
FROM INFORMATION_SCHEMA.STATISTICS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'EMP';

-- 7) 뷰
SELECT TABLE_NAME, VIEW_DEFINITION
FROM INFORMATION_SCHEMA.VIEWS
WHERE TABLE_SCHEMA = DATABASE();

-- 8) MySQL 확장 명령 (실기 단골)
SHOW DATABASES;                                       -- DB 목록
SHOW TABLES;                                          -- 현재 DB 의 테이블
SHOW TABLES FROM mydb;                                -- 다른 DB 의 테이블
SHOW COLUMNS FROM EMP;                                -- 컬럼 구조 (= DESCRIBE EMP;)
SHOW CREATE TABLE EMP;                                -- 테이블 DDL 원문
SHOW INDEX FROM EMP;                                  -- 인덱스
SHOW GRANTS FOR 'scott'@'localhost';                  -- 사용자 권한
DESCRIBE EMP;                                         -- 컬럼 요약 (MySQL/Oracle 공통)
DESC EMP;                                             -- 약어
```

#### 코드 예시 N — SQL Server sys.* + PostgreSQL 특수

```sql
-- 데이터 사전 코드 예시 N: SQL Server sys.* + PostgreSQL

-- SQL Server (sys 카탈로그 뷰)
SELECT name AS TABLE_NAME, object_id, create_date, modify_date
FROM sys.tables
ORDER BY name;

SELECT t.name AS TABLE_NAME, c.name AS COLUMN_NAME,
       ty.name AS DATA_TYPE, c.max_length, c.is_nullable
FROM sys.columns c
JOIN sys.tables  t  ON c.object_id = t.object_id
JOIN sys.types   ty ON c.user_type_id = ty.user_type_id
WHERE t.name = 'EMP'
ORDER BY c.column_id;

-- CHECK / FK 제약조건
SELECT * FROM sys.check_constraints WHERE parent_object_id = OBJECT_ID('EMP');
SELECT * FROM sys.foreign_keys     WHERE parent_object_id = OBJECT_ID('EMP');

-- 인덱스
SELECT name, type_desc, is_unique, is_primary_key
FROM sys.indexes
WHERE object_id = OBJECT_ID('EMP');

-- SQL Server 확장
EXEC sp_help 'EMP';                                  -- 테이블 종합 정보
EXEC sp_columns EMP;                                 -- 컬럼 상세

-- PostgreSQL 특수 (psql 명령)
-- \dt                                               -- 테이블 목록
-- \d emp                                            -- emp 구조
-- \d+ emp                                           -- 상세
-- \di                                               -- 인덱스 목록

-- PostgreSQL pg_catalog (네이티브)
SELECT tablename FROM pg_tables WHERE schemaname = 'public';
SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'emp';

-- SQLite
-- .tables                                           -- 테이블 목록
-- PRAGMA table_info(EMP);                           -- 컬럼 스펙
-- SELECT name FROM sqlite_master WHERE type='table';
```

## 기출·변형 문제

### 문제 1 (SQL 작성형) — CREATE TABLE + 제약조건 6종

**물음**: 아래 요구사항에 맞추어 `STUDENT` 테이블을 생성하는 DDL 을 Oracle 기준으로 작성하시오.
- `SNO` (학번, 4자리 숫자) — **기본키** (제약조건 이름: `PK_STUDENT`)
- `SNAME` (이름, 가변 문자 20자) — **NOT NULL**
- `EMAIL` (이메일, 가변 문자 50자) — **유일성 제약** (이름: `UK_STUDENT_EMAIL`)
- `AGE` (나이, 숫자 3자리) — **0 이상 150 이하** (이름: `CK_STUDENT_AGE`)
- `STATUS` (상태, 가변 문자 10자) — **기본값 'ACTIVE'**
- `DEPTNO` (학과번호, 숫자 2자리) — 부모 테이블 `DEPT(DEPTNO)` 를 참조, **부모 삭제 시 NULL 로 설정** (이름: `FK_STUDENT_DEPT`)

**모범답안**:

```sql
CREATE TABLE STUDENT (
    SNO     NUMBER(4),
    SNAME   VARCHAR2(20) NOT NULL,
    EMAIL   VARCHAR2(50),
    AGE     NUMBER(3),
    STATUS  VARCHAR2(10) DEFAULT 'ACTIVE',
    DEPTNO  NUMBER(2),
    CONSTRAINT PK_STUDENT         PRIMARY KEY (SNO),
    CONSTRAINT UK_STUDENT_EMAIL   UNIQUE (EMAIL),
    CONSTRAINT CK_STUDENT_AGE     CHECK (AGE BETWEEN 0 AND 150),
    CONSTRAINT FK_STUDENT_DEPT    FOREIGN KEY (DEPTNO)
                                  REFERENCES DEPT(DEPTNO)
                                  ON DELETE SET NULL
);
```

**채점 키워드**: `CREATE TABLE`, `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, `FOREIGN KEY ... REFERENCES`, `ON DELETE SET NULL`, `CONSTRAINT 이름`

**해설**: 실기 최빈출 패턴으로 **제약조건 6종 모두** 가 등장한다. 테이블 레벨 `CONSTRAINT 이름 ...` 형식을 사용하면 이후 `ALTER TABLE ... DROP CONSTRAINT 이름` 으로 개별 삭제가 가능하다. `BETWEEN A AND B` 는 양끝 포함이므로 `0 ≤ AGE ≤ 150` 조건에 부합. FK 참조 동작은 `ON DELETE CASCADE`(동반 삭제), `SET NULL`(NULL 처리), `NO ACTION`(기본/거부) 중 선택 — 문제에서 "NULL 로 설정" 이라 했으므로 `SET NULL`. 필기 [2_1_1 DDL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 1 기반 변형 / 필기 `2_1_1_DDL_Data_Definition_Language` 기반.

### 문제 2 (SQL 작성형) — 조건부 SELECT + GROUP BY + HAVING

**물음**: `EMP` 테이블에서 **각 부서(DEPTNO) 별 사원 수와 평균 급여** 를 조회하되, (a) `COMM` 이 NULL 이 아닌 사원만 집계 대상으로 하고, (b) 부서별 **평균 급여가 2000 이상** 인 부서만 출력하며, (c) 평균 급여 **내림차순** 으로 정렬하시오.

**모범답안**:

```sql
SELECT DEPTNO,
       COUNT(*)    AS 사원수,
       AVG(SAL)    AS 평균급여
FROM EMP
WHERE COMM IS NOT NULL             -- (a) 행 필터: COMM NULL 제외
GROUP BY DEPTNO
HAVING AVG(SAL) >= 2000            -- (b) 그룹 필터: 평균 2000 이상
ORDER BY 평균급여 DESC;            -- (c) 정렬: 평균 내림차순
```

**채점 키워드**: `GROUP BY`, `HAVING`, `COUNT(*)`, `AVG(SAL)`, `IS NOT NULL`, `ORDER BY ... DESC`, `집계함수는 HAVING`

**해설**: `WHERE` 와 `HAVING` 의 구분이 핵심. `WHERE COMM IS NOT NULL` 은 **집계 전 행 필터** 이고, `HAVING AVG(SAL) >= 2000` 은 **집계 후 그룹 필터** 이다. 처리 순서는 FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY. `WHERE AVG(SAL) >= 2000` 으로 쓰면 "group function is not allowed here" 오류. NULL 은 `=` 비교 불가, 반드시 `IS NULL`/`IS NOT NULL`. 필기 [2_1_2 DML] 연결.

**출처**: 공식 출제기준 5-1 수행준거 2 기반 변형 / 필기 `2_1_2_DML_Data_Manipulation_Language` 기반.

### 문제 3 (SQL 작성형) — INSERT / UPDATE / DELETE 트랜잭션 세트

**물음**: 다음 3개의 DML 을 하나의 트랜잭션으로 수행한 뒤 변경을 영구 반영하시오. (1) `EMP` 에 `(1200, '김실기', 3500, 10)` 을 추가. (2) 10번 부서 모든 사원의 급여를 **5% 인상**. (3) `SAL` 이 NULL 인 사원을 모두 삭제. 마지막에 트랜잭션을 완료.

**모범답안**:

```sql
INSERT INTO EMP (EMPNO, ENAME, SAL, DEPTNO)
VALUES (1200, '김실기', 3500, 10);

UPDATE EMP
SET SAL = SAL * 1.05
WHERE DEPTNO = 10;

DELETE FROM EMP
WHERE SAL IS NULL;

COMMIT;
```

**채점 키워드**: `INSERT INTO ... VALUES`, `UPDATE ... SET ... WHERE`, `DELETE FROM ... WHERE`, `COMMIT`, `IS NULL`, `WHERE` 명시

**해설**: 3개 명령을 별도 트랜잭션으로 실행 후 마지막 `COMMIT` 으로 영구 반영. `UPDATE/DELETE` 의 `WHERE` 누락은 전체 행을 영향시키는 실수로 채점 감점. NULL 삭제 조건은 `=` 이 아닌 `IS NULL` 로 작성. `COMMIT` 누락 시 다른 세션에는 변경 내역이 보이지 않는다. 필기 [2_1_2 DML] + [2_1_4 TCL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 2·3 기반 변형 / 필기 `2_1_2_DML_Data_Manipulation_Language`, `2_1_4_TCL_Transaction_Control_Language` 기반.

### 문제 4 (SQL 작성형) — GRANT + REVOKE 권한 관리

**물음**: 다음을 순서대로 SQL 로 작성하시오. (1) 사용자 `SCOTT` 에게 `EMP` 테이블의 `SELECT`, `INSERT`, `UPDATE` 권한을 **재부여 가능하게** 부여. (2) `HR` 사용자에게 `EMP` 테이블의 `SELECT` 권한을 부여. (3) `SCOTT` 로부터 `INSERT`, `UPDATE` 권한만 회수. (4) `EMP` 테이블의 `SELECT` 권한을 모든 사용자(`PUBLIC`) 에게 부여.

**모범답안**:

```sql
-- (1) SCOTT 에게 재부여 가능한 권한
GRANT SELECT, INSERT, UPDATE ON EMP TO SCOTT WITH GRANT OPTION;

-- (2) HR 에게 SELECT
GRANT SELECT ON EMP TO HR;

-- (3) SCOTT 로부터 INSERT, UPDATE 만 회수
REVOKE INSERT, UPDATE ON EMP FROM SCOTT;

-- (4) PUBLIC 에 SELECT 개방
GRANT SELECT ON EMP TO PUBLIC;
```

**채점 키워드**: `GRANT`, `REVOKE`, `ON 객체 TO 사용자`, `ON 객체 FROM 사용자`, `WITH GRANT OPTION`, `PUBLIC`, `SELECT / INSERT / UPDATE` 개별 권한

**해설**: `GRANT ... TO ...`, `REVOKE ... FROM ...` 전치사 구분이 최빈출 함정. `WITH GRANT OPTION` 은 수령자가 제3자에게 재부여할 수 있게 하며, 회수 시 전파된 권한도 연쇄 회수(Oracle 기본). `PUBLIC` 은 모든 사용자 그룹. 필기 [2_1_3 DCL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 3 기반 변형 / 필기 `2_1_3_DCL_Data_Control_Language` 기반.

### 문제 5 (SQL 작성형) — SAVEPOINT 와 부분 ROLLBACK

**물음**: 다음 트랜잭션 시나리오를 SQL 로 작성하시오. (1) 사원 `(5001, '세A', 1500)` 삽입. (2) `SP1` 세이브포인트 설정. (3) 사원 `(5002, '세B', 2000)` 삽입. (4) `SP2` 세이브포인트 설정. (5) 사원 `(5003, '세C', 2500)` 삽입. (6) **`SP2` 이후 변경만 취소** (세C 만 취소). (7) 나머지(세A, 세B) 변경 사항을 영구 반영.

**모범답안**:

```sql
INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (5001, '세A', 1500);
SAVEPOINT SP1;

INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (5002, '세B', 2000);
SAVEPOINT SP2;

INSERT INTO EMP (EMPNO, ENAME, SAL) VALUES (5003, '세C', 2500);

ROLLBACK TO SAVEPOINT SP2;      -- 세C 만 취소, 세A·세B 는 유지
COMMIT;                          -- 세A, 세B 영구 반영
```

**채점 키워드**: `SAVEPOINT name`, `ROLLBACK TO SAVEPOINT name`, `COMMIT`, `부분 롤백`, 세이브포인트 위치

**해설**: `SAVEPOINT SP2` 는 세B 직후 설정했으므로 `ROLLBACK TO SAVEPOINT SP2` 는 **그 지점 이후의 변경(= 세C 삽입)** 만 취소하고 이전(세A, 세B) 는 보존한다. `COMMIT` 하면 유효한 변경이 영구 반영되고 모든 세이브포인트는 삭제된다. `SP1` 지점으로 롤백하면 세B 도 취소되었을 것. 필기 [2_1_4 TCL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 3 기반 변형 / 필기 `2_1_4_TCL_Transaction_Control_Language` 기반.

### 문제 6 (SQL 작성형) — ALTER TABLE 3가지 변경

**물음**: 이미 생성된 `EMP` 테이블에 대해 다음 작업을 Oracle SQL 로 작성하시오. (1) `JOB` 컬럼(VARCHAR2(10)) 을 추가. (2) `SAL` 컬럼의 데이터 타입을 `NUMBER(9,2)` 로 변경. (3) `COMM` 컬럼을 삭제. (4) `JOB` 컬럼에 `CK_EMP_JOB` 이라는 이름의 `IN ('CLERK','MANAGER','ANALYST','SALESMAN','PRESIDENT')` CHECK 제약조건 추가.

**모범답안**:

```sql
-- (1) 컬럼 추가
ALTER TABLE EMP ADD (JOB VARCHAR2(10));

-- (2) 컬럼 타입 수정 (Oracle: MODIFY)
ALTER TABLE EMP MODIFY (SAL NUMBER(9, 2));

-- (3) 컬럼 삭제
ALTER TABLE EMP DROP COLUMN COMM;

-- (4) CHECK 제약조건 추가
ALTER TABLE EMP
    ADD CONSTRAINT CK_EMP_JOB
    CHECK (JOB IN ('CLERK','MANAGER','ANALYST','SALESMAN','PRESIDENT'));
```

**채점 키워드**: `ALTER TABLE ... ADD`, `MODIFY`, `DROP COLUMN`, `ADD CONSTRAINT ... CHECK`, `IN (...)`, 제약조건 이름

**해설**: Oracle 은 `ADD (컬럼)` · `MODIFY (컬럼)` 괄호를 사용하며, 컬럼 삭제는 `DROP COLUMN`. MySQL 은 `ADD COLUMN` · `MODIFY COLUMN` 또는 `CHANGE COLUMN`, SQL Server 는 `ALTER COLUMN` 사용. 제약조건은 이름을 지정해야 이후 개별 `DROP CONSTRAINT` 가능. 필기 [2_1_1 DDL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 1 기반 변형 / 필기 `2_1_1_DDL_Data_Definition_Language` 기반.

### 문제 7 (SQL 작성형) — 데이터 사전 조회

**물음**: 현재 사용자 스키마에서 (1) **테이블 목록**, (2) `EMP` 테이블의 **컬럼 이름·데이터 타입·NULL 허용 여부**, (3) `EMP` 테이블의 **모든 제약조건 이름과 유형** 을 조회하는 SQL 을 **Oracle** 과 **MySQL** 두 DBMS 로 각각 작성하시오.

**모범답안**:

```sql
-- Oracle

-- (1) 테이블 목록
SELECT TABLE_NAME FROM USER_TABLES ORDER BY TABLE_NAME;

-- (2) EMP 컬럼 스펙
SELECT COLUMN_NAME, DATA_TYPE, DATA_LENGTH, NULLABLE
FROM USER_TAB_COLUMNS
WHERE TABLE_NAME = 'EMP'
ORDER BY COLUMN_ID;

-- (3) EMP 제약조건
SELECT CONSTRAINT_NAME, CONSTRAINT_TYPE, SEARCH_CONDITION
FROM USER_CONSTRAINTS
WHERE TABLE_NAME = 'EMP';

-- MySQL

-- (1) 테이블 목록
SHOW TABLES;
-- 또는
SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA = DATABASE();

-- (2) EMP 컬럼 스펙
SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'EMP';

-- (3) EMP 제약조건
SELECT CONSTRAINT_NAME, CONSTRAINT_TYPE
FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'EMP';
```

**채점 키워드**: `USER_TABLES`, `USER_TAB_COLUMNS`, `USER_CONSTRAINTS`, `INFORMATION_SCHEMA.TABLES / COLUMNS / TABLE_CONSTRAINTS`, `SHOW TABLES`, `DATABASE()`

**해설**: Oracle 은 `USER_*` 접두어(본인 소유만), MySQL/PostgreSQL 은 표준 `INFORMATION_SCHEMA` 를 사용한다. `CONSTRAINT_TYPE` 코드는 Oracle 이 `P/R/U/C` (PK/FK/UNIQUE/CHECK), 표준은 `PRIMARY KEY`/`FOREIGN KEY`/`UNIQUE`/`CHECK` 문자열이다. MySQL 의 `SHOW TABLES`/`DESCRIBE EMP` 는 편의 명령. 필기 [2_1_1 DDL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 4 기반 변형 / 필기 `2_1_1_DDL_Data_Definition_Language` 기반.

### 문제 8 (약술형) — DROP vs TRUNCATE vs DELETE

**물음**: `DROP TABLE`, `TRUNCATE TABLE`, `DELETE FROM` 의 차이를 **분류 · WHERE 절 사용 여부 · Rollback 가능 여부 · Auto Increment 초기화 · 트리거 발동** 5가지 관점에서 설명하시오.

**모범답안**:

| 관점 | `DROP TABLE` | `TRUNCATE TABLE` | `DELETE FROM` |
|---|---|---|---|
| 분류 | DDL | DDL (일부 DML 분류) | DML |
| 대상 | 테이블 구조+데이터 | 데이터만 (구조 유지) | 데이터만 |
| `WHERE` | 불가 | 불가 (전체) | **가능** |
| Rollback | 불가 (묵시적 커밋) | 불가 (묵시적 커밋) | **가능** (COMMIT 전까지) |
| Auto Increment | 테이블 제거됨 | **1 로 초기화** | 유지 |
| 트리거 | 미발동 | 미발동 | **발동** |
| 속도 | 매우 빠름 | 매우 빠름 | 느림 |

> **DROP** 은 테이블 **구조까지 제거** 하는 완전 삭제로, 이후 참조 불가. **TRUNCATE** 는 **데이터만 빠르게 삭제** 하면서 구조와 권한은 유지하되 묵시적 커밋으로 `ROLLBACK` 이 불가하고 Auto Increment 값이 1 로 초기화된다. **DELETE** 는 DML 로서 `WHERE` 조건으로 **선택 삭제** 가 가능하고 `COMMIT` 전까지 `ROLLBACK` 으로 복구할 수 있으며 `BEFORE/AFTER DELETE` 트리거를 발동시킨다.

**채점 키워드**: `DDL vs DML`, `WHERE 사용 여부`, `Rollback`, `묵시적 커밋`, `Auto Increment 초기화`, `트리거 발동`, 속도

**해설**: 실기 단골 약술형으로 **3종 비교표** 를 그대로 답안에 쓰면 가장 안전하다. 특히 `TRUNCATE` 는 일부 교재가 DML 로 분류하지만 공식 출제기준과 Oracle·MySQL 매뉴얼 모두 DDL 로 분류하며, "Rollback 불가" 와 "Auto Increment 초기화" 가 차별화 포인트. 필기 [2_1_1 DDL] + [2_1_2 DML] 연결.

**출처**: 공식 출제기준 5-1 수행준거 1·2 기반 변형 / 필기 `2_1_1_DDL_Data_Definition_Language`, `2_1_2_DML_Data_Manipulation_Language` 기반.

### 문제 9 (SQL 추적형) — SELECT 논리 처리 순서

**물음**: 아래 SQL 의 **논리적 처리 순서** 를 각 절의 실행 번호로 표기하고, 결과 행을 추적하시오. (EMP 테이블: 10번 부서 3명 평균 3000, 20번 부서 2명 평균 2000, 30번 부서 4명 평균 1500)

```sql
SELECT DEPTNO, AVG(SAL) AS 평균
FROM EMP
WHERE SAL >= 1500
GROUP BY DEPTNO
HAVING AVG(SAL) >= 2000
ORDER BY 평균 DESC;
```

**모범답안**:

**논리 실행 순서**: ① `FROM EMP` → ② `WHERE SAL >= 1500` → ③ `GROUP BY DEPTNO` → ④ `HAVING AVG(SAL) >= 2000` → ⑤ `SELECT DEPTNO, AVG(SAL)` → ⑥ `ORDER BY 평균 DESC`

추적:
1. **FROM**: EMP 전체 9행 로드.
2. **WHERE SAL >= 1500**: 1500 미만 제외 (30번 부서의 일부 저급여자 제외 가능).
3. **GROUP BY DEPTNO**: 10/20/30 세 그룹으로 묶음.
4. **HAVING AVG(SAL) >= 2000**: 평균 2000 이상만 — 10번(3000) ✓, 20번(2000) ✓, 30번(1500) ✗ → 10·20 만 남음.
5. **SELECT**: DEPTNO, AVG(SAL) 컬럼 투영.
6. **ORDER BY 평균 DESC**: 평균 내림차순 — 10번(3000) → 20번(2000).

**최종 결과**:
```
DEPTNO | 평균
-------+------
  10   | 3000
  20   | 2000
```

**채점 키워드**: `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`, 각 단계 결과, `HAVING 은 집계 후`, 내림차순 정렬

**해설**: SELECT 6대 절의 **작성 순서와 논리 실행 순서가 다르다** 는 점이 실기 함정. `WHERE` 는 개별 행 필터, `HAVING` 은 그룹 집계 결과 필터로 순서가 고정. `SELECT` 의 alias (`평균`) 는 `ORDER BY` 에서만 참조 가능하고 `WHERE`/`GROUP BY` 에서는 대부분의 DBMS 에서 불가. 필기 [2_1_2 DML] 연결.

**출처**: 공식 출제기준 5-1 수행준거 2 기반 변형 / 필기 `2_1_2_DML_Data_Manipulation_Language` 기반.

### 문제 10 (단답형 빈칸 채우기) — 키워드 복원 5종

**물음**: 다음 SQL 의 빈칸 ⓐ~ⓔ 에 들어갈 **SQL 키워드** 를 정확히 쓰시오.

```sql
-- 1)
CREATE TABLE EMP (
    EMPNO NUMBER(4),
    ENAME VARCHAR2(20) [ⓐ] NULL,
    DEPTNO NUMBER(2),
    CONSTRAINT PK_EMP PRIMARY KEY (EMPNO),
    CONSTRAINT FK_EMP FOREIGN KEY (DEPTNO)
        [ⓑ] DEPT(DEPTNO) ON DELETE CASCADE
);

-- 2)
SELECT DEPTNO, COUNT(*) FROM EMP
GROUP BY DEPTNO
[ⓒ] COUNT(*) >= 3;

-- 3)
GRANT SELECT ON EMP [ⓓ] SCOTT WITH GRANT OPTION;

-- 4)
ROLLBACK [ⓔ] SAVEPOINT SP1;
```

**모범답안**:

| 빈칸 | 정답 | 설명 |
|---|---|---|
| ⓐ | `NOT` | `NOT NULL` 제약조건 |
| ⓑ | `REFERENCES` | FK 참조 키워드 |
| ⓒ | `HAVING` | 집계 필터 (WHERE 는 집계 전) |
| ⓓ | `TO` | GRANT 는 `TO`, REVOKE 는 `FROM` |
| ⓔ | `TO` | `ROLLBACK TO SAVEPOINT name` |

**채점 키워드**: `NOT NULL`, `REFERENCES`, `HAVING`, `TO` (GRANT), `TO SAVEPOINT`

**해설**: 실기 정답 키워드 복원형 단골. 특히 ⓓ 는 `TO`, REVOKE 는 `FROM` 으로 전치사가 다르다는 함정, ⓔ 는 `ROLLBACK TO` (`TO` 없이 `ROLLBACK SAVEPOINT SP1` 은 오류). ⓒ `HAVING` 과 `WHERE` 구분, ⓑ `REFERENCES` (REFERENCE 단수가 아닌 복수형 정확 표기) 가 채점 포인트. 필기 [2_1_1 DDL] + [2_1_2 DML] + [2_1_3 DCL] + [2_1_4 TCL] 연결.

**출처**: 공식 출제기준 5-1 수행준거 1·2·3 기반 종합 변형 / 필기 4개 모두 기반.

## 키워드 체크리스트

| 키워드 | 한 줄 정의 |
|---|---|
| SQL | 관계형 DB 질의 언어 |
| DDL | 구조 정의(CREATE/ALTER/DROP) |
| DML | 데이터 조작(CRUD) |
| DCL | 권한 제어(GRANT/REVOKE) |
| TCL | 트랜잭션 제어(COMMIT 등) |
| CREATE TABLE | 테이블 생성 |
| ALTER TABLE | 테이블 구조 변경 |
| DROP TABLE | 테이블 완전 삭제 |
| TRUNCATE TABLE | 데이터만 삭제+auto-commit |
| RENAME | 테이블 이름 변경 |
| ADD COLUMN | 컬럼 추가 |
| MODIFY COLUMN | 컬럼 타입 수정 (Oracle) |
| ALTER COLUMN | 컬럼 타입 수정 (MS/PG) |
| CHANGE COLUMN | 이름+타입 수정 (MySQL) |
| DROP COLUMN | 컬럼 삭제 |
| PRIMARY KEY | 기본키, Entity 무결성 |
| FOREIGN KEY | 외래키, 참조 무결성 |
| REFERENCES | FK 참조 대상 표기 |
| UNIQUE | 유일성 제약 |
| NOT NULL | NULL 금지 |
| CHECK | 도메인 값 제한 |
| DEFAULT | 기본값 지정 |
| CONSTRAINT 이름 | 제약조건에 이름 부여 |
| ON DELETE CASCADE | 부모 삭제 시 자식 동반 |
| ON DELETE SET NULL | 부모 삭제 시 자식 NULL |
| ON DELETE NO ACTION | 부모 삭제 거부(기본) |
| CASCADE CONSTRAINTS | DROP 시 FK 연쇄 |
| Entity 무결성 | PK NOT NULL UNIQUE |
| 참조 무결성 | FK 유효 값 |
| 도메인 무결성 | CHECK 범위 |
| 묵시적 커밋 | DDL/DCL 자동 commit |
| NUMBER(p,s) | Oracle 숫자 타입 |
| VARCHAR2(n) | Oracle 가변 문자열 |
| VARCHAR(n) | 표준 가변 문자열 |
| CHAR(n) | 고정 문자열 |
| DATE | 날짜 타입 |
| TIMESTAMP | 날짜+시간 |
| CLOB/BLOB | 대용량 문자/이진 |
| SELECT | 조회 |
| INSERT | 삽입 |
| UPDATE | 수정 |
| DELETE | 삭제 |
| FROM | 소스 테이블 |
| WHERE | 행 필터 (집계 전) |
| GROUP BY | 그룹화 |
| HAVING | 그룹 필터 (집계 후) |
| ORDER BY | 정렬 |
| ASC / DESC | 오름/내림차순 |
| DISTINCT | 중복 제거 |
| AS alias | 별칭 |
| AND / OR / NOT | 논리 연산자 |
| BETWEEN A AND B | 범위(양끝 포함) |
| IN (list) | 집합 매칭 |
| LIKE '%_' | 패턴 (% 다수, _ 단일) |
| IS NULL | NULL 비교(=는 불가) |
| IS NOT NULL | NULL 아님 |
| NVL(col, 0) | Oracle NULL 치환 |
| COALESCE | 표준 NULL 치환 |
| IFNULL | MySQL NULL 치환 |
| COUNT(*) | 행 개수 |
| SUM / AVG | 합계/평균 |
| MAX / MIN | 최대/최소 |
| INSERT INTO ... VALUES | 명시형 삽입 |
| INSERT INTO ... SELECT | 복사형 삽입 |
| UPDATE ... SET ... WHERE | 조건부 수정 |
| DELETE FROM ... WHERE | 조건부 삭제 |
| SYSDATE | Oracle 현재 시각 |
| CURRENT_DATE | 표준 현재 날짜 |
| CASE WHEN THEN END | 조건 분기 식 |
| 논리적 처리 순서 | FROM→WHERE→GB→H→S→OB |
| ROWNUM | Oracle 상위 N행 |
| FETCH FIRST N ROWS | 표준 상위 N행 |
| LIMIT N | MySQL/PG 상위 N행 |
| TOP N | SQL Server 상위 N행 |
| GRANT | 권한 부여 |
| REVOKE | 권한 회수 |
| WITH GRANT OPTION | 재부여 허용 |
| PUBLIC | 모든 사용자 |
| 시스템 권한 | CREATE SESSION 등 |
| 객체 권한 | SELECT/INSERT 등 |
| ALL PRIVILEGES | 모든 권한 |
| 역할(Role) | 권한 묶음 |
| CONNECT / RESOURCE / DBA | Oracle 기본 역할 |
| RBAC | 역할 기반 접근 제어 |
| COMMIT | 트랜잭션 영구 반영 |
| ROLLBACK | 트랜잭션 취소 |
| SAVEPOINT name | 중간 지점 설정 |
| ROLLBACK TO SAVEPOINT | 부분 롤백 |
| SET TRANSACTION | 격리 수준 설정 |
| READ UNCOMMITTED | 최저(Dirty Read) |
| READ COMMITTED | 기본(Non-repeatable Read) |
| REPEATABLE READ | MySQL 기본 |
| SERIALIZABLE | 최고 |
| ACID | 원자·일관·고립·지속 |
| AUTOCOMMIT | 자동 커밋 모드 |
| 데이터 사전 | 시스템 메타데이터 |
| 시스템 카탈로그 | 동의어 |
| USER_TABLES | Oracle 본인 테이블 |
| USER_TAB_COLUMNS | Oracle 컬럼 정보 |
| USER_CONSTRAINTS | Oracle 제약조건 |
| USER_INDEXES | Oracle 인덱스 |
| USER_VIEWS | Oracle 뷰 |
| USER_TAB_PRIVS | Oracle 객체 권한 |
| ALL_TABLES | 접근 가능 모든 테이블 |
| DBA_TABLES | DB 전체(DBA 권한) |
| INFORMATION_SCHEMA | 표준 메타 스키마 |
| INFORMATION_SCHEMA.TABLES | 표준 테이블 목록 |
| INFORMATION_SCHEMA.COLUMNS | 표준 컬럼 목록 |
| TABLE_CONSTRAINTS | 표준 제약조건 |
| KEY_COLUMN_USAGE | 키 컬럼 매핑 |
| CHECK_CONSTRAINTS | CHECK 제약조건 |
| sys.tables | SQL Server 테이블 |
| sys.columns | SQL Server 컬럼 |
| sys.foreign_keys | SQL Server FK |
| sys.check_constraints | SQL Server CHECK |
| sys.indexes | SQL Server 인덱스 |
| DESCRIBE / DESC | 컬럼 구조 요약 |
| SHOW TABLES | MySQL 테이블 목록 |
| SHOW COLUMNS FROM | MySQL 컬럼 |
| SHOW CREATE TABLE | MySQL DDL 원문 |
| PRAGMA table_info | SQLite 컬럼 |

## 연습문제

### 연습문제 1 (DDL)

아래 요구사항에 맞추어 `BOOK` 테이블을 생성하는 Oracle DDL 을 작성하시오.
- `ISBN` (13자 고정 문자) — **기본키**
- `TITLE` (가변 문자 100) — **NOT NULL**
- `PRICE` (숫자 8,2) — **0 이상 CHECK**
- `STOCK` (숫자 4) — **기본값 0**
- `CATEGORY_ID` (숫자 2) — `CATEGORY(ID)` 참조, 부모 삭제 시 자식 동반 삭제

<details>
<summary>정답 보기</summary>

```sql
CREATE TABLE BOOK (
    ISBN         CHAR(13),
    TITLE        VARCHAR2(100) NOT NULL,
    PRICE        NUMBER(8, 2),
    STOCK        NUMBER(4)     DEFAULT 0,
    CATEGORY_ID  NUMBER(2),
    CONSTRAINT PK_BOOK        PRIMARY KEY (ISBN),
    CONSTRAINT CK_BOOK_PRICE  CHECK (PRICE >= 0),
    CONSTRAINT FK_BOOK_CAT    FOREIGN KEY (CATEGORY_ID)
                              REFERENCES CATEGORY(ID)
                              ON DELETE CASCADE
);
```

**채점 키워드**: `CHAR(13)`, `NOT NULL`, `CHECK (PRICE >= 0)`, `DEFAULT 0`, `REFERENCES CATEGORY(ID)`, `ON DELETE CASCADE`, `CONSTRAINT 이름`

</details>

### 연습문제 2 (DML - SELECT)

`EMP(EMPNO, ENAME, JOB, SAL, DEPTNO, COMM)` 테이블에서 다음을 만족하는 SQL 을 작성하시오.
- 직무(`JOB`)가 `'MANAGER'` 이거나 `'ANALYST'` 이면서
- 급여(`SAL`) 가 **2500 ~ 5000 사이** 이고
- 커미션(`COMM`) 이 NULL 이 아닌 사원의
- 이름(`ENAME`)·급여·부서번호(`DEPTNO`) 를 부서 오름차순, 급여 내림차순으로 조회.

<details>
<summary>정답 보기</summary>

```sql
SELECT ENAME, SAL, DEPTNO
FROM EMP
WHERE JOB IN ('MANAGER', 'ANALYST')
  AND SAL BETWEEN 2500 AND 5000
  AND COMM IS NOT NULL
ORDER BY DEPTNO ASC, SAL DESC;
```

**채점 키워드**: `IN (...)`, `BETWEEN A AND B`, `IS NOT NULL`, `ORDER BY DEPTNO ASC, SAL DESC`, `AND` 결합

</details>

### 연습문제 3 (DML - 집계)

`EMP` 테이블에서 **부서별 사원 수가 3명 이상** 인 부서의 `DEPTNO`, `사원수`, `총급여`, `최고급여` 를 총급여 내림차순으로 조회하시오.

<details>
<summary>정답 보기</summary>

```sql
SELECT DEPTNO,
       COUNT(*)   AS 사원수,
       SUM(SAL)   AS 총급여,
       MAX(SAL)   AS 최고급여
FROM EMP
GROUP BY DEPTNO
HAVING COUNT(*) >= 3
ORDER BY 총급여 DESC;
```

**채점 키워드**: `GROUP BY`, `HAVING COUNT(*) >= 3`, `SUM`, `MAX`, 별칭, 내림차순. `WHERE COUNT(*) >= 3` 은 오류(집계는 `HAVING`).

</details>

### 연습문제 4 (DCL/TCL)

다음을 순서대로 SQL 로 작성하시오.
1. 사용자 `APP_USER` 에게 `EMP` 테이블의 **모든 권한** 을 재부여 가능한 옵션과 함께 부여.
2. `APP_USER` 로부터 `DELETE` 권한만 회수.
3. 트랜잭션 시작 후 10번 부서 급여를 10% 인상, `SP1` 세이브포인트 설정, 20번 부서도 5% 인상 후 `SP1` 까지만 롤백, 최종 커밋.

<details>
<summary>정답 보기</summary>

```sql
-- 1) 모든 권한 + 재부여
GRANT ALL PRIVILEGES ON EMP TO APP_USER WITH GRANT OPTION;

-- 2) DELETE 만 회수
REVOKE DELETE ON EMP FROM APP_USER;

-- 3) 트랜잭션
UPDATE EMP SET SAL = SAL * 1.10 WHERE DEPTNO = 10;
SAVEPOINT SP1;

UPDATE EMP SET SAL = SAL * 1.05 WHERE DEPTNO = 20;
ROLLBACK TO SAVEPOINT SP1;      -- 20번 인상 취소, 10번은 유지

COMMIT;
```

**채점 키워드**: `GRANT ALL PRIVILEGES ... WITH GRANT OPTION`, `REVOKE ... FROM`, `SAVEPOINT`, `ROLLBACK TO SAVEPOINT`, `COMMIT`

</details>

### 연습문제 5 (데이터 사전)

Oracle 에서 현재 사용자가 소유한 테이블 중 **컬럼 수가 10개 이상** 인 테이블 목록을 조회하는 SQL 을 작성하시오. (힌트: `USER_TAB_COLUMNS` 를 `TABLE_NAME` 으로 GROUP BY.)

<details>
<summary>정답 보기</summary>

```sql
SELECT TABLE_NAME, COUNT(*) AS 컬럼수
FROM USER_TAB_COLUMNS
GROUP BY TABLE_NAME
HAVING COUNT(*) >= 10
ORDER BY 컬럼수 DESC;
```

**채점 키워드**: `USER_TAB_COLUMNS`, `GROUP BY TABLE_NAME`, `HAVING COUNT(*) >= 10`, 별칭, 정렬

</details>

### 연습문제 6 (종합 — DDL + DML + TCL)

(1) 주문(`ORDER`) 테이블(`ORDER_ID` PK, `CUST_ID` FK, `AMOUNT` CHECK > 0, `ORDER_DATE` DEFAULT SYSDATE) 생성. (2) 주문 2건 삽입. (3) 1건 수정. (4) `SP1` 세이브포인트 설정 후 1건 삭제, `SP1` 까지 롤백. (5) COMMIT.

<details>
<summary>정답 보기</summary>

```sql
-- (1) DDL
CREATE TABLE ORDERS (          -- ORDER 는 예약어이므로 ORDERS 권장
    ORDER_ID    NUMBER(10),
    CUST_ID     NUMBER(10),
    AMOUNT      NUMBER(10, 2),
    ORDER_DATE  DATE          DEFAULT SYSDATE,
    CONSTRAINT PK_ORDERS         PRIMARY KEY (ORDER_ID),
    CONSTRAINT CK_ORDERS_AMOUNT  CHECK (AMOUNT > 0),
    CONSTRAINT FK_ORDERS_CUST    FOREIGN KEY (CUST_ID) REFERENCES CUSTOMER(ID)
);

-- (2) INSERT
INSERT INTO ORDERS (ORDER_ID, CUST_ID, AMOUNT) VALUES (1, 100, 50000);
INSERT INTO ORDERS (ORDER_ID, CUST_ID, AMOUNT) VALUES (2, 101, 75000);

-- (3) UPDATE
UPDATE ORDERS SET AMOUNT = 80000 WHERE ORDER_ID = 2;

-- (4) SAVEPOINT + 부분 롤백
SAVEPOINT SP1;
DELETE FROM ORDERS WHERE ORDER_ID = 1;
ROLLBACK TO SAVEPOINT SP1;       -- DELETE 취소, UPDATE 는 유지

-- (5) COMMIT
COMMIT;
```

**채점 키워드**: `ORDERS` (예약어 회피), `PK/FK/CHECK/DEFAULT`, `INSERT/UPDATE/DELETE`, `SAVEPOINT`, `ROLLBACK TO SAVEPOINT`, `COMMIT`

</details>

### 연습문제 7 (비교 약술형)

`TRUNCATE TABLE` 과 `DELETE FROM T` (WHERE 없음) 의 차이 3가지를 설명하시오.

<details>
<summary>정답 보기</summary>

**차이점 3가지**:

1. **분류와 커밋**: `TRUNCATE` 는 **DDL** 로 묵시적 커밋이 발생해 실행 후 `ROLLBACK` 불가. `DELETE` 는 **DML** 로 `COMMIT` 전까지 `ROLLBACK` 가능.
2. **Auto Increment**: `TRUNCATE` 는 Auto Increment/IDENTITY/SEQUENCE 값을 **1 로 초기화**. `DELETE` 는 기존 값 유지(다음 INSERT 시 이어서 증가).
3. **트리거 및 속도**: `TRUNCATE` 는 트리거 **미발동** + 메타데이터만 변경해 매우 빠름. `DELETE` 는 **행 단위 삭제 로그** 와 `BEFORE/AFTER DELETE` 트리거 **발동** 으로 느림.

보조 차이: `TRUNCATE` 는 `WHERE` 불가(전체 삭제), `DELETE` 는 `WHERE` 로 선택 삭제 가능. FK 참조 관계가 있으면 `TRUNCATE` 는 대부분 DBMS 에서 차단, `DELETE` 는 CASCADE 설정에 따라 가능.

**채점 키워드**: `DDL vs DML`, `Rollback 가능 여부`, `Auto Increment 초기화`, `트리거 발동`, `속도`

</details>

### 연습문제 8 (SELECT 논리 처리 순서 추적)

다음 SELECT 문에서 각 절의 **실행 순서** 를 번호로 표기하고, `WHERE` 대신 `HAVING` 에 해당 조건을 넣으면 오류가 나는 이유를 설명하시오.

```sql
SELECT JOB, SUM(SAL)
FROM EMP
WHERE DEPTNO = 10
GROUP BY JOB
HAVING SUM(SAL) >= 5000
ORDER BY SUM(SAL) DESC;
```

<details>
<summary>정답 보기</summary>

**실행 순서**:
1. `FROM EMP` (①)
2. `WHERE DEPTNO = 10` (②) — 행 필터 (집계 전)
3. `GROUP BY JOB` (③) — 그룹화
4. `HAVING SUM(SAL) >= 5000` (④) — 그룹 필터 (집계 후)
5. `SELECT JOB, SUM(SAL)` (⑤) — 투영
6. `ORDER BY SUM(SAL) DESC` (⑥) — 정렬

**HAVING 에 `DEPTNO = 10` 을 넣으면?**: `HAVING` 은 `GROUP BY` 이후에 평가되므로 집계된 그룹 안에서만 `DEPTNO` 를 참조해야 한다. `GROUP BY JOB` 에 포함되지 않은 `DEPTNO` 는 집계 함수를 거치지 않은 단일 컬럼으로서 그룹 수준에서 접근 불가 → "not a GROUP BY expression" / "column must appear in GROUP BY" 오류. 단일 행 조건은 집계 전에 적용해야 하므로 **`WHERE` 에 위치시키는 것이 맞다**.

반대로 `WHERE SUM(SAL) >= 5000` 은 집계 전 평가 시점에 `SUM(SAL)` 이 존재하지 않아 "group function is not allowed here" 오류.

**채점 키워드**: `FROM→WHERE→GROUP BY→HAVING→SELECT→ORDER BY`, `WHERE 는 행 필터 / HAVING 은 그룹 필터`, 집계 함수 사용 가능 절

</details>
