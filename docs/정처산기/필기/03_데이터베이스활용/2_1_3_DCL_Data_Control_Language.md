---
title: "DCL(Data Control Language)"
subject: 정처산기
track: 필기
과목: "데이터베이스 활용"
과목번호: 3
대영역: "SQL 활용"
대영역번호: 2
중영역: "기본 SQL 작성"
중영역번호: 1
세세번호: 3
slug: "2_1_3_DCL_Data_Control_Language"
outline_path: "docs/정처산기/필기/03_데이터베이스활용/_outline.md"
prev: 2_1_2_DML_Data_Manipulation_Language.md
next: 2_1_4_TCL_Transaction_Control_Language.md
related:
  - 2_1_1_DDL_Data_Definition_Language.md
  - 2_1_2_DML_Data_Manipulation_Language.md
  - 2_1_4_TCL_Transaction_Control_Language.md
est_read_min: 25
word_count_target: 9000
tags: ["정처산기", "필기", "데이터베이스활용", "SQL", "DCL", "권한관리"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- DCL(Data Control Language)의 정의와 역할을 설명하고, DDL·DML·TCL과 구분할 수 있다.
- `GRANT` 문과 `REVOKE` 문의 기본 문법을 이해하고, 시스템 권한과 객체 권한을 구분하여 부여·회수할 수 있다.
- `WITH GRANT OPTION`과 `WITH ADMIN OPTION`의 의미 차이를 설명하고, 연쇄 회수(Cascade Revoke)가 발생하는 상황을 판별할 수 있다.
- 롤(Role) 기반 권한 관리의 장점과 사용자·롤·권한의 계층적 부여 구조를 이해한다.
- `CREATE USER`, `PUBLIC` 권한, `AUDIT` 등 보조적인 보안 개념을 DCL의 맥락에서 파악한다.
- Oracle, MySQL, PostgreSQL 등 주요 DBMS별 DCL 문법 차이를 비교할 수 있다.

## 1. 개념 정의

**DCL(Data Control Language, 데이터 제어어)** 는 데이터베이스 관리 시스템(DBMS)이 제공하는 SQL 하위 언어 중 하나로, 데이터베이스에 저장된 객체(테이블, 뷰, 프로시저 등)에 대한 **사용자의 접근 권한을 부여(Grant)하고 회수(Revoke)** 하는 데 사용되는 명령어 집합이다. 표준 SQL(ISO/IEC 9075)에서는 DCL의 핵심 명령으로 `GRANT`와 `REVOKE` 두 가지를 정의하며, 여기에 사용자 관리(`CREATE USER`, `ALTER USER`, `DROP USER`)·감사(`AUDIT`, `NOAUDIT`)·리소스 제한(`LOCK`)등이 관례적으로 함께 분류되기도 한다.

DCL은 데이터베이스의 **보안(Security)과 접근 통제(Access Control)** 를 담당하므로, 데이터베이스 관리자(DBA, Database Administrator)가 일반 사용자에게 "무엇을 할 수 있는지"를 정의하는 언어라고 할 수 있다. 같은 SQL 문장이라도 DCL은 "데이터 그 자체"를 조작하지 않고 "데이터를 조작할 자격"을 조작한다는 점에서 DDL·DML과 근본적으로 구분된다.

> 참고: 일부 교재와 DBMS 벤더(특히 Oracle)는 `COMMIT`, `ROLLBACK`, `SAVEPOINT` 등의 트랜잭션 제어 명령을 DCL에 포함시키기도 한다. 그러나 표준 SQL과 정처산기 출제기준에서는 이를 **TCL(Transaction Control Language)** 로 분리한다. 본 세세항목에서는 **권한 관리 중심의 DCL**만 다루며, 트랜잭션 제어는 [다음 세세항목](2_1_4_TCL_Transaction_Control_Language.md)에서 별도로 설명한다.

## 2. 배경과 필요성

초창기 파일 시스템 기반 데이터 관리에서는 운영체제의 파일 권한(예: UNIX의 `rwx`)만으로 데이터 보안을 수행했다. 그러나 데이터베이스가 대규모 다중 사용자 환경으로 확장되면서 다음과 같은 문제가 발생했다.

1. **세분화된 권한의 부재**: 파일 시스템의 권한은 "파일 단위"이지만, 데이터베이스에서는 "테이블의 특정 컬럼"이나 "특정 연산(SELECT만 가능, UPDATE는 불가)" 같은 **세분화된 제어**가 필요했다.
2. **다중 사용자의 역할 분담**: 동일한 데이터베이스를 사용하더라도 개발자·분석가·운영자·감사자의 권한은 서로 달라야 한다.
3. **보안 정책의 일관성**: 수백 명의 사용자를 개별적으로 관리하면 정책이 일관되지 않게 적용되므로, **역할(Role)** 단위로 권한을 묶어 관리할 필요가 있었다.
4. **감사 추적(Audit Trail)**: 누가 어떤 데이터를 언제 접근했는지 기록해야 하는 컴플라이언스(Compliance) 요구가 증가했다.

이러한 요구에 대응하여 1986년 SQL-86 표준부터 `GRANT`/`REVOKE` 문법이 도입되었고, SQL:1999에서는 **표준 롤(Standard Role)** 개념이 공식화되었다. 오늘날 대부분의 상용·오픈소스 DBMS는 표준 문법을 기본으로 하되, 벤더별 확장(예: Oracle의 `CONNECT`, `RESOURCE` 사전 정의 롤)을 추가로 제공한다.

DCL이 존재함으로써 얻는 효과는 다음과 같다.

- **최소 권한의 원칙(Principle of Least Privilege)**: 사용자에게 업무 수행에 필요한 최소 권한만 부여함으로써 오류와 악의적 행위의 피해를 최소화한다.
- **책임의 분리(Segregation of Duties)**: 데이터 입력자와 승인자를 분리하여 내부 통제를 강화한다.
- **접근 통제의 중앙 집중화**: 모든 권한이 DBMS에서 관리되므로 일관된 정책 적용이 가능하다.

## 3. 원리와 구성요소

### 3.1. 권한 관리 모델

DBMS의 권한 관리 모델은 일반적으로 **주체(Subject)**, **객체(Object)**, **권한(Privilege)** 의 세 가지 요소로 구성된다. 주체는 권한을 부여받는 사용자 또는 롤이며, 객체는 권한의 대상이 되는 데이터베이스 자원이고, 권한은 주체가 객체에 대해 수행할 수 있는 연산의 집합이다.

```mermaid
classDiagram
    class User {
        +userId: VARCHAR
        +password: VARCHAR
        +defaultTablespace: VARCHAR
        +login()
        +executeSQL()
    }
    class Role {
        +roleName: VARCHAR
        +isDefault: BOOLEAN
        +grantTo()
        +revokeFrom()
    }
    class Privilege {
        +privilegeType: VARCHAR
        +grantable: BOOLEAN
    }
    class Object {
        +objectName: VARCHAR
        +objectType: VARCHAR
        +owner: VARCHAR
    }
    User "1" --> "*" Role : 부여받음
    Role "1" --> "*" Privilege : 포함
    Privilege "1" --> "1" Object : 대상
    User "1" --> "*" Privilege : 직접 부여
```

위 클래스 다이어그램에서 보듯, 사용자는 롤을 통해 간접적으로 권한을 부여받거나 직접 부여받을 수 있다. 롤은 "권한의 묶음"이며, 권한은 특정 객체에 연결된다.

### 3.2. 권한 계층 구조

대규모 조직에서는 권한을 계층적으로 관리하기 위해 **관리자 → 롤 → 사용자** 의 삼층 구조를 채택한다. 관리자가 롤을 만들어 권한을 부여하면, 사용자는 롤을 부여받음으로써 일괄적으로 여러 권한을 획득한다.

```mermaid
flowchart TD
    DBA["데이터베이스 관리자(DBA)"] -->|"권한 부여"| R1["개발자 롤(DEV_ROLE)"]
    DBA -->|"권한 부여"| R2["분석가 롤(ANALYST_ROLE)"]
    DBA -->|"권한 부여"| R3["운영자 롤(OP_ROLE)"]
    R1 -->|"롤 부여"| U1["사용자 A"]
    R1 -->|"롤 부여"| U2["사용자 B"]
    R2 -->|"롤 부여"| U3["사용자 C"]
    R3 -->|"롤 부여"| U4["사용자 D"]
    R1 -.->|"SELECT, INSERT, UPDATE"| T1["테이블 EMP"]
    R2 -.->|"SELECT"| T1
    R3 -.->|"ALL PRIVILEGES"| T2["테이블 SYS_CONFIG"]
```

이러한 구조의 장점은 다음과 같다.

- 사용자가 늘어나도 "사용자에게 롤만 부여"하면 되므로 관리 부담이 줄어든다.
- 정책 변경 시 롤 하나만 수정하면 모든 사용자에게 자동으로 반영된다.
- 감사 시 "이 롤이 어떤 권한을 가지고 있는가"만 점검하면 된다.

### 3.3. GRANT와 REVOKE의 메시지 흐름

사용자가 데이터베이스에 접속하고 쿼리를 실행할 때, DBMS는 매번 사용자의 권한을 확인한다. 다음 시퀀스 다이어그램은 DBA가 권한을 부여한 뒤, 사용자가 쿼리를 실행하고, 이후 권한이 회수되는 과정을 보여준다.

```mermaid
sequenceDiagram
    participant DBA as 관리자
    participant DBMS as DBMS 서버
    participant Cat as 시스템 카탈로그
    participant User as 일반 사용자
    DBA->>DBMS: GRANT SELECT ON emp TO scott
    DBMS->>Cat: 권한 정보 INSERT
    Cat-->>DBMS: OK
    DBMS-->>DBA: Grant succeeded
    User->>DBMS: SELECT * FROM emp
    DBMS->>Cat: 권한 확인(scott, emp, SELECT)
    Cat-->>DBMS: 허용
    DBMS-->>User: 결과 반환
    DBA->>DBMS: REVOKE SELECT ON emp FROM scott
    DBMS->>Cat: 권한 정보 DELETE
    Cat-->>DBMS: OK
    DBMS-->>DBA: Revoke succeeded
    User->>DBMS: SELECT * FROM emp
    DBMS->>Cat: 권한 확인(scott, emp, SELECT)
    Cat-->>DBMS: 거부
    DBMS-->>User: ORA-00942 또는 유사 오류
```

이처럼 DCL은 데이터베이스의 시스템 카탈로그(System Catalog, 일명 데이터 사전(Data Dictionary))에 직접 기록되며, 이후의 모든 SQL 실행에 즉시 영향을 준다. 시스템 카탈로그는 Oracle의 `DBA_SYS_PRIVS`, `DBA_TAB_PRIVS`, PostgreSQL의 `information_schema.table_privileges`, MySQL의 `mysql.user` 등으로 구현된다.

### 3.4. 권한 확인 알고리즘

DBMS는 사용자가 SQL을 실행할 때마다 다음과 같은 권한 검사 절차를 거친다.

```mermaid
flowchart TD
    Q[SQL 쿼리 접수] --> P{사용자가 직접 권한 보유?}
    P -->|예| OK[실행 허용]
    P -->|아니오| R{부여받은 롤에 포함?}
    R -->|예| OK
    R -->|아니오| PUB{PUBLIC 권한으로 부여?}
    PUB -->|예| OK
    PUB -->|아니오| DENY[권한 부족 오류]
```

실제 DBMS는 성능을 위해 접속 시 권한을 메모리에 캐시하며, DCL 실행 시 이를 갱신한다.

## 4. 분류·종류·비교

### 4.1. DCL 명령어 분류

| 구분 | 명령어 | 기능 | 표준 여부 |
|---|---|---|---|
| 권한 부여 | `GRANT` | 사용자·롤에게 권한을 부여 | 표준 SQL |
| 권한 회수 | `REVOKE` | 부여된 권한을 회수 | 표준 SQL |
| 사용자 생성 | `CREATE USER` | 데이터베이스 사용자 계정을 생성 | 벤더별 확장 |
| 사용자 변경 | `ALTER USER` | 비밀번호·속성 변경 | 벤더별 확장 |
| 사용자 삭제 | `DROP USER` | 계정 삭제 | 벤더별 확장 |
| 롤 생성 | `CREATE ROLE` | 권한 묶음 생성 | 표준 SQL(99 이후) |
| 롤 삭제 | `DROP ROLE` | 롤 삭제 | 표준 SQL(99 이후) |
| 감사 설정 | `AUDIT` / `NOAUDIT` | 접근 기록 활성화·해제 | 벤더별 확장 |

### 4.2. 시스템 권한과 객체 권한

| 구분 | 시스템 권한(System Privilege) | 객체 권한(Object Privilege) |
|---|---|---|
| 대상 | 데이터베이스 전체 또는 스키마 수준 | 특정 객체(테이블, 뷰, 프로시저 등) |
| 예시 | `CREATE SESSION`, `CREATE TABLE`, `CREATE VIEW`, `CREATE USER`, `DROP ANY TABLE` | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES`, `EXECUTE`, `INDEX`, `ALTER` |
| 부여자 | 주로 DBA | 객체 소유자(Owner) 또는 `WITH GRANT OPTION`을 받은 사용자 |
| 전파 옵션 | `WITH ADMIN OPTION` | `WITH GRANT OPTION` |
| 회수 동작 | Cascade 되지 않음(직접 부여만 회수) | `CASCADE`시 연쇄 회수 가능 |

### 4.3. 주요 객체 권한 상세

| 권한명 | 적용 객체 | 허용되는 연산 |
|---|---|---|
| `SELECT` | 테이블, 뷰, 시퀀스 | 데이터 조회, 시퀀스의 현재값 조회 |
| `INSERT` | 테이블, 뷰 | 새 행 삽입 |
| `UPDATE` | 테이블, 뷰 | 기존 행 수정(컬럼별 지정 가능) |
| `DELETE` | 테이블, 뷰 | 행 삭제 |
| `REFERENCES` | 테이블 | 외래 키(FK) 제약 생성 시 참조 |
| `ALTER` | 테이블, 시퀀스 | 스키마 변경 |
| `INDEX` | 테이블 | 인덱스 생성 |
| `EXECUTE` | 프로시저, 함수, 패키지 | 프로시저·함수 실행 |
| `ALL PRIVILEGES` | 모든 객체 | 위의 모든 권한을 일괄 부여 |

## 5. 상세 설명

### 5.1. GRANT 문의 기본 문법

`GRANT`는 권한을 부여하는 명령어이며 다음과 같은 표준 형식을 가진다.

```sql
-- 객체 권한 부여의 일반 형식
GRANT <권한 목록>
   ON <객체명>
   TO <사용자 또는 롤 목록>
   [WITH GRANT OPTION];
```

가장 단순한 예부터 살펴보자.

```sql
-- scott 사용자에게 emp 테이블의 조회 권한을 부여
GRANT SELECT ON emp TO scott;

-- 여러 권한을 한 번에 부여
GRANT SELECT, INSERT, UPDATE ON emp TO scott;

-- 모든 권한을 부여
GRANT ALL PRIVILEGES ON emp TO scott;

-- 여러 사용자에게 동시에 부여
GRANT SELECT ON emp TO scott, hr, analyst;

-- 컬럼 단위 권한(UPDATE 시 가능)
GRANT UPDATE (sal, comm) ON emp TO scott;
```

컬럼 단위 권한은 모든 DBMS가 지원하지는 않으며, Oracle·PostgreSQL·SQL Server는 `UPDATE`와 `REFERENCES`, `INSERT` 등에서 지원한다. MySQL은 5.7 이후 컬럼 단위 `SELECT`, `INSERT`, `UPDATE` 권한을 지원한다.

시스템 권한을 부여할 때는 `ON` 절이 없다.

```sql
-- 시스템 권한 부여(Oracle 예)
GRANT CREATE SESSION TO scott;
GRANT CREATE TABLE TO scott;
GRANT CREATE VIEW, CREATE SEQUENCE TO scott;
```

### 5.2. WITH GRANT OPTION과 WITH ADMIN OPTION

권한을 부여받은 사용자가 **다시 다른 사용자에게 그 권한을 전파(재부여)** 할 수 있도록 허용하려면 권한 전파 옵션을 명시해야 한다.

- **`WITH GRANT OPTION`**: **객체 권한**에 사용. 부여받은 사용자가 같은 객체 권한을 제3자에게 다시 부여할 수 있다.
- **`WITH ADMIN OPTION`**: **시스템 권한과 롤**에 사용. 부여받은 사용자가 같은 시스템 권한 또는 롤을 제3자에게 다시 부여하거나 회수할 수 있다.

```sql
-- 객체 권한 전파
GRANT SELECT ON emp TO scott WITH GRANT OPTION;

-- 이제 scott이 hr 에게 재부여 가능
-- (scott 세션에서)
GRANT SELECT ON king.emp TO hr;

-- 시스템 권한 전파(Oracle)
GRANT CREATE TABLE TO scott WITH ADMIN OPTION;

-- 롤 전파
GRANT dev_role TO scott WITH ADMIN OPTION;
```

두 옵션의 차이를 정리하면 다음과 같다.

| 구분 | WITH GRANT OPTION | WITH ADMIN OPTION |
|---|---|---|
| 적용 대상 | 객체 권한 | 시스템 권한, 롤 |
| 재부여 가능 | 예 | 예 |
| 연쇄 회수(Cascade Revoke) | 예 — 원 부여자가 회수 시 파생된 권한도 함께 회수 | 아니오 — 파생된 권한은 유지됨 |
| 대표 DBMS | 표준 SQL, 대부분 지원 | Oracle 중심, PostgreSQL도 일부 지원 |

특히 **연쇄 회수의 차이**는 시험에서 자주 출제된다. `WITH GRANT OPTION`으로 부여된 객체 권한을 원 부여자가 `REVOKE`하면, 해당 권한을 통해 전파된 하위 권한들도 모두 자동으로 회수되지만, `WITH ADMIN OPTION`으로 부여된 시스템 권한·롤은 회수 시에도 파생된 권한이 유지된다.

### 5.3. REVOKE 문의 기본 문법

`REVOKE`는 `GRANT`와 대칭되는 구조를 가진다.

```sql
-- 객체 권한 회수의 일반 형식
REVOKE <권한 목록>
    ON <객체명>
    FROM <사용자 또는 롤 목록>
    [CASCADE | RESTRICT];
```

예시는 다음과 같다.

```sql
-- 단일 권한 회수
REVOKE SELECT ON emp FROM scott;

-- 여러 권한 동시 회수
REVOKE SELECT, INSERT, UPDATE ON emp FROM scott;

-- 시스템 권한 회수
REVOKE CREATE TABLE FROM scott;

-- 롤 회수
REVOKE dev_role FROM scott;

-- CASCADE 옵션(PostgreSQL·SQL Server 등에서)
REVOKE SELECT ON emp FROM scott CASCADE;
```

주의할 점은 다음과 같다.

- **`WITH GRANT OPTION` 자체만 회수하는 것**은 표준 SQL에서 지원하지 않으며, 권한 전체를 회수한 뒤 다시 부여해야 한다.
- **부분 회수**는 `GRANT`의 권한 목록과 동일한 수준에서만 가능하다.
- Oracle은 `CASCADE`를 명시하지 않아도 객체 권한의 경우 자동으로 연쇄 회수가 발생한다. 반면 시스템 권한은 `CASCADE`가 적용되지 않는다.

### 5.4. 사용자 생성과 비밀번호 관리

표준 SQL의 `CREATE USER`는 SQL-99 이후 규정되었으나, 벤더별로 문법 차이가 크다. 다음은 Oracle의 예이다.

```sql
-- 사용자 생성(Oracle)
CREATE USER scott
    IDENTIFIED BY tiger
    DEFAULT TABLESPACE users
    TEMPORARY TABLESPACE temp
    QUOTA 100M ON users
    PROFILE default
    PASSWORD EXPIRE
    ACCOUNT UNLOCK;

-- 접속 권한 부여(필수)
GRANT CREATE SESSION TO scott;

-- 비밀번호 변경
ALTER USER scott IDENTIFIED BY new_password;

-- 계정 잠금/해제
ALTER USER scott ACCOUNT LOCK;
ALTER USER scott ACCOUNT UNLOCK;

-- 사용자 삭제
DROP USER scott CASCADE;
```

MySQL은 `CREATE USER`가 접속 호스트를 함께 명시한다.

```sql
-- MySQL
CREATE USER 'scott'@'localhost' IDENTIFIED BY 'tiger';
CREATE USER 'scott'@'%' IDENTIFIED BY 'tiger';  -- 모든 호스트에서 접속 허용
GRANT SELECT, INSERT ON hr.emp TO 'scott'@'localhost';
FLUSH PRIVILEGES;  -- (구버전 호환용) 현대 MySQL/MariaDB에서는 GRANT/REVOKE가 즉시 반영되므로 불필요
```

> **FLUSH PRIVILEGES 주의**: `FLUSH PRIVILEGES`는 MySQL 초창기에 `mysql.user` 시스템 테이블을 `INSERT`/`UPDATE` 로 **직접 수정**했을 때 메모리에 적재된 권한 캐시를 강제로 갱신하기 위해 필요했다. 그러나 **현재는 `CREATE USER`·`GRANT`·`REVOKE`·`RENAME USER`·`DROP USER` 같은 계정 관리 문장을 쓰면 MySQL/MariaDB가 캐시를 자동으로 갱신**하므로 `FLUSH PRIVILEGES`를 따로 실행할 필요가 없다. 과거 교재·블로그 습관이 남아 있을 뿐이며, 필수 요구사항이 아니다.

PostgreSQL은 `CREATE USER`와 `CREATE ROLE`을 사실상 동등하게 취급한다.

```sql
-- PostgreSQL
CREATE ROLE scott LOGIN PASSWORD 'tiger';
-- 또는
CREATE USER scott WITH PASSWORD 'tiger';
GRANT SELECT ON emp TO scott;
```

### 5.5. 롤 기반 권한 관리(Role-Based Access Control, RBAC)

롤은 권한의 집합을 이름으로 관리하는 메커니즘이다. 사용자에게 롤을 부여하면 해당 롤이 가진 모든 권한이 자동으로 활성화된다.

```sql
-- 1) 롤 생성
CREATE ROLE dev_role;

