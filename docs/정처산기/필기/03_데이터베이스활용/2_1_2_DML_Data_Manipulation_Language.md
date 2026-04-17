---
title: "DML(Data Manipulation Language)"
subject: 정처산기
track: 필기
과목: "데이터베이스 활용"
과목번호: 3
대영역: "SQL 활용"
대영역번호: 2
중영역: "기본 SQL 작성"
중영역번호: 1
세세번호: 2
slug: "2_1_2_DML_Data_Manipulation_Language"
outline_path: "docs/정처산기/필기/03_데이터베이스활용/_outline.md"
prev: 2_1_1_DDL_Data_Definition_Language.md
next: 2_1_3_DCL_Data_Control_Language.md
related:
  - 2_1_1_DDL_Data_Definition_Language.md
  - 2_2_1_집합연산자.md
  - 2_2_2_조인_서브쿼리.md
est_read_min: 26
word_count_target: 9500
tags: ["정처산기", "필기", "데이터베이스활용", "SQL", "DML"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- DML(Data Manipulation Language)의 정의와 DDL·DCL·TCL과의 차이를 설명할 수 있는가?
- SELECT 문의 기본 절 구조와 내부 실행 순서(FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT)를 논리적으로 기술할 수 있는가?
- WHERE 절 비교 연산자, BETWEEN, IN, LIKE, IS NULL 등의 조건과 집계 함수(COUNT, SUM, AVG, MAX, MIN)를 사용할 수 있는가?
- INSERT, UPDATE, DELETE, MERGE 문을 표준 SQL 문법에 맞게 작성할 수 있으며, DELETE와 TRUNCATE의 차이를 구분할 수 있는가?
- NULL 값 처리 시 COALESCE, NVL, IS NULL 연산자의 동작 원리와 주의점을 이해하고, 문자열·날짜·숫자 함수의 대표 예를 활용할 수 있는가?

---

## 1. 개념 정의

**DML(Data Manipulation Language, 데이터 조작어)** 은 관계형 데이터베이스의 테이블에 저장된 튜플(tuple, 행)을 **조회·삽입·수정·삭제**하는 SQL 하위 언어이다. DML은 데이터 구조(스키마) 자체가 아니라 그 구조 위에 놓인 **실제 데이터**를 다루는 것을 본질로 하며, 데이터베이스 응용 프로그램에서 가장 빈번하게 사용되는 문장 집합이다. 표준 SQL에서 DML의 대표 문장은 `SELECT`, `INSERT`, `UPDATE`, `DELETE` 네 가지이며, SQL:2003 이후로는 `MERGE`(UPSERT, 병합) 문이 DML에 포함된다.

DML은 SQL 언어의 분류 체계에서 DDL(Data Definition Language)·DCL(Data Control Language)·TCL(Transaction Control Language)과 구별된다. DDL이 `CREATE`, `ALTER`, `DROP`, `TRUNCATE` 등 **스키마**에 작용한다면, DML은 스키마가 이미 존재하는 상태에서 그 안의 **데이터 인스턴스**에만 작용한다. DML 수행 결과는 트랜잭션(transaction) 범위 안에서만 유효하며, `COMMIT`이 호출되기 전까지는 논리적으로 임시 상태에 있다. 즉 DML은 트랜잭션 제어어(TCL)와 짝을 이루어 완전한 데이터 변경 의미론을 갖춘다.

관점에 따라 DML을 두 부류로 다시 나누기도 한다. 데이터를 읽기만 하고 변형하지 않는 `SELECT`를 **DQL(Data Query Language, 데이터 질의어)** 로 따로 분류하는 관례가 있으나, ANSI·ISO 표준 및 정처산기 출제기준에서는 일반적으로 DQL을 별도 분류로 두지 않고 **DML의 일부로 본다**. 본 세세항목에서도 출제기준에 따라 `SELECT`를 DML에 포함시켜 설명한다.

---

## 2. 배경과 필요성

데이터베이스가 등장하기 이전의 파일 시스템에서는 응용 프로그램이 각자 고유한 방식으로 파일을 읽고 썼다. 이는 데이터 중복, 무결성 훼손, 동시성 문제, 애플리케이션 종속성 등 다양한 문제를 야기했다. 1970년 E. F. Codd가 제안한 관계형 모델은 데이터를 수학적 릴레이션(relation)으로 추상화하고, **선언적 언어**로 접근할 수 있게 하는 것을 목표로 했다. 이 아이디어를 실현한 것이 SQL(Structured Query Language)이며, 그중에서도 데이터 조작을 담당하는 부분이 DML이다.

DML이 필요한 이유는 세 가지로 요약된다.

첫째, **데이터 독립성**을 확보하기 위함이다. DML은 "어떻게(How)"가 아닌 "무엇(What)"을 기술하는 선언형 언어이다. 사용자는 원하는 결과를 기술할 뿐, DBMS 내부의 질의 처리기(query processor)와 최적화기(optimizer)가 실행 계획을 선택한다. 이 덕분에 저장 구조가 변경되거나 인덱스가 새로 추가되어도 응용 프로그램의 SQL을 수정할 필요가 없다.

둘째, **일관된 접근 인터페이스**를 제공하기 위함이다. 표준 DML 문장은 Oracle, MySQL, PostgreSQL, SQL Server, MariaDB 등 여러 DBMS에서 공통으로 동작한다. 물론 벤더별 확장(방언)이 존재하지만, 핵심 문법은 ANSI/ISO SQL 표준을 공유한다. 이 덕분에 개발자·운영자 간의 의사소통과 이식성이 확보된다.

셋째, **집합 기반 사고(set-oriented thinking)** 를 가능하게 한다. DML의 `UPDATE`, `DELETE`, `SELECT`는 조건에 맞는 모든 행(row)에 대해 한 번의 문장으로 연산을 수행한다. 한 행씩 순차적으로 처리하는 절차적 프로그래밍과 달리, DML은 **집합 연산**으로 사고해야 한다. 이러한 선언적·집합적 특성이 오늘날 데이터베이스 프로그래밍의 기본 패러다임을 형성한다.

---

## 3. 원리와 구성요소

DML은 `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `MERGE` 다섯 가지 문장으로 구성된다. 각 문장은 다음과 같은 공통 구성을 가진다.

- **대상(target)**: 어떤 테이블(또는 뷰)에 대해 동작하는가. `FROM`, `INTO`, `UPDATE`, `USING` 절로 지정된다.
- **필터(predicate)**: 어떤 조건의 행에만 적용되는가. `WHERE`, `ON`, `HAVING` 절로 지정된다.
- **투영(projection)·변경(assignment)**: 어떤 컬럼을 반환하거나 변경하는가. `SELECT` 목록, `SET` 절, `VALUES` 절로 지정된다.
- **그룹화·정렬**: 결과를 어떻게 집계·정렬하는가. `GROUP BY`, `HAVING`, `ORDER BY` 절로 지정된다.
- **행 수 제한**: 상위 N건만 반환하거나 조작하는가. `LIMIT`, `TOP`, `FETCH FIRST`, `ROWNUM` 등으로 지정된다.

DML 중 가장 구조가 복잡한 문장은 `SELECT`이다. 개발자는 코드 순서대로 `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ...` 를 기술하지만, DBMS는 내부적으로 **논리적 실행 순서**에 따라 질의를 처리한다. 이 순서를 이해하는 것은 별칭(alias)의 가시성, 집계 함수의 위치, NULL 처리 등 수많은 SQL 규칙의 근거가 되므로 필수적이다.

### 3.1. SELECT 문의 논리적 실행 순서

```mermaid
flowchart TD
    Start(["질의 시작"]) --> FROM["1) FROM / JOIN<br/>소스 테이블에서 기본 집합 생성"]
    FROM --> WHERE["2) WHERE<br/>행 단위 조건 필터링"]
    WHERE --> GROUP["3) GROUP BY<br/>그룹 단위 집합 생성"]
    GROUP --> HAVING["4) HAVING<br/>그룹 단위 조건 필터링"]
    HAVING --> SELECT["5) SELECT<br/>열 투영과 집계 함수 평가"]
    SELECT --> DISTINCT["6) DISTINCT<br/>중복 행 제거"]
    DISTINCT --> ORDER["7) ORDER BY<br/>결과 행 정렬"]
    ORDER --> LIMIT["8) LIMIT / TOP / ROWNUM<br/>반환 행 수 제한"]
    LIMIT --> End(["최종 결과 집합"])
```

위 다이어그램은 표준 SQL이 규정한 **논리적 실행 순서(logical processing order)** 이다. 실제 최적화기는 동일한 결과를 보장하는 한 이 순서를 재배열할 수 있지만, **의미론적으로는** 항상 위 순서대로 평가되는 것으로 간주된다. 이 순서에서 도출되는 중요한 결론 세 가지가 있다.

1. `WHERE` 절은 `GROUP BY`보다 먼저 실행되므로 **집계 함수**(SUM, AVG 등)를 `WHERE` 절에 쓸 수 없다. 집계 결과를 기준으로 필터링하려면 `HAVING` 절을 사용해야 한다.
2. `SELECT` 절의 별칭(alias)은 `ORDER BY`에서만 참조 가능하며, `WHERE`, `GROUP BY`, `HAVING`에서는 사용할 수 없다. 이는 `SELECT`가 `ORDER BY`보다 먼저지만 다른 절보다는 뒤에 실행되기 때문이다. (단, 일부 DBMS는 `GROUP BY`에서 별칭을 허용하는 확장을 제공한다.)
3. `LIMIT`은 가장 마지막에 적용되므로 `ORDER BY`가 없으면 반환 행의 순서가 보장되지 않는다. 상위 N건을 의미 있게 얻으려면 반드시 `ORDER BY`와 함께 사용해야 한다.

#### 3.1.1. 별칭(alias) 참조 가능 위치 매트릭스

위의 두 번째 결론을 매트릭스로 정리하면 기출 함정 선지를 즉시 걸러낼 수 있다. `SELECT col1 AS alias1, ...` 로 정의한 **컬럼 별칭(alias)** 은 다음 절에서만 유효하다(표준 SQL 기준).

| 절 | 실행 순서 | 별칭 참조 가능? | 비고 |
|---|:---:|:---:|---|
| `FROM` / `JOIN` | 1 | ✗ | SELECT 이전 단계 — 별칭 아직 생성 안 됨 |
| `WHERE` | 2 | **✗** | SELECT 이전 단계 — 원본 컬럼명으로만 |
| `GROUP BY` | 3 | **✗** (표준) / 일부 DBMS 확장 | PostgreSQL/MySQL 은 별칭·순번 허용, Oracle/SQL Server 는 원본 컬럼명만 |
| `HAVING` | 4 | **✗** (표준) / 일부 DBMS 확장 | 집계 함수 결과는 가능, SELECT 별칭은 표준상 불가 |
| `SELECT` | 5 | — (정의 단계) | — |
| `ORDER BY` | 6 | **✓** | **유일하게 별칭 참조가 항상 가능한 절** |
| `LIMIT` | 7 | — | 마지막 단계 |

> **함정 선지 패턴**: "`SELECT price * 0.9 AS sale_price FROM products WHERE sale_price < 1000;`" 는 **오류**다. `WHERE` 절은 `SELECT` 보다 먼저 실행되므로 `sale_price` 별칭이 아직 존재하지 않는다. 수정하려면 `WHERE price * 0.9 < 1000` 또는 서브쿼리로 감싼다.

### 3.2. UPDATE 트랜잭션의 메시지 흐름

```mermaid
sequenceDiagram
    actor User as 사용자
    participant App as 응용 프로그램
    participant DB as DBMS 엔진
    participant Log as 트랜잭션 로그
    participant Data as 데이터 파일

    User->>App: 변경 요청
    App->>DB: BEGIN TRANSACTION
    DB->>Log: 트랜잭션 시작 기록
    App->>DB: UPDATE employees SET salary = salary * 1.1 WHERE dept = 'IT'
    DB->>Data: 대상 행 읽기(배타적 잠금 획득)
    DB->>Log: Before/After 이미지 WAL 기록
    DB->>Data: 메모리 버퍼에 변경 적용
    DB-->>App: 영향 받은 행 수 반환
    App->>DB: COMMIT
    DB->>Log: COMMIT 로그 플러시
    DB->>Data: 더티 버퍼 비동기 기록
    DB-->>App: COMMIT OK
    App-->>User: 성공 응답
```

`UPDATE`는 단순해 보이지만 내부적으로는 (1) 대상 행 식별, (2) 배타 잠금(exclusive lock) 획득, (3) 트랜잭션 로그(WAL, Write-Ahead Logging) 기록, (4) 메모리 버퍼 변경, (5) `COMMIT` 시 로그 영속화의 단계를 거친다. 이 구조 덕분에 장애가 발생해도 커밋된 변경은 복구(recovery)가 가능하며, 커밋되지 않은 변경은 롤백(rollback)된다. DML과 트랜잭션 제어어(TCL)의 긴밀한 관계는 [TCL(Transaction Control Language) 세세항목](2_1_4_TCL_Transaction_Control_Language.md)에서 심화 설명한다.

---

## 4. 분류·종류·비교

### 4.1. DML 문장 분류표

| 문장 | 기능 | 트랜잭션 | 표준 키워드 | 비고 |
| --- | --- | --- | --- | --- |
| `SELECT` | 행 조회 | 로그 없음(읽기 전용) | `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` | DQL로 따로 분류하기도 함 |
| `INSERT` | 행 삽입 | 로그 기록 | `INTO`, `VALUES`, `SELECT` | 다중 행, 서브쿼리 삽입 지원 |
| `UPDATE` | 행 수정 | 로그 기록 | `SET`, `WHERE` | WHERE 없으면 전체 갱신 |
| `DELETE` | 행 삭제 | 로그 기록 | `FROM`, `WHERE` | WHERE 없으면 전체 삭제 |
| `MERGE` | 병합(UPSERT) | 로그 기록 | `USING`, `ON`, `WHEN MATCHED`, `WHEN NOT MATCHED` | SQL:2003 표준 |

### 4.2. DELETE vs TRUNCATE vs DROP

| 구분 | DELETE | TRUNCATE | DROP |
| --- | --- | --- | --- |
| 분류 | DML | DDL(일부 DBMS에서 DML처럼 취급) | DDL |
| 조건 절 | `WHERE` 가능 | 불가(전체 삭제) | 불가 |
| 트랜잭션 | 롤백 가능 | 대부분 즉시 확정(암묵적 COMMIT) | 즉시 확정 |
| 속도 | 느림(행 단위 로그) | 빠름(데이터 페이지 일괄 해제) | 매우 빠름 |
| 테이블 정의 | 유지 | 유지 | 제거 |
| 시퀀스/자동증가 | 보존 | 일반적으로 초기화 | 제거 |
| 트리거 | 발동 | 발동하지 않음 | 해당 없음 |

세 문장은 "데이터를 지운다"는 점만 비슷할 뿐, 트랜잭션 의미론과 성능이 완전히 다르다. 정처산기 시험에서 자주 비교 선지로 등장한다.

### 4.3. WHERE 절 조건 연산자

| 연산자 | 의미 | 예시 |
| --- | --- | --- |
| `=`, `<>`(또는 `!=`) | 같음·다름 | `WHERE dept = 'SALES'` |
| `<`, `<=`, `>`, `>=` | 대소 비교 | `WHERE salary >= 3000000` |
| `BETWEEN A AND B` | 폐구간 범위(A, B 포함) | `WHERE hire_date BETWEEN '2024-01-01' AND '2024-12-31'` |
| `IN (...)` | 값 집합 포함 | `WHERE dept IN ('IT', 'HR')` |
| `NOT IN (...)` | 값 집합 미포함 | `WHERE dept NOT IN ('IT')` |
| `LIKE` | 문자 패턴 일치(`%`, `_`) | `WHERE name LIKE '김%'` |
| `IS NULL`, `IS NOT NULL` | NULL 판정 | `WHERE manager_id IS NULL` |
| `AND`, `OR`, `NOT` | 논리 결합 | `WHERE a = 1 AND (b = 2 OR c IS NULL)` |

---

## 5. 상세 설명

### 5.1. SELECT 문 기본 구조

`SELECT` 문은 다음과 같은 기본 골격을 가진다.

```sql
SELECT [DISTINCT] 컬럼목록
  FROM 테이블 [JOIN 조건]
 [WHERE 행조건]
 [GROUP BY 그룹컬럼]
 [HAVING 그룹조건]
 [ORDER BY 정렬컬럼 [ASC|DESC]]
 [LIMIT n | FETCH FIRST n ROWS ONLY];
```

아래는 사원 테이블 `emp(emp_no, name, dept, salary, hire_date, manager_id)`를 기준으로 한 실습 예시이다.

```sql
-- 1) 모든 컬럼, 모든 행 조회
SELECT * FROM emp;

