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

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 부록은 §1~§8 본문에서 다룬 DML(Data Manipulation Language, 데이터 조작어)의 개념과 구문을 **PostgreSQL 18 공식 매뉴얼**, **GeeksforGeeks DBMS·SQL 튜토리얼**, **TTA 정보통신용어사전** 등 외부 권위자료와 교차·확장한다. 정처산기 필기 출제기준은 SELECT 처리 순서, WHERE·GROUP BY·HAVING 구분, COUNT/SUM/AVG 와 NULL, DELETE vs TRUNCATE 같은 "표면 규칙"을 묻지만, 실무에서 같은 DML 을 빠르고 안전하게 쓰려면 **질의 계획(query plan)**, **인덱스 선택(index selection)**, **집합 지향 사고(set-oriented thinking)** 라는 한 층 아래의 메커니즘을 이해해야 한다. 본 §9 는 이 한 층 아래를 공식 출처 기반으로 채운다.

---

### 9.1. 외부 공식 문서 발췌·번역

다음 네 블록은 PostgreSQL 18 공식 매뉴얼(Chapter 11 Indexes, Chapter 14 Using EXPLAIN), GeeksforGeeks DBMS 개요, TTA 용어사전에서 본 주제와 직접 관련된 부분을 발췌·번역한 것이다. 모두 원문 인용과 출처 URL 을 남긴다.

#### 9.1.1. PostgreSQL Manual — 질의 계획의 구조 (Ch 14.1.1 Using EXPLAIN)