-- 2) 롤에 권한 부여
GRANT CREATE SESSION TO dev_role;
GRANT SELECT, INSERT, UPDATE ON emp TO dev_role;
GRANT SELECT ON dept TO dev_role;
GRANT EXECUTE ON pkg_hr TO dev_role;

-- 3) 사용자에게 롤 부여
GRANT dev_role TO scott;
GRANT dev_role TO hr, analyst;

-- 4) 기본 롤 설정(Oracle)
ALTER USER scott DEFAULT ROLE dev_role;

-- 5) 롤 활성화(세션 내)
SET ROLE dev_role;

-- 6) 롤 회수
REVOKE dev_role FROM scott;

-- 7) 롤 삭제
DROP ROLE dev_role;
```

롤의 주요 장점은 다음과 같다.

1. **관리의 단순화**: 수십 개의 권한을 롤 한 번의 부여로 처리.
2. **보안 정책의 일관성**: 동일 역할의 사용자에게 항상 같은 권한이 적용됨.
3. **동적 활성화**: 세션 단위로 롤을 켜고 끌 수 있어 필요 시점에만 권한 활성화 가능.
4. **계층적 롤 구성**: 롤이 다른 롤을 상속 가능(예: `GRANT junior_dev TO senior_dev`).

Oracle은 사전 정의 롤 `CONNECT`, `RESOURCE`, `DBA` 등을 제공하지만, 최근 버전에서는 최소 권한 원칙에 맞게 축소되거나 사용이 권장되지 않는다.

### 5.6. PUBLIC 권한

`PUBLIC`은 "모든 사용자"를 의미하는 특수 키워드이다. 특정 객체를 모든 사용자가 접근할 수 있도록 할 때 사용한다.

```sql
-- 모든 사용자에게 SELECT 부여
GRANT SELECT ON system_parameters TO PUBLIC;