-- 2) 특정 컬럼만 조회 (투영 projection)
SELECT emp_no, name, salary FROM emp;

-- 3) 중복 제거
SELECT DISTINCT dept FROM emp;

-- 4) 컬럼 별칭 (AS 키워드는 선택적)
SELECT emp_no         AS 사번,
       name           AS 이름,
       salary * 12    AS 연봉
  FROM emp;

-- 5) WHERE 절 조건 조합
SELECT name, salary
  FROM emp
 WHERE dept = 'IT'
   AND salary BETWEEN 3000000 AND 5000000
   AND name LIKE '김%';

-- 6) NULL 검사
SELECT name
  FROM emp
 WHERE manager_id IS NULL;

-- 7) ORDER BY (기본 ASC, 내림차순은 DESC)
SELECT name, salary
  FROM emp
 ORDER BY salary DESC, name ASC;
```

별칭(alias)은 컬럼뿐 아니라 테이블에도 부여할 수 있다. 테이블 별칭은 조인 시 컬럼 구분에 필수적이며, 가독성을 크게 향상시킨다.

```sql
SELECT e.name, d.dept_name
  FROM emp e
  JOIN dept d ON e.dept = d.dept_code;
```

### 5.2. LIMIT / TOP / ROWNUM — 상위 N건 조회

상위 N건만 조회하는 문법은 DBMS마다 차이가 있다. 정처산기에서는 구문 차이를 묻는 문제가 종종 출제된다.

```sql
-- MySQL, MariaDB, PostgreSQL, SQLite : LIMIT
SELECT name, salary
  FROM emp
 ORDER BY salary DESC
 LIMIT 5;

