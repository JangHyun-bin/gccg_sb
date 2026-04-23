---
title: "TCL(Transaction Control Language)"
subject: 정처산기
track: 필기
과목: "데이터베이스 활용"
과목번호: 3
대영역: "SQL 활용"
대영역번호: 2
중영역: "기본 SQL 작성"
중영역번호: 1
세세번호: 4
slug: "2_1_4_TCL_Transaction_Control_Language"
outline_path: "docs/정처산기/필기/03_데이터베이스활용/_outline.md"
prev: 2_1_3_DCL_Data_Control_Language.md
next: 2_2_1_집합연산자.md
related:
  - 2_1_1_DDL_Data_Definition_Language.md
  - 2_1_3_DCL_Data_Control_Language.md
  - 3_3_1_프로시저_이해.md
  - 3_3_2_프로시저_오류처리_이해.md
est_read_min: 25
word_count_target: 8000
tags: ["정처산기", "필기", "데이터베이스활용", "TCL", "트랜잭션", "ACID", "격리수준"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- 트랜잭션(Transaction)의 개념과 데이터베이스에서 반드시 필요한 이유를 설명할 수 있어야 한다.
- ACID 4대 속성(원자성·일관성·격리성·지속성)을 각각 정의하고 서로 구분할 수 있어야 한다.
- 트랜잭션의 5가지 상태(활동·부분 완료·실패·완료·철회)를 상태 전이도로 그릴 수 있어야 한다.
- TCL 명령어 `COMMIT`·`ROLLBACK`·`SAVEPOINT`·`SET TRANSACTION`의 역할과 문법을 구분해 사용할 수 있어야 한다.
- 격리 수준 4단계와 각 수준에서 발생 가능한 현상(더티 리드·비반복 읽기·팬텀 리드)을 매트릭스로 암기할 수 있어야 한다.
- 공유 락과 배타 락, 2단계 잠금(2PL), 교착 상태(Deadlock)의 개념을 구분할 수 있어야 한다.

## 1. 개념 정의

**TCL(Transaction Control Language, 트랜잭션 제어어)** 는 데이터베이스에서 발생하는 **트랜잭션(Transaction)** 을 제어하기 위한 SQL 명령어 집합이다. 여기서 **트랜잭션**이란 데이터베이스의 상태를 변화시키기 위해 수행되는 **논리적으로 분할될 수 없는 하나의 작업 단위(Logical Unit of Work, LUW)** 를 의미한다. 즉, 여러 개의 DML(INSERT·UPDATE·DELETE) 문이 모여 하나의 의미 있는 업무(예: 계좌 이체, 주문 처리)를 구성할 때, 이 전체를 "전부 성공하거나 전부 실패"하는 원자적(Atomic) 단위로 묶어 처리하는 것이 트랜잭션의 본질이다.

TCL은 SQL 표준의 **트랜잭션 경계(Transaction Boundary)** 를 정의하는 언어로서, 데이터 정의어(DDL)·데이터 조작어(DML)·데이터 제어어(DCL)와 구분되는 독립적인 카테고리이다. 대표적인 TCL 명령어에는 트랜잭션을 영구적으로 반영하는 `COMMIT`, 트랜잭션을 취소하는 `ROLLBACK`, 트랜잭션 내부에 중간 저장점을 설정하는 `SAVEPOINT`, 그리고 트랜잭션의 격리 수준과 접근 모드를 지정하는 `SET TRANSACTION` 이 있다. 일부 교재에서는 DCL의 하위 범주로 TCL을 묶기도 하나, 정처산기 출제기준에서는 **DCL과 TCL을 별개의 세세항목**으로 분리해 다룬다.

## 2. 배경과 필요성

데이터베이스가 단일 사용자만 접근하는 단순 파일 시스템이라면 트랜잭션이라는 개념은 불필요할 것이다. 그러나 현실의 데이터베이스는 **동시에 수백·수천 명의 사용자**가 접근하며, **중간에 시스템이 다운**될 수도 있고, **여러 단계로 이루어진 업무**를 한꺼번에 처리해야 한다. 이러한 환경에서 데이터의 **무결성(Integrity)** 과 **일관성(Consistency)** 을 보장하기 위해 등장한 것이 트랜잭션이다.

대표적인 예가 **계좌 이체** 업무이다. A 계좌에서 B 계좌로 10만 원을 이체하려면 다음 두 개의 UPDATE 문이 필요하다.

1. A 계좌의 잔액에서 10만 원을 차감한다.
2. B 계좌의 잔액에 10만 원을 가산한다.

만약 첫 번째 UPDATE 직후 시스템이 다운된다면, A 계좌에서는 10만 원이 사라졌지만 B 계좌로는 입금되지 않은 "돈이 증발한" 상태가 되어버린다. 이는 데이터베이스의 관점에서 **일관성이 깨진 상태**이며, 현실에서는 심각한 금융 사고로 이어진다. 트랜잭션은 이러한 두 UPDATE를 "전부 성공하거나 전부 실패"하는 하나의 단위로 묶어, 중간 단계가 외부에 노출되지 않도록 보장한다.

또 다른 필요성은 **동시성 제어(Concurrency Control)** 이다. 여러 사용자가 동시에 같은 데이터를 읽고 쓰려 할 때, 아무런 제약 없이 실행하면 한 사용자의 중간 작업이 다른 사용자에게 노출되거나, 한 사용자가 방금 쓴 값이 다른 사용자에 의해 덮어쓰여지는 등의 이상 현상이 발생한다. 트랜잭션은 **격리 수준(Isolation Level)** 이라는 개념을 통해 이러한 동시성 문제를 체계적으로 다룬다.

마지막 필요성은 **장애 복구(Recovery)** 이다. 데이터베이스는 운영 중 하드웨어 고장·정전·OS 충돌 등 예기치 못한 사건으로 중단될 수 있다. 이때 트랜잭션 로그(Transaction Log)를 기반으로 재시작 후 "확정된 트랜잭션은 재실행(REDO)하고, 미확정 트랜잭션은 취소(UNDO)" 하는 방식으로 시스템을 일관된 상태로 복구할 수 있다.

## 3. 원리와 구성요소

### 3.1. 트랜잭션의 상태 전이

트랜잭션은 시작부터 종료까지 다섯 가지 상태를 거치며 이동한다. 정처산기 시험에서 빈출되는 고전적 상태 모델은 다음과 같다.

```mermaid
stateDiagram-v2
    [*] --> 활동
    활동 --> 부분완료: 마지막 연산 실행
    활동 --> 실패: 오류/장애 발생
    부분완료 --> 완료: COMMIT 성공
    부분완료 --> 실패: 커밋 중 장애
    실패 --> 철회: ROLLBACK 수행
    완료 --> [*]
    철회 --> [*]
```

각 상태의 의미는 다음과 같다.

- **활동(Active) 상태**: 트랜잭션이 시작되어 연산을 정상적으로 실행하고 있는 상태이다. 대부분의 시간 동안 트랜잭션은 이 상태에 머무른다.
- **부분 완료(Partially Committed) 상태**: 트랜잭션의 마지막 연산까지 모두 실행을 마쳤으나 아직 `COMMIT` 으로 확정되지 않은 상태이다. 이 시점의 변경 사항은 아직 주 기억장치 또는 로그 버퍼에만 존재한다.
- **완료(Committed) 상태**: 트랜잭션이 성공적으로 커밋되어 변경 내용이 데이터베이스에 영구 반영된 상태이다. 이 상태에 도달한 트랜잭션은 더 이상 취소할 수 없다.
- **실패(Failed) 상태**: 트랜잭션이 더 이상 정상 진행될 수 없음이 확인된 상태이다. 제약 조건 위반·시스템 장애·교착 상태 감지 등이 원인이 될 수 있다.
- **철회(Aborted) 상태**: 실패한 트랜잭션이 `ROLLBACK` 을 통해 수행 중 변경한 내용을 모두 되돌리고 트랜잭션 시작 이전 상태로 복귀한 상태이다. 이후 같은 업무를 다시 시도하려면 새로운 트랜잭션을 시작해야 한다.

### 3.2. ACID 4대 속성

데이터베이스 트랜잭션이 반드시 만족해야 할 네 가지 성질을 머리글자를 따서 **ACID** 라고 부른다.

```mermaid
flowchart TD
    T["트랜잭션(Transaction)"] --> A["원자성(Atomicity)<br/>All or Nothing"]
    T --> C["일관성(Consistency)<br/>제약 조건 유지"]
    T --> I["격리성(Isolation)<br/>동시 실행 분리"]
    T --> D["지속성(Durability)<br/>영구 보존"]
    A --> L["로그 기반 UNDO/REDO"]
    C --> K["무결성 제약 검사"]
    I --> K2["락·MVCC"]
    D --> K3["WAL·체크포인트"]
```

- **원자성(Atomicity)**: 트랜잭션은 완전히 실행되거나 전혀 실행되지 않아야 한다. 중간 상태에서의 실패는 반드시 이전 상태로 되돌려져야 한다. "All or Nothing" 성질이라 부르며, `ROLLBACK` 과 UNDO 로그가 이를 구현한다.
- **일관성(Consistency)**: 트랜잭션이 실행되기 전과 실행이 완료된 후 데이터베이스는 항상 **일관된 상태**를 유지해야 한다. 여기서 일관성이란 무결성 제약(기본키·외래키·CHECK·NOT NULL 등)이 모두 만족되는 상태를 의미한다. 트랜잭션 중간에는 일시적으로 깨질 수 있으나, 종료 시점에는 반드시 복원되어야 한다.
- **격리성(Isolation)**: 여러 트랜잭션이 동시에 수행되더라도 **서로의 연산에 간섭하지 않아야** 한다. 이상적으로는 각 트랜잭션이 혼자서 시스템을 독점한 것처럼 동작해야 한다. 현실에서는 성능과의 절충을 위해 여러 단계의 **격리 수준**이 정의되어 있다.
- **지속성(Durability)**: 성공적으로 커밋된 트랜잭션의 결과는 이후 시스템 장애가 발생하더라도 **영구적으로 보존**되어야 한다. WAL(Write-Ahead Logging), 체크포인트, 미러링 등이 이를 보장하는 기법이다.

이 네 가지 속성은 시험에서 "원자성의 정의는?", "'영구 반영' 성질은?" 과 같은 단답 선택형 문제로 자주 출제된다. 특히 **일관성과 격리성을 혼동**하는 실수가 많으므로 주의해야 한다.

### 3.3. TCL 명령어의 역할

트랜잭션은 자동 혹은 명시적으로 시작되며, TCL 명령어에 의해 명시적으로 종료된다. 종료 방식에는 정상 확정(COMMIT)과 취소(ROLLBACK) 두 가지가 있고, 중간 저장점을 활용한 부분 롤백을 위해 SAVEPOINT 가 제공된다.

```mermaid
flowchart LR
    S["트랜잭션 시작"] --> O1["DML 1"]
    O1 --> O2["DML 2"]
    O2 --> SP["SAVEPOINT sp1"]
    SP --> O3["DML 3"]
    O3 --> D{"성공?"}
    D -->|YES| C["COMMIT"]
    D -->|일부 취소| R1["ROLLBACK TO sp1"]
    R1 --> O4["재시도"]
    O4 --> C
    D -->|전부 취소| R2["ROLLBACK"]
    C --> E["종료"]
    R2 --> E
```

## 4. 분류·종류·비교

### 4.1. TCL 명령어 요약

| 명령어 | 역할 | 문법 예시 | 비고 |
|---|---|---|---|
| `COMMIT` | 트랜잭션의 모든 변경을 **영구 반영** | `COMMIT;` | 완료 상태로 전이 |
| `ROLLBACK` | 트랜잭션의 모든 변경을 **취소** | `ROLLBACK;` | 철회 상태로 전이 |
| `SAVEPOINT` | 트랜잭션 내부에 **중간 저장점** 설정 | `SAVEPOINT sp1;` | 부분 롤백에 사용 |
| `ROLLBACK TO` | 지정한 SAVEPOINT 까지만 **부분 취소** | `ROLLBACK TO sp1;` | 저장점 이후 변경만 취소 |
| `SET TRANSACTION` | 격리 수준·읽기 모드 설정 | `SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;` | 트랜잭션 시작 직후에만 유효 |

### 4.2. 4가지 SQL 언어 카테고리 비교

| 구분 | 대표 명령어 | 주요 역할 | 자동 커밋 여부 |
|---|---|---|---|
| DDL | CREATE, ALTER, DROP, TRUNCATE | 스키마 정의 | 자동 커밋(묵시적) |
| DML | SELECT, INSERT, UPDATE, DELETE | 데이터 조작 | 수동 커밋 필요 |
| DCL | GRANT, REVOKE | 권한 제어 | DBMS 의존적 |
| **TCL** | **COMMIT, ROLLBACK, SAVEPOINT, SET TRANSACTION** | **트랜잭션 제어** | **명령 자체가 커밋** |

DDL 은 대부분의 상용 DBMS(오라클·MySQL)에서 **묵시적 커밋(Implicit Commit)** 을 수행한다. 즉, `CREATE TABLE` 을 실행하는 순간 그 이전의 DML 변경까지 모두 자동 커밋되어 버린다. 이 특성은 실무에서 DDL 과 DML 을 섞어 쓰면 의도치 않은 커밋을 유발할 수 있으므로 시험뿐 아니라 현업에서도 주의 대상이다.

### 4.3. 트랜잭션 격리 수준과 현상 매트릭스

격리 수준은 낮을수록 동시성은 높지만 이상 현상이 많이 발생하며, 높을수록 동시성은 떨어지지만 엄격한 일관성을 보장한다. ANSI/ISO SQL 표준에서 정의한 4단계와 각 수준에서 발생 가능한 현상은 다음과 같다.

| 격리 수준 | Dirty Read | Non-Repeatable Read | Phantom Read | 설명 |
|---|:---:|:---:|:---:|---|
| READ UNCOMMITTED | O | O | O | 커밋되지 않은 데이터도 읽음. 가장 낮은 수준. |
| READ COMMITTED | X | O | O | 커밋된 데이터만 읽음. 오라클·PostgreSQL 기본값. |
| REPEATABLE READ | X | X | O | 같은 행을 반복해도 같은 값. MySQL InnoDB 기본값. |
| SERIALIZABLE | X | X | X | 직렬 실행과 동등. 가장 높은 수준, 성능 비용 높음. |

`O`는 해당 현상이 **발생 가능**함을 의미한다. 정처산기 시험에서는 이 매트릭스가 **표 그대로** 또는 "SERIALIZABLE 에서 발생 가능한 현상은?" 형식으로 출제된다.

### 4.4. 이상 현상(Anomaly) 용어 정리

| 현상 | 정의 | 발생 시나리오 | 방지 수단 |
|---|---|---|---|
| 더티 리드(Dirty Read) | 아직 **커밋되지 않은** 다른 트랜잭션의 중간 결과를 읽는 현상 | T1이 값을 쓰고 ROLLBACK 하기 전에 T2가 그 값을 읽음 | READ COMMITTED 이상 |
| 비반복 읽기(Non-Repeatable Read) | 같은 행을 **두 번 읽을 때 값이 달라지는** 현상 | T1이 행을 읽고 다시 읽는 사이에 T2가 그 행을 수정·커밋 | REPEATABLE READ 이상 |
| 팬텀 리드(Phantom Read) | 같은 조건의 범위 질의를 반복할 때 **없던 행이 나타나거나 사라지는** 현상 | T1이 `WHERE age > 30` 을 두 번 실행하는 사이 T2가 새 행을 INSERT·커밋 | SERIALIZABLE |
| **갱신 분실(Lost Update)** | 두 트랜잭션이 같은 행을 읽어 각자 수정한 뒤 커밋하면, **나중 커밋이 앞의 변경을 덮어쓰는** 현상 | T1·T2가 `balance=100` 을 동시에 읽고 각각 `-50`, `-30` 을 적용. 마지막 UPDATE 만 남음 | `SELECT ... FOR UPDATE` 잠금, SERIALIZABLE, **낙관적 잠금(버전 필드)** |

비반복 읽기와 팬텀 리드는 "같은 행"과 "범위 질의"의 차이로 구분하는 것이 핵심이다. 전자는 특정 행의 값이 바뀌는 문제, 후자는 결과 집합에 행이 추가·삭제되는 문제이다.

> **Lost Update 에 대한 주의** — ANSI/ISO SQL 표준의 "격리 수준" 정의에는 Lost Update 가 포함되어 있지 **않다**. 그러나 실무와 정처산기 기출에서는 "두 사용자가 같은 레코드를 동시 수정할 때 나중 트랜잭션이 앞의 변경을 덮어쓰는 현상" 을 묻는 문항이 자주 등장한다. Lost Update 는 **SERIALIZABLE 수준에서 원칙적으로 방지** 되며, 그보다 낮은 수준에서는 **`SELECT ... FOR UPDATE`** 로 읽는 즉시 배타 락을 획득(= 비관적 잠금)하거나 **낙관적 잠금** 의 **버전 필드 불일치 검사** 로 해결한다.

## 5. 상세 설명

### 5.1. COMMIT 과 ROLLBACK

`COMMIT` 은 현재 활성 트랜잭션의 모든 변경을 영구적으로 데이터베이스에 반영하고 트랜잭션을 종료한다. 커밋 이후에는 변경 사항을 되돌릴 수 없으며, 사용한 락이 해제되고 대기 중이던 다른 트랜잭션이 진행할 수 있게 된다. `ROLLBACK` 은 반대로 트랜잭션 시작 이후의 모든 변경을 취소하고 이전 상태로 복귀한다.

```sql
-- 트랜잭션 시작
-- 아래 BEGIN TRANSACTION 은 SQL Server/일부 방언 구문이다.
--   · MySQL/MariaDB: BEGIN; 또는 START TRANSACTION;
--   · Oracle       : 명시적 시작 구문 없음. DML 실행 순간 트랜잭션이 자동 시작되며
--                   COMMIT/ROLLBACK 으로 종료한다.
--   · PostgreSQL   : BEGIN; 또는 START TRANSACTION; (둘 다 지원)
BEGIN TRANSACTION;

-- A 계좌에서 10만 원 차감
UPDATE accounts
   SET balance = balance - 100000
 WHERE account_id = 'A';

-- B 계좌에 10만 원 입금
UPDATE accounts
   SET balance = balance + 100000
 WHERE account_id = 'B';

-- 두 UPDATE 모두 성공했으므로 영구 반영
COMMIT;
-- 만약 중간에 오류가 있었다면 ROLLBACK 으로 전체 취소
```

위 예시에서 두 UPDATE 중 어느 하나라도 실패하면, 응용 프로그램은 예외를 감지해 `ROLLBACK` 을 호출함으로써 A 계좌의 차감까지도 취소할 수 있다. 이것이 원자성을 구현하는 가장 기본적인 패턴이다.

DBMS 별로 트랜잭션 시작 구문이 조금씩 다르다는 점도 시험에 등장한다. 오라클은 DML 실행 시 트랜잭션이 자동 시작되므로 별도의 `BEGIN` 이 필요 없고, MySQL 은 `START TRANSACTION` 또는 `BEGIN` 을, SQL Server 는 `BEGIN TRAN` 을 사용한다. ANSI 표준은 트랜잭션이 "묵시적 시작(Implicit Begin)" 모델을 따르나, 많은 클라이언트에서 가독성을 위해 명시적 `BEGIN` 을 권장한다.

### 5.2. SAVEPOINT 와 부분 롤백

SAVEPOINT 는 하나의 트랜잭션 내부에 **이름 붙은 중간 지점**을 설정한다. 이후 오류가 발생했을 때 `ROLLBACK TO <name>` 을 사용하면 해당 저장점 이후의 변경만 취소할 수 있다. 이는 "큰 트랜잭션 전체를 버리지 않고, 실패한 하위 작업만 재시도" 하고 싶을 때 유용하다.

```sql
BEGIN TRANSACTION;

INSERT INTO orders(order_id, customer_id, total)
VALUES (1001, 'C001', 50000);

SAVEPOINT sp_order_created;

INSERT INTO order_items(order_id, item_id, qty)
VALUES (1001, 'X', 2);

INSERT INTO order_items(order_id, item_id, qty)
VALUES (1001, 'Y', 1);

-- 두 번째 아이템에 재고 부족 오류가 발생했다고 가정
ROLLBACK TO sp_order_created;
-- 여기까지 order_items 의 두 INSERT 만 취소됨
-- orders 테이블의 주문 헤더는 살아 있음

-- 아이템을 교체해 다시 삽입
INSERT INTO order_items(order_id, item_id, qty)
VALUES (1001, 'Z', 3);

COMMIT;
```

주의할 점은 `ROLLBACK TO sp_order_created` 가 트랜잭션을 종료하지 않는다는 사실이다. 저장점까지의 변경은 여전히 트랜잭션의 일부이며, 최종적으로 `COMMIT` 또는 `ROLLBACK` 을 호출해야 트랜잭션이 종료된다. 또한 일부 DBMS 는 특정 저장점 이후 같은 이름의 SAVEPOINT 를 재정의하면 기존 저장점을 덮어쓰는 방식으로 동작한다.

### 5.3. SET TRANSACTION

`SET TRANSACTION` 은 현재 트랜잭션의 속성을 설정하는 명령으로, 일반적으로 트랜잭션 시작 직후에 사용한다. 가장 자주 쓰이는 속성은 **격리 수준**과 **접근 모드(읽기 전용 vs 읽기·쓰기)** 이다.

```sql
-- 이번 트랜잭션은 SERIALIZABLE 수준으로 실행
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;

-- 읽기 전용 트랜잭션
SET TRANSACTION READ ONLY;

-- ANSI/오라클 복합 구문
SET TRANSACTION ISOLATION LEVEL READ COMMITTED READ WRITE;
```

읽기 전용 트랜잭션은 데이터를 변경하지 않겠다는 선언으로, DBMS 가 이를 활용해 **일관된 스냅샷**을 더 효율적으로 제공하거나 락 획득 비용을 줄이는 최적화를 수행할 수 있다. 보고서 생성처럼 장시간 SELECT 만 수행하는 업무에 적합하다.

### 5.4. 격리 수준과 이상 현상 시나리오

격리 수준이 왜 필요한지는 실제 두 트랜잭션의 시간 흐름을 그려 보면 분명해진다. 다음 시퀀스는 READ UNCOMMITTED 에서 발생 가능한 **더티 리드** 시나리오이다.

```mermaid
sequenceDiagram
    participant T1 as 트랜잭션 T1
    participant DB as Database
    participant T2 as 트랜잭션 T2
    T1->>DB: UPDATE balance = 200 WHERE id = 1
    Note over DB: 아직 커밋 안 됨
    T2->>DB: SELECT balance WHERE id = 1
    DB-->>T2: 200 (더티 값)
    T1->>DB: ROLLBACK
    Note over DB: balance 원복
    Note over T2: T2 는 존재하지 않는 200을 이미 읽어버림
```

T2가 본 200은 실제로는 존재한 적이 없는 값이다. T1 이 롤백했기 때문이다. 이런 현상을 차단하려면 READ COMMITTED 이상의 격리 수준을 사용해 "커밋된 데이터만 읽기" 정책을 적용해야 한다.

다음은 READ COMMITTED 에서도 발생하는 **비반복 읽기** 시나리오이다.

```mermaid
sequenceDiagram
    participant T1 as 트랜잭션 T1
    participant DB as Database
    participant T2 as 트랜잭션 T2
    T1->>DB: SELECT balance WHERE id = 1
    DB-->>T1: 100
    T2->>DB: UPDATE balance = 300 WHERE id = 1
    T2->>DB: COMMIT
    T1->>DB: SELECT balance WHERE id = 1
    DB-->>T1: 300
    Note over T1: 같은 트랜잭션 안에서 100 → 300 으로 바뀜
```

T1이 동일한 행을 두 번 읽었는데 값이 달라졌다. 보고서 집계처럼 "트랜잭션 동안 값의 일관성이 유지되어야 하는" 상황에서는 REPEATABLE READ 이상이 필요하다.

마지막으로 **팬텀 리드** 는 REPEATABLE READ 에서도 일어날 수 있는 현상이다.

```mermaid
sequenceDiagram
    participant T1 as 트랜잭션 T1
    participant DB as Database
    participant T2 as 트랜잭션 T2
    T1->>DB: SELECT COUNT(*) WHERE age > 30
    DB-->>T1: 5
    T2->>DB: INSERT (..., age=35)
    T2->>DB: COMMIT
    T1->>DB: SELECT COUNT(*) WHERE age > 30
    DB-->>T1: 6
    Note over T1: 없던 "유령 행" 이 나타남
```

이런 범위 질의의 불일치를 완벽히 차단하려면 SERIALIZABLE 을 선택하거나, 범위 락(Range Lock)·MVCC 기반 스냅샷 격리(Snapshot Isolation) 같은 확장 기법을 사용해야 한다. 단, SERIALIZABLE 은 동시성이 가장 낮고 성능 비용도 가장 크기 때문에, 일반적인 OLTP 시스템에서는 READ COMMITTED 나 REPEATABLE READ 를 기본값으로 두고 필요할 때만 상향 조정한다.

### 5.5. 락(Locking)과 2단계 잠금

DBMS 는 격리성을 구현하기 위해 자원에 **잠금(Lock)** 을 건다. 기본 잠금 유형은 두 가지이다.

- **공유 락(Shared Lock, S-Lock)**: 다른 트랜잭션이 **같이 읽을 수 있게** 허용하는 락. 읽기 작업(SELECT)에 사용된다. 같은 자원에 여러 개의 S-Lock 이 공존할 수 있다.
- **배타 락(Exclusive Lock, X-Lock)**: 다른 어떤 트랜잭션도 **읽거나 쓸 수 없게** 하는 락. 쓰기 작업(UPDATE·DELETE·INSERT)에 사용된다. 같은 자원에 하나의 X-Lock 만 걸릴 수 있다.

락 호환성은 다음 표로 요약된다. O는 호환(동시 획득 가능), X는 충돌(대기)을 의미한다.

| 기존 / 요청 | S(공유) | X(배타) |
|---|:---:|:---:|
| S(공유) | O | X |
| X(배타) | X | X |

**2단계 잠금 규약(Two-Phase Locking, 2PL)** 은 트랜잭션의 락 획득을 두 단계로 나누어 직렬 가능성(Serializability)을 보장하는 고전적 프로토콜이다.

1. **확장(Growing) 단계**: 트랜잭션이 필요한 락을 계속 획득할 수 있으나, 한 번이라도 해제해서는 안 된다.
2. **축소(Shrinking) 단계**: 한 번이라도 락을 해제하면 이후에는 새 락을 획득할 수 없다.

실무에서는 트랜잭션이 끝날 때까지 락을 잡고 있다가 COMMIT/ROLLBACK 시점에 한꺼번에 해제하는 **엄격한 2PL(Strict 2PL)** 이 주로 사용된다. 이는 복구 용이성까지 확보해준다.

#### 5.5.1. 낙관적 잠금 vs 비관적 잠금

위의 락·2PL 은 모두 **데이터를 읽는 순간 즉시 락을 획득** 하는 방식으로 충돌을 차단한다. 이런 접근을 **비관적 잠금(Pessimistic Locking)** 이라 부르며, "충돌이 자주 일어날 것이라 가정" 하는 전제 위에 서 있다. 반대 접근이 **낙관적 잠금(Optimistic Locking)** 이다.

| 구분 | 낙관적 잠금 (Optimistic) | 비관적 잠금 (Pessimistic) |
|---|---|---|
| 전제 | 충돌이 드물게 발생한다 | 충돌이 자주 발생한다 |
| 읽기 시 락 | **없음** | `SELECT ... FOR UPDATE` 등으로 **배타 락 획득** |
| 검사 시점 | **커밋 직전** — 버전 필드·타임스탬프가 초기 값과 같은지 확인 | 락 획득 시점부터 이미 독점 |
| 충돌 처리 | 버전 불일치 → **롤백 후 재시도** | 대기·타임아웃·교착 회피 |
| 장점 | 대기 없음 → 처리량 높음 | 충돌 확실히 차단, 일관성 강 |
| 단점 | 충돌이 잦으면 재시도 비용 폭증 | 대기·교착 발생, 처리량 저하 |
| 전형 사례 | 웹·모바일 폼(같은 레코드 수정 충돌이 드물다) | 은행 계좌이체, 재고 차감(정밀한 일관성 필수) |

**낙관적 잠금 구현 패턴** — 테이블에 `version` 컬럼을 두고, `UPDATE ... SET col = ?, version = version + 1 WHERE id = ? AND version = ?` 로 갱신. 조건에 맞는 행이 0 건이면 "다른 트랜잭션이 먼저 커밋했다" 는 뜻이므로 재시도한다. JPA/Hibernate 의 `@Version` 애너테이션이 같은 원리다.

**MVCC 와의 관계** — 낙관적 잠금과 혼동하기 쉬운 개념이 **MVCC(Multi-Version Concurrency Control)** 이다. MVCC 는 "읽기와 쓰기가 서로를 막지 않도록" DBMS 가 각 트랜잭션에 **일관된 스냅샷**을 제공하는 동시성 제어 기법이다. **Oracle 과 PostgreSQL 의 기본 격리 수준(Read Committed)** 은 MVCC 위에 구축되며, 읽기 트랜잭션은 **락을 획득하지 않고** 스냅샷을 본다. MySQL InnoDB 의 REPEATABLE READ 역시 MVCC 기반이다. 낙관적 잠금은 **응용 수준의 설계 패턴**, MVCC 는 **DBMS 내부의 동시성 구현 메커니즘** 이라는 점에서 층위가 다르다.

### 5.6. 교착 상태(Deadlock)

여러 트랜잭션이 서로가 가진 락을 기다리며 무한정 멈춰 있는 상태를 **교착 상태(Deadlock)** 라고 한다. 가장 단순한 교착 상태는 다음 시나리오이다.

- T1 은 자원 A 에 락을 걸고 B 에 락을 요청한다.
- T2 는 자원 B 에 락을 걸고 A 에 락을 요청한다.
- 둘 다 상대가 락을 놓아주기를 기다리지만 영원히 오지 않는다.

교착 상태를 해결하는 접근에는 네 가지가 있다.

1. **예방(Prevention)**: 트랜잭션이 미리 필요한 자원을 한꺼번에 요청하거나 자원 요청 순서를 강제한다.
2. **회피(Avoidance)**: Wait-Die · Wound-Wait 등 타임스탬프 기반 알고리즘으로 교착이 생길 수 있는 대기를 거부한다.
3. **탐지(Detection)**: 대기 그래프(Wait-For Graph)를 주기적으로 검사해 순환을 감지한다. 대부분의 상용 DBMS 가 채택한 방식이다.
4. **회복(Recovery)**: 교착이 감지되면 **희생자(Victim)** 트랜잭션 하나를 선택해 강제로 `ROLLBACK` 한다. 피해를 최소화하기 위해 진행 시간이 짧거나 남은 작업이 적은 트랜잭션을 우선 선택한다.

응용 개발 관점에서는 "같은 자원을 항상 같은 순서로 접근", "트랜잭션을 짧게 유지", "재시도 루프(Retry Loop) 작성" 등이 교착 상태를 줄이는 실전 기법이다.

### 5.7. 분산 트랜잭션과 2단계 커밋(2PC)

한 트랜잭션이 **여러 DBMS 또는 여러 리소스 매니저(RM)** 에 걸쳐 동작하는 경우(예: 결제는 DB A, 재고는 DB B, 알림은 메시지 큐) 단일 DBMS 의 COMMIT 만으로는 원자성(All-or-Nothing)을 보장할 수 없다. 이때 사용되는 고전적 프로토콜이 **2단계 커밋(Two-Phase Commit, 2PC)** 이다.

```mermaid
sequenceDiagram
    participant C as 조정자<br/>(Coordinator)
    participant P1 as 참여자 1<br/>(RM-1)
    participant P2 as 참여자 2<br/>(RM-2)

    Note over C,P2: Phase 1 — Prepare
    C->>P1: prepare
    C->>P2: prepare
    P1-->>C: vote-commit (ready)
    P2-->>C: vote-commit (ready)

    Note over C,P2: Phase 2 — Commit
    C->>P1: commit
    C->>P2: commit
    P1-->>C: ack
    P2-->>C: ack
```

**Phase 1 (Prepare / Voting)**
조정자가 모든 참여자에게 `prepare` 요청을 보낸다. 각 참여자는 로컬 변경을 **영속 로그** 에 기록하고, 완료하면 `vote-commit`, 실패하면 `vote-abort` 를 반환한다. 이 시점 참여자는 "언제든 커밋 또는 롤백 가능" 한 **prepared 상태** 로 대기한다.

**Phase 2 (Commit / Abort)**
모든 참여자가 `vote-commit` 을 보냈다면 조정자는 전역 커밋을 결정하고 모두에게 `commit` 을 전파한다. 한 명이라도 `vote-abort` 였다면 `abort` 를 전파한다. 참여자는 지시에 따라 커밋/롤백 후 `ack` 를 보낸다.

**인-다우트(In-doubt) 상태**
Phase 1 이후 Phase 2 메시지가 도달하기 전에 조정자가 장애로 멈추면, 참여자는 **어떻게 마무리해야 할지 모르는 상태** 로 남아 락을 계속 잡고 있게 된다. 이를 인-다우트 트랜잭션이라 하며, 조정자 재시작 후 로그를 읽어 수동 복구하거나 DBA 가 강제 해제한다.

**대안: SAGA 패턴**
마이크로서비스 환경에서는 2PC 의 "모든 참여자가 상호 대기" 특성이 확장성과 가용성을 떨어뜨리므로, **SAGA** 처럼 각 단계를 개별 로컬 트랜잭션으로 쪼개고 실패 시 **보상 트랜잭션(Compensating Transaction)** 으로 되돌리는 방식이 널리 쓰인다. 2PC 는 강한 일관성, SAGA 는 eventual consistency 를 추구한다는 점에서 트레이드오프가 명확하다.

### 5.8. 자동 커밋 vs 수동 커밋

DBMS 클라이언트의 **자동 커밋(Auto Commit)** 모드는 각 SQL 문을 실행할 때마다 즉시 커밋하는 설정이다. 대화형 SQL 클라이언트의 기본값은 대체로 자동 커밋 ON 이어서, 사용자가 `INSERT` 하나를 치면 곧바로 영구 반영된다. 반면 **수동 커밋(Manual Commit)** 모드에서는 명시적인 `COMMIT` 혹은 `ROLLBACK` 이 있어야만 트랜잭션이 종료된다.

```sql
-- 자동 커밋 해제 (MySQL)
SET autocommit = 0;

START TRANSACTION;
UPDATE stock SET qty = qty - 1 WHERE id = 100;
UPDATE stock SET qty = qty - 1 WHERE id = 101;
COMMIT;
```

자동 커밋은 단순 조회나 독립 INSERT 에 편리하지만, **여러 문장이 하나의 업무 단위로 묶여야 하는 경우에는 반드시 수동 커밋** 으로 전환해야 원자성을 보장할 수 있다. 오라클은 기본이 수동 커밋(명시적 COMMIT 요구)이고, MySQL · SQL Server 는 기본이 자동 커밋이라는 차이도 시험에 등장할 수 있다.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

이 세세항목은 정처산기 필기 60문항 중 데이터베이스 활용 20문항에서 **1~2문항**이 출제되는 빈출 주제이다. 출제 패턴은 대략 네 가지로 수렴한다.

첫째, **ACID 정의 매칭 문제** 이다. "트랜잭션이 성공적으로 수행되면 영구 반영되고, 시스템 장애가 발생해도 데이터가 손실되지 않는 성질은?" 같은 질문에 **지속성(Durability)** 을 고르게 하는 유형이다. 원자성·일관성·격리성·지속성 네 가지 정의를 한국어와 영어 모두 암기해야 한다.

둘째, **격리 수준 매트릭스 문제** 이다. "REPEATABLE READ 격리 수준에서 발생 가능한 이상 현상은?" 같이 매트릭스에서 O 가 남아 있는 행·열을 찾게 한다. 정답은 **팬텀 리드** 이다. 반대로 "SERIALIZABLE 에서 발생 가능한 현상"은 없음을 선택해야 한다.

셋째, **TCL 명령어 식별 문제** 이다. 보기로 `COMMIT`, `ROLLBACK`, `SAVEPOINT`, `GRANT`, `CREATE` 등을 섞어 놓고 "TCL 에 속하는 명령은?" 을 묻는 유형이다. `GRANT`·`REVOKE` 는 DCL, `CREATE`·`ALTER`·`DROP` 은 DDL 이므로 제외해야 한다.

넷째, **트랜잭션 상태 또는 이상 현상 정의 문제** 이다. "아직 커밋되지 않은 다른 트랜잭션의 변경 내용을 읽는 현상은?" → **더티 리드**, "같은 행을 두 번 읽었는데 값이 바뀐 현상은?" → **비반복 읽기**, "범위 질의의 결과 행 수가 달라지는 현상은?" → **팬텀 리드** 식이다.

시험 팁으로는 다음 두 가지가 유용하다. 첫째, **격리 수준 매트릭스는 반드시 표째로 암기**해두고, 시험지 여백에 즉시 그리며 답을 찾는다. 둘째, **"일관성(C)"은 제약 조건 유지**, **"격리성(I)"은 동시 실행 분리**라는 1 대 1 대응을 외워 두면 혼동을 막을 수 있다.

### 6.2. 실무 활용

현업에서 TCL 은 백엔드 애플리케이션의 서비스 계층에서 가장 자주 등장한다. 예를 들어 스프링(Spring) 프레임워크의 `@Transactional` 애너테이션은 내부적으로 트랜잭션의 시작·커밋·롤백을 관리하며, 예외가 발생하면 자동으로 `ROLLBACK` 을 호출한다. ORM(JPA·Hibernate) 도 같은 방식으로 동작한다.

격리 수준 설정은 특히 **동시성이 높은 금융·전자상거래** 서비스에서 중요하다. 재고 차감·포인트 차감·계좌 이체 같은 업무는 비반복 읽기가 허용되지 않으므로 REPEATABLE READ 이상이 필요하고, 특정 집계 보고서는 READ COMMITTED 로도 충분히 안전하다. 무조건 높은 수준을 쓰면 성능이 나빠지고, 너무 낮게 두면 정합성이 깨지기 때문에 업무별로 적절한 수준을 선택하는 감각이 실무에서 요구된다.

분산 시스템 시대에 들어서는 단일 DBMS 안의 로컬 트랜잭션뿐 아니라, **분산 트랜잭션(2PC, Two-Phase Commit)** 과 **SAGA 패턴**, **이벤트 소싱** 같은 확장 개념이 등장한다. 이들은 정처산기 범위를 넘어서지만, 핵심 개념인 ACID 와 격리 수준은 모든 확장의 출발점이라는 사실을 인지해두면 이후 산업기사 이상의 자격·실무 학습에 큰 도움이 된다.

## 7. 자주 틀리는 점 · 암기 포인트

- **일관성(Consistency) vs 격리성(Isolation) 구분**: 일관성은 "제약 조건이 유지된다"는 정적인 성질, 격리성은 "동시 실행이 서로 간섭하지 않는다"는 동적인 성질이다. 시험에서 두 정의를 뒤바꾼 오답 선택지가 자주 나온다.
- **더티 리드·비반복 읽기·팬텀 리드 구분**: 더티 리드는 "아직 커밋되지 않은" 값, 비반복 읽기는 "같은 행의 값이 바뀜", 팬텀 리드는 "범위 질의의 행 수가 바뀜"으로 기억한다. 단답 3종 세트.
- **격리 수준 기본값**: 오라클 · PostgreSQL 은 READ COMMITTED, MySQL InnoDB 는 REPEATABLE READ 가 기본값이라는 사실도 종종 출제된다.
- **DDL 의 묵시적 커밋**: `CREATE TABLE` 같은 DDL 은 많은 DBMS 에서 자동 커밋되어 이전의 DML 변경까지 확정해버린다. 이 때문에 DDL 을 트랜잭션 중간에 실행하면 의도치 않은 커밋이 발생한다.
- **ROLLBACK TO 와 ROLLBACK 의 차이**: `ROLLBACK` 은 트랜잭션 전체를 종료하지만, `ROLLBACK TO <savepoint>` 는 저장점까지만 되돌리고 트랜잭션은 여전히 활성 상태이다.
- **암기용 두문자어**: ACID 는 그대로 "에이시드(산성)"로 기억하고, 격리 수준 4단계는 머리글자로 **RU·RC·RR·S** (Read Uncommitted → Read Committed → Repeatable Read → Serializable) 순서로 외운다. 매트릭스의 O 개수는 위에서부터 3·2·1·0 으로 감소한다.
- **공유 락(S) vs 배타 락(X)** 호환 표: S-S 만 공존, 나머지는 모두 충돌. "읽기는 같이, 쓰기는 혼자."
- **교착 상태 해결의 주력**: 상용 DBMS 의 주력 기법은 탐지 후 희생자 롤백이다. "예방을 한다"를 정답으로 착각하지 않도록 한다.
- **갱신 분실(Lost Update)** 는 ANSI 격리 수준 정의에 **없지만** 실무·기출에 등장한다. 방지 수단: `SELECT ... FOR UPDATE`(비관적) / 버전 필드(낙관적) / SERIALIZABLE.
- **낙관적 vs 비관적 잠금**: 낙관적 = **읽을 때 락 없음 + 커밋 시 버전 검사**, 비관적 = **읽는 순간 배타 락**. 웹 앱 = 낙관적, 은행 계좌이체 = 비관적.
- **MVCC**: 읽기에 락을 걸지 않는 DBMS 내부 동시성 메커니즘. **Oracle·PostgreSQL 기본 = Read Committed + MVCC Snapshot**, MySQL InnoDB REPEATABLE READ 도 MVCC 기반.
- **2PC 의 두 단계**: Phase 1 = **Prepare(Voting)**, Phase 2 = **Commit/Abort**. 조정자 장애 시 참여자는 **인-다우트(In-doubt)** 상태로 남는다.
- **2PC vs SAGA**: 2PC 는 강한 일관성·확장성 낮음, SAGA 는 로컬 트랜잭션 + 보상 트랜잭션으로 **eventual consistency** 지향.

## 8. 연습 문제

### 문제 1 (4지선다)

트랜잭션의 ACID 4대 속성 중 "성공적으로 완료된 트랜잭션의 결과는 시스템 장애가 발생해도 영구적으로 반영되어야 한다" 는 성질을 무엇이라 하는가?

① 원자성(Atomicity)  
② 일관성(Consistency)  
③ 격리성(Isolation)  
④ 지속성(Durability)

**[정답]** ④  
**해설:** 시스템 장애가 있어도 커밋된 내용이 손실되지 않아야 한다는 성질은 지속성(Durability)이다. WAL(Write-Ahead Logging)과 체크포인트 등이 이를 구현한다. 원자성은 "전부 반영 또는 전부 취소", 일관성은 "제약 조건 유지", 격리성은 "동시 실행 간섭 방지" 성질이다.

### 문제 2 (4지선다)

다음 중 TCL(Transaction Control Language)에 속하는 명령어만으로 짝지어진 것은?

① CREATE, ALTER, DROP  
② SELECT, INSERT, UPDATE  
③ COMMIT, ROLLBACK, SAVEPOINT  
④ GRANT, REVOKE, DENY

**[정답]** ③  
**해설:** `COMMIT`·`ROLLBACK`·`SAVEPOINT`(그리고 `SET TRANSACTION`)는 모두 TCL 에 속한다. ①은 DDL, ②는 DML, ④는 DCL 명령이다. 일부 교재에서는 TCL 을 DCL 의 하위로 묶기도 하지만, 정처산기 출제기준은 두 항목을 별도로 다룬다.

### 문제 3 (4지선다)

트랜잭션 격리 수준에 대한 설명으로 옳지 않은 것은?

① READ UNCOMMITTED 에서는 더티 리드(Dirty Read)가 발생할 수 있다.  
② READ COMMITTED 에서는 비반복 읽기(Non-Repeatable Read)가 발생할 수 있다.  
③ REPEATABLE READ 에서는 팬텀 리드(Phantom Read)가 발생하지 않는다.  
④ SERIALIZABLE 은 가장 엄격한 격리 수준이며 세 가지 이상 현상이 모두 차단된다.

**[정답]** ③  
**해설:** REPEATABLE READ 는 같은 행을 반복 읽을 때의 값 변화(비반복 읽기)는 막아주지만, 범위 질의에서 새 행이 삽입되어 나타나는 **팬텀 리드는 여전히 발생 가능**하다. 팬텀 리드까지 완벽히 막는 수준은 SERIALIZABLE 이다. ①·②·④는 모두 옳은 설명이다.

### 문제 4 (4지선다)

다음 중 트랜잭션의 상태 전이로 옳지 않은 것은?

① 활동 → 부분 완료: 마지막 연산까지 정상 실행  
② 부분 완료 → 완료: COMMIT 이 성공적으로 반영  
③ 실패 → 철회: ROLLBACK 수행으로 이전 상태 복귀  
④ 완료 → 활동: COMMIT 된 트랜잭션을 다시 실행 중 상태로 되돌림

**[정답]** ④  
**해설:** 완료(Committed) 상태에 도달한 트랜잭션은 영구 반영된 것이므로 다시 활동 상태로 되돌릴 수 없다. 같은 업무를 다시 수행하려면 새로운 트랜잭션을 시작해야 한다. 나머지 상태 전이는 모두 표준 트랜잭션 상태 모델에서 정의된 전이이다.

### 문제 5 (약술형)

다음 두 트랜잭션이 READ COMMITTED 격리 수준에서 아래 순서로 실행될 때 T1 이 두 번 수행한 SELECT 의 결과가 어떻게 달라질 수 있는지 설명하고, 이 현상의 이름과 이를 방지하기 위한 최소 격리 수준을 쓰시오.

```text
T1: SELECT balance FROM account WHERE id = 1;  -- (1)
T2: UPDATE account SET balance = 999 WHERE id = 1;
T2: COMMIT;
T1: SELECT balance FROM account WHERE id = 1;  -- (2)
```

**문항:** 위 시나리오에서 (1)과 (2)의 결과 값이 서로 다를 수 있는가? 현상의 이름과 방지 수단을 제시하라.

**[정답]**
READ COMMITTED 는 "다른 트랜잭션이 커밋한 데이터만 읽는다"는 규칙만 보장하며, 같은 트랜잭션 안에서 같은 행을 두 번 읽을 때 동일한 값을 보장하지는 않는다. 따라서 (1)과 (2) 사이에 T2 가 커밋되면 (1)에서는 이전 값, (2)에서는 999 로 **값이 달라질 수 있다**. 이 현상을 **비반복 읽기(Non-Repeatable Read)** 라고 부른다. 이를 막으려면 최소 **REPEATABLE READ** 격리 수준 이상을 사용해야 한다. 다만 범위 질의에서 새 행이 나타나는 **팬텀 리드**까지 완전히 차단하려면 SERIALIZABLE 수준이 필요하다는 점도 함께 기억해야 한다.

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 §9 부록은 PostgreSQL 공식 매뉴얼·GeeksforGeeks DBMS·TTA 정보통신용어사전 등 외부 권위자료를 §1~§8 본문과 교차검증·확장한 L3 심화 단원이다. 정처산기 필기 출제 범위를 넘어서는 깊이(MVCC·SSI·XA/2PC·Write Skew 등)를 다루되, 모든 확장 개념은 §1~§8에서 정립한 ACID·격리수준·락 어휘 위에서 전개한다. 각 인용은 괄호 출처와 원문 병기(footnote 또는 blockquote)를 통해 근거를 명시한다.

### 9.1 PostgreSQL Transactions 공식 매뉴얼 핵심 발췌

PostgreSQL 공식 튜토리얼 Chapter 3.4 "Transactions" 는 트랜잭션을 "여러 단계를 하나의 all-or-nothing 연산으로 묶는 단위" 로 정의한다. 이 섹션은 은행 계좌 이체 예시와 `BEGIN`/`COMMIT`/`ROLLBACK`/`SAVEPOINT` 의미를 표준 용어로 압축해 놓은 가장 권위 있는 1차 자료이므로 네 블록으로 나누어 발췌·번역한다.

> **PostgreSQL 18 Documentation — Chapter 3.4 Transactions** (원문 발췌·번역)
>
> 트랜잭션(Transaction)은 모든 데이터베이스 시스템의 근본적 개념이다. 트랜잭션의 핵심은 여러 단계를 하나의 **all-or-nothing(전부 아니면 전혀)** 연산으로 묶는 것이다. 단계 사이의 중간 상태는 다른 동시 트랜잭션에 보이지 않으며, 트랜잭션 완료를 막는 장애가 발생하면 그 어떤 단계도 데이터베이스에 반영되지 않는다.
>
> *원문: "Transactions are a fundamental concept of all database systems. The essential point of a transaction is that it bundles multiple steps into a single, all-or-nothing operation. The intermediate states between the steps are not visible to other concurrent transactions, and if some failure occurs that prevents the transaction from completing, then none of the steps affect the database at all."*

이 문장은 본문 §1·§3.2 의 **원자성(Atomicity)** 과 **격리성(Isolation)** 정의를 동시에 관통한다. "중간 상태가 다른 동시 트랜잭션에 보이지 않는다" 는 격리성의 정확한 작업 정의이며, "장애 시 어떤 단계도 반영되지 않는다" 는 원자성의 작업 정의이다. 시험에서 "트랜잭션의 정의" 를 묻는 단답형이 나올 때 이 두 문장을 그대로 사용해도 무방하다.

> **PostgreSQL 18 Documentation — Chapter 3.4 Transactions (커밋·롤백 표준 구문)**
>
> PostgreSQL 에서 트랜잭션은 SQL 명령을 `BEGIN` 과 `COMMIT` 명령으로 감싸는 방식으로 설정한다. 트랜잭션 도중에 커밋하지 않기로 결정했다면(예: Alice 의 잔액이 음수가 된 것을 발견했다면), `COMMIT` 대신 `ROLLBACK` 명령을 내릴 수 있고, 지금까지의 모든 갱신이 취소된다. PostgreSQL 은 실제로 모든 SQL 문을 **트랜잭션 내부에서 실행** 한다. `BEGIN` 명령을 내리지 않으면 각 개별 문장 주위에 묵시적 `BEGIN` 과 (성공 시) `COMMIT` 이 감싸진다. `BEGIN` 과 `COMMIT` 으로 감싼 여러 문장의 그룹을 **트랜잭션 블록(transaction block)** 이라고 부른다.
>
> *원문: "In PostgreSQL, a transaction is set up by surrounding the SQL commands of the transaction with BEGIN and COMMIT commands. … PostgreSQL actually treats every SQL statement as being executed within a transaction. If you do not issue a BEGIN command, then each individual statement has an implicit BEGIN and (if successful) COMMIT wrapped around it. A group of statements surrounded by BEGIN and COMMIT is sometimes called a transaction block."*

본문 §5.1 에서 다룬 자동 커밋·수동 커밋의 차이를 공식 문서 관점에서 재확인할 수 있다. PostgreSQL 에서 "자동 커밋" 이란 사실상 "한 문장짜리 트랜잭션" 의 동의어이며, `BEGIN` 을 명시하는 순간 그 시점부터 `COMMIT` 까지가 하나의 트랜잭션으로 묶인다.

> **PostgreSQL 18 Documentation — Chapter 3.4 Savepoints (부분 롤백 의미론)**
>
> `SAVEPOINT` 로 저장점을 정의한 뒤 필요 시 `ROLLBACK TO` 로 해당 저장점까지 되돌릴 수 있다. 저장점 정의 후 되돌릴 때까지의 모든 데이터베이스 변경은 폐기되지만, 저장점 이전의 변경은 유지된다. 저장점으로 롤백한 후에도 저장점은 계속 정의된 상태로 남아 있으므로 여러 번 되돌릴 수 있다. 반대로 특정 저장점을 다시 사용하지 않을 것이 확실하다면 **릴리스(release)** 해서 리소스를 회수할 수 있다. **저장점을 릴리스하거나 롤백하면 그 이후에 정의된 모든 저장점이 자동으로 릴리스된다** 는 점을 유념해야 한다.
>
> *원문: "After defining a savepoint with SAVEPOINT, you can if needed roll back to the savepoint with ROLLBACK TO. All the transaction's database changes between defining the savepoint and rolling back to it are discarded, but changes earlier than the savepoint are kept. After rolling back to a savepoint, it continues to be defined, so you can roll back to it several times. Conversely, if you are sure you won't need to roll back to a particular savepoint again, it can be released, so the system can free some resources. Keep in mind that either releasing or rolling back to a savepoint will automatically release all savepoints that were defined after it."*

본문 §5.2 에서 다룬 SAVEPOINT 의미론이 공식 문서에서 어떻게 정의되는지 확인할 수 있다. 특히 "릴리스나 롤백이 이후 저장점을 자동 릴리스한다" 는 규칙은 정처산기 직접 출제 포인트는 아니지만, 실무에서 중첩 저장점을 쓸 때 빈번히 혼동되는 부분이다.

> **PostgreSQL 18 Documentation — Chapter 41.8 PL/pgSQL Transaction Management** (원문 발췌·번역)
>
> PL/pgSQL 은 함수(function)·트리거·익명 블록(DO) 내부에서 PostgreSQL 의 모든 SQL 을 절차적으로 묶는 SQL 절차 언어(Procedural Language)이다. 트랜잭션 관리(Transaction Management)는 저장 프로시저(Procedure)와 최상위 DO 블록 안에서만 허용되며, 함수(function) 안에서는 허용되지 않는다. 저장 프로시저 내부의 `COMMIT`·`ROLLBACK` 명령은 현재 트랜잭션을 확정·취소하고 새 트랜잭션을 즉시 시작한다. 따라서 트랜잭션 경계는 PL/pgSQL 블록의 중간에 위치할 수 있다.
>
> *참고: "PL/pgSQL — SQL Procedural Language ... Transaction Management" (Ch 41.8)*

PostgreSQL 11 부터 PL/pgSQL 저장 프로시저에서 `COMMIT`/`ROLLBACK` 을 직접 호출할 수 있게 되었다는 점이 중요하다. 본문 §4.1 의 `SET TRANSACTION` 이 트랜잭션 시작 직후에만 유효하다는 규칙과 마찬가지로, 저장 프로시저 내부의 COMMIT 은 기존 트랜잭션을 종료하고 **즉시 새 트랜잭션** 을 시작한다는 점을 반드시 기억해야 한다. 배치 처리(예: 100만 행 UPDATE 를 10만 행씩 쪼개 커밋)에서 유용하게 활용된다.

### 9.2 ANSI·ISO SQL 표준과 트랜잭션 격리수준 진화

ANSI/ISO SQL 표준은 1986년 첫 버전 이래 거의 모든 주요 개정에서 트랜잭션·격리 수준 정의를 보완해 왔다. 트랜잭션 제어어(TCL)의 문법 자체는 SQL-86 부터 `COMMIT`/`ROLLBACK` 이 존재했지만, **격리 수준(Isolation Level) 개념은 SQL-92 에서 최초로 표준화** 되었다. 이하에서는 표준의 진화와 주요 격리수준 논쟁을 정리한다.

**SQL-86 → SQL-89**: 트랜잭션 `COMMIT`/`ROLLBACK` 기본 구문을 표준화했으나, 격리 수준은 벤더에 맡겨두었다. 이 시기 각 DBMS 는 자체 락 정책을 가지고 있었고, 이식성 문제가 심각했다.

**SQL-92 (ISO/IEC 9075:1992)**: 네 가지 표준 격리 수준(READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ, SERIALIZABLE)과 세 가지 현상(Dirty Read, Non-Repeatable Read, Phantom Read)을 정의했다. 본문 §4.3 의 격리 매트릭스가 바로 이 표준에서 유래한다. `SET TRANSACTION ISOLATION LEVEL` 구문도 이때 표준화되었다.

**SQL:1999 (ISO/IEC 9075:1999)**: SAVEPOINT 와 `ROLLBACK TO SAVEPOINT` 가 표준에 공식 편입되었다. 이전까지 SAVEPOINT 는 오라클 확장에 가까웠으나, 이 버전부터 표준 문법이 되었다. 재귀 CTE(Recursive Common Table Expressions)·트리거·객체 지향 확장도 이 버전의 주요 추가 사항이다.

**SQL:2003**: 윈도우 함수(`OVER ... PARTITION BY ... ORDER BY`)와 `MERGE` 문(UPSERT)이 표준화되었다. `MERGE` 는 트랜잭션 경계 안에서 INSERT/UPDATE/DELETE 를 하나의 논리 연산으로 묶는다는 점에서 TCL 과 밀접하다.

**SQL:2008 / SQL:2011**: `WITHIN GROUP` 집계, 시간 데이터 타입(TEMPORAL), `TRUNCATE TABLE` 표준화 등. 트랜잭션 관련해서는 `SET TRANSACTION READ ONLY` 의 세부 의미가 명확해졌다.

**SQL:2016**: JSON 처리·Row Pattern Matching·polymorphic table functions 등 분석 기능이 강화되었다. 트랜잭션 모델 자체는 크게 바뀌지 않았으나, 애플리케이션-time versioning(시스템 버전 테이블) 이 격리와 맞물려 해석된다.

**Berenson et al. 1995 "A Critique of ANSI SQL Isolation Levels"**: ANSI SQL-92 의 격리 수준 정의가 현실의 MVCC 기반 DBMS(예: Oracle Serializable, PostgreSQL Snapshot Isolation) 를 충분히 포괄하지 못한다는 유명한 비판 논문이다. 이 논문은 **Write Skew**, **Read Skew**, **A5 Phantom** 같은 추가 현상을 정의하고, 실무에서 "Snapshot Isolation ≠ Serializable" 임을 분명히 했다. 오늘날 **Snapshot Isolation** 과 **Serializable Snapshot Isolation(SSI, Cahill 2008)** 의 구분은 이 논문의 논의 위에서 이루어진다.

**Härder & Reuter 1983**: ACID 약어가 처음 제안된 논문("Principles of Transaction-Oriented Database Recovery", ACM Computing Surveys)이다. 원래 Jim Gray 1981 의 네 속성을 재정리하며 **A**tomicity, **C**onsistency, **I**solation, **D**urability 의 머리글자로 명명했다. 본문 §3.2 의 ACID 는 이 1983년 논문에서 시작되었다.

**표준 vs 벤더 확장**: ANSI SQL 격리 수준은 현상 기반(phenomenon-based) 정의이지만, Oracle 은 `SERIALIZABLE` 을 사실상 Snapshot Isolation 으로 구현하고, PostgreSQL 은 9.1 부터 SSI 를 통해 진짜 직렬화 가능(true serializability)을 제공한다. MySQL InnoDB 의 `REPEATABLE READ` 는 Next-Key Lock 으로 팬텀을 부분 차단한다. 이처럼 같은 이름의 격리 수준이어도 **벤더 구현이 다름** 을 실무에서 반드시 인지해야 한다.

### 9.3 격리수준·현상·구현 메커니즘 통합 비교 표

본문 §4.3 의 ANSI 매트릭스를 확장해 **추가 현상(Write Skew·Read Skew·Lost Update)과 벤더별 구현** 을 함께 정리한다. 정처산기 필기 직접 출제 범위는 Dirty/Non-Repeatable/Phantom 세 현상이 중심이지만, 실무 이해를 위해서는 아래 확장 표가 필수이다.

| 격리 수준 | Dirty Read | Non-Repeatable Read | Phantom Read | Lost Update | Write Skew | 대표 구현 | 성능 비용 |
|---|:---:|:---:|:---:|:---:|:---:|---|:---:|
| READ UNCOMMITTED | O | O | O | O | O | 락 거의 없음(PG는 지원 안 함) | 최소 |
| READ COMMITTED | X | O | O | O | O | 문장 단위 스냅샷(Oracle/PG 기본값) | 낮음 |
| REPEATABLE READ (MVCC) | X | X | X* | X* | O | 트랜잭션 스냅샷(MySQL InnoDB/PG 확장) | 중간 |
| SNAPSHOT ISOLATION | X | X | X | X | **O** | MVCC(Oracle/PG Serializable 이전) | 중간 |
| SSI (Cahill 2008) | X | X | X | X | X | PG 9.1+ SERIALIZABLE | 중상 |
| SERIALIZABLE (2PL) | X | X | X | X | X | 엄격한 2PL + 범위락 | 최대 |

*표 해설*: O 는 해당 현상이 발생할 수 있음, X 는 차단됨을 의미한다. 별표(X\*)는 "ANSI 정의상 발생 가능하나 MVCC 구현에서는 실질적으로 차단" 을 나타낸다. PostgreSQL 의 REPEATABLE READ 는 ANSI 정의와 달리 팬텀을 차단하는데, 이는 트랜잭션 시작 시점의 스냅샷 위에서 모든 읽기가 이루어지기 때문이다. 마찬가지로 Oracle 의 "SERIALIZABLE" 역시 Berenson et al. 1995 의 정의에 따르면 엄밀히는 Snapshot Isolation 이다. **진짜** 직렬화 가능은 PostgreSQL 9.1 이상에서 Serializable Snapshot Isolation(SSI) 을 선택해야 보장된다.

또한 주요 상용 DBMS 의 트랜잭션·격리 동작을 다음 표로 비교할 수 있다.

| 항목 | PostgreSQL | Oracle | MySQL InnoDB | SQL Server |
|---|---|---|---|---|
| 기본 격리 수준 | Read Committed | Read Committed | Repeatable Read | Read Committed |
| 동시성 제어 | MVCC (3.8 이후) | MVCC | MVCC + Next-Key Lock | Lock 기반 + RCSI 옵션 |
| 트랜잭션 시작 | `BEGIN`/`START TRANSACTION` | DML 실행 시 묵시적 | `BEGIN`/`START TRANSACTION` | `BEGIN TRAN` |
| 자동 커밋 기본값 | ON (psql `\set AUTOCOMMIT off` 로 해제) | OFF (명시 COMMIT 필요) | ON (`SET autocommit = 0` 로 해제) | ON |
| DDL 묵시적 커밋 | X (DDL 도 트랜잭션 안) | O (DDL = auto commit) | O | O (기본) |
| SERIALIZABLE 구현 | SSI (진짜 직렬화) | Snapshot Isolation 유사 | Next-Key Lock 기반 | 2PL + Range Lock |
| SAVEPOINT 중첩 | O | O | O | O |
| 분산 2PC 지원 | `PREPARE TRANSACTION` | XA 표준 지원 | XA 지원(InnoDB) | DTC(MSDTC) |

표의 "DDL 묵시적 커밋" 행은 본문 §7 암기 포인트의 핵심이다. PostgreSQL 은 DDL도 트랜잭션에 포함되기 때문에 `BEGIN; CREATE TABLE ...; ROLLBACK;` 이 가능하지만, Oracle 은 `CREATE TABLE` 실행 순간 이전까지의 DML 변경까지 커밋되어 버린다. 이식성을 고려하는 애플리케이션은 이 차이를 반드시 의식해야 한다.

### 9.4 신규 Mermaid 다이어그램 5종

#### 9.4.1 분산 2단계 커밋(2PC) 상세 시퀀스 — Prepare/Commit/Abort 전 과정

본문 §5.7 에서 2PC 의 Phase 1·2 를 간략히 소개했다. 여기서는 **vote-abort 시 abort 전파**, **참여자 장애 시 재시도**, **in-doubt 복구** 를 포함한 완전한 시퀀스를 그린다.

```mermaid
sequenceDiagram
    participant App as "애플리케이션"
    participant TM as "트랜잭션 매니저<br/>(Coordinator)"
    participant RM1 as "참여자 1<br/>(RM-1, DB)"
    participant RM2 as "참여자 2<br/>(RM-2, MQ)"

    App->>TM: "begin global tx (xid)"
    TM->>RM1: "xa_start(xid)"
    TM->>RM2: "xa_start(xid)"
    App->>RM1: "로컬 DML 실행"
    App->>RM2: "로컬 메시지 enqueue"

    Note over TM,RM2: "Phase 1 — Prepare (Voting)"
    TM->>RM1: "xa_prepare(xid)"
    TM->>RM2: "xa_prepare(xid)"
    RM1->>RM1: "영속 로그 기록 (WAL force)"
    RM2->>RM2: "영속 로그 기록"
    RM1-->>TM: "vote-commit (ready)"
    RM2-->>TM: "vote-abort (제약 위반)"

    Note over TM,RM2: "vote-abort 수신 → 전역 abort 결정"
    TM->>TM: "전역 결정 로그 기록"
    TM->>RM1: "xa_rollback(xid)"
    TM->>RM2: "xa_rollback(xid)"
    RM1-->>TM: "ack"
    RM2-->>TM: "ack"
    TM-->>App: "rollback 완료"

    Note over TM,RM2: "만약 모두 vote-commit 이었다면"
    Note over TM,RM2: "Phase 2 — Commit 을 전파하고 각 RM 은 최종 커밋"
```

시퀀스에서 한 참여자라도 `vote-abort` 를 보내면 조정자는 전역 롤백을 결정하고 모든 참여자에게 `xa_rollback` 을 전파한다. 이것이 2PC 의 "All-or-Nothing" 보장의 핵심이다. 반대로 `xa_prepare` 가 모두 성공했다면 조정자는 **전역 결정 로그** 를 강제 기록한 뒤 `xa_commit` 을 전파하며, 이 시점부터는 이미 결정이 확정되었기 때문에 나중에 참여자 중 누가 재시작하더라도 조정자 로그를 조회해 같은 결과(commit)로 수렴한다. 단, 조정자 자체가 Phase 1 직후 다운되고 결정 로그가 쓰이기 전이라면 참여자들은 in-doubt 상태로 남는다.

#### 9.4.2 Deadlock 순환 의존과 탐지·회복

본문 §5.6 에서 교착 상태를 간략히 설명했다. 여기서는 두 트랜잭션이 서로의 락을 기다리는 구체 시퀀스와 DBMS 의 **Wait-For Graph** 기반 탐지·희생자 선정 과정을 시각화한다.

```mermaid
sequenceDiagram
    participant T1 as "트랜잭션 T1"
    participant A as "자원 A"
    participant B as "자원 B"
    participant T2 as "트랜잭션 T2"
    participant DD as "Deadlock Detector"

    T1->>A: "LOCK X on A (획득 성공)"
    T2->>B: "LOCK X on B (획득 성공)"
    T1->>B: "LOCK X on B (대기 — T2 보유)"
    T2->>A: "LOCK X on A (대기 — T1 보유)"
    Note over T1,T2: "Wait-For Graph: T1 → T2, T2 → T1 (순환)"

    DD->>DD: "주기적 그래프 스캔"
    DD->>DD: "순환 감지 → 희생자 선정"
    Note over DD: "희생자: 작업량이 적거나 시작이 늦은 쪽"
    DD->>T2: "VICTIM — 강제 ROLLBACK"
    T2-->>B: "락 해제"
    T2-->>DD: "aborted"
    Note over T1: "T1 의 B 락 획득 성공 → 진행"
    T1->>B: "UPDATE ... 진행"
    T1->>T1: "COMMIT"
```

PostgreSQL 의 경우 `deadlock_timeout` 설정(기본 1초) 이 지나면 데드락 감지 루틴이 구동되어 Wait-For Graph 를 스캔하고, 순환이 있으면 `ERROR: deadlock detected` 와 함께 한쪽 트랜잭션을 abort 시킨다. Oracle 은 기본적으로 데드락 감지기가 상시 동작하며 ORA-00060 오류로 희생자 세션에 알린다. 실무 관점에서 중요한 규칙은 **"모든 트랜잭션이 같은 자원 순서(A 먼저, B 나중)로 접근하면 순환이 발생하지 않는다"** 는 것이다. 이 규칙은 계좌 이체 같은 업무에서 account_id 를 정렬한 뒤 락을 획득하는 관용구로 구현된다.

#### 9.4.3 MVCC(Multi-Version Concurrency Control) 구조

본문 §5.5.1 에서 MVCC 를 "읽기와 쓰기가 서로 막지 않는 DBMS 내부 메커니즘" 으로 소개했다. 여기서는 튜플 버전 체인과 가시성 결정 과정을 구체화한다.

```mermaid
flowchart TD
    T["행 id=1 의 버전 체인"] --> V1["버전1<br/>balance=100<br/>xmin=10, xmax=20"]
    V1 --> V2["버전2<br/>balance=200<br/>xmin=20, xmax=30"]
    V2 --> V3["버전3<br/>balance=300<br/>xmin=30, xmax=∞"]

    S1["스냅샷 xid=25"] -.->|"가시 여부 판정"| V2
    S2["스냅샷 xid=15"] -.->|"가시 여부 판정"| V1
    S3["스냅샷 xid=35"] -.->|"가시 여부 판정"| V3

    VIS["가시성 규칙<br/>(xmin ≤ snap AND<br/>xmax &gt; snap OR NULL)"] --> V1
    VIS --> V2
    VIS --> V3

    GC["VACUUM<br/>오래된 버전 정리"] --> V1
    GC --> V2
```

MVCC 의 핵심은 **"기존 행을 덮어쓰지 않고 새 버전을 만들고 포인터를 연결"** 하는 것이다. PostgreSQL 에서 각 튜플은 `xmin`(생성 트랜잭션 ID)과 `xmax`(삭제 또는 갱신 트랜잭션 ID)를 헤더로 가진다. 스냅샷 격리에서 어떤 트랜잭션이 어떤 버전을 볼지는 `xmin ≤ 스냅샷ID` 이고 `xmax > 스냅샷ID` (또는 `xmax` 미할당)인 버전을 선택하는 규칙으로 결정된다. 읽기 트랜잭션은 **락을 전혀 잡지 않고** 자기 스냅샷에 맞는 버전을 찾아가면 된다. 쓰기 트랜잭션은 새 버전을 삽입할 뿐이므로 읽기와 간섭하지 않는다. 대신 오래된 버전이 쌓이기 때문에 `VACUUM`(PostgreSQL)·UNDO 테이블스페이스(Oracle) 로 주기적으로 정리해야 한다.

#### 9.4.4 트랜잭션 확장 상태 전이도 (SAVEPOINT 포함)

본문 §3.1 의 5상태 모델(활동·부분완료·완료·실패·철회)을 SAVEPOINT 분기 상태까지 포함해 확장한다.

```mermaid
stateDiagram-v2
    [*] --> 활동
    활동 --> 저장점있음: "SAVEPOINT sp 선언"
    저장점있음 --> 활동: "RELEASE sp"
    저장점있음 --> 활동: "ROLLBACK TO sp"
    활동 --> 부분완료: "마지막 DML 실행"
    저장점있음 --> 부분완료: "마지막 DML 실행"
    활동 --> 실패: "오류·장애"
    저장점있음 --> 실패: "오류·장애"
    부분완료 --> 완료: "COMMIT 성공"
    부분완료 --> 실패: "커밋 중 장애"
    실패 --> 철회: "ROLLBACK"
    실패 --> 활동: "ROLLBACK TO sp (부분)"
    완료 --> [*]
    철회 --> [*]

    note right of 저장점있음
        SAVEPOINT sp1
        SAVEPOINT sp2
        ...
        ROLLBACK TO sp1
        으로 복귀
    end note
```

주목할 부분은 **실패 → 활동 (ROLLBACK TO 부분)** 전이이다. PostgreSQL 의 경우 트랜잭션 내에서 오류가 발생하면 전체가 aborted 상태로 표시되지만, 만약 오류 발생 전에 SAVEPOINT 가 설정되어 있었다면 `ROLLBACK TO sp` 로 오류 이전 지점으로 돌아가 트랜잭션을 다시 활동 상태로 만들 수 있다. 이것이 본문 §5.2 의 "ROLLBACK TO 는 트랜잭션을 종료하지 않는다" 는 규칙의 상태 전이 해석이다.

#### 9.4.5 격리수준별 동시 트랜잭션 관찰 결과 비교

마지막으로 세 트랜잭션(T1 읽기, T2 쓰기, T3 범위 INSERT)이 동시에 실행될 때 격리 수준에 따라 T1 이 관찰하는 결과가 어떻게 달라지는지 비교한다.

```mermaid
flowchart TD
    subgraph RU ["READ UNCOMMITTED"]
        T1a["T1 SELECT x"] --> R1a["v=200 (T2 미커밋)"]
        R1a --> R2a["T2 ROLLBACK → 실제 v=100"]
        R2a --> P1a["Dirty Read 발생"]
    end

    subgraph RC ["READ COMMITTED"]
        T1b["T1 SELECT x (첫 번째)"] --> R1b["v=100"]
        R1b --> M1b["T2 UPDATE x=200 COMMIT"]
        M1b --> T1b2["T1 SELECT x (두 번째)"]
        T1b2 --> R2b["v=200 → 달라짐"]
        R2b --> P1b["Non-Repeatable Read 발생"]
    end

    subgraph RR ["REPEATABLE READ (MVCC)"]
        T1c["T1 SELECT x (첫 번째)"] --> R1c["v=100 (스냅샷)"]
        R1c --> M1c["T2 UPDATE x=200 COMMIT"]
        M1c --> T1c2["T1 SELECT x (두 번째)"]
        T1c2 --> R2c["v=100 (같은 스냅샷)"]
        R2c --> P1c["Non-Repeatable Read 차단"]
    end

    subgraph SER ["SERIALIZABLE (SSI)"]
        T1d["T1 범위 질의 + T3 INSERT"] --> D1d["의존성 그래프 추적"]
        D1d --> R1d["이상 감지 시 serialization_failure"]
        R1d --> P1d["Phantom 포함 전면 차단"]
    end

    RU --> RC --> RR --> SER
```

다이어그램은 왼쪽에서 오른쪽으로 갈수록 격리가 강해지고 관찰 일관성이 높아짐을 보여준다. RC 에서 RR 로 올라가면서 **같은 스냅샷에서 읽기** 가 적용되어 Non-Repeatable 이 사라지고, SSI 에서는 의존성 그래프(dependency graph)를 추적해 직렬화 이상이 감지되면 SQLSTATE 40001(serialization_failure)을 던진다. 이때 응용은 트랜잭션을 재시도해야 한다.

### 9.5 심화 박스

#### 심화: Snapshot Isolation vs Serializable Snapshot Isolation (Cahill 2008)

**Snapshot Isolation(SI)** 은 MVCC 의 자연스러운 확장으로, "모든 읽기는 트랜잭션 시작 시점의 일관된 스냅샷에서 수행되고, 쓰기는 자기만 보는 버전에 기록한 뒤 커밋 시점에 충돌을 검사" 하는 모델이다. Oracle 의 `SERIALIZABLE` 과 PostgreSQL 9.0 이전의 `SERIALIZABLE` 은 사실상 SI 였다. SI 는 Dirty/Non-Repeatable/Phantom 을 모두 차단하지만 **Write Skew** 이상은 차단하지 못한다.

*Write Skew 예시*: 병원 온콜 의사 제약 "항상 최소 1명의 의사가 온콜" 을 가정. T1 은 의사 A 의 온콜 해제, T2 는 의사 B 의 온콜 해제를 병렬 수행. 각자는 시작 시점 스냅샷에서 "온콜 의사 2명(A·B)" 을 보고 "나 하나 해제해도 최소 1명 남는다" 고 판단해 둘 다 커밋한다. 결과는 온콜 0명이 되어 제약 위반. SI 는 같은 행을 쓰는 경합만 감지하므로 이 시나리오를 차단하지 못한다.

**Serializable Snapshot Isolation(SSI)** 은 Cahill 등이 2008년 SIGMOD 에서 제안한 기법으로, SI 위에 **rw-antidependency**(읽기→쓰기 반의존성) 그래프를 추적해 "위험한 구조" 가 감지되면 한 트랜잭션을 abort 시킨다. PostgreSQL 9.1 이 SSI 를 최초로 상용 적용했고, 현재 `SERIALIZABLE` 격리 수준은 SSI 를 의미한다. Write Skew 까지 차단하는 진짜 직렬화 가능 보장을 제공하면서도 2PL 대비 **읽기 락이 없어** 높은 동시성을 유지한다. 단, 충돌 감지 시 애플리케이션이 재시도해야 하는 부담은 여전하다.

#### 심화: XA 표준과 분산 트랜잭션

**X/Open XA** 는 분산 트랜잭션의 산업 표준으로, 트랜잭션 매니저(TM)와 리소스 매니저(RM) 사이의 인터페이스를 정의한다. XA 표준이 규정하는 주요 함수는 다음과 같다.

| 함수 | 역할 |
|---|---|
| `xa_start(xid)` | 글로벌 트랜잭션을 RM 에 연결 |
| `xa_end(xid)` | RM 과의 연결 종료(SUSPEND·SUCCESS 플래그) |
| `xa_prepare(xid)` | Phase 1 투표(READY 또는 RDONLY 또는 실패) |
| `xa_commit(xid)` | Phase 2 커밋 전파 |
| `xa_rollback(xid)` | Phase 2 롤백 전파 |
| `xa_recover()` | 조정자 재시작 시 in-doubt 트랜잭션 목록 조회 |
| `xa_forget(xid)` | 완료된 트랜잭션의 로그 해제 |

Java EE 의 `javax.transaction.xa.XAResource` 는 XA 를 그대로 옮겨온 인터페이스이며, JTA(Java Transaction API)가 TM 역할을 한다. PostgreSQL 은 `PREPARE TRANSACTION 'xid'` 명령으로 Phase 1 을 수행하고, 이후 `COMMIT PREPARED` / `ROLLBACK PREPARED` 로 Phase 2 를 완료한다. 운영 관점에서 주의할 점은 **조정자 장애로 in-doubt 상태가 된 prepared 트랜잭션은 락을 계속 잡고 있기 때문에** DBA 가 `pg_prepared_xacts` 뷰로 확인해 수동 해결(`COMMIT PREPARED` 또는 `ROLLBACK PREPARED`)하거나, `max_prepared_transactions` 를 0 으로 두어 아예 XA 자체를 금지하는 것이 일반적인 선택이다.

#### 심화: WAL(Write-Ahead Logging)과 ARIES 알고리즘

본문 §3.2 에서 지속성(Durability)을 "WAL·체크포인트" 로 구현한다고 언급했다. WAL 의 핵심 규칙은 다음과 같다.

1. **변경을 데이터 페이지에 기록하기 전에 로그를 먼저 디스크에 flush 한다**(Write-Ahead 규칙).
2. **커밋 기록이 로그 디스크에 flush 된 시점에야 트랜잭션이 커밋된 것으로 간주한다**(Force-at-Commit 규칙).

이 두 규칙 덕분에 시스템이 어떤 시점에 죽어도 로그로부터 **REDO**(커밋된 트랜잭션의 변경 재실행)와 **UNDO**(미커밋 트랜잭션의 변경 되돌리기)를 수행해 일관된 상태로 복구할 수 있다. IBM 의 Mohan 등이 1992년 제안한 **ARIES(Algorithms for Recovery and Isolation Exploiting Semantics)** 가 이 패러다임의 완성형이다. ARIES 는 다음 세 가지 원칙으로 요약된다.

- **WAL**: 모든 변경은 로그 후 데이터.
- **로그 재실행(Log-based Repeating History)**: 복구 시 마지막 체크포인트 이후의 로그를 순서대로 전부 재실행해 장애 직전 상태를 재구성한 뒤 미커밋 트랜잭션만 UNDO.
- **Logging of Updates During Undo**: UNDO 자체를 로그에 기록해 중첩 장애에서도 멱등(idempotent) 복구 보장.

PostgreSQL·Oracle·SQL Server 의 복구 서브시스템은 모두 ARIES 의 변형이다. 정처산기 시험에서는 WAL 의 두 규칙과 REDO/UNDO 용어가 중심이며, ARIES 이름 자체가 출제되지는 않지만 실무 이해의 토대가 된다.

#### 심화: SAGA 패턴과 보상 트랜잭션

마이크로서비스 환경에서 2PC 는 **블로킹(blocking)** 특성 때문에 가용성을 떨어뜨린다. 예를 들어 10개 서비스가 참여하는 2PC 에서 한 서비스가 느려지면 전체가 대기한다. **SAGA** 는 이를 극복하는 대안으로, "긴 트랜잭션을 여러 개의 로컬 트랜잭션(T1, T2, ..., Tn)으로 쪼개고, 각 Ti 가 실패하면 이미 완료된 T1~T(i-1) 을 **보상 트랜잭션**(C1, C2, ..., C(i-1))로 취소" 하는 방식이다.

*예시*: 주문 = 결제 → 재고 차감 → 배송 요청.
- 정상: T1(결제 승인) → T2(재고 −1) → T3(배송 요청) → 완료.
- 배송 실패: C2(재고 +1) → C1(결제 취소) 순으로 보상.

SAGA 는 강한 일관성을 포기하고 **eventual consistency** 를 수용하는 대신, 서비스 간 결합도를 낮추고 장애 격리를 강화한다. 단점은 "보상 트랜잭션을 모든 비즈니스 단계마다 설계·구현해야 하는" 추가 복잡도와, 중간 관찰자가 inconsistent 상태를 볼 수 있다는 점이다. 분산 시스템 실무에서는 "강한 일관성이 정말 필요한가" 를 먼저 묻고, 가능하면 SAGA 또는 이벤트 소싱(Event Sourcing) 을 선택하는 것이 최근 추세이다.

#### 심화: 애플리케이션 프레임워크와 선언적 트랜잭션

실무에서 개발자가 수동으로 `BEGIN`·`COMMIT`·`ROLLBACK` 을 호출하는 경우는 극히 드물며, 대부분의 트랜잭션 경계는 **선언적 트랜잭션(Declarative Transaction)** 으로 프레임워크에 위임된다. 대표 사례 세 가지를 비교한다.

| 프레임워크/언어 | 선언 방식 | 기본 전파(propagation) | 기본 롤백 조건 |
|---|---|---|---|
| Spring (Java) | `@Transactional` 애너테이션 | `REQUIRED` (기존 TX 재사용 또는 새로 시작) | `RuntimeException`·`Error` (체크드 예외는 명시적으로만) |
| Django (Python) | `@transaction.atomic` 데코레이터 / `with` 블록 | 중첩 시 SAVEPOINT 로 감싸기 | 블록 내 미처리 예외 시 전체 ROLLBACK |
| ASP.NET (C#) | `TransactionScope` 블록 | 주변 TX 가 있으면 조인, 없으면 시작 | `TransactionScope.Complete()` 호출이 없으면 ROLLBACK |

*Spring 의 propagation 세부 옵션*: `REQUIRED`(기본)·`REQUIRES_NEW`(기존을 suspend 하고 새 TX)·`NESTED`(SAVEPOINT 기반 하위 TX)·`MANDATORY`(기존 필요)·`SUPPORTS`(있으면 사용, 없으면 비트랜잭션)·`NOT_SUPPORTED`(TX suspend)·`NEVER`(TX 있으면 오류). 실무에서 `NESTED` 는 SAVEPOINT 기반이므로 하위 TX 실패 시 부분 롤백만 발생한다는 점이 본문 §5.2 와 직결된다.

선언적 트랜잭션의 가장 흔한 함정은 **"같은 클래스 내부 호출은 프록시를 우회한다"** 는 점이다. Spring AOP 기반 `@Transactional` 은 메서드 진입 시 프록시가 트랜잭션을 시작하는데, 같은 Bean 내에서 `this.method()` 로 호출하면 프록시를 거치지 않아 트랜잭션이 시작되지 않는다. 이 함정은 실무 디버깅의 단골 원인이다.

#### 심화: 체크섬·Fsync·fuel-stable storage

지속성(Durability) 보장은 파일 시스템·디스크 컨트롤러 수준까지 내려가는 주제이다. PostgreSQL 의 `fsync=on`(기본) 설정은 커밋 시 WAL 을 디스크로 강제 flush 하지만, 디스크 컨트롤러가 **write cache** 를 활성화해 두면 fsync 호출에도 불구하고 실제 플래터까지는 쓰이지 않을 수 있다. 이 경우 전원 장애 시 커밋된 트랜잭션의 일부가 손실될 수 있다. 이를 막기 위해 PostgreSQL 의 `full_page_writes=on` 과 `wal_sync_method=fdatasync` (Linux 기본) 등 옵션을 적절히 설정해야 하며, 서버급 스토리지는 배터리 백업 캐시(BBU) 또는 Capacitor-backed SSD 를 사용해 전원 장애에도 캐시 내용이 보존되도록 설계된다. **"ACID 의 D 는 WAL 하나로 완성되지 않는다"** 는 점이 실무 교훈이다.

### 9.6 추가 연습문제

#### 문제 6 (4지선다 — PostgreSQL 18 Documentation Ch 3.4 출처)

다음 중 PostgreSQL 의 트랜잭션 처리에 대한 설명으로 **옳지 않은** 것은?

① PostgreSQL 은 모든 SQL 문을 트랜잭션 내부에서 실행하며, `BEGIN` 을 명시하지 않으면 개별 문장에 묵시적 `BEGIN`·`COMMIT` 이 감싸진다.
② `ROLLBACK TO savepoint_name` 은 저장점 이후의 변경만 취소하며, 트랜잭션은 종료되지 않는다.
③ 저장점을 릴리스(release)하거나 롤백하면 그 이후에 정의된 모든 저장점도 자동으로 릴리스된다.
④ 트랜잭션 블록 내에서 DDL(예: `CREATE TABLE`)을 실행하면 그 시점에 자동 커밋이 발생해 이전까지의 DML 이 영구 반영된다.

**[정답]** ④
**해설:** PostgreSQL 에서는 DDL 도 트랜잭션에 포함되므로 `BEGIN; CREATE TABLE ...; ROLLBACK;` 이 가능하다. 자동 커밋이 발생해 이전 DML 을 확정하는 것은 Oracle·MySQL·SQL Server 에서 볼 수 있는 동작이며, PostgreSQL 의 표준 동작이 아니다. 나머지 ①·②·③ 은 PostgreSQL 공식 튜토리얼 Ch 3.4 Transactions 에 명시된 규칙 그대로이다.
**근거:** PostgreSQL 18 Documentation Ch 3.4 Transactions — "PostgreSQL actually treats every SQL statement as being executed within a transaction."

#### 문제 7 (4지선다 — Berenson et al. 1995 / Cahill 2008 출처)

다음 중 **Snapshot Isolation(SI)** 에서는 허용되지만 **Serializable Snapshot Isolation(SSI)** 에서는 차단되는 이상 현상은 무엇인가?

① Dirty Read
② Non-Repeatable Read
③ Phantom Read
④ Write Skew

**[정답]** ④
**해설:** Snapshot Isolation 은 ANSI SQL 이 정의한 세 현상(Dirty Read·Non-Repeatable Read·Phantom Read)을 모두 차단하지만, 서로 다른 행을 각각 읽고 쓰는 **Write Skew** 는 차단하지 못한다. Berenson et al. 1995 논문이 이 허점을 지적했고, Cahill 2008 SIGMOD 논문이 제안한 **SSI(Serializable Snapshot Isolation)** 가 rw-antidependency 그래프 추적을 통해 Write Skew 까지 차단한다. PostgreSQL 9.1 이상의 `SERIALIZABLE` 격리 수준이 SSI 를 채택하고 있다.
**근거:** Berenson et al., "A Critique of ANSI SQL Isolation Levels", SIGMOD 1995; Cahill et al., "Serializable Isolation for Snapshot Databases", SIGMOD 2008.

#### 문제 8 (4지선다 — 분산 트랜잭션 / XA 표준 출처)

다음은 2단계 커밋(2PC)에 대한 설명이다. **옳지 않은** 것은?

① Phase 1 에서 조정자가 `prepare` 요청을 보내면 각 참여자는 영속 로그에 기록 후 `vote-commit` 또는 `vote-abort` 를 반환한다.
② Phase 1 에서 한 참여자라도 `vote-abort` 를 반환하면 조정자는 전역 abort 를 결정하고 모든 참여자에게 `rollback` 을 전파한다.
③ Phase 1 과 Phase 2 사이에 조정자가 장애로 멈추고 결정 로그가 아직 쓰이지 않았다면, 참여자는 이미 받은 vote 결과에 따라 **독립적으로** 커밋 또는 롤백을 진행해 완료한다.
④ XA 표준의 `xa_recover()` 호출은 조정자 재시작 후 in-doubt 상태의 트랜잭션 목록을 조회하는 데 사용된다.

**[정답]** ③
**해설:** 조정자가 Phase 2 로 넘어가는 시점의 결정을 영속 로그에 기록하기 전에 장애가 나면 참여자는 **어떻게 마무리해야 할지 모르는 in-doubt 상태** 로 남아 락을 계속 잡고 있게 된다. 참여자는 자기 판단으로 커밋·롤백을 결정할 수 없고, 조정자가 재시작해 결정 로그를 읽어 전파하거나 DBA 가 수동 개입(PostgreSQL `COMMIT PREPARED` / `ROLLBACK PREPARED`)해야 한다. 이것이 2PC 의 가장 큰 약점이며 마이크로서비스 환경에서 SAGA 같은 대안이 선호되는 이유이다. 나머지 ①·②·④ 는 모두 XA 표준의 정확한 설명이다.
**근거:** X/Open XA Specification; PostgreSQL 18 Documentation Ch 3.4 및 `PREPARE TRANSACTION` 레퍼런스.

#### 문제 9 (약술형 — MVCC 기반 가시성 판정)

PostgreSQL 의 MVCC 구현에서 각 튜플은 `xmin`(생성 트랜잭션 ID)과 `xmax`(삭제 또는 갱신 트랜잭션 ID)를 헤더로 가진다. 스냅샷 ID 가 25 인 읽기 트랜잭션 T 가 실행 중일 때, 다음 세 버전 중 T 에게 **가시(visible)** 한 것은 무엇이며 그 이유는 무엇인지 설명하시오.

| 버전 | xmin | xmax |
|---|---|---|
| V1 | 10 | 20 |
| V2 | 20 | 30 |
| V3 | 30 | 40 |

**[정답]**
가시성 규칙은 대략 "xmin 이 스냅샷 ID 이하이면서 커밋된 트랜잭션이고, xmax 가 스냅샷 ID 초과이거나 아직 커밋되지 않았을 때 가시" 로 요약된다.

- **V1 (xmin=10, xmax=20)**: xmin=10 ≤ 25 이므로 생성은 보이지만, xmax=20 < 25 이므로 T 시점에는 이미 삭제되었다. **불가시.**
- **V2 (xmin=20, xmax=30)**: xmin=20 ≤ 25 이고 xmax=30 > 25 이므로, T 시점에는 여전히 살아 있는 버전이다. **가시.**
- **V3 (xmin=30, xmax=40)**: xmin=30 > 25 이므로, T 가 스냅샷을 잡을 당시에는 이 버전이 존재하지 않았다. **불가시.**

따라서 T 는 V2 만 읽게 되며, 이것이 PostgreSQL 의 `REPEATABLE READ` / `SERIALIZABLE` 격리 수준에서 "트랜잭션 시작 시점의 일관된 스냅샷" 을 제공하는 방식이다. 읽기 트랜잭션은 락을 전혀 잡지 않고 헤더만 비교해 자기 스냅샷에 맞는 버전을 찾아간다.

**근거:** PostgreSQL 18 Documentation Ch 13 Concurrency Control; Berenson et al. 1995 의 Snapshot Isolation 정의.

#### 문제 10 (약술형 — SAVEPOINT 실무 패턴)

다음 PL/pgSQL 의사코드는 배치 `INSERT` 중 **개별 레코드 실패를 건너뛰되 나머지는 커밋** 해야 하는 요구사항을 구현하려는 초안이다. `EXCEPTION` 구문만으로는 이 요구를 만족할 수 없는 이유와, SAVEPOINT 를 이용해 해결하는 패턴을 설명하시오.

```sql
-- 초안: 실패한 한 건만 건너뛰고 나머지는 커밋하고자 함
BEGIN;
FOR r IN SELECT * FROM staging LOOP
    INSERT INTO target VALUES (r.id, r.value);
END LOOP;
COMMIT;
```

**[정답]**
위 의사코드에서 한 `INSERT` 가 제약 위반으로 실패하면 PostgreSQL 은 전체 트랜잭션을 aborted 상태로 표시하고, 이후의 모든 문장은 "current transaction is aborted, commands ignored until end of transaction block" 오류를 내며 거부된다. 즉 **한 건 실패가 전체 실패** 로 전파된다.

해결 패턴은 각 `INSERT` 앞에서 SAVEPOINT 를 설정하고, 실패 시 `ROLLBACK TO` 로 해당 저장점으로 돌아가 트랜잭션을 다시 활성 상태로 만드는 것이다.

```sql
BEGIN;
FOR r IN SELECT * FROM staging LOOP
    BEGIN  -- PL/pgSQL 의 BEGIN ... EXCEPTION 블록은 내부적으로 SAVEPOINT 를 설정
        INSERT INTO target VALUES (r.id, r.value);
    EXCEPTION
        WHEN unique_violation THEN
            INSERT INTO errlog VALUES (r.id, 'duplicate');
            -- SAVEPOINT 덕분에 루프 계속 가능
    END;
END LOOP;
COMMIT;
```

PL/pgSQL 의 `BEGIN ... EXCEPTION ... END` 서브블록은 내부적으로 SAVEPOINT 를 설정·롤백·릴리스한다. 따라서 개별 실패를 `EXCEPTION` 으로 잡으면 트랜잭션은 자동으로 저장점 직전으로 복귀하고 이후 작업을 계속할 수 있다. 이 패턴은 실무에서 **ETL 배치** 와 **데이터 마이그레이션** 에서 매우 흔히 사용된다.

**근거:** PostgreSQL 18 Documentation Ch 41.6.8 "Trapping Errors" 및 Ch 3.4 Savepoints.

### 9.7 추가 읽을거리

| 소스 | 형식 | 위치 |
|---|---|---|
| PostgreSQL 18 Documentation — Ch 3.4 Transactions | Web(공식) | https://www.postgresql.org/docs/current/tutorial-transactions.html |
| PostgreSQL 18 Documentation — Ch 13 Concurrency Control | Web(공식) | https://www.postgresql.org/docs/current/mvcc.html |
| PostgreSQL 18 Documentation — Ch 14.1 Using EXPLAIN | Web(공식) | https://www.postgresql.org/docs/current/using-explain.html |
| PostgreSQL 18 Documentation — Ch 41 PL/pgSQL | Web(공식) | https://www.postgresql.org/docs/current/plpgsql.html |
| Berenson et al., "A Critique of ANSI SQL Isolation Levels" | Paper(SIGMOD 1995) | https://dl.acm.org/doi/10.1145/223784.223785 |
| Cahill et al., "Serializable Isolation for Snapshot Databases" | Paper(SIGMOD 2008) | https://dl.acm.org/doi/10.1145/1376616.1376690 |
| Härder & Reuter, "Principles of Transaction-Oriented Database Recovery" | Paper(ACM CSUR 1983) | https://dl.acm.org/doi/10.1145/289.291 |
| Mohan et al., "ARIES: A Transaction Recovery Method" | Paper(ACM TODS 1992) | https://dl.acm.org/doi/10.1145/128765.128770 |
| X/Open XA Specification — Distributed Transaction Processing | Spec | https://pubs.opengroup.org/onlinepubs/009680699/toc.pdf |
| ANSI/ISO SQL Standard (ISO/IEC 9075) | Spec | https://www.iso.org/standard/76583.html |
| GeeksforGeeks — Introduction to DBMS (Database Languages: DDL·DML·DCL·TCL) | Web | https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/ |
| GeeksforGeeks — SQL Tutorial (Transactions) | Web | https://www.geeksforgeeks.org/sql-tutorial/ |
| TTA 정보통신용어사전 — "트랜잭션(transaction)" (word_seq: 058427-1) | Web(사전) | https://terms.tta.or.kr |
| Oracle Database 19c Concepts — Ch 10 Transactions | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/ |
| MySQL 8.0 Reference Manual — Ch 15 InnoDB Storage Engine (Locking) | Web | https://dev.mysql.com/doc/refman/8.0/en/innodb-locking.html |

## 관련 항목

- [이전: DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
- [다음: 집합연산자](2_2_1_집합연산자.md)
- **같은 중영역 항목**:
  - [DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
  - [DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
  - [프로시저 이해](3_3_1_프로시저_이해.md)