-- 회수
REVOKE SELECT ON system_parameters FROM PUBLIC;
```

주의할 점은 `PUBLIC`으로 부여된 권한은 **아직 존재하지 않는 미래의 사용자에게도 자동으로 적용**된다는 것이다. 즉 신규 사용자가 생성되는 순간 해당 권한을 기본으로 가진다. 이러한 특성 때문에 민감한 객체에 `PUBLIC` 권한을 주는 것은 보안상 매우 위험하며, 대부분의 운영 환경에서는 금지된다.

### 5.7. 감사(AUDIT) 개요

감사(Audit)는 **누가 언제 어떤 작업을 수행했는지 기록**하는 기능으로, DCL과 긴밀히 연관되는 보조 메커니즘이다.

```sql
-- Oracle의 감사 설정 예
AUDIT SELECT ON hr.emp BY ACCESS;
AUDIT INSERT, UPDATE, DELETE ON hr.emp BY SESSION;
AUDIT CREATE USER, DROP USER;

-- 감사 해제
NOAUDIT SELECT ON hr.emp;
```

감사는 데이터베이스 성능에 일정 부담을 주지만, 금융·의료·공공 분야 등 컴플라이언스가 중요한 환경에서 필수적이다. `BY SESSION`은 같은 세션 내 동일 작업을 한 번만 기록하며, `BY ACCESS`는 모든 개별 실행을 기록한다. Oracle 12c 이후에는 **통합 감사(Unified Auditing)** 로 대체되었고, MySQL·PostgreSQL은 플러그인이나 확장(`pgaudit`)으로 유사 기능을 제공한다.

### 5.8. 주요 DBMS별 DCL 차이

| 기능 | Oracle | MySQL | PostgreSQL |
|---|---|---|---|
| 사용자 생성 | `CREATE USER ... IDENTIFIED BY ...` | `CREATE USER 'u'@'host' IDENTIFIED BY ...` | `CREATE ROLE u LOGIN PASSWORD ...` |
| 시스템 권한 부여 | `GRANT CREATE TABLE TO u` | `GRANT CREATE ON db.* TO 'u'@'host'` | `GRANT CREATE ON DATABASE d TO u` |
| 객체 권한 부여 | `GRANT SELECT ON emp TO u` | `GRANT SELECT ON hr.emp TO 'u'@'host'` | `GRANT SELECT ON emp TO u` |
| 전파 옵션(객체) | `WITH GRANT OPTION` | `WITH GRANT OPTION` | `WITH GRANT OPTION` |
| 전파 옵션(시스템) | `WITH ADMIN OPTION` | (단일 `WITH GRANT OPTION`으로 대체) | `WITH ADMIN OPTION` |
| 사전 정의 롤 | `DBA`, `CONNECT`, `RESOURCE` | (없음) | `pg_read_all_data`, `pg_write_all_data`(14+) |
| 권한 캐시 갱신 | 즉시 반영 | 즉시 반영(과거 `FLUSH PRIVILEGES` 필요) | 즉시 반영 |
| 감사 | `AUDIT`/Unified Auditing | 감사 플러그인(Enterprise) | `pgaudit` 확장 |

MySQL은 시스템 권한과 객체 권한의 구분이 Oracle만큼 엄격하지 않으며, 스키마 단위 와일드카드(`db.*`, `*.*`)를 많이 사용한다는 점이 특징이다. PostgreSQL은 "사용자=로그인 가능한 롤"이라는 관점을 채택하므로 `CREATE USER`와 `CREATE ROLE`의 실질적 차이가 거의 없다.

### 5.9. 통합 예제: 인사 시스템의 권한 설계

다음은 가상의 인사 시스템에서 DCL을 이용해 권한 체계를 구축하는 예이다.

```sql
-- 0) 관리자로 접속한 상태에서 수행