-- SQL Server : TOP
SELECT TOP 5 name, salary
  FROM emp
 ORDER BY salary DESC;

-- Oracle(과거) : ROWNUM (11g 이하)
SELECT name, salary
  FROM (SELECT name, salary
          FROM emp
         ORDER BY salary DESC)
 WHERE ROWNUM <= 5;

-- 표준 SQL:2008 : FETCH FIRST ... ROWS ONLY (Oracle 12c 이상, PostgreSQL 등 지원)
SELECT name, salary
  FROM emp
 ORDER BY salary DESC
 FETCH FIRST 5 ROWS ONLY;
```

여기서 주의할 점은 `ROWNUM`이 **정렬 이전**에 부여된다는 것이다. 따라서 Oracle에서 단순히 `WHERE ROWNUM <= 5 ORDER BY salary DESC`라고 쓰면 의도한 "급여 상위 5명"이 아니라 "임의 5명을 뽑은 후 정렬"이 된다. 서브쿼리로 먼저 정렬한 뒤 `ROWNUM`을 적용해야 한다.

### 5.3. 집계 함수와 GROUP BY / HAVING

집계 함수(aggregate function)는 여러 행의 값을 하나의 값으로 요약한다. 표준 SQL의 대표 집계 함수는 다섯 개이다.

| 함수 | 의미 | NULL 처리 |
| --- | --- | --- |
| `COUNT(*)` | 행 수(NULL 포함) | 모든 행 카운트 |
| `COUNT(컬럼)` | 컬럼이 NULL이 아닌 행 수 | NULL 제외 |
| `SUM(컬럼)` | 합계 | NULL 제외 |
| `AVG(컬럼)` | 평균 | NULL 제외 |
| `MAX(컬럼)` | 최댓값 | NULL 제외 |
| `MIN(컬럼)` | 최솟값 | NULL 제외 |

`COUNT(*)`와 `COUNT(컬럼)`의 차이는 시험에서 반복 출제된다. `COUNT(*)`은 NULL 여부와 무관하게 행 수를 세지만, `COUNT(컬럼)`은 해당 컬럼 값이 NULL이 아닌 행만 센다. `COUNT(DISTINCT 컬럼)`은 NULL을 제외한 뒤 중복을 제거하고 센다.

`GROUP BY`는 특정 컬럼 값이 같은 행들을 하나의 그룹으로 묶고, 각 그룹에 집계 함수를 적용한다. `HAVING`은 그룹을 필터링하는 조건으로, 집계 함수를 조건식에 포함할 수 있다.

```sql
-- 부서별 인원 수, 평균 급여, 최대 급여
SELECT dept,
       COUNT(*)     AS 인원수,
       AVG(salary)  AS 평균급여,
       MAX(salary)  AS 최대급여
  FROM emp
 GROUP BY dept;