> **PostgreSQL 18 Manual — 14.1.1. EXPLAIN Basics** (PostgreSQL 18 docs Ch 14.1.1 발췌·번역)
>
> "질의 계획(query plan)의 구조는 **계획 노드(plan node)의 트리**이다. 트리의 맨 아래 노드들은 **스캔 노드(scan node)** 로, 테이블에서 원시 행(raw row)을 반환한다. 스캔 노드는 테이블 접근 방식에 따라 종류가 다른데, 순차 스캔(sequential scan), 인덱스 스캔(index scan), 비트맵 인덱스 스캔(bitmap index scan) 등이 존재한다. 질의가 조인·집계·정렬 등 추가 연산을 요구하면, 스캔 노드 위에 해당 연산을 수행하는 노드들이 더 올라간다. EXPLAIN 의 출력은 계획 트리의 각 노드당 한 줄을 보여 주며, 노드 유형과 함께 해당 노드 실행에 대한 **비용 추정(cost estimate)** 을 포함한다. 최상위 노드 요약 라인이 담은 **추정 총 비용(estimated total cost)** 이 바로 플래너가 최소화하려는 값이다."
>
> *원문: "The structure of a query plan is a tree of plan nodes. Nodes at the bottom level of the tree are scan nodes: they return raw rows from a table. ... The very first line (the summary line for the topmost node) has the estimated total execution cost for the plan; it is this number that the planner seeks to minimize."*
>
> 출처: [PostgreSQL 18 Manual Ch 14.1.1 Using EXPLAIN — Basics](https://www.postgresql.org/docs/current/using-explain.html)

SELECT·UPDATE·DELETE·MERGE 모두 내부적으로는 위와 같은 트리형 질의 계획으로 컴파일된다. 본 §9.4.1 의 Mermaid 다이어그램에서 이 구조를 시각화한다.

#### 9.1.2. PostgreSQL Manual — EXPLAIN ANALYZE 와 DML 수행 (Ch 14.1.2)

> **PostgreSQL 18 Manual — 14.1.2. EXPLAIN ANALYZE** (PostgreSQL 18 docs Ch 14.1.2 발췌·번역)
>
> "질의가 INSERT, UPDATE, DELETE, MERGE 명령일 때, **테이블 변경의 실제 작업은 최상위 Insert / Update / Delete / Merge 계획 노드가 수행한다**. 그 아래 계획 노드들은 이전 행을 찾거나 새 데이터를 계산하는 역할만 한다. 예를 들어 `BEGIN; EXPLAIN ANALYZE UPDATE tenk1 SET hundred = hundred + 1 WHERE unique1 < 100; ROLLBACK;` 의 출력에서 우리는 이미 본 것과 같은 비트맵 테이블 스캔(bitmap table scan)이 수행되고, 그 출력이 갱신된 행을 저장하는 Update 노드로 공급되는 것을 확인한다. 주목할 점은 데이터를 변경하는 노드가 상당한 실행 시간을 소비할 수 있음에도, **플래너는 비용 추정에 해당 작업을 현재 반영하지 않는다**는 것이다. 모든 올바른 질의 계획이 같은 작업을 해야 하므로 계획 결정에 영향을 주지 않기 때문이다."
>
> *원문: "As seen in this example, when the query is an INSERT, UPDATE, DELETE, or MERGE command, the actual work of applying the table changes is done by a top-level Insert, Update, Delete, or Merge plan node. The plan nodes underneath this node perform the work of locating the old rows and/or computing the new data."*
>
> 출처: [PostgreSQL 18 Manual Ch 14.1.2 EXPLAIN ANALYZE](https://www.postgresql.org/docs/current/using-explain.html)

이 발췌는 §5.5·§5.6 에서 본문이 설명한 UPDATE·DELETE 의 "대상 행 식별 → 잠금 → 변경" 단계가 옵티마이저 관점에서 **두 층(스캔 서브플랜 + Modify 노드)** 으로 나뉘어 표현됨을 공식 문서로 재확인한 것이다. 트랜잭션 내에서 `EXPLAIN ANALYZE UPDATE ... ; ROLLBACK;` 기법은 운영 DB 에서 대량 UPDATE 의 실제 영향 범위를 **롤백 가능하게 관찰**하는 실전 도구로 자주 쓰인다.

#### 9.1.3. PostgreSQL Manual — 인덱스 종류 (Ch 11.2 Index Types)

> **PostgreSQL 18 Manual — 11.2. Index Types** (PostgreSQL 18 docs Ch 11.2 발췌·번역)
>
> "PostgreSQL 은 **B-tree, Hash, GiST, SP-GiST, GIN, BRIN** 등 여러 인덱스 유형과 확장인 bloom 을 제공한다. 각 인덱스 유형은 서로 다른 알고리즘을 사용하며 서로 다른 종류의 인덱싱 가능한 조건절(indexable clause)에 적합하다. 기본적으로 `CREATE INDEX` 명령은 가장 흔한 상황에 맞는 B-tree 인덱스를 생성한다. 다른 인덱스 유형은 `USING 인덱스유형` 키워드를 적어 선택한다. B-tree 는 **정렬 가능한 데이터에 대한 등호 및 범위 질의(equality and range queries)** 를 처리할 수 있으며, PostgreSQL 플래너는 인덱스 컬럼이 `<, <=, =, >=, >` 중 하나의 비교에 관여할 때마다 B-tree 인덱스 사용을 고려한다. BETWEEN 과 IN 같은 이들의 조합 또한 B-tree 인덱스 검색으로 구현 가능하다."
>
> *원문: "PostgreSQL provides several index types: B-tree, Hash, GiST, SP-GiST, GIN, BRIN, and the extension bloom. ... B-trees can handle equality and range queries on data that can be sorted into some ordering. In particular, the PostgreSQL query planner will consider using a B-tree index whenever an indexed column is involved in a comparison using one of these operators: < <= = >= >."*
>
> 출처: [PostgreSQL 18 Manual Ch 11.2 Index Types](https://www.postgresql.org/docs/current/indexes-types.html)

본문 §6.2 의 "WHERE 조건의 컬럼에 인덱스가 있으면 옵티마이저가 인덱스 스캔을 선택할 수 있다"는 서술은 공식 문서에서 더 엄밀하게 "B-tree 는 `<, <=, =, >=, >` 와 그 조합(BETWEEN·IN)만 지원한다"로 한정된다. `LIKE '%foo'` 처럼 선두 와일드카드는 B-tree 로 가속할 수 없는 이유도 이 인덱스 비교 규칙에서 온다.

#### 9.1.4. GeeksforGeeks — DBMS 언어 분류 재확인

> **GeeksforGeeks — Introduction of DBMS** (gfg DBMS 튜토리얼 발췌·번역)
>
> "데이터베이스와 상호작용하기 위해 사용되는 **데이터베이스 언어(database language)** 는 각기 고유한 역할을 가지며 다음과 같이 구분된다. **DDL(Data Definition Language)** 은 스키마 정의를 담당하며 CREATE·ALTER·DROP·TRUNCATE 를 포함한다. **DML(Data Manipulation Language)** 은 데이터 조작을 담당하며 INSERT·UPDATE·DELETE·MERGE·CALL·EXPLAIN PLAN·LOCK TABLE 을 포함한다. **DCL(Data Control Language)** 은 접근 권한을 관리하며 GRANT·REVOKE 를 포함한다. **TCL(Transaction Control Language)** 은 트랜잭션 일관성을 제어하며 COMMIT·ROLLBACK·SAVEPOINT 를 포함한다. **DQL(Data Query Language)** 은 데이터를 변경하지 않고 조회만 하는 SELECT 를 별도 분류로 두는 관례로, 본질적으로는 DML 의 부분 집합이다."
>
> *원문: "DML: INSERT — insert data into a table, UPDATE — updates existing data within a table, DELETE — Delete all records from a database table, MERGE — UPSERT operation (insert or update), CALL — call a PL/SQL or Java subprogram, EXPLAIN PLAN — interpretation of the data access path, LOCK TABLE — concurrency Control."*
>
> 출처: [GeeksforGeeks — Introduction of DBMS](https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/)

여기서 주목할 점은 **EXPLAIN PLAN 과 LOCK TABLE 도 DML 로 분류하는 관례**가 있다는 것이다. 정처산기 출제기준은 DML 의 핵심 4~5 문(SELECT·INSERT·UPDATE·DELETE·MERGE)만 다루지만, 학술·벤더 문서는 접근 경로 해석(EXPLAIN)과 동시성 제어(LOCK TABLE)까지 DML 범주에 포함시킨다. 이 확장 정의가 §9.4.1·§9.5.1 의 옵티마이저 논의와 연결된다.

#### 9.1.5. TTA — DML 공식 정의

> **TTA 정보통신용어사전 — 데이터 조작 처리 언어 (Data Manipulation Language, DML)** (word_seq 040397-1 발췌)
>
> "데이터베이스에 저장된 자료를 **검색, 삽입, 삭제, 갱신, 재구성**하기 위해 사용되는 언어. 크게 응용 프로그램을 작성하는 **호스트 언어(host language)** 에 포함되어 사용되는 것과, 사용자가 대화식으로 단말기를 통해 직접 사용하는 것으로 구별할 수 있다. 전자를 **데이터 종속 언어(data sublanguage)** 라 하고 후자를 **질의 언어(query language)** 라 한다."
>
> *원문 출처: terms.tta.or.kr, word_seq 040397-1*
>
> 출처: [TTA 정보통신용어사전 — DML](https://terms.tta.or.kr/)

TTA 의 "호스트 언어 내장 DML(embedded DML) vs 대화식 질의 언어(interactive query language)" 구분은 오늘날 **Prepared Statement(내장 DML)** 와 **psql·SQL*Plus 대화 세션(interactive)** 의 기원이 되는 고전적 분류이다. ORM(Object-Relational Mapping)은 내장 DML 의 최신 형태로 볼 수 있다.

---

### 9.2. ANSI / ISO SQL 표준 단원

SQL 의 DML 구문은 단일 벤더의 발명이 아니라 **ANSI(American National Standards Institute) / ISO(International Organization for Standardization)** 표준으로 정립된 결과이다. 본 단원은 SQL 표준의 진화와 DML 관련 주요 추가 기능을 정리한다.

**SQL 표준의 진화** — 최초 표준 **SQL-86**(ISO 9075:1987)은 Codd 의 관계 대수를 기반으로 한 초기 SQL 을 성문화했으며 SELECT·INSERT·UPDATE·DELETE 의 기본 구문을 규정했다. 이어 **SQL-89** 는 참조 무결성(referential integrity) 제약을 도입했고, **SQL-92**(ISO/IEC 9075:1992)는 DML 의 중추인 **외부 조인(OUTER JOIN)**, **CASE 식**, **INFORMATION_SCHEMA**, **문자열 함수(UPPER/LOWER/SUBSTRING/TRIM)** 를 표준화했다. 본문 §5.1 과 §5.8 이 다루는 대부분의 문법은 SQL-92 에서 확정된 것이다.

**SQL:1999**(흔히 SQL3)는 DML 에 세 가지 중요한 추가를 가져왔다. 첫째, **재귀 공통 테이블 표현식(recursive WITH, CTE)** 이 도입되어 계층 구조(조직도·BOM) 를 집합 지향으로 순회할 수 있게 되었다. 둘째, **트리거(trigger)** 가 표준에 편입되어 BEFORE/AFTER INSERT·UPDATE·DELETE 훅을 선언적으로 걸 수 있게 되었다. 셋째, **사용자 정의 타입(UDT)** 과 **배열(ARRAY)** 이 추가되어 1NF 의 원자성 제약을 완화한 확장 관계 모델이 표준화되었다.

**SQL:2003**(ISO/IEC 9075:2003)은 현대 DML 의 분수령이다. 첫째, **윈도우 함수(window function, OVER 절)** 가 표준화되어 `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `LAG()`, `LEAD()`, `SUM() OVER(PARTITION BY ...)` 같은 분석 함수가 집합 연산의 일부가 되었다. 둘째, **MERGE 문**(§5.7 참고)이 도입되어 UPSERT 시맨틱을 표준 구문으로 표현할 수 있게 되었다. 셋째, **SQL/XML** 이 표준에 편입되어 관계형과 계층형을 오가는 브리지가 마련되었다. 본문 §5.7 에서 언급한 MERGE 는 이때 표준이 되었고, PostgreSQL 은 15 버전부터 표준 MERGE 를 공식 지원한다.

**SQL:2008 / SQL:2011 / SQL:2016** — SQL:2008 은 **FETCH FIRST n ROWS ONLY**, **ORDER BY ... NULLS FIRST/LAST**, **INSTEAD OF 트리거**를 표준화했다. 본문 §5.2 의 "표준 SQL:2008 : FETCH FIRST ... ROWS ONLY" 가 바로 이 버전 기준이다. SQL:2011 은 **시간 테이블(temporal table, SYSTEM/APPLICATION VERSIONING)** 을 도입해 "시간 여행 질의" 를 표준화했다. SQL:2016 은 **JSON 데이터타입과 JSON_TABLE / JSON_EXISTS / JSON_VALUE / JSON_QUERY** 를 편입했고, **행 패턴 매칭(MATCH_RECOGNIZE, row pattern recognition)** 을 추가해 이벤트 시계열을 SQL 에서 직접 다룰 수 있게 했다. SQL:2023 은 **멀티셋(multiset) 개선**과 **속성 그래프 질의(Property Graph Query, GQL 과의 상호운용)** 을 예고하고 있다.

**표준 vs 벤더 확장** — 표준이 존재함에도 각 벤더는 고유 절차형 확장을 제공한다. Oracle 의 **PL/SQL**, Microsoft SQL Server 의 **T-SQL**, PostgreSQL 의 **PL/pgSQL**, MySQL 의 **저장 프로그램(Stored Program)** 이 대표적이다. 이들은 공통적으로 DML 에 **제어 흐름(IF/LOOP/WHILE)**, **예외 처리(EXCEPTION/TRY-CATCH)**, **트랜잭션 조작** 을 추가한다. 절차형 확장은 단일 서버에서 완결되는 배치·트리거 로직을 작성할 때 강력하지만, DBMS 간 이식성을 해치므로 현대 실무는 **표준 SQL + 애플리케이션 계층 로직** 조합을 선호한다.

**ACID 트랜잭션 모델** — DML 은 **트랜잭션(transaction)** 단위로 실행되며, ANSI SQL 은 네 가지 **격리 수준(isolation level)** 을 정의한다: `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`. E. F. Codd 가 1970년 "A Relational Model of Data for Large Shared Data Banks" 에서 제시한 관계 모델은 동시성을 명시적으로 다루지 않았으나, 1981년 Gray 의 "The Transaction Concept" 가 **ACID(Atomicity, Consistency, Isolation, Durability)** 원리를 정립했고, ANSI SQL-92 가 이를 격리 수준으로 표준화했다. 본 세세항목은 DML 자체를 다루므로 트랜잭션 세부는 [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md) 에 위임하지만, 모든 DML 의 결과는 트랜잭션 의미론과 격리 수준에 의해 최종 가시성이 결정된다는 점을 기억해야 한다.

---

### 9.3. DML 문·DBMS·인덱스·격리 수준 비교 표

본 단원은 본문 §4 의 분류표를 네 개의 축(DML 문 비교 / DBMS 문법 방언 / 인덱스 종류 / 격리 수준)으로 심화·확장한다. 모든 출처를 명시한다.

#### 9.3.1. SELECT · INSERT · UPDATE · DELETE · MERGE 상세 비교

본문 §4.1 의 기본 분류표를 **트랜잭션 로그 양, 대상 행 식별 방식, 잠금(lock) 수준, 복제 영향** 축으로 확장한다.

| 축 | SELECT | INSERT | UPDATE | DELETE | MERGE |
|---|---|---|---|---|---|
| 로그 기록량 | 0 (읽기 전용) | 신규 행 × | Before/After 이미지 × 행수 | Before 이미지 × 행수 | INSERT+UPDATE 합산 |
| 대상 행 식별 | WHERE 스캔/인덱스 | 해당 없음 | WHERE 스캔/인덱스 | WHERE 스캔/인덱스 | ON 조건 스캔 |
| 기본 잠금 수준 | `SHARE` 또는 MVCC snapshot | 새 행 `EXCLUSIVE` | 대상 행 `EXCLUSIVE` | 대상 행 `EXCLUSIVE` | 대상+신규 `EXCLUSIVE` |
| 트랜잭션 롤백 | N/A | 가능 | 가능 | 가능 | 가능 |
| 복제 전파 | 없음 | INSERT 이벤트 | UPDATE 이벤트 | DELETE 이벤트 | INSERT+UPDATE 이벤트 |
| 트리거 발동 | 없음(SELECT 트리거는 비표준) | BEFORE/AFTER INSERT | BEFORE/AFTER UPDATE | BEFORE/AFTER DELETE | WHEN MATCHED/NOT MATCHED |

출처: [PostgreSQL 18 Manual Ch 14.1.2](https://www.postgresql.org/docs/current/using-explain.html) + [GeeksforGeeks DBMS 언어 분류](https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/). SELECT 의 잠금 수준은 기본이 MVCC(Multi-Version Concurrency Control) 스냅숏 읽기이지만 `FOR UPDATE` / `FOR SHARE` 절로 명시적 잠금도 가능하다.

#### 9.3.2. PostgreSQL vs Oracle vs MySQL — DML 방언 비교

동일한 DML 목적을 각 벤더가 어떻게 표현하는지 비교한다. 정처산기 시험은 주로 ANSI 표준 구문을 묻지만, 실무에서는 벤더 방언을 혼동하지 않는 것이 중요하다.

| DML 기능 | PostgreSQL 18 | Oracle 19c/21c | MySQL 8.x |
|---|---|---|---|
| 상위 N 행 | `LIMIT n` / `FETCH FIRST n ROWS ONLY` | `FETCH FIRST n ROWS ONLY` (12c+), `ROWNUM <= n` (legacy) | `LIMIT n` |
| UPSERT | `INSERT ... ON CONFLICT (key) DO UPDATE SET ...` + `MERGE` (15+) | `MERGE INTO ... USING ... WHEN MATCHED/NOT MATCHED` | `INSERT ... ON DUPLICATE KEY UPDATE` |
| RETURNING | `INSERT/UPDATE/DELETE ... RETURNING col, ...` | `INSERT/UPDATE/DELETE ... RETURNING ... INTO :var` (PL/SQL) | (미지원, `SELECT LAST_INSERT_ID()`) |
| UPDATE JOIN | `UPDATE a SET ... FROM b WHERE a.id = b.id` | `UPDATE (SELECT ... JOIN ...) SET ...` 또는 MERGE | `UPDATE a JOIN b ON a.id = b.id SET ...` |
| DELETE JOIN | `DELETE FROM a USING b WHERE a.id = b.id` | `DELETE FROM (SELECT ... JOIN ...)` 또는 `DELETE ... WHERE EXISTS (...)` | `DELETE a FROM a JOIN b ON a.id = b.id` |
| 시퀀스 | `SERIAL` / `BIGSERIAL` / `GENERATED AS IDENTITY` | `SEQUENCE` + `seq.NEXTVAL` + `GENERATED AS IDENTITY` (12c+) | `AUTO_INCREMENT` |
| NULL 처리 | `COALESCE` (표준), `||` 결합 시 NULL | `NVL`, `NVL2`, `DECODE`, `||` 결합 시 NULL 을 빈 문자열로 취급 | `IFNULL`, `COALESCE` |
| 현재 시각 | `NOW()`, `CURRENT_TIMESTAMP` | `SYSDATE`, `SYSTIMESTAMP`, `CURRENT_TIMESTAMP` | `NOW()`, `CURRENT_TIMESTAMP` |

출처: [PostgreSQL 18 Manual](https://www.postgresql.org/docs/current/), [GeeksforGeeks SQL Tutorial](https://www.geeksforgeeks.org/sql-tutorial/). Oracle 의 `||` 연산자가 NULL 을 빈 문자열로 취급하는 동작은 **표준 SQL 과 다른 Oracle 고유 예외**로, 이식성을 해치므로 주의해야 한다.

#### 9.3.3. PostgreSQL 인덱스 종류 비교 (B-tree / Hash / GiST / SP-GiST / GIN / BRIN)

PostgreSQL Manual Ch 11.2 를 기반으로, DML 의 WHERE 절이 어느 인덱스로 가속되는지 정리한다. 실무에서 "어떤 인덱스를 만들 것인가" 는 DML 성능의 핵심 결정이다.

| 인덱스 유형 | 지원 연산자 | 주 용도 | 특징 |
|---|---|---|---|
| **B-tree** | `<`, `<=`, `=`, `>=`, `>`, `BETWEEN`, `IN`, `LIKE 'foo%'` (prefix) | 범용·기본 | 기본값, 정렬 가능한 데이터의 등호·범위 질의 |
| **Hash** | `=` 만 | 등호 전용 | 32-bit 해시 코드, 범위 질의 불가 |
| **GiST** | 공간·기하 연산자 (`<<`, `@>`, `<@`, `&&` 등) | 2D 공간·전문 검색 | 인프라(framework), 연산자 클래스로 확장, 최근접 이웃 검색 지원 |
| **SP-GiST** | quadtree/k-d tree/trie 연산자 | 비균형 트리 구조 | 공간 파티션 분할, IP·URL 같은 계층형 텍스트 |
| **GIN** | `<@`, `@>`, `=`, `&&` (배열), 전문 검색 `@@` | 다중 값 컨테이너 | **역색인(inverted index)**, 배열·JSONB·tsvector |
| **BRIN** | `<`, `<=`, `=`, `>=`, `>` | 물리 순서 상관 큰 테이블 | **블록 범위 요약**, 시계열·로그처럼 데이터가 물리 순서로 쌓이는 경우 |

출처: [PostgreSQL 18 Manual Ch 11.2 Index Types](https://www.postgresql.org/docs/current/indexes-types.html). "LIKE '%foo'" (선두 와일드카드) 는 B-tree 로 가속되지 않지만 `pg_trgm` 확장 + GIN 인덱스로는 가속 가능하다. 전문 검색은 `to_tsvector` + GIN 이 표준 패턴이다.

#### 9.3.4. ANSI SQL 격리 수준 (Isolation Level) 비교

DML 의 동시 실행에서 어떤 **이상 현상(anomaly)** 이 허용되는지를 네 단계로 정의한다.

| 격리 수준 | Dirty Read | Non-Repeatable Read | Phantom Read | Serialization Anomaly |
|---|:---:|:---:|:---:|:---:|
| `READ UNCOMMITTED` | 허용 | 허용 | 허용 | 허용 |
| `READ COMMITTED` | 금지 | 허용 | 허용 | 허용 |
| `REPEATABLE READ` | 금지 | 금지 | 허용 (표준) / 금지 (PostgreSQL MVCC) | 허용 |
| `SERIALIZABLE` | 금지 | 금지 | 금지 | 금지 |

출처: ANSI SQL:1992 Section 4.28, 재정의는 Berenson et al. "A Critique of ANSI SQL Isolation Levels" (SIGMOD 1995). PostgreSQL 의 `REPEATABLE READ` 는 MVCC 스냅숏 기반이므로 표준보다 강하게 **팬텀 리드(phantom read)** 까지 방지한다. MySQL InnoDB 의 기본 격리 수준은 `REPEATABLE READ`, PostgreSQL·Oracle 의 기본은 `READ COMMITTED` 이다. 정처산기 시험은 격리 수준 네 이름과 각 레벨에서 **어떤 이상이 방지되는가** 를 묻는 선지를 자주 낸다.

---

### 9.4. 신규 Mermaid 다이어그램

본 단원은 본문 §3 의 두 다이어그램(SELECT 실행 순서, UPDATE 트랜잭션 시퀀스)을 보완해 **질의 계획 구조, 인덱스 스캔 의사결정, MVCC 스냅숏, MERGE 제어 흐름, 페이지네이션 방식 비교** 다섯 개를 추가한다. 모든 라벨은 큰따옴표로 감쌌다.

#### 9.4.1. PostgreSQL EXPLAIN 질의 계획 트리 구조

아래 다이어그램은 [PostgreSQL 18 Manual Ch 14.1.1](https://www.postgresql.org/docs/current/using-explain.html) 의 "query plan is a tree of plan nodes" 를 한국어로 시각화한 것이다. DML(특히 SELECT·JOIN·UPDATE·DELETE) 이 실제로 어떻게 실행 트리로 컴파일되는지 보여 준다.

```mermaid
flowchart TD
    SQL["SELECT/UPDATE/DELETE/MERGE 쿼리 텍스트"] --> Parser["파서(Parser)<br/>구문·의미 분석, 파스 트리 생성"]
    Parser --> Rewriter["재작성기(Rewriter)<br/>뷰·규칙 확장"]
    Rewriter --> Planner["플래너/옵티마이저(Planner)<br/>비용 기반 탐색 — 최소 비용 트리 선택"]
    Planner --> PlanTree["계획 트리(Plan Tree)<br/>노드별 (startup cost..total cost rows width)"]

    PlanTree --> Top["최상위 노드(Top Node)<br/>예: Nested Loop / Hash Join / Update / Delete"]
    Top --> Upper1["상위 연산 노드<br/>Sort, Aggregate, Limit, Materialize"]
    Upper1 --> Scan1["스캔 노드(Scan Node) A<br/>Seq Scan / Index Scan / Bitmap Heap Scan"]
    Top --> Upper2["상위 연산 노드<br/>Hash, GroupAggregate"]
    Upper2 --> Scan2["스캔 노드(Scan Node) B<br/>Index Only Scan / Bitmap Index Scan"]

    PlanTree --> Executor["실행기(Executor)<br/>Volcano 모델, 노드별 next() 호출"]
    Executor --> Result["결과 집합 또는 변경된 행수"]
```

이 구조는 본문 §3.1 의 "논리적 실행 순서" 가 옵티마이저에 의해 **물리적 계획 트리** 로 변환된 결과임을 보여 준다. FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT 의 논리 순서는 "결과가 같아야 한다" 는 의미 조건일 뿐, 실제 실행 순서는 플래너가 비용 기반으로 재배열한다.

#### 9.4.2. WHERE 조건 → 인덱스 스캔 의사결정 트리

[PostgreSQL 18 Manual Ch 11.2 Index Types](https://www.postgresql.org/docs/current/indexes-types.html) 와 Ch 14.1.1 의 예제("`WHERE unique1 < 100` → Bitmap Heap Scan", "`WHERE unique1 = 42` → Index Scan", "`WHERE unique1 < 7000` → Seq Scan")를 기반으로, **플래너가 어떤 스캔 방식을 선택하는가**를 도식화했다.

```mermaid
flowchart TD
    Start(["WHERE 조건 + 인덱스 조합"]) --> HasIdx{"WHERE 컬럼에<br/>사용 가능 인덱스?"}
    HasIdx -- "아니오" --> SeqScan["Seq Scan<br/>모든 페이지 읽기 — 소형 테이블 또는 고선택성 결여"]
    HasIdx -- "예" --> Selectivity{"선택도(selectivity) 평가<br/>예상 출력 행수 / 전체 행수"}

    Selectivity -- "> 약 10% (고비선택)" --> SeqScan2["Seq Scan 선호<br/>전체 스캔이 인덱스 스캔보다 저렴"]
    Selectivity -- "1% ~ 10%" --> BitmapScan["Bitmap Heap Scan<br/>Bitmap Index Scan 으로 페이지 비트맵 생성 후 일괄 힙 페치"]
    Selectivity -- "< 1% (고선택성)" --> IdxType{"인덱스 유형?"}

    IdxType -- "B-tree + 등호/범위" --> IndexScan["Index Scan<br/>cost=0.29..8.30 rows=1 (단일 행 페치)"]
    IdxType -- "B-tree + ORDER BY 일치" --> IndexScanOrder["Index Scan (정렬 유지)<br/>추가 Sort 노드 불필요"]
    IdxType -- "B-tree + 인덱스만으로 답 완성" --> IndexOnlyScan["Index Only Scan<br/>Heap Fetches: 0 — 테이블 방문 없음"]
    IdxType -- "GIN / GiST (배열·공간)" --> SpecialScan["Bitmap Index Scan (GIN/GiST)<br/>lossy recheck 가능"]

    SeqScan --> Output["실행 계획 확정"]
    SeqScan2 --> Output
    BitmapScan --> Output
    IndexScan --> Output
    IndexScanOrder --> Output
    IndexOnlyScan --> Output
    SpecialScan --> Output
```

이 의사결정 트리는 왜 `WHERE unique1 < 7000` (70% 선택도)는 Seq Scan 이 되고, `WHERE unique1 < 100` (1% 선택도)은 Bitmap Heap Scan 이 되며, `WHERE unique1 = 42` (단일 행)은 Index Scan 이 되는지를 설명한다. 본문 §6.2 의 "인덱스가 있어도 옵티마이저가 고를 수 있는가" 문제의 근거가 여기 있다.

#### 9.4.3. MVCC 스냅숏 — 동시 SELECT / UPDATE 의 격리

PostgreSQL·Oracle 이 채택한 **MVCC(Multi-Version Concurrency Control)** 를 시퀀스 다이어그램으로 그린다. DML 의 동시 실행이 어떻게 **읽기-쓰기 차단 없이(non-blocking)** 격리되는지 보여 준다.

```mermaid
sequenceDiagram
    participant T1 as "트랜잭션 T1 (읽기)"
    participant T2 as "트랜잭션 T2 (쓰기)"
    participant MVCC as "MVCC 버전 저장소"
    participant Data as "테이블 데이터 페이지"

    T1->>MVCC: "BEGIN TRANSACTION — 스냅숏 S1 획득 (xmin=100)"
    T1->>Data: "SELECT * FROM emp WHERE id=7"
    Data-->>T1: "version V1 (xmin=80, xmax=∞)"

    T2->>MVCC: "BEGIN TRANSACTION — 스냅숏 S2 획득 (xmin=101)"
    T2->>Data: "UPDATE emp SET salary=5000 WHERE id=7"
    Data->>MVCC: "V1 을 xmax=101 로 마크"
    Data->>MVCC: "V2 생성 (xmin=101, xmax=∞) — 새 버전 행"
    T2->>MVCC: "COMMIT"

    T1->>Data: "SELECT * FROM emp WHERE id=7 (동일 트랜잭션 내 재조회)"
    Note over T1,Data: "T1 은 S1 스냅숏을 계속 사용 — xmin=80 행이 여전히 가시"
    Data-->>T1: "version V1 (여전히 xmin=80) — REPEATABLE READ 보장"

    T1->>MVCC: "COMMIT"
    MVCC->>Data: "VACUUM 이 V1 을 dead tuple 로 정리"
```

MVCC 의 핵심은 **쓰기가 읽기를 차단하지 않고, 읽기가 쓰기를 차단하지 않는다(writers don't block readers, readers don't block writers)** 는 점이다. T2 의 UPDATE 는 새 버전(V2)을 만들 뿐, T1 이 이미 보고 있는 V1 을 지우지 않는다. 이 설계가 PostgreSQL 의 `REPEATABLE READ` 가 표준보다 강해 팬텀 리드까지 방지하는 근거다. 자세한 MVCC 원리는 §9.5.1 에서 이어진다.

#### 9.4.4. MERGE 문의 제어 흐름

[SQL:2003 MERGE 표준](https://www.iso.org/standard/34132.html) 과 본문 §5.7 의 `MERGE INTO ... USING ... WHEN MATCHED/NOT MATCHED` 를 흐름도로 표현한다.

```mermaid
flowchart TD
    Start(["MERGE 문 시작"]) --> Target["타깃 테이블(Target) 식별<br/>MERGE INTO emp_target t"]
    Target --> Source["소스 테이블/서브쿼리(Source) 준비<br/>USING emp_source s"]
    Source --> Join["조인 조건(ON) 평가<br/>ON (t.emp_no = s.emp_no)"]

    Join --> RowLoop{"각 소스 행에 대해"}
    RowLoop -- "타깃에 매칭 행 있음" --> Matched["WHEN MATCHED 분기"]
    RowLoop -- "타깃에 매칭 행 없음" --> NotMatched["WHEN NOT MATCHED 분기"]

    Matched --> MatchedOp{"동작 선택"}
    MatchedOp -- "UPDATE SET ..." --> DoUpdate["기존 행 갱신<br/>t.col = s.col"]
    MatchedOp -- "DELETE (일부 DBMS)" --> DoDelete["기존 행 삭제"]
    MatchedOp -- "DO NOTHING (PostgreSQL 15+)" --> Skip1["건너뜀"]

    NotMatched --> NotMatchedOp{"동작 선택"}
    NotMatchedOp -- "INSERT (col,...) VALUES (s.col,...)" --> DoInsert["신규 행 삽입"]
    NotMatchedOp -- "DO NOTHING" --> Skip2["건너뜀"]

    DoUpdate --> NextRow["다음 소스 행"]
    DoDelete --> NextRow
    DoInsert --> NextRow
    Skip1 --> NextRow
    Skip2 --> NextRow

    NextRow --> RowLoop
    RowLoop -- "모든 행 처리 완료" --> End(["COMMIT 또는 ROLLBACK 대기"])
```

MERGE 는 "읽기(ON 조건) + 조건부 쓰기(WHEN 분기)" 를 한 문장 안에 결합해 **ETL(Extract-Transform-Load)의 핵심 도구** 가 된다. 동일한 조회 집합에 대해 INSERT 와 UPDATE 를 따로 쓰면 동시성·원자성 보장이 깨질 수 있지만, MERGE 는 단일 문장이므로 옵티마이저가 공유 스캔을 쓰고, 표준 트랜잭션 원자성이 적용된다.

#### 9.4.5. 페이지네이션 — OFFSET/LIMIT vs Cursor(Keyset)

현대 웹 애플리케이션이 DML(주로 SELECT + LIMIT)로 구현하는 두 가지 페이지네이션 방식을 비교한다. 본문 §5.2 의 `LIMIT` 설명을 확장한 실무 심화다.

```mermaid
flowchart LR
    subgraph Offset["OFFSET/LIMIT 방식"]
        O1["1페이지<br/>LIMIT 20 OFFSET 0"] --> O2["2페이지<br/>LIMIT 20 OFFSET 20"]
        O2 --> O3["3페이지<br/>LIMIT 20 OFFSET 40"]
        O3 --> O4["N페이지<br/>LIMIT 20 OFFSET (N-1)*20"]
        O4 --> Ocost["비용 = O(N) — OFFSET 이 커질수록 스캔 페이지 증가"]
        O4 --> Oissue["문제: 페이지 넘기는 동안 새 행 삽입 시<br/>동일 행이 두 페이지에 나타나거나 건너뜀"]
    end

    subgraph Cursor["Cursor / Keyset 방식"]
        C1["1페이지<br/>WHERE (created_at, id) < (:max_ts, :max_id)<br/>ORDER BY created_at DESC, id DESC<br/>LIMIT 20"] --> C2["2페이지<br/>직전 페이지 마지막 (ts, id) 을 커서로 전달"]
        C2 --> C3["3페이지<br/>커서 = 직전 마지막 (ts, id)"]
        C3 --> Ccost["비용 = O(log N) — 인덱스 점프로 바로 이동"]
        C3 --> Cbenefit["장점: 삽입/삭제 중에도 커서 기준 일관성 유지"]
    end

    Start(["페이지네이션 요구"]) --> Choose{"쿼리 파라미터"}
    Choose -- "임의 페이지 이동 필요" --> Offset
    Choose -- "무한 스크롤/다음 페이지만 필요" --> Cursor
```

OFFSET 방식은 "3페이지로 바로 이동" 같은 임의 접근이 필요할 때 쓰지만, OFFSET 이 크면 DBMS 가 건너뛸 행까지 모두 읽어야 해 느려진다. Cursor(Keyset) 방식은 인덱스 순서를 타고 "직전 마지막 키보다 작은 첫 20건" 을 바로 점프하므로 대량 데이터에 적합하다. 본문 §6.2 의 "청크 처리(chunked DML)" 도 동일한 Keyset 원리를 배치 UPDATE/DELETE 에 적용한 것이다.

---

### 9.5. 심화 박스

#### 9.5.1. 심화: MVCC(Multi-Version Concurrency Control) — 쓰기가 읽기를 차단하지 않는 이유

전통적인 락 기반 동시성 제어(strict 2-phase locking)는 읽기 트랜잭션이 `SHARE LOCK` 을, 쓰기 트랜잭션이 `EXCLUSIVE LOCK` 을 걸어 서로 차단하는 구조였다. 이 방식은 일관성은 보장하지만 **긴 읽기 트랜잭션이 쓰기를 막거나, 활발한 쓰기가 읽기를 지연시키는** 병목을 낳았다. **MVCC(Multi-Version Concurrency Control)** 는 이 문제를 "행을 수정하지 말고 새 버전을 추가하라"는 단일 원칙으로 해결한다.

PostgreSQL 에서 각 행(row, tuple)은 두 개의 트랜잭션 ID 헤더를 가진다: `xmin`(이 행을 **생성한** 트랜잭션 ID)과 `xmax`(이 행을 **삭제/갱신한** 트랜잭션 ID). 초기 생성 시 xmin = 생성 트랜잭션, xmax = ∞(무한대, 삭제되지 않음) 로 설정된다. UPDATE 가 오면 **기존 행을 그 자리에서 덮어쓰지 않고**, 기존 행의 xmax 를 UPDATE 트랜잭션 ID 로 마크한 뒤 **새 행 버전을 삽입**한다(xmin = UPDATE TX, xmax = ∞). DELETE 도 마찬가지로 xmax 만 마크한다.

읽기 트랜잭션은 시작 시 **스냅숏(snapshot)** 을 받는다: 스냅숏은 "내가 볼 수 있는 트랜잭션 ID 범위"를 정의하며, 각 행의 xmin/xmax 와 비교해 **가시성(visibility)** 을 판정한다. 조건은 대략 다음과 같다.

- **보인다(visible)**: xmin 이 내 스냅숏에서 COMMIT 됐고, xmax 가 ∞ 이거나 내 스냅숏에서 아직 COMMIT 되지 않음.
- **보이지 않음(invisible)**: xmin 이 내 스냅숏 이후 COMMIT 됐거나, xmax 가 내 스냅숏에서 COMMIT 됨(삭제된 행).

이 규칙에서 두 가지 결과가 나온다. 첫째, **쓰기 트랜잭션이 진행 중이어도 읽기 트랜잭션은 이전 버전을 계속 본다** — 따라서 블로킹이 없다. 둘째, 같은 읽기 트랜잭션 안에서는 같은 스냅숏을 계속 쓰므로 **REPEATABLE READ**(동일 행을 다시 읽어도 같은 값) 가 자동 보장된다. PostgreSQL 의 `REPEATABLE READ` 는 ANSI SQL 표준보다 강해서 **팬텀 리드(phantom read)** 까지 방지한다.

대가는 있다. **낡은 버전(dead tuple)이 축적**되므로 주기적으로 **VACUUM** 이 실행되어 가비지 컬렉션을 해야 한다. 장기 미수행 트랜잭션이 있으면 VACUUM 이 오래된 버전을 제거하지 못해 테이블이 비대해지는 **테이블 블로트(table bloat)** 문제가 생긴다. `pg_stat_activity` 로 장기 트랜잭션을 모니터링하고, `autovacuum` 을 적절히 튜닝해야 한다. 출처: [PostgreSQL 18 Manual Ch 14 Performance Tips](https://www.postgresql.org/docs/current/using-explain.html).

Oracle 의 MVCC 는 **UNDO 세그먼트(tablespace)** 에 이전 버전을 저장하는 점이 다르다. 테이블 자체는 항상 최신 행만 가지고, 읽기 트랜잭션은 UNDO 를 타고 "과거 버전을 재구성" 한다. MySQL InnoDB 도 UNDO log 기반 MVCC 를 쓴다. 이 세 구현의 차이는 "버전을 어디에 저장하는가" 이지만, 사용자 관점에서는 동일한 비차단 읽기를 제공한다.

#### 9.5.2. 심화: 옵티마이저 통계와 비용 모델 — 왜 같은 쿼리가 다른 계획을 뽑는가

[PostgreSQL 18 Manual Ch 14.1.1](https://www.postgresql.org/docs/current/using-explain.html) 의 예제에서, `SELECT * FROM tenk1` 은 `cost=0.00..445.00` 으로 추정된다. 이 445 는 어디서 나왔을까? 매뉴얼은 "추정 비용 = (disk pages read × seq_page_cost) + (rows scanned × cpu_tuple_cost) = (345 × 1.0) + (10000 × 0.01) = 445" 라고 설명한다. 여기서 345 는 `tenk1` 테이블의 디스크 페이지 수, 10000 은 행 수로 **`pg_class` 카탈로그와 `pg_statistic` 통계** 에서 온다.

**ANALYZE** 명령은 테이블을 샘플링해 이 통계를 갱신한다. 갱신되는 주요 통계는 (1) `relpages, reltuples` — 페이지 수와 행 수, (2) `null_frac` — NULL 비율, (3) `most_common_vals / most_common_freqs` — 가장 자주 등장하는 값 상위 N개와 빈도, (4) `histogram_bounds` — 값 분포의 히스토그램 경계, (5) `correlation` — 물리 순서와 논리 순서의 상관계수(BRIN 인덱스 선택 지표) 이다. 플래너는 이 통계로 WHERE 조건의 **선택도(selectivity)** 를 추정하고, 조인의 **카디널리티(cardinality)** 를 추정한다.

"같은 쿼리가 다른 계획을 뽑는 이유" 는 세 가지다. 첫째, **통계가 낡으면** 플래너가 데이터 분포를 잘못 알아 비효율적 계획을 선택한다. 대량 INSERT/UPDATE 후에는 `ANALYZE tablename` 이 필요하다. 둘째, **비용 파라미터(cost parameter)** 가 환경마다 다르다. SSD 환경에서는 `random_page_cost` 를 1.1 로 낮춰야 B-tree Index Scan 이 선호된다(기본값은 HDD 가정 4.0). 셋째, **데이터가 통계 임계치 근처** 에 있으면 약간의 행수 변화에도 Seq Scan ↔ Bitmap Scan 경계를 오간다.

EXPLAIN ANALYZE 출력의 `(cost=0.00..445.00 rows=10000)` 과 `(actual time=0.030..1.995 rows=7000.00 loops=1)` 을 비교하는 것이 튜닝의 출발점이다. 매뉴얼 인용: *"The thing that's usually most important to look for is whether the estimated row counts are reasonably close to reality"*. 추정과 실제가 10배 이상 어긋나면 통계 갱신 또는 확장 통계(`CREATE STATISTICS`) 가 필요하다. 추정이 정확해도 계획이 느리다면 인덱스 추가 또는 쿼리 재작성을 검토한다.

#### 9.5.3. 심화: NewSQL vs NoSQL 와 DML 의 위치

2009년 전후로 등장한 **NoSQL**(MongoDB, Cassandra, DynamoDB, Redis, HBase)은 전통 RDBMS 의 제약 — 엄격한 스키마, 단일 서버 확장 한계, 조인 기반 질의 복잡성 — 을 회피해 **수평 확장(horizontal scaling)** 과 **스키마 유연성** 을 추구했다. 하지만 이 대가로 **트랜잭션 ACID 와 SQL 표준 DML 을 부분적으로 또는 전체적으로 포기** 했다. MongoDB 는 단일 문서 ACID 만 제공하고(다중 문서는 4.0 부터), Cassandra 는 궁극적 일관성(eventual consistency)과 CQL 이라는 SQL 유사 방언을 사용한다.

**NewSQL** (Google Spanner, CockroachDB, TiDB, YugabyteDB, VoltDB)은 NoSQL 의 수평 확장성과 RDBMS 의 ACID·SQL 을 결합하려는 시도다. Spanner 는 TrueTime API(원자시계 + GPS) 로 전역 시각을 동기화해 분산 SERIALIZABLE 을 구현했고, CockroachDB 는 Raft 합의와 MVCC 로 PostgreSQL 와이어 프로토콜 호환 분산 DB 를 만들었다. NewSQL 들은 **표준 SQL DML 을 그대로 지원** 하면서 파티셔닝과 복제를 투명하게 처리한다. 본 세세항목의 SELECT·INSERT·UPDATE·DELETE·MERGE 는 NewSQL 에도 그대로 적용된다.

실무 기준: **순수 OLTP + 강 일관성 + 중간 규모** 는 PostgreSQL/MySQL 로 충분하다. **전역 분산 + 강 일관성** 이 필요하면 Spanner/CockroachDB. **대량 문서/키-값 + 유연 스키마 + 궁극적 일관성 허용** 이면 MongoDB/Cassandra/DynamoDB. **인메모리 초저지연 캐시** 는 Redis. DML 을 배울 때는 여전히 표준 SQL 기반 RDBMS 를 축으로 삼는 것이 옳다. 출처: [GeeksforGeeks DBMS Types](https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/).

#### 9.5.4. 심화: SQL 인젝션과 Prepared Statement 의 내부

본문 §6.2 는 "바인드 변수를 반드시 사용해야 한다" 고 서술했다. 이 원칙의 내부 메커니즘을 한 단계 깊이 본다.

**SQL 인젝션(SQL Injection)** 은 사용자 입력을 문자열 결합으로 DML 에 주입할 때 발생한다. 예: `"SELECT * FROM users WHERE name = '" + userInput + "'"` 에 userInput 으로 `' OR '1'='1` 이 들어오면 `WHERE name = '' OR '1'='1'` 이 되어 전체 행이 노출된다. 더 악질적인 `'; DROP TABLE users; --` 는 테이블 파괴로 이어진다.

**Prepared Statement** (준비된 문) 는 DML 을 **구문 템플릿(syntax template)** 과 **파라미터(parameter)** 로 분리한다. 내부 처리는 두 단계다.

1. **PREPARE (파싱·계획 수립)**: 템플릿 `SELECT * FROM users WHERE name = $1` 이 DB 로 전송되어 파서가 구문 트리를 만들고 플래너가 계획을 세운다. **이 시점에 `$1` 은 단순 파라미터 참조**일 뿐, 값이 아니다. 구문이 이미 고정됐으므로 값이 무엇이든 구문 구조를 바꿀 수 없다.
2. **EXECUTE (바인딩·실행)**: 이후 클라이언트가 `$1 = "' OR '1'='1"` 같은 값을 바인딩하면, DB 는 이를 **타입이 지정된 문자열 리터럴** 로만 취급한다. 쿼리 구조는 변하지 않고, `WHERE name = '\' OR \'1\'=\'1'` 이라는 긴 문자열을 이름 컬럼과 비교만 한다 — 매칭되는 행이 없으므로 결과는 0 건.

이 구조는 모든 주요 DBMS 드라이버(JDBC PreparedStatement, psycopg2 %s, node-postgres $1)에 공통이다. 추가 장점은 **계획 재사용** — 같은 템플릿이 반복 실행되면 플래너가 계획을 캐시해 재파싱을 생략한다. ORM(Hibernate, SQLAlchemy, TypeORM, Prisma)은 내부적으로 모두 Prepared Statement 를 사용한다.

주의: **동적 SQL 이 필요한 경우에도** `ORDER BY` 뒤 컬럼명이나 `LIMIT` 뒤 숫자 같은 **구조 식별자**는 바인드 변수로 받을 수 없다(파싱 단계에서 필요). 이 경우 애플리케이션 계층에서 화이트리스트 검증을 해야 한다. 출처: [GeeksforGeeks SQL Injection](https://www.geeksforgeeks.org/sql-tutorial/).

---

### 9.6. 추가 연습문제

#### 문제 6 (4지선다 — PostgreSQL Manual 출처)

다음 EXPLAIN 출력을 보고, **가장 먼저 실행되는 연산**을 고르시오.

```
EXPLAIN SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 < 100 AND t1.unique2 = t2.unique2;

                                        QUERY PLAN
---------------------------------------------------------------------------------------
 Hash Join  (cost=226.23..709.73 rows=100 width=488)
   Hash Cond: (t2.unique2 = t1.unique2)
   ->  Seq Scan on tenk2 t2  (cost=0.00..445.00 rows=10000 width=244)
   ->  Hash  (cost=224.98..224.98 rows=100 width=244)
         ->  Bitmap Heap Scan on tenk1 t1  (cost=5.06..224.98 rows=100 width=244)
               Recheck Cond: (unique1 < 100)
               ->  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=100 width=0)
                     Index Cond: (unique1 < 100)
```

① `Hash Join` — 최상위 노드가 먼저 실행된다.  
② `Seq Scan on tenk2 t2` — 외부 테이블을 가장 먼저 스캔한다.  
③ `Bitmap Index Scan on tenk1_unique1` — 트리 맨 아래의 스캔 노드가 먼저 실행된다.  
④ `Hash` — 해시 테이블 구성이 먼저 실행된다.

**[정답]** ③  
**해설:** PostgreSQL Manual Ch 14.1.1 은 "계획 트리의 맨 아래 노드들은 스캔 노드로, 테이블에서 원시 행을 반환한다"고 명시한다. 실행은 **leaf 에서 root 방향**으로 일어난다. 위 트리의 리프는 `Bitmap Index Scan on tenk1_unique1` 과 `Seq Scan on tenk2 t2` 두 개인데, Hash Join 의 구조상 먼저 **inner side** 인 Hash 를 완전히 구성한 뒤에야 outer side (tenk2) 를 스캔하며 probe 하므로, inner side 의 맨 아래인 ③ 이 가장 먼저 실행된다. 최상위 Hash Join 노드는 양쪽 입력이 준비돼야 실행된다. 비용 `cost=startup..total` 표기에서 startup cost 가 0에 가까운 노드가 먼저 시작되는 것을 관찰하면 직관적으로 이해할 수 있다.  
**근거:** [PostgreSQL 18 Manual Ch 14.1.1 EXPLAIN Basics](https://www.postgresql.org/docs/current/using-explain.html)

---

#### 문제 7 (4지선다 — PostgreSQL Index Types 출처)

다음 각 SQL 의 WHERE 절이 **B-tree 인덱스로 가속될 수 있는가**를 판정하시오. `CREATE INDEX idx_name ON users(name);` (기본 B-tree) 가 이미 존재한다고 가정한다.

```sql
(A) SELECT * FROM users WHERE name = '김철수';
(B) SELECT * FROM users WHERE name BETWEEN 'A' AND 'M';
(C) SELECT * FROM users WHERE name LIKE '김%';
(D) SELECT * FROM users WHERE name LIKE '%철수';
```

① (A)만 가능  
② (A), (B), (C) 가능, (D) 불가능  
③ 네 개 모두 가능  
④ (D) 만 불가능한 것은 아니고, (C) 역시 불가능하다

**[정답]** ②  
**해설:** PostgreSQL Manual Ch 11.2.1 은 "B-tree 는 `<, <=, =, >=, >` 와 그 조합인 BETWEEN·IN 을 지원한다" 고 명시하며, "LIKE 와 ~ 는 **패턴이 상수이고 문자열 시작에 고정**(anchored to the beginning)된 경우에만 가속된다 — 예: `col LIKE 'foo%'` 는 가능하지만 `col LIKE '%bar'` 는 불가능" 이라고 설명한다. 따라서 (A) 등호, (B) 범위, (C) 앞쪽 고정 패턴은 모두 B-tree 가 커버하고, (D) 선두 와일드카드는 B-tree 로 가속할 수 없다. (D) 는 역문자열 인덱스(`CREATE INDEX ON users(reverse(name))`) 또는 `pg_trgm` + GIN 으로 가속한다.  
**근거:** [PostgreSQL 18 Manual Ch 11.2 Index Types](https://www.postgresql.org/docs/current/indexes-types.html)

---

#### 문제 8 (4지선다 — ANSI SQL 격리 수준)

트랜잭션 T1 이 `SELECT salary FROM emp WHERE id=1` 을 두 번 실행하는 사이, 다른 트랜잭션 T2 가 같은 행을 `UPDATE emp SET salary=5000 WHERE id=1` 하고 COMMIT 했다. T1 의 두 번째 SELECT 가 **첫 번째와 다른 salary 값을 본다면** 이는 어떤 이상 현상이며 어떤 격리 수준부터 방지되는가?

① Dirty Read, `READ COMMITTED` 부터 방지  
② Non-Repeatable Read, `REPEATABLE READ` 부터 방지  
③ Phantom Read, `SERIALIZABLE` 부터 방지  
④ Lost Update, `READ UNCOMMITTED` 부터 방지

**[정답]** ②  
**해설:** 같은 행을 반복 읽었을 때 값이 달라지는 현상은 **Non-Repeatable Read(반복 불가능 읽기)** 이다. ANSI SQL:1992 격리 수준 표에 따르면 `READ UNCOMMITTED` 와 `READ COMMITTED` 는 이를 허용하고, `REPEATABLE READ` 부터 금지한다. Dirty Read 는 COMMIT 되지 않은 값을 읽는 현상(T2 가 아직 COMMIT 안 했는데 T1 이 그 값을 본 경우) 으로 `READ COMMITTED` 에서 금지된다. Phantom Read 는 동일 조건으로 범위 SELECT 를 두 번 했을 때 **행 수가 달라지는** 현상이다. 본 문제는 "같은 행의 같은 컬럼" 을 두 번 읽어 값이 다른 경우이므로 Non-Repeatable Read 에 해당한다. PostgreSQL 의 `REPEATABLE READ` 는 MVCC 스냅숏으로 이를 보장한다.  
**근거:** ANSI SQL:1992 Section 4.28 Isolation Levels; [PostgreSQL 18 Manual Ch 13 Concurrency Control](https://www.postgresql.org/docs/current/mvcc.html)

---

#### 문제 9 (약술형 — SQL 작성 + EXPLAIN 해석)

사원 테이블 `emp(emp_no PK, name, dept, salary, hire_date, manager_id FK)` 과 부서 테이블 `dept(dept_code PK, dept_name)` 가 있다. 다음을 만족하는 SQL 문을 작성하고, 각 절이 `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT` 실행 순서 중 **어느 단계에서 평가되는지** 1줄씩 부기하라.

> "2023년 이후 입사자 중 `dept_name` 별로 직원 수가 3명 이상인 부서의 평균 급여 상위 5개 부서를 조회하되, 평균 급여 내림차순, 동률시 dept_name 오름차순으로 정렬하라."

**[정답]**

```sql
SELECT d.dept_name,
       COUNT(*)     AS 인원수,
       AVG(e.salary) AS 평균급여
  FROM emp e
  JOIN dept d ON e.dept = d.dept_code           -- 1) FROM + JOIN: 기본 행 집합 구성
 WHERE e.hire_date >= '2023-01-01'              -- 2) WHERE: 행 단위 필터 (집계 전)
 GROUP BY d.dept_name                           -- 3) GROUP BY: dept_name 별 그룹 생성
HAVING COUNT(*) >= 3                            -- 4) HAVING: 그룹 단위 필터 (집계 조건)
 ORDER BY 평균급여 DESC, d.dept_name ASC         -- 6) ORDER BY: SELECT 별칭 참조 가능
 LIMIT 5;                                       -- 7) LIMIT: 최종 단계, 상위 5건
```

각 절 평가 단계 (본문 §3.1 참고):
- `FROM ... JOIN dept d ON ...`: **1단계** — 두 테이블의 행 집합을 결합해 기본 집합 생성.
- `WHERE e.hire_date >= '2023-01-01'`: **2단계** — 그룹 생성 전 행 필터. 집계 함수는 쓸 수 없다.
- `GROUP BY d.dept_name`: **3단계** — 같은 dept_name 끼리 그룹 묶음.
- `HAVING COUNT(*) >= 3`: **4단계** — 그룹 필터. 집계 함수 사용 가능. COUNT(*) 는 NULL 포함 행 수.
- `SELECT d.dept_name, COUNT(*) AS 인원수, AVG(e.salary) AS 평균급여`: **5단계** — 컬럼 투영과 별칭 생성. 이 단계에서 **평균급여 별칭이 생성**된다.
- `ORDER BY 평균급여 DESC, d.dept_name ASC`: **6단계** — SELECT 에서 생성된 별칭 참조 가능(본문 §3.1.1 매트릭스).
- `LIMIT 5`: **7단계** — 정렬된 결과에서 상위 5건만 반환.

**근거:** 본문 §3.1, [PostgreSQL 18 Manual Ch 7 Queries](https://www.postgresql.org/docs/current/queries.html), [GeeksforGeeks SQL Tutorial](https://www.geeksforgeeks.org/sql-tutorial/).

---

#### 문제 10 (4지선다 — MVCC/격리)

PostgreSQL 에서 두 트랜잭션 T1(격리수준 `REPEATABLE READ`) 과 T2(기본 `READ COMMITTED`) 가 다음과 같이 실행된다.

```
시각 1: T1 BEGIN;  SELECT balance FROM acct WHERE id=1;   -- 결과: 1000
시각 2: T2 BEGIN;  UPDATE acct SET balance=2000 WHERE id=1; COMMIT;
시각 3: T1 SELECT balance FROM acct WHERE id=1;          -- 결과: ?
```

시각 3에서 T1 이 보는 `balance` 값은?

① 2000 — T2 가 COMMIT 됐으므로 최신 값  
② 1000 — T1 의 스냅숏 기준이므로 시각 1 의 값 유지  
③ NULL — T2 의 UPDATE 로 T1 스냅숏이 무효화되어 에러  
④ 잠금 대기로 T1 이 블로킹됨

**[정답]** ②  
**해설:** PostgreSQL 의 `REPEATABLE READ` 는 트랜잭션 시작 시 스냅숏을 획득하며, 그 스냅숏 기준으로 가시성이 판정된다. T1 이 시각 1 에 스냅숏 S1 을 잡았고 그 스냅숏에서 balance=1000 인 행 버전 V1 이 보인다. 시각 2 에 T2 가 UPDATE 하면 새 버전 V2(balance=2000) 가 생성되지만, V2 의 xmin 은 T1 스냅숏 S1 이후의 트랜잭션이므로 T1 에게는 **보이지 않는다**. 따라서 시각 3 에서도 T1 은 V1 을 보며 결과는 1000 이다. 만약 T1 이 `READ COMMITTED` 였다면 시각 3 에서 새 스냅숏을 받아 2000 을 봤을 것이다. ④ 의 블로킹은 MVCC 의 핵심 특성인 "쓰기가 읽기를 차단하지 않는다" 에 반해 틀린 선지다.  
**근거:** [PostgreSQL 18 Manual Ch 13 Concurrency Control](https://www.postgresql.org/docs/current/mvcc.html) — MVCC 스냅숏 가시성 규칙.

---

### 9.7. 추가 읽을거리

| 소스 | 형식 | 위치 | 라이선스/참고 |
|---|---|---|---|
| PostgreSQL 18 Documentation (Full) | Web | https://www.postgresql.org/docs/current/ | PostgreSQL License |
| PostgreSQL 18 Manual — Ch 14 Using EXPLAIN | Web | https://www.postgresql.org/docs/current/using-explain.html | PostgreSQL License |
| PostgreSQL 18 Manual — Ch 11.2 Index Types | Web | https://www.postgresql.org/docs/current/indexes-types.html | PostgreSQL License |
| PostgreSQL 18 Manual — Ch 13 Concurrency Control (MVCC) | Web | https://www.postgresql.org/docs/current/mvcc.html | PostgreSQL License |
| PostgreSQL 18 Manual — Ch 5 Data Definition | Web | https://www.postgresql.org/docs/current/ddl-basics.html | PostgreSQL License |
| PostgreSQL 18 Manual — Ch 7 Queries (SELECT 상세) | Web | https://www.postgresql.org/docs/current/queries.html | PostgreSQL License |
| GeeksforGeeks — Introduction of DBMS | Web | https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/ | 학습용 |
| GeeksforGeeks — SQL Tutorial | Web | https://www.geeksforgeeks.org/sql-tutorial/ | 학습용 |
| TTA 정보통신용어사전 — DML (word_seq 040397-1) | Web | https://terms.tta.or.kr/ | 공공 |
| Oracle Database 19c Concepts | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/ | Oracle 약관 |
| Use The Index, Luke! — SQL performance | Web | https://use-the-index-luke.com/ | 학습용 |
| ISO/IEC 9075 SQL Standard (Parts 1-14) | Spec | https://www.iso.org/standard/76583.html | ISO 유료 |
| Berenson et al. — A Critique of ANSI SQL Isolation Levels (SIGMOD 1995) | Paper | https://dl.acm.org/doi/10.1145/223784.223785 | ACM |
| Jim Gray — The Transaction Concept (1981) | Paper | https://jimgray.azurewebsites.net/papers/thetransactionconcept.pdf | 역사 자료 |
| E. F. Codd — A Relational Model of Data for Large Shared Data Banks (1970) | Paper | https://dl.acm.org/doi/10.1145/362384.362685 | ACM — 관계형 모델 시조 |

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