-- 1) 사용자 생성
CREATE USER hr_admin IDENTIFIED BY admin_pwd;
CREATE USER hr_user  IDENTIFIED BY user_pwd;
CREATE USER hr_reader IDENTIFIED BY read_pwd;

-- 2) 롤 생성
CREATE ROLE hr_admin_role;
CREATE ROLE hr_user_role;
CREATE ROLE hr_reader_role;

-- 3) 시스템 권한 부여(공통)
GRANT CREATE SESSION TO hr_admin_role, hr_user_role, hr_reader_role;

-- 4) 관리자 롤에 모든 권한
GRANT ALL PRIVILEGES ON hr.emp  TO hr_admin_role;
GRANT ALL PRIVILEGES ON hr.dept TO hr_admin_role;
GRANT EXECUTE ON hr.pkg_payroll TO hr_admin_role;

-- 5) 일반 사용자 롤
GRANT SELECT, INSERT, UPDATE ON hr.emp TO hr_user_role;
GRANT SELECT ON hr.dept TO hr_user_role;
GRANT EXECUTE ON hr.pkg_payroll TO hr_user_role;

-- 6) 조회 전용 롤
GRANT SELECT ON hr.emp  TO hr_reader_role;
GRANT SELECT ON hr.dept TO hr_reader_role;