-- 인원이 5명 이상인 부서만 (HAVING 사용)
SELECT dept, COUNT(*) AS 인원수
  FROM emp
 GROUP BY dept
HAVING COUNT(*) >= 5;

-- WHERE와 HAVING을 함께: 2024년 이후 입사자 중, 부서별 평균 급여가 400만 이상인 부서
SELECT dept, AVG(salary) AS 평균급여
  FROM emp
 WHERE hire_date >= '2024-01-01'
 GROUP BY dept
HAVING AVG(salary) >= 4000000
 ORDER BY 평균급여 DESC;
```

주의점은 다음과 같다. `GROUP BY`를 사용하면 `SELECT` 목록에는 **그룹 키 컬럼**과 **집계 함수**만 올 수 있으며, 일반 컬럼을 그대로 쓰면 표준 SQL에서는 오류가 발생한다. (MySQL은 `ONLY_FULL_GROUP_BY` 모드가 꺼져 있으면 허용하지만, 비표준 동작이므로 피해야 한다.)

#### 5.3.1. AVG 와 NULL 의 함정

집계 함수의 NULL 처리는 "NULL 을 제외한다" 는 한 줄로 요약되지만, 이 규칙이 **분모에 영향을 준다는 점** 때문에 `AVG` 는 흔히 오해를 일으킨다. 다음 3행짜리 예시를 보자.

| id | salary |
|---|---:|
| 1 | 300 |
| 2 | NULL |
| 3 | 600 |

| 식 | 계산 | 결과 |
|---|---|---:|
| `SUM(salary)` | `300 + 600` (NULL 제외) | **900** |
| `COUNT(salary)` | NULL 제외 행 수 | **2** |
| `COUNT(*)` | 전체 행 수 | **3** |
| `AVG(salary)` | `SUM(salary) / COUNT(salary)` = `900 / 2` | **450** |
| `SUM(salary) / COUNT(*)` | `900 / 3` | **300** |

즉 **`AVG(salary)` 는 `SUM(salary) / COUNT(*)` 와 다르다**. `AVG` 는 **NULL 이 아닌 행 수로 나누기** 때문에 전체 행 수가 아닌 유효 행 수를 분모로 쓴다. 시험에서는 "다음 두 식의 결과가 다를 수 있는가?" 라는 형태로 출제되기도 한다. NULL 을 0 으로 취급하고 싶다면 `AVG(COALESCE(salary, 0))` 처럼 명시해야 한다.

### 5.4. INSERT 문 — 행 삽입

`INSERT` 문은 새로운 행을 테이블에 추가한다.

```sql
-- 1) 모든 컬럼에 대해 값 지정 (컬럼 생략 가능, 권장하지 않음)
INSERT INTO emp VALUES (1001, '김철수', 'IT', 3500000, '2024-03-01', NULL);

-- 2) 특정 컬럼만 지정 (권장)
INSERT INTO emp (emp_no, name, dept, salary, hire_date)
VALUES (1002, '이영희', 'HR', 3200000, '2024-03-15');

-- 3) 다중 행 삽입 (표준 SQL)
INSERT INTO emp (emp_no, name, dept, salary, hire_date) VALUES
  (1003, '박민수', 'IT', 3800000, '2024-04-01'),
  (1004, '최지혜', 'SALES', 3300000, '2024-04-10'),
  (1005, '정다은', 'IT', 4100000, '2024-05-02');

-- 4) SELECT 결과를 그대로 삽입 (INSERT INTO ... SELECT)
INSERT INTO emp_archive (emp_no, name, dept)
SELECT emp_no, name, dept
  FROM emp
 WHERE hire_date < '2020-01-01';
```

`INSERT INTO ... SELECT ...`는 ETL(Extract-Transform-Load), 아카이빙, 데이터 이관 등에 자주 쓰인다. 컬럼 개수와 자료형이 일치해야 하며, NOT NULL 제약이 있는 컬럼을 빼먹으면 오류가 발생한다. `VALUES` 절에서 특정 컬럼을 생략하면 해당 컬럼은 기본값(DEFAULT) 또는 NULL로 채워진다.

### 5.5. UPDATE 문 — 행 수정

`UPDATE`는 지정된 조건을 만족하는 행의 컬럼 값을 변경한다.

```sql
-- 1) 단일 컬럼 수정
UPDATE emp
   SET salary = 3500000
 WHERE emp_no = 1001;

-- 2) 다중 컬럼 수정
UPDATE emp
   SET salary = salary * 1.10,
       dept   = 'IT'
 WHERE emp_no = 1002;

-- 3) 조건부 업데이트 (CASE 식 활용)
UPDATE emp
   SET salary = CASE
                  WHEN dept = 'IT'    THEN salary * 1.10
                  WHEN dept = 'SALES' THEN salary * 1.05
                  ELSE                     salary
                END
 WHERE hire_date < '2024-01-01';

-- 4) 서브쿼리를 이용한 업데이트
UPDATE emp e
   SET salary = (SELECT AVG(salary)
                   FROM emp
                  WHERE dept = e.dept)
 WHERE e.salary < 2000000;
```

**WHERE 절을 생략하면 테이블 전체 행이 갱신**된다. 이는 실수일 가능성이 높으며, 운영 데이터베이스에서 가장 위험한 실수 중 하나이다. 반드시 `WHERE` 조건을 먼저 작성하고, 실행 전에는 `SELECT` 문으로 대상 행을 미리 확인하는 습관이 필요하다.

```sql
-- 사전 확인 (안전 습관)
SELECT emp_no, name, salary
  FROM emp
 WHERE dept = 'IT'
   AND hire_date < '2024-01-01';

-- 확인된 집합에만 실제 UPDATE
UPDATE emp
   SET salary = salary * 1.10
 WHERE dept = 'IT'
   AND hire_date < '2024-01-01';
```

### 5.6. DELETE 문 — 행 삭제

`DELETE`는 조건을 만족하는 행을 삭제한다. 역시 `WHERE`를 생략하면 **전체 행이 삭제**되므로 주의가 필요하다.

```sql
-- 1) 조건부 삭제
DELETE FROM emp
 WHERE emp_no = 1005;

