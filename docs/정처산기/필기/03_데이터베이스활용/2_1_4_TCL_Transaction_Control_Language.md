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

## 관련 항목

- [이전: DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
- [다음: 집합연산자](2_2_1_집합연산자.md)
- **같은 중영역 항목**:
  - [DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
  - [DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
  - [프로시저 이해](3_3_1_프로시저_이해.md)