-- 7) 사용자에게 롤 부여
GRANT hr_admin_role  TO hr_admin;
GRANT hr_user_role   TO hr_user;
GRANT hr_reader_role TO hr_reader;

-- 8) 기본 롤 설정
ALTER USER hr_admin  DEFAULT ROLE hr_admin_role;
ALTER USER hr_user   DEFAULT ROLE hr_user_role;
ALTER USER hr_reader DEFAULT ROLE hr_reader_role;

-- 9) 특정 사용자의 비밀번호 만료 처리
ALTER USER hr_user PASSWORD EXPIRE;
```

이 예시는 "역할별 권한 묶음 정의 → 사용자에게 역할 부여"라는 전형적인 RBAC 패턴을 보여준다. 정책이 바뀌면 롤만 수정하면 되므로 유지보수가 간편해진다.

### 5.10. 권한의 조회

권한 정책을 운영할 때는 시스템 카탈로그에서 현재 권한 상태를 조회할 수 있어야 한다.

```sql
-- Oracle: 내 권한 조회
SELECT * FROM USER_SYS_PRIVS;
SELECT * FROM USER_TAB_PRIVS;
SELECT * FROM USER_ROLE_PRIVS;

-- Oracle: 전체 권한 조회(DBA 권한 필요)
SELECT * FROM DBA_SYS_PRIVS WHERE GRANTEE = 'SCOTT';
SELECT * FROM DBA_TAB_PRIVS WHERE GRANTEE = 'SCOTT';