-- 2) 범위 삭제
DELETE FROM emp
 WHERE hire_date < '2015-01-01';

-- 3) 전체 삭제 (권장하지 않음; TRUNCATE가 더 효율적)
DELETE FROM emp;
```

전체 데이터를 삭제해야 한다면 `TRUNCATE TABLE`이 더 빠르다. `TRUNCATE`는 DDL로 분류되며 데이터 페이지를 일괄 해제하기 때문에 행 단위 로그를 남기지 않는다. 하지만 롤백이 제한적이고, 트리거도 발동하지 않으며, 일부 DBMS는 자동 증가 컬럼이나 시퀀스를 초기화한다. 데이터 삭제가 필요하면서 롤백 가능성과 트리거 발동이 중요한 상황에서는 `DELETE`를 써야 한다.

```sql
-- 빠른 전체 삭제 (DDL, 롤백 불가/제한적)
TRUNCATE TABLE emp_log;
```

### 5.7. MERGE 문 — UPSERT(병합)

`MERGE`는 하나의 문장으로 **이미 존재하는 행은 UPDATE, 존재하지 않는 행은 INSERT**를 수행하는 병합(upsert) 구문이다. SQL:2003 표준이며 Oracle, SQL Server, PostgreSQL 15+, DB2 등이 지원한다.

```sql
MERGE INTO emp_target t
USING emp_source s
   ON (t.emp_no = s.emp_no)
 WHEN MATCHED THEN
   UPDATE SET t.name   = s.name,
              t.salary = s.salary,
              t.dept   = s.dept
 WHEN NOT MATCHED THEN
   INSERT (emp_no, name, salary, dept)
   VALUES (s.emp_no, s.name, s.salary, s.dept);
```

MySQL은 `MERGE` 대신 비표준인 `INSERT ... ON DUPLICATE KEY UPDATE`를, PostgreSQL은 전통적으로 `INSERT ... ON CONFLICT ... DO UPDATE`를 제공해 왔다. 정처산기 필기 수준에서는 **MERGE의 개념**(조건에 따라 INSERT와 UPDATE를 동시에 수행)과 **USING·ON·WHEN MATCHED·WHEN NOT MATCHED** 키워드 정도를 기억하면 충분하다.

### 5.8. 문자열·숫자·날짜 함수

DML에서 자주 사용되는 대표 내장 함수를 정리한다. DBMS마다 이름이 조금씩 다르다는 점을 감안해 설명한다.

**문자열 함수**

| 함수 | 설명 | 예시(표준/Oracle 기준) |
| --- | --- | --- |
| `UPPER(s)` | 대문자 변환 | `UPPER('sql') → 'SQL'` |
| `LOWER(s)` | 소문자 변환 | `LOWER('SQL') → 'sql'` |
| `LENGTH(s)` / `CHAR_LENGTH(s)` | 문자 수 | `LENGTH('한글') → 2(Oracle에서는 바이트일 수 있음)` |
| `LENGTHB(s)` / `OCTET_LENGTH(s)` | 바이트 수 | `LENGTHB('한글') → 6` (UTF-8 기준) |

> **DBMS별 문자·바이트 길이 차이**: 표준 SQL·MySQL·PostgreSQL의 `CHAR_LENGTH(s)`는 항상 **문자 수**를, `OCTET_LENGTH(s)`는 **바이트 수**를 반환한다. MySQL은 `LENGTH(s)`를 바이트 수로 해석한다는 점에 주의한다(문자 수는 `CHAR_LENGTH`). Oracle은 `LENGTH(s)`가 문자 수이고 바이트 수는 `LENGTHB(s)` 로 별도 제공한다. 한글·이모지처럼 1 글자가 여러 바이트로 표현되는 경우, 의도한 단위(문자/바이트)를 확인한 뒤 함수를 선택해야 한다.
| `SUBSTR(s, p, n)` / `SUBSTRING(s FROM p FOR n)` | 부분 문자열 | `SUBSTR('database', 5, 4) → 'base'` |
| `TRIM(s)` | 양쪽 공백 제거 | `TRIM('  hello  ') → 'hello'` |
| `LTRIM(s)`, `RTRIM(s)` | 좌/우 공백 제거 | `LTRIM('  abc') → 'abc'` |
| `CONCAT(a, b)` / `\|\|` | 문자열 결합 | `CONCAT('Hello', ' SQL') → 'Hello SQL'` |
| `REPLACE(s, a, b)` | 부분 치환 | `REPLACE('abcabc', 'a', 'X') → 'XbcXbc'` |

**숫자 함수**

| 함수 | 설명 | 예시 |
| --- | --- | --- |
| `ABS(n)` | 절댓값 | `ABS(-7) → 7` |
| `ROUND(n, d)` | 반올림(소수점 d자리) | `ROUND(3.14159, 2) → 3.14` |
| `CEIL(n)` / `CEILING(n)` | 올림 | `CEIL(3.1) → 4` |
| `FLOOR(n)` | 내림 | `FLOOR(3.9) → 3` |
| `MOD(a, b)` / `%` | 나머지 | `MOD(10, 3) → 1` |
| `POWER(a, b)` | 거듭제곱 | `POWER(2, 10) → 1024` |

**날짜 함수**

| 함수 | 설명 | 비고 |
| --- | --- | --- |
| `CURRENT_DATE`, `CURRENT_TIMESTAMP` | 현재 날짜/시각 | 표준 SQL |
| `NOW()` | 현재 시각 | MySQL/PostgreSQL 등 |
| `SYSDATE` | 현재 시각 | Oracle |
| `DATEADD(unit, n, d)` / `DATE_ADD` / `ADD_MONTHS` | 날짜 연산 | DBMS별 이름 다름 |
| `DATEDIFF(d1, d2)` | 날짜 차이 | MySQL은 일수, SQL Server는 단위 지정 |
| `EXTRACT(unit FROM d)` | 부분 추출 | 표준 SQL (`EXTRACT(YEAR FROM d)`) |
| `TO_CHAR(d, fmt)` | 날짜→문자 변환 | Oracle/PostgreSQL |
| `TO_DATE(s, fmt)` | 문자→날짜 변환 | Oracle/PostgreSQL |

```sql
-- 이름을 대문자로, 입사년도를 추출해 조회
SELECT UPPER(name)                     AS 이름,
       EXTRACT(YEAR FROM hire_date)    AS 입사년도,
       LENGTH(name)                    AS 이름길이
  FROM emp;

-- Oracle 예
SELECT TO_CHAR(hire_date, 'YYYY-MM-DD') AS 입사일 FROM emp;

-- MySQL 예
SELECT DATE_FORMAT(hire_date, '%Y-%m-%d') AS 입사일 FROM emp;
```

### 5.9. NULL 처리와 관련 함수

NULL은 "값이 없음" 또는 "알 수 없음(unknown)"을 의미하며, 0이나 빈 문자열('')과 **절대 같지 않다**. SQL에서 NULL이 가지는 고유한 성질을 정리하면 다음과 같다.

1. `NULL = NULL`은 TRUE가 아니라 **UNKNOWN**이다. NULL 비교에는 반드시 `IS NULL` / `IS NOT NULL`을 사용해야 한다.
2. NULL이 포함된 산술 연산 결과는 NULL이다. `salary + NULL` → NULL.
3. NULL이 포함된 문자열 결합은 표준 SQL에서 NULL이다. (Oracle은 예외적으로 `||` 결합 시 NULL을 빈 문자열처럼 취급한다.)
4. 집계 함수는 일반적으로 NULL을 **제외**한다. 단 `COUNT(*)`는 예외이다.
5. `ORDER BY`에서 NULL의 정렬 위치는 DBMS마다 다르다. Oracle은 ASC에서 맨 뒤, PostgreSQL도 기본은 맨 뒤, MySQL은 맨 앞이다. `NULLS FIRST` / `NULLS LAST`로 명시할 수 있다.

**NULL 처리 함수**

| 함수 | 동작 | 지원 |
| --- | --- | --- |
| `COALESCE(a, b, c, ...)` | 인수를 순서대로 보고 NULL이 아닌 **첫 번째 값**을 반환 | 표준 SQL |
| `NVL(a, b)` | a가 NULL이면 b, 아니면 a | Oracle |
| `NVL2(a, b, c)` | a가 NULL이 아니면 b, NULL이면 c | Oracle |
| `NULLIF(a, b)` | a와 b가 같으면 NULL, 다르면 a | 표준 SQL |
| `ISNULL(a, b)` | NVL과 동일 | SQL Server |
| `IFNULL(a, b)` | NVL과 동일 | MySQL |

```sql
-- 보너스가 NULL인 사원은 0으로 처리해 연봉 계산
SELECT name,
       salary * 12 + COALESCE(bonus, 0) AS 연봉총액
  FROM emp;

-- Oracle: NVL
SELECT name, NVL(bonus, 0) AS bonus FROM emp;

-- NULLIF: 두 값이 같으면 NULL로 만들어 0으로 나누기를 피하는 기법
SELECT a / NULLIF(b, 0) AS ratio FROM stats;
```

`COALESCE`는 ANSI 표준이며 여러 DBMS에 공통으로 존재하므로 **이식성 있는 NULL 처리**를 원한다면 COALESCE를 사용하는 것이 좋다. NVL은 Oracle 전용이고, IFNULL은 MySQL 전용이다. 시험에서는 "COALESCE와 NVL의 관계", "COUNT(*)와 COUNT(컬럼)의 NULL 처리 차이"가 대표적인 출제 포인트이다.

#### 5.9.1. `NOT IN` 과 NULL 의 함정

SQL 의 **3값 논리**(`TRUE` / `FALSE` / `UNKNOWN`) 때문에 `NOT IN` 절이 서브쿼리 결과에 NULL 을 포함하면 **직관과 반대로 전체 결과가 비어버린다**. 원인은 다음과 같다.

- `x NOT IN (a, b, NULL)` 은 논리적으로 `x <> a AND x <> b AND x <> NULL`
- 그러나 `x <> NULL` 은 항상 `UNKNOWN` 이므로 전체 `AND` 결과도 `TRUE` 가 되지 못한다
- 따라서 **어떤 `x` 도 `NOT IN` 조건을 만족할 수 없고 결과가 0 건**

```sql
-- 퇴사한 부서(= dept 가 이미 해체)의 사원을 찾고 싶다는 가정
SELECT emp_id, emp_name
  FROM emp
 WHERE dept NOT IN (SELECT dept_id FROM active_dept);
```

만약 `active_dept.dept_id` 에 NULL 이 한 행이라도 있으면 위 쿼리는 **무조건 빈 결과** 를 반환한다. 해결책은 두 가지다.

```sql
-- 1) NULL 을 명시적으로 걸러내기
SELECT emp_id, emp_name
  FROM emp
 WHERE dept NOT IN (SELECT dept_id FROM active_dept WHERE dept_id IS NOT NULL);

-- 2) NOT EXISTS 로 바꾸기 (권장)
SELECT e.emp_id, e.emp_name
  FROM emp e
 WHERE NOT EXISTS (
       SELECT 1 FROM active_dept a WHERE a.dept_id = e.dept);
```

`NOT EXISTS` 는 3값 논리 함정을 일으키지 않고, 옵티마이저가 보통 더 잘 처리한다. 실무 규칙: **"서브쿼리 결과가 NULL 을 포함할 가능성이 있으면 `NOT IN` 대신 `NOT EXISTS` 를 사용한다"**. 자세한 JOIN·서브쿼리 주제는 [관련: 2_2_2 조인·서브쿼리](2_2_2_조인_서브쿼리.md) 참고.

### 5.10. 확장 주제 개요

아래 주제들은 DML과 밀접하지만 별도 세세항목에서 다룬다. 본 세세항목에서는 간단한 정의만 언급한다.

- **집합 연산자**(UNION, INTERSECT, EXCEPT/MINUS): 두 개 이상의 `SELECT` 결과를 집합론적으로 결합. 자세한 내용은 [집합연산자 세세항목](2_2_1_집합연산자.md) 참고.
- **조인과 서브쿼리**(JOIN, Subquery): 두 개 이상의 테이블을 결합하거나, SELECT 안에 또 다른 SELECT를 내포하는 구조. 자세한 내용은 [조인, 서브쿼리 세세항목](2_2_2_조인_서브쿼리.md) 참고.
- **뷰와 인덱스**: DML이 사용하는 가상 테이블과 성능 보조 구조. 동일 중영역의 별도 세세항목에서 설명.

---

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

정처산기 필기 "데이터베이스 활용" 과목에서 DML은 매 회차 거의 빠짐없이 출제되는 핵심 주제이다. 20문제 중 SQL 문장 자체를 묻는 문제는 2~4문항, DML 관련 함수·NULL 처리를 묻는 문제가 1~2문항 출제되는 경향을 보인다. 자주 나오는 유형은 다음과 같다.

1. **SQL 명령어 분류**: 주어진 명령어가 DDL, DML, DCL, TCL 중 무엇인지 고르는 문제. 
   - DDL: `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME`
   - DML: `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `MERGE`
   - DCL: `GRANT`, `REVOKE`
   - TCL: `COMMIT`, `ROLLBACK`, `SAVEPOINT`
   - 특히 `TRUNCATE`가 DDL인지 DML인지, `SELECT`가 DML인지 DQL인지 헷갈리기 쉽다. 출제기준은 TRUNCATE = DDL, SELECT = DML로 본다.