-- PostgreSQL
SELECT * FROM information_schema.role_table_grants
 WHERE grantee = 'scott';

-- MySQL
SHOW GRANTS FOR 'scott'@'localhost';
```

### 5.11. 연쇄 회수 (Cascade Revoke)

SQL 의 `GRANT ... WITH GRANT OPTION` 은 권한을 **재부여 가능**하게 만든다. 이 경우 원 수여자가 권한을 회수(`REVOKE`) 할 때 **연쇄적으로** 모든 재부여 수혜자에게서도 회수된다.

**시나리오 — 3단계 권한 위임**:

```sql
-- DBA 가 A 에게 SELECT 권한과 재부여 옵션 부여
GRANT SELECT ON 사원 TO A WITH GRANT OPTION;

-- A 가 B 에게 재부여
GRANT SELECT ON 사원 TO B WITH GRANT OPTION;

-- B 가 C 에게 재부여
GRANT SELECT ON 사원 TO C;
```

권한 흐름:

```mermaid
flowchart LR
  DBA[DBA] -->|GRANT WITH GRANT OPTION| A
  A -->|GRANT WITH GRANT OPTION| B
  B -->|GRANT| C
```

**회수 시점**:

```sql
REVOKE SELECT ON 사원 FROM A CASCADE;
```

이 한 줄로 **A, B, C 모두 권한 상실** 한다. A 가 잃으면 A 에게서 받은 B 도, B 에게서 받은 C 도 권한 근거가 사라지기 때문이다.

**REVOKE 옵션 비교**:

| 옵션 | 동작 |
|---|---|
| `REVOKE ... FROM A CASCADE` | A 와 A 가 재부여한 모든 대상자의 권한을 회수 |
| `REVOKE ... FROM A RESTRICT` | A 가 재부여한 적이 있으면 **에러** 발생 — 수동으로 하위 회수 먼저 필요 |
| `REVOKE GRANT OPTION FOR ... FROM A` | **재부여 옵션만** 회수, SELECT 권한 자체는 유지 |

**주의점**:

1. **다중 경로 권한**: C 가 B 외에 **다른 경로**로도 권한을 받았다면 CASCADE REVOKE 후에도 C 는 권한 유지. 예: `DBA → C` 와 `B → C` 두 경로에서 받았다면 B→C 만 회수되고 DBA→C 는 유지.
2. **트리거·프로시저 의존**: 회수 대상 권한에 의존하는 뷰·프로시저가 있으면 **자동으로 비활성**(invalid) 상태가 됨. Oracle 의 경우 `USER_OBJECTS.STATUS = 'INVALID'`.
3. **객체 소유자 권한**: 객체 소유자는 항상 전체 권한을 가지며 REVOKE 불가.

### 5.12. 사전 정의 롤 (Predefined Role) 경고

DBMS 들은 편의를 위해 **사전 정의된 롤**을 제공한다. 대표적으로 Oracle 의 `CONNECT`, `RESOURCE`, `DBA` 가 있다. 이것들은 **편리하지만 위험** 하다.

**Oracle 사전 정의 롤의 변천**:

| 롤 | 9i 이전 | 10g | 11g+ |
|---|---|---|---|
| `CONNECT` | 8가지 권한 (CREATE SESSION, CREATE TABLE, CREATE VIEW, ...) | **CREATE SESSION 만** | CREATE SESSION 만 |
| `RESOURCE` | 8가지 권한 (CREATE TABLE, CREATE PROCEDURE, ...) + `UNLIMITED TABLESPACE` | 좌동 | 좌동 |
| `DBA` | 모든 관리 권한 | 좌동 | 좌동 |

**왜 위험한가?**:

1. **버전 간 의미 변경**: Oracle 9i 에서 `CONNECT` 는 CREATE TABLE 을 포함했으나 10g 에서 제거됐다. 같은 SQL 이 버전마다 다른 권한을 부여한다 → 이식·업그레이드 취약
2. **과잉 권한**: `RESOURCE` 는 `UNLIMITED TABLESPACE` 를 포함해 사용자가 모든 테이블스페이스를 무한정 쓸 수 있게 만든다 — 할당량 관리 무력화
3. **최소 권한 원칙 위반**: 편의상 CONNECT + RESOURCE 를 주면 세밀한 권한 제어가 불가능, 감사 어려움
4. **Oracle 공식 비권장**: Oracle 문서에서 **사전 정의 롤 사용을 지양**하고, 필요한 권한만 명시적으로 부여하라고 권고

**권장 대안**:

```sql
-- 비권장
GRANT CONNECT, RESOURCE TO 사용자;

-- 권장 — 필요한 최소 권한만 직접 부여
GRANT CREATE SESSION TO 사용자;
GRANT CREATE TABLE TO 사용자;
GRANT CREATE VIEW TO 사용자;
ALTER USER 사용자 QUOTA 100M ON USERS;
```

**PostgreSQL 의 경우**: `pg_read_all_data`, `pg_write_all_data`, `pg_monitor` 같은 롤이 있지만 각각 범위가 **문서화되어 있고 변경되지 않는다**. 대체로 안전.

**시험 포인트**: "Oracle 의 CONNECT 롤에는 어떤 권한이 포함되는가?" 는 **버전 의존적** 질문이라 정답이 모호하다. 최신(11g+)에서는 **CREATE SESSION 하나** 만 기억.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

정처산기 필기 데이터베이스 활용 과목에서 DCL은 **필수 출제 영역**이며 20문제 중 평균 1~2문제가 고정적으로 출제된다. 빈출 포인트는 다음과 같다.

1. **SQL 분류 구분 문제**
    - "다음 중 DCL에 속하는 SQL 명령어가 아닌 것은?" 형태로 `GRANT`, `REVOKE`, `COMMIT`, `CREATE`, `INSERT` 등을 섞어 출제. 표준 분류 기준에서 DCL은 `GRANT`/`REVOKE`이며, `COMMIT`/`ROLLBACK`/`SAVEPOINT`는 TCL임을 기억해야 한다. 단, 일부 교재는 TCL을 DCL의 하위로 포함시키므로 문항 전체 맥락을 확인해야 한다.
2. **GRANT/REVOKE 문법의 빈칸 채우기**
    - "GRANT SELECT ___ emp ___ scott" 같은 형태에서 `ON`, `TO`의 위치를 묻는다. `GRANT <권한> ON <객체> TO <사용자>` 형태를 반드시 암기.
3. **WITH GRANT OPTION의 의미**
    - "GRANT SELECT ON emp TO scott WITH GRANT OPTION 의 효과는?" — 권한을 부여받은 사용자가 다시 다른 사용자에게 재부여 가능하다는 점, 그리고 원 부여자가 회수하면 연쇄 회수된다는 점.
4. **WITH ADMIN OPTION과의 차이**
    - "시스템 권한이나 롤을 재부여 가능하도록 하려면 어떤 옵션을 사용하는가?" — `WITH ADMIN OPTION`.
5. **객체 권한 vs 시스템 권한**
    - `CREATE TABLE`, `CREATE SESSION`은 시스템 권한, `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `EXECUTE`, `REFERENCES`는 객체 권한.
6. **PUBLIC**
    - "모든 사용자에게 권한을 부여할 때 사용하는 키워드는?" — `PUBLIC`.
7. **REVOKE 시 CASCADE의 동작**
    - 연쇄 회수의 개념과, 회수 시 함께 사라지는 파생 권한.
8. **DCL과 TCL의 구분**
    - 이는 학계와 업계 관점이 혼재하는 영역이므로 문항의 의도를 파악해야 한다. 정처산기 표준 분류에서는 권한 제어만 DCL로 본다.

**시험 팁**

- 선택지에 `INSERT`, `UPDATE`, `SELECT` 등이 있으면 DML과 혼동하지 말 것. DML의 `INSERT`와 DCL에서 권한의 대상인 `INSERT`는 다른 맥락이다.
- `GRANT`의 목적어가 "권한"인지 "롤"인지에 따라 문법이 달라지므로 구분해야 한다.
- 약어 암기: **D**CL = **D**ata **C**ontrol Language = 접근 제**어**.

### 6.2. 실무 활용

실무에서 DCL은 단순한 SQL 문법을 넘어서 **보안 거버넌스**의 핵심 도구이다.

- **개발·운영 환경 분리**: 개발자에게는 개발 DB의 DDL 권한을, 운영 DB에는 조회 권한만 부여한다.
- **최소 권한의 원칙 적용**: 배치 작업용 서비스 계정에는 정확히 필요한 테이블·컬럼에만 권한을 부여하고, 애플리케이션 계정은 실행할 프로시저만 `EXECUTE` 권한을 가지게 한다.
- **감사 대응**: 금융·의료 등 규제 산업에서는 감사 로그와 권한 변경 이력이 법적 증거가 되므로, DCL 이력은 별도 저장소에 백업한다.
- **CI/CD 파이프라인 통합**: 권한 설정을 코드(Infrastructure as Code)로 관리하여 버전 관리하고, 롤백 가능하게 한다. 예: Flyway, Liquibase 마이그레이션 스크립트.
- **장애 격리**: 특정 롤에만 성능 영향이 큰 권한(예: `SELECT ANY TABLE`)을 부여하여 사고 발생 시 영향 범위를 제한한다.

## 7. 자주 틀리는 점 · 암기 포인트

- **DCL vs TCL**: 권한 제어는 DCL, 트랜잭션 제어는 TCL. 다만 일부 교재는 TCL을 DCL의 일부로 분류한다. 정처산기에서는 대부분 **권한 제어만 DCL**로 본다.
- **GRANT와 REVOKE의 전치사**: `GRANT ... TO`, `REVOKE ... FROM` — 방향이 반대.
- **WITH GRANT OPTION vs WITH ADMIN OPTION**: 전자는 **객체 권한**, 후자는 **시스템 권한·롤**. 둘 다 "재부여 가능"이라는 점은 같지만 **연쇄 회수의 동작**이 다르다.
- **PUBLIC**은 "모든 사용자"를 의미하는 특수 대상. 권한 부여·회수가 가능한 롤과 유사하게 취급된다.
- **GRANT의 대상**: 권한, 롤, 또는 둘 모두. 롤은 `WITH ADMIN OPTION`으로 전파.
- **객체 권한 목록 암기**: S I U D R E — **S**elect, **I**nsert, **U**pdate, **D**elete, **R**eferences, **E**xecute.
- **시스템 권한 목록 암기**: `CREATE SESSION`(접속), `CREATE TABLE`, `CREATE VIEW`, `CREATE USER`, `DROP ANY TABLE` 등 `CREATE`/`DROP`/`ALTER ANY` 패턴.
- **CASCADE 회수**: 객체 권한은 자동 연쇄 회수, 시스템 권한은 연쇄 회수 없음.
- **권한 확인 우선순위**: 직접 권한 → 롤을 통한 권한 → PUBLIC 권한.
- **MySQL의 `FLUSH PRIVILEGES`**: 과거 버전에서는 수동 갱신이 필요했으나, 현재는 대부분 자동 반영.

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 DCL(Data Control Language)에 해당하는 SQL 명령어만을 모두 고른 것은?