2. **SELECT 절 실행 순서**: "다음 중 SQL 질의 처리 순서로 옳은 것은?"이라는 문제. 정답은 `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`이다. LIMIT은 ORDER BY 이후이며, DISTINCT는 SELECT와 ORDER BY 사이에 적용된다.
3. **WHERE vs HAVING**: 집계 함수가 들어간 조건식이 어느 절에 위치해야 하는지 묻는 문제. 결론은 "행 단위 조건은 WHERE, 그룹 단위 집계 조건은 HAVING".
4. **COUNT(*) vs COUNT(컬럼)**: `COUNT(*)`은 NULL 포함 행 수, `COUNT(컬럼)`은 NULL 제외 행 수. 시험 선지로 자주 등장.
5. **NULL 관련 함수**: `NVL`, `COALESCE`, `IS NULL`, `NULLIF`의 차이와 결과. 특히 `NVL(NULL, 0)`의 결과가 `0`임을 묻는 기초 문제와, `COUNT(DISTINCT 컬럼)`의 NULL 취급을 묻는 심화 문제가 병존.
6. **DELETE vs TRUNCATE vs DROP**: 트랜잭션 롤백 여부, 테이블 정의 유지 여부, 속도 차이 등을 비교. DELETE만 DML이라는 것이 핵심.
7. **INSERT 문의 올바른 문법**: 컬럼 목록과 VALUES 목록의 개수가 맞는지, 자료형이 맞는지 확인하는 문제.
8. **UPDATE 문의 WHERE 절 생략**: WHERE 없는 UPDATE/DELETE의 결과(전체 갱신·삭제)를 묻는 문제.
9. **LIKE 패턴**: `%`는 임의 길이 문자, `_`는 한 문자. `'김%'`, `'%부%'` 등의 매칭 결과를 묻는 문제.
10. **BETWEEN·IN 연산자**: BETWEEN은 양 끝 포함(폐구간), IN은 값 집합의 OR 나열과 같다는 점.

**시험 팁**:
- SQL 문제는 선지의 **키워드 위치**와 **콤마**만 봐도 오답을 빠르게 제거할 수 있다. 예를 들어 `WHERE` 뒤에 `GROUP BY`가 오는 것이 옳고, `GROUP BY` 뒤에 `HAVING`이 오는 것이 옳다.
- 집계 함수가 `SELECT` 목록에 있다면 일반 컬럼은 반드시 `GROUP BY`에 나와야 한다는 규칙을 기억하자.
- `ORDER BY`가 없는 `LIMIT`은 "비결정적(nondeterministic)"하다는 점이 지문의 함정으로 자주 등장한다.

### 6.2. 실무 활용

DML은 웹 애플리케이션의 CRUD(Create-Read-Update-Delete) 뼈대를 그대로 구현하는 수단이다. 백엔드 프레임워크에서 ORM(Object-Relational Mapping)을 사용해도 궁극적으로는 DML 문장이 생성되어 DBMS로 전송된다. 실무에서 특히 강조되는 지점은 다음과 같다.

- **대량 UPDATE/DELETE 주의**: 운영 데이터베이스에서 WHERE 없이 `UPDATE`/`DELETE`를 실행하면 수십만~수백만 행이 한 번에 변경되어 테이블 잠금, 로그 폭증, 복제 지연, 트랜잭션 타임아웃을 유발할 수 있다. 배치 처리 시에는 LIMIT으로 나눠 커밋하는 **청크 처리(chunked DML)** 패턴이 권장된다.
- **인덱스 활용**: `WHERE` 조건의 컬럼에 인덱스가 있으면 옵티마이저가 인덱스 스캔을 선택할 수 있다. 반면 `LIKE '%foo'`처럼 와일드카드가 선두에 오면 인덱스를 사용할 수 없다.
- **SQL 인젝션 방지**: 사용자 입력을 DML에 직접 문자열 결합하면 SQL 인젝션에 취약해진다. **바인드 변수(prepared statement)** 를 반드시 사용해야 한다.
- **트랜잭션 경계 설정**: DML 수행 후 `COMMIT` / `ROLLBACK`을 적절히 호출해 데이터 일관성을 유지해야 한다. 애플리케이션 서버의 자동 커밋(auto-commit) 모드를 켜둔 상태에서 멀티-DML을 호출하면 중간 실패 시 부분 반영이 발생할 수 있다.
- **배치 INSERT 최적화**: 많은 행을 삽입할 때는 `INSERT ... VALUES (...), (...), (...)` 다중 값 구문이나 `COPY`, `BULK INSERT` 등 DBMS별 벌크 로드를 사용한다.
- **감사 로그와 트리거**: `UPDATE`/`DELETE` 대상 행의 변경 이력을 저장하려면 트리거로 `emp_history` 같은 감사 테이블에 원본을 기록한다. 법규(개인정보 보호, 금융 규제)에 따라 필수가 되는 경우가 많다.

---

## 7. 자주 틀리는 점 · 암기 포인트

- **DML과 DDL의 경계**: `TRUNCATE`는 데이터 삭제지만 DDL이다. 반면 `INSERT`, `UPDATE`, `DELETE`, `MERGE`는 모두 DML이다. `SELECT`는 일부 교재에서 DQL로 따로 빼지만, 정처산기 출제기준은 DML에 포함시킨다.
- **SELECT 실행 순서 암기법**: "From-Where-Group-Having-Select-Order-Limit". 첫 글자만 따서 **F-W-G-H-S-O-L**로 외우면 된다.
- **WHERE에 집계 함수 금지**: `WHERE SUM(x) > 100`은 오류이다. 집계 조건은 `HAVING`.
- **NULL = NULL은 FALSE가 아니라 UNKNOWN**: NULL을 비교할 때는 반드시 `IS NULL` / `IS NOT NULL`.
- **COUNT(*) vs COUNT(컬럼)**: `*`은 행 수, 컬럼은 NULL 아닌 행 수. `COUNT(DISTINCT 컬럼)`은 NULL 제외 + 중복 제거.
- **DELETE vs TRUNCATE**: DELETE는 WHERE 가능·로그 기록·롤백 가능·느림, TRUNCATE는 전체·빠름·롤백 제한·DDL.
- **WHERE 절 누락**: `UPDATE`/`DELETE`에서 WHERE를 빼면 전체 행이 대상. 실무에서 가장 자주 일어나는 사고.
- **LIMIT 없이 ORDER BY 없이**: `LIMIT 5`만 쓰고 `ORDER BY`가 없으면 "어떤 5건"이 나올지 보장되지 않는다.
- **NVL vs COALESCE**: NVL은 Oracle 전용 2-인수 함수, COALESCE는 표준 SQL의 N-인수 함수. 시험에서는 둘 다 나오며, 결과가 같음을 묻기도 한다.
- **LIKE의 `%`와 `_`**: `%`는 0문자 이상, `_`는 정확히 1문자. `'김%'`은 '김'으로 시작하는 모든 이름, `'김_'`은 '김'으로 시작하는 **두 글자** 이름.
- **BETWEEN은 폐구간**: `BETWEEN 10 AND 20`은 10과 20을 **포함**한다(`10 <= x AND x <= 20`).
- **GROUP BY 컬럼 규칙**: `SELECT` 목록에 그룹 키가 아닌 일반 컬럼을 쓰면 표준 SQL에서는 오류.