보기: `SELECT`, `GRANT`, `REVOKE`, `INSERT`, `COMMIT`, `ALTER`

① `SELECT`, `INSERT`  
② `GRANT`, `REVOKE`  
③ `GRANT`, `REVOKE`, `COMMIT`  
④ `ALTER`, `GRANT`, `REVOKE`  

**[정답]** ②  
**해설:** DCL은 데이터 접근 권한을 제어하는 명령어이며 표준 SQL 분류에서 `GRANT`와 `REVOKE`가 이에 해당한다. `SELECT`·`INSERT`는 DML, `ALTER`는 DDL, `COMMIT`은 TCL이다. 일부 교재가 `COMMIT`을 DCL로 분류하기도 하지만, 정처산기 표준 분류에서는 TCL로 구분하므로 정답은 ②이다.

### 문제 2 (4지선다)

`GRANT SELECT ON emp TO scott WITH GRANT OPTION;` 을 실행했을 때의 효과로 가장 옳은 것은?

① scott 사용자만 emp 테이블을 조회할 수 있으며, 다른 사용자에게 권한을 전파할 수 없다.  
② scott 사용자는 emp 테이블을 조회할 수 있고, 받은 SELECT 권한을 다른 사용자에게 다시 부여할 수 있다.  
③ scott 사용자는 emp 테이블의 모든 데이터를 수정할 수 있다.  
④ scott 사용자에게 `CREATE TABLE` 시스템 권한이 함께 부여된다.  

**[정답]** ②  
**해설:** `WITH GRANT OPTION`은 **객체 권한의 재부여**를 허용하는 옵션이다. scott은 emp 테이블의 `SELECT` 권한을 가지며, 이를 다시 다른 사용자에게 `GRANT`할 수 있다. 이후 원 부여자가 scott으로부터 권한을 회수하면 scott이 전파한 권한도 연쇄 회수(Cascade Revoke)된다. ③은 UPDATE가 포함되지 않았으므로 틀리고, ④는 시스템 권한과 무관하다.

### 문제 3 (4지선다)

다음 중 시스템 권한(System Privilege)에 해당하지 **않는** 것은?

① `CREATE SESSION`  
② `CREATE TABLE`  
③ `SELECT ANY TABLE`  
④ `EXECUTE`  

**[정답]** ④  
**해설:** 시스템 권한은 데이터베이스 전역에 걸쳐 행사 가능한 권한으로, 주로 `CREATE`·`ALTER`·`DROP`·`ANY` 등의 키워드로 구성된다. `CREATE SESSION`, `CREATE TABLE`, `SELECT ANY TABLE`은 모두 시스템 권한이다. `EXECUTE`는 특정 프로시저·함수·패키지에 대한 객체 권한이므로 시스템 권한이 아니다.

### 문제 4 (약술형)

**문항:** `WITH GRANT OPTION`과 `WITH ADMIN OPTION`의 차이를 3가지 이상 설명하시오.

**[정답]**

1. **적용 대상의 차이**: `WITH GRANT OPTION`은 **객체 권한(Object Privilege)** 에 사용되며, `WITH ADMIN OPTION`은 **시스템 권한(System Privilege)** 과 **롤(Role)** 에 사용된다.
2. **회수 시의 동작 차이**: `WITH GRANT OPTION`으로 부여된 권한은 원 부여자가 회수하면 **파생된 권한도 연쇄 회수(Cascade Revoke)** 된다. 반면 `WITH ADMIN OPTION`으로 부여된 시스템 권한·롤은 원 부여자가 회수해도 **파생된 권한은 유지**된다.
3. **재부여의 범위**: 두 옵션 모두 제3자에게 같은 권한을 재부여할 수 있지만, `WITH ADMIN OPTION`은 추가로 **회수(REVOKE)의 권한**까지 부여한다. 즉 파생된 권한 수여자도 동일 권한을 회수할 수 있다.
4. **표준 규정**: `WITH GRANT OPTION`은 SQL-86부터 표준에 정의되었고, `WITH ADMIN OPTION`은 SQL-99의 표준 롤과 함께 공식화되었다.

이 차이로 인해 민감한 권한은 `WITH GRANT OPTION`을 쓰면 원 부여자가 언제든 파생 권한까지 되돌릴 수 있으므로 안전성이 높고, `WITH ADMIN OPTION`은 권한 위임을 항구화해야 할 때 사용한다.

### 문제 5 (약술형)

**문항:** 다음 요구사항을 만족하는 DCL 문장을 작성하시오.
(a) `dev_role`이라는 롤을 새로 만든다.
(b) `dev_role`에 `emp` 테이블에 대한 `SELECT`, `INSERT`, `UPDATE` 권한을 부여한다.
(c) `scott` 사용자에게 `dev_role`을 부여한다.
(d) 이후 `scott` 사용자로부터 `dev_role`을 다시 회수한다.

**[정답]**

```sql
-- (a) 롤 생성
CREATE ROLE dev_role;

-- (b) 롤에 객체 권한 부여
GRANT SELECT, INSERT, UPDATE ON emp TO dev_role;

-- (c) 사용자에게 롤 부여
GRANT dev_role TO scott;

-- (d) 사용자로부터 롤 회수
REVOKE dev_role FROM scott;
```

**해설:** 롤 기반 권한 관리의 전형적인 작업 흐름이다. 먼저 `CREATE ROLE`로 권한의 묶음을 만들고, `GRANT`로 권한을 롤에 부여한 뒤, 다시 `GRANT`로 사용자에게 롤을 할당한다. 회수 시 `REVOKE <롤명> FROM <사용자>` 형식을 사용한다. 권한을 직접 사용자에게 부여하지 않고 롤을 거치는 이유는 정책 변경 시 롤만 수정하면 모든 관련 사용자에게 자동으로 반영되기 때문이다. 만약 scott이 `dev_role`을 다른 사용자에게 재부여할 수 있어야 한다면 `WITH ADMIN OPTION`을 추가해야 한다.

## 관련 항목

- [이전: DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
- [다음: TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
- **같은 중영역 항목**:
  - [DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
  - [DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
  - [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