---

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 SQL 질의의 **논리적 실행 순서**로 옳은 것은?

① SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY  
② FROM → SELECT → WHERE → GROUP BY → HAVING → ORDER BY  
③ FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY  
④ FROM → WHERE → SELECT → GROUP BY → HAVING → ORDER BY  

**[정답]** ③  
**해설:** 표준 SQL이 정의하는 SELECT 문의 논리적 실행 순서는 `FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`이다. 개발자는 `SELECT`를 가장 앞에 적지만, 평가는 `FROM`에서 시작한다. 이 순서에서 나오는 핵심 규칙은 (1) `WHERE`에 집계 함수를 쓸 수 없다, (2) `SELECT` 목록의 별칭은 `ORDER BY`에서만 사용 가능하다(일부 DBMS 확장 제외)라는 점이다.

---

### 문제 2 (4지선다)

사원 테이블 `emp(emp_no, name, dept, salary, bonus)`에 10개의 행이 있고, 그중 `bonus` 컬럼이 `NULL`인 행이 4개이다. 다음 질의를 수행했을 때 결과로 옳은 것은?

```sql
SELECT COUNT(*)    AS a,
       COUNT(bonus) AS b,
       SUM(bonus)  AS c
  FROM emp;
```

① a=10, b=10, c=NULL을 포함한 합  
② a=10, b=6, c=NULL을 제외한 합  
③ a=6, b=6, c=NULL을 제외한 합  
④ a=10, b=4, c=0  

**[정답]** ②  
**해설:** `COUNT(*)`은 NULL 여부와 관계없이 모든 행을 세므로 10이다. `COUNT(bonus)`는 `bonus`가 NULL이 아닌 행만 세므로 10-4=6이다. `SUM(bonus)`는 집계 함수로, 표준 SQL에서 집계 함수는 NULL을 **무시**하므로 NULL이 아닌 6개 행의 합을 반환한다. 모든 행이 NULL이었다면 SUM은 0이 아니라 **NULL**을 반환한다는 점도 함께 기억한다.

---

### 문제 3 (4지선다)

다음 중 `DELETE`와 `TRUNCATE`의 차이에 대한 설명으로 **옳지 않은 것**은?

① `DELETE`는 DML, `TRUNCATE`는 DDL로 분류된다.  
② `DELETE`는 WHERE 조건으로 일부 행만 삭제할 수 있지만, `TRUNCATE`는 전체 행을 삭제한다.  
③ `DELETE`는 트리거를 발동시키지만, `TRUNCATE`는 일반적으로 트리거를 발동시키지 않는다.  
④ `DELETE`와 `TRUNCATE` 모두 테이블 구조(스키마)를 함께 제거한다.  

**[정답]** ④  
**해설:** `DELETE`와 `TRUNCATE`는 모두 테이블의 **데이터**만 제거할 뿐, 테이블의 정의(컬럼, 인덱스 등 스키마)는 유지한다. 테이블 정의까지 제거하는 문장은 `DROP TABLE`이다. 따라서 ④가 틀린 설명이다. 나머지 ①, ②, ③은 모두 옳다. 추가로 `DELETE`는 롤백이 가능하지만 `TRUNCATE`는 대부분의 DBMS에서 암묵적 커밋이 일어나 롤백이 제한된다는 점도 함께 알아두자.

---

### 문제 4 (4지선다)

다음 SQL 문장에서 **오류가 발생하는** 것은?

① `SELECT dept, AVG(salary) FROM emp GROUP BY dept HAVING AVG(salary) >= 3000000;`  
② `SELECT dept, COUNT(*) FROM emp WHERE hire_date >= '2024-01-01' GROUP BY dept;`  
③ `SELECT dept, AVG(salary) FROM emp WHERE AVG(salary) >= 3000000 GROUP BY dept;`  
④ `SELECT dept, COUNT(*) AS cnt FROM emp GROUP BY dept ORDER BY cnt DESC;`  

**[정답]** ③  
**해설:** ③은 `WHERE` 절에 집계 함수 `AVG(salary)`를 사용했다. `WHERE`는 `GROUP BY`보다 먼저 실행되므로 그 시점에는 아직 그룹이 만들어지지 않았고, 따라서 집계 함수를 사용할 수 없다. 집계 결과에 대한 조건은 `HAVING` 절에 써야 한다. ①은 `HAVING`에 집계 함수가 있으므로 정상이고, ②는 일반 컬럼 조건을 `WHERE`에 쓴 올바른 예이며, ④는 `SELECT` 목록의 별칭(`cnt`)을 `ORDER BY`에서 참조한 합법적 패턴이다.

---

### 문제 5 (약술형)

다음 요구사항을 만족하는 SQL 문장을 작성하고, 사용된 핵심 구문을 한 줄씩 설명하라.

> `emp(emp_no, name, dept, salary, bonus)` 테이블에서, 부서(`dept`)별로 **기본급(salary) + 보너스(bonus)** 의 평균을 조회하되, 보너스가 NULL인 경우 0으로 간주한다. 평균이 3,500,000 이상인 부서만 표시하며, 평균의 내림차순으로 정렬한다.

**[정답]**

```sql
SELECT dept,
       AVG(salary + COALESCE(bonus, 0)) AS 평균총액
  FROM emp
 GROUP BY dept
HAVING AVG(salary + COALESCE(bonus, 0)) >= 3500000
 ORDER BY 평균총액 DESC;
```

- `COALESCE(bonus, 0)`: 표준 SQL의 NULL 처리 함수로, `bonus`가 NULL이면 `0`을 반환한다. Oracle이라면 `NVL(bonus, 0)`으로 대체할 수 있다. NULL이 포함된 산술 연산은 결과도 NULL이 되므로, 이 처리가 없으면 보너스를 못 받는 사원은 총액이 NULL이 되어 집계에서 빠져 버린다.
- `GROUP BY dept`: 부서별로 그룹을 만든다. `SELECT` 목록의 일반 컬럼 `dept`는 반드시 `GROUP BY`에 포함되어야 한다.
- `HAVING AVG(...) >= 3500000`: 그룹 집계 결과에 대한 조건이므로 `WHERE`가 아닌 `HAVING` 절에 작성한다. 집계 함수는 `WHERE`에 쓸 수 없다.
- `ORDER BY 평균총액 DESC`: `SELECT` 목록에서 부여한 별칭 `평균총액`을 참조해 내림차순 정렬한다. `ORDER BY`는 `SELECT` 다음에 실행되므로 별칭 참조가 허용된다.

---

## 관련 항목

- [이전: DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
- [다음: DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
- **같은 중영역 항목**:
  - [DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
  - [DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
  - [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
- **관련 심화 주제**:
  - [집합연산자](2_2_1_집합연산자.md)
  - [조인, 서브쿼리](2_2_2_조인_서브쿼리.md)
