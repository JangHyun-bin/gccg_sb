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

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 부록은 데이터 제어어(Data Control Language, DCL)의 이해를 심화하기 위해 PostgreSQL 공식 문서, TTA 정보통신용어사전, GeeksforGeeks 등 외부 권위자료를 발췌·번역·종합한다. §1~§8 본문이 Oracle 중심의 권한 관리 문법과 정처산기 출제 포인트에 초점을 맞추었다면, §9에서는 **PostgreSQL 역할(Role) 모델·트랜잭션 경계·ISO/IEC 9075 표준·역할 기반 접근 제어(Role-Based Access Control, RBAC) 이론·감사(Audit) 프레임워크**를 보강한다.

### 9.1 PostgreSQL·TTA 공식 자료 발췌

DCL 은 단순한 `GRANT`/`REVOKE` 문법을 넘어 **트랜잭션 경계·저장 프로시저(Stored Procedure)·시스템 카탈로그**와 유기적으로 결합한다. 다음은 권위자료 네 건의 핵심 발췌·번역이다.

> **PostgreSQL 18 Documentation — 3.4 Transactions** (PostgreSQL 공식 튜토리얼 3.4절 발췌·번역)
>
> 트랜잭션(Transaction)은 모든 데이터베이스 시스템의 근본 개념이다. 핵심 요점은 트랜잭션이 여러 단계(step)를 **하나의 전부-또는-전무(all-or-nothing)** 연산으로 묶는다는 것이다. 단계 사이의 중간 상태는 동시 실행 중인 다른 트랜잭션에 보이지 않으며, 완료를 막는 장애가 발생하면 단계들은 데이터베이스에 어떤 영향도 주지 않는다. PostgreSQL 에서 트랜잭션은 SQL 명령들을 `BEGIN` 과 `COMMIT` 으로 둘러싸 구성한다. 중간에 `ROLLBACK` 을 발행하면 지금까지의 모든 갱신이 취소된다. PostgreSQL 은 모든 SQL 문을 트랜잭션 내에서 실행한다고 간주하며, `BEGIN` 을 명시하지 않으면 개별 문 각각에 암시적 `BEGIN` 과 (성공 시) `COMMIT` 이 자동으로 감싸진다.
>
> *원문: "Transactions are a fundamental concept of all database systems. The essential point of a transaction is that it bundles multiple steps into a single, all-or-nothing operation. ... In PostgreSQL, a transaction is set up by surrounding the SQL commands of the transaction with BEGIN and COMMIT commands."*

이 발췌는 **DCL 과 TCL 의 구분**이라는 정처산기 출제 포인트를 재확인한다. `GRANT`/`REVOKE` 같은 권한 변경 문장도 트랜잭션 블록 내에서 실행될 수 있으며, `ROLLBACK` 시 함께 되돌려진다는 점이 PostgreSQL·Oracle 에서 모두 보장된다(Oracle 은 DDL 류 문장에 **암시적 COMMIT** 이 걸리지만 `GRANT`/`REVOKE` 는 DCL 이므로 동작이 다르다). [PostgreSQL 18 Tutorial 3.4]

> **PostgreSQL 18 Documentation — Chapter 41 PL/pgSQL (SQL Procedural Language)** (PostgreSQL 공식 매뉴얼 41장 목차 발췌·번역)
>
> PL/pgSQL 은 SQL 을 확장하는 **절차적 언어(SQL Procedural Language)** 이다. 챕터는 41.1 개요, 41.2 구조, 41.3 선언, 41.4 표현식, 41.5 기본 문장, 41.6 제어 구조, 41.7 커서, **41.8 트랜잭션 관리(Transaction Management)**, 41.9 오류와 메시지, 41.10 트리거 함수, 41.11 내부 동작, 41.12 개발 팁, 41.13 Oracle PL/SQL 로부터의 이식(Porting) 으로 구성된다. 특히 41.10 트리거 함수는 데이터 변경 트리거(Triggers on Data Changes)와 이벤트 트리거(Triggers on Events)를 분리한다.
>
> *원문: "Chapter 41. PL/pgSQL — SQL Procedural Language ... 41.8 Transaction Management, 41.10 Trigger Functions (41.10.1 Triggers on Data Changes, 41.10.2 Triggers on Events)"*

PL/pgSQL 은 `EXECUTE` 객체 권한을 부여받은 사용자가 저장 프로시저(Stored Procedure)를 호출하여 간접적으로 테이블 데이터를 수정할 수 있게 한다. 즉 `SELECT`/`INSERT`/`UPDATE` 를 직접 부여하지 않더라도 **프로시저를 통한 간접 접근**이 가능하며, 이는 **보안 정의 함수(Security Definer Function)** 로 세밀하게 제어된다(§9.5.2 참조). [PostgreSQL 18 Manual Ch 41]

> **TTA 정보통신용어사전 — SQL (ISO/IEC 9075)** (한국정보통신기술협회 용어사전 발췌)
>
> 구조화된 질의 언어(Structured Query Language, SQL)는 관계형 데이터베이스 관리 시스템(RDBMS) 또는 관계형 데이터 스트림 관리 시스템(RDSMS)의 조작과 관리를 위한 표준 질의 언어이다. 1970년대에 미국 IBM 사가 최초로 개발하였으며, 국제 표준으로 채택된 이후 **ISO/IEC JTC 1 SC32 Data Management and Interchange WG3** 에서 지속적인 개정과 보완을 담당한다. ISO/IEC 국제 표준화 기구에서는 약어가 아닌 고유 명사 "시퀼(SQL)"을 사용하여 ISO/IEC 9075 로 국제 표준화하였다. SQL 은 용도에 따라 DDL, DML, **데이터 접근 제어어(DCL: Data Control Language — 데이터베이스에 대한 접근 권한을 부여하고 회수하는 작업을 수행하는 언어. 데이터의 보안, 무결성, 회복 등을 정의하는 데 사용)**, TCL(DCL 에서 `COMMIT`, `ROLLBACK` 연산만을 별도로 분리한 언어)로 나눈다.
>
> *원문: "데이터 접근 제어어(DCL: data control language): 데이터베이스에 대한 접근 권한을 부여하고 회수하는 작업을 수행하는 언어. 데이터의 보안, 무결성, 회복 등을 정의하는 데 사용한다."*

TTA 는 정처산기 표준 용어의 공식 근거이다. 여기서 **TCL 이 DCL 의 하위집합으로 출발했다**는 역사적 관점이 확인된다. 따라서 일부 교재가 `COMMIT`/`ROLLBACK` 을 DCL 로 분류하는 것은 근거가 있으나, 현행 ISO/IEC 9075 와 정처산기 출제기준은 **별도 분리**한다. [TTA 용어사전 word_seq: 056898-4]

> **GeeksforGeeks — Introduction to DBMS** (DBMS 튜토리얼 "Database Languages" 절 발췌·번역, 2026-04-17 최종 갱신)
>
> 데이터베이스 언어(Database Languages)는 데이터베이스 내에서 데이터를 **정의·조작·제어**하기 위해 사용되는 특화된 명령·지시어 집합이다. 각 언어 유형은 데이터의 효율적 저장·검색·보안을 보장하는 고유 역할을 수행한다. 주요 언어로는 (1) **DDL** — `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `COMMENT`, `RENAME`; (2) **DML** — `INSERT`, `UPDATE`, `DELETE`, `MERGE`, `CALL`, `EXPLAIN PLAN`, `LOCK TABLE`; (3) **DCL — 접근 권한을 관리하여 데이터 보안을 보장하고, 데이터베이스에서 특정 행위를 수행할 수 있는 자를 통제. `GRANT`(사용자에게 특정 특권 부여 — 예: SELECT, INSERT), `REVOKE`(이전에 부여된 권한을 회수)**; (4) **TCL** — `ROLLBACK`, `COMMIT`, `SAVEPOINT`; (5) **DQL** — `SELECT`.
>
> *원문: "DCL commands manage access permissions, ensuring data security by controlling who can perform certain actions on the database. GRANT: Provides specific privileges to a user (e.g., SELECT, INSERT). REVOKE: Removes previously granted permissions from a user."*

GfG 는 대중적 설명 자료로서 DCL 을 **권한 관리 + 보안** 역할로 간명하게 정의한다. 특히 DML(`LOCK TABLE`)과 DCL(`GRANT`/`REVOKE`) 의 경계가 벤더·교재마다 다름을 시사한다. [GeeksforGeeks DBMS Introduction, 2026-04-17]

### 9.2 SQL 표준 진화와 DCL — ISO/IEC 9075

DCL 은 1970년대 IBM Sequel 에서 출발했으나 `GRANT`/`REVOKE` 문법이 공식화된 것은 **SQL-86 표준(ANSI X3.135-1986, ISO 9075:1987)** 부터이다. 이후 SQL 표준은 다음과 같이 진화했다.

- **SQL-86 (ANSI)**: 최초 표준화. `GRANT <privilege> ON <table> TO <user>` 기본 문법 규정. 권한은 `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES` 의 5종.
- **SQL-89 (ISO 9075:1989)**: Integrity Enhancement Feature — 무결성 제약이 DCL 과 연동. `REFERENCES` 권한의 의미(외래키 생성 허가) 명확화.
- **SQL-92 (ISO/IEC 9075:1992)**: `WITH GRANT OPTION` 의 연쇄 회수 의미 정비, Schema 권한 추가. Information Schema(`information_schema.role_table_grants` 등) 표준화.
- **SQL:1999 (ISO/IEC 9075:1999)**: **SQL/Schemata 표준 롤(Standard Role)** 공식 정의. `CREATE ROLE`/`DROP ROLE` 표준화. `WITH ADMIN OPTION` 키워드 도입. PSM(Persistent Stored Module — 저장 프로시저)의 `EXECUTE` 권한 규정.
- **SQL:2003 (ISO/IEC 9075:2003)**: OLAP 확장(Window 함수). DCL 본체 변화는 미미.
- **SQL:2008**: `TRUNCATE` 객체 권한 명시. `GRANT ... ON SCHEMA <schema>` 형식의 스키마 단위 부여 확장.
- **SQL:2011**: 시간대(Temporal) 테이블 관련 권한 보완. 시스템 버전 테이블(System-Versioned Table)의 감사 연계.
- **SQL:2016 (ISO/IEC 9075:2016)**: **Row Pattern Recognition**(`MATCH_RECOGNIZE`) 추가. JSON 기능이 DCL 과 직결되지는 않으나, 함수별 `EXECUTE` 권한 체계가 확장됨.
- **SQL:2023 (ISO/IEC 9075:2023)**: 가장 최근 개정. Multi-dimensional array, Property graph query. DCL 측면에서는 role hierarchy(계층적 롤)의 엄밀화와 `CURRENT_ROLE`·`SESSION_ROLE` 의 표현식 확장이 반영되었다.

**ACID 트랜잭션과 DCL 의 관계**: Edgar F. Codd 가 1970년 관계 모델을 제안한 뒤, Jim Gray 가 1981년 **ACID 속성(Atomicity·Consistency·Isolation·Durability)** 을 정식화했다. DCL 의 권한 변경 문장은 보통 **트랜잭션 내에서 실행**되며, PostgreSQL 은 `ROLLBACK` 으로 취소 가능하다(Oracle 은 `GRANT`/`REVOKE` 가 암시적으로 커밋되지 않지만, DDL 과 달리 즉시 반영된다는 점에서 벤더마다 차이가 있다). SQL 표준 격리 수준은 `READ UNCOMMITTED`/`READ COMMITTED`/`REPEATABLE READ`/`SERIALIZABLE` 의 4단계로 정의되며, DCL 의 권한 조회도 이 격리 수준 하에서 이루어진다.

**벤더별 확장**: 표준 SQL 이 정의하지 않은 부분은 벤더가 독자 확장한다.

- **PL/SQL (Oracle)**: Ada 언어 기반 절차 언어. `CREATE PROCEDURE`/`CREATE PACKAGE` 를 통해 권한 캡슐화. `AUTHID DEFINER` vs `AUTHID CURRENT_USER` 로 실행 시 권한 컨텍스트 결정.
- **T-SQL (Microsoft SQL Server)**: `EXECUTE AS` 절로 권한 위임. Schema-Object 이원화.
- **PL/pgSQL (PostgreSQL)**: PostgreSQL 공식 매뉴얼 41장에 기술. `SECURITY DEFINER` 함수로 호출자 권한과 무관하게 작성자 권한으로 실행. [PostgreSQL 18 Ch 41]

**DCL 의 다섯 가지 역할**: DCL 은 단순히 권한 부여/회수 문법에 그치지 않는다. 데이터베이스 시스템 전체에서 DCL 이 담당하는 역할을 요약하면 다음과 같다. (1) **접근 통제(Access Control)** — 누가 어떤 객체에 어떤 연산을 할 수 있는지 결정, (2) **데이터 보안(Data Security)** — 민감 정보의 노출 차단(예: 급여 컬럼을 특정 롤만 조회), (3) **데이터 무결성(Data Integrity)** — 무단 수정 방지를 통한 값의 신뢰성 보장(TTA 용어사전 정의의 "무결성" 항목), (4) **책임 추적(Accountability)** — 감사 로그와 결합한 행위자 식별, (5) **컴플라이언스(Compliance)** — GDPR·HIPAA·PCI DSS 같은 규제 요구의 기술적 구현. 이 다섯 역할이 **보안 거버넌스의 최소 단위**로 맞물려 작동한다.

[ISO/IEC 9075:2023, GeeksforGeeks DBMS Intro, TTA 용어사전]

### 9.3 접근 제어 모델 비교 — GRANT/REVOKE·RBAC·DAC·MAC·ABAC

DCL 의 `GRANT`/`REVOKE` 는 **임의 접근 제어(Discretionary Access Control, DAC)** 모델을 구현한다. 객체의 소유자(Owner)가 임의로 다른 사용자에게 권한을 부여·회수할 수 있기 때문이다. 그러나 조직 규모가 커지고 규제 요구가 강해지면 DAC 만으로는 한계가 있으며, 이를 보완하는 여러 모델이 존재한다.

| 모델 | 영문 | 권한 결정 주체 | 대표 예 | DCL 매핑 | 장점 | 단점 |
|---|---|---|---|---|---|---|
| DAC | Discretionary Access Control | 객체 소유자 | Unix `chmod`, SQL `GRANT`/`REVOKE` | 직접적 매핑 (`GRANT SELECT ON t TO u`) | 유연·단순 | 트로이 목마·권한 누수 취약 |
| MAC | Mandatory Access Control | 시스템 보안 정책 | SELinux, Bell-LaPadula, 군사 등급 | Oracle Label Security (OLS) — 행 단위 라벨 | 강한 보안, 정책 중앙화 | 유연성 낮음, 구현 복잡 |
| RBAC | Role-Based Access Control | 역할(Role) 관리자 | ANSI INCITS 359-2004, ISO/IEC 10181-3 | `CREATE ROLE`/`GRANT role TO user` | 대규모 관리 용이 | 역할 폭증(Role Explosion) |
| ABAC | Attribute-Based Access Control | 속성 기반 정책 엔진 | NIST SP 800-162, XACML 3.0 | PostgreSQL RLS + `current_user` 결합 | 세밀·동적 | 정책 디버깅 어려움 |
| RuBAC | Rule-Based Access Control | 규칙 엔진 | 방화벽 룰, DB 트리거 | AFTER LOGON 트리거 | 상황적응 | 성능 부담 |

**ANSI INCITS 359-2004 RBAC 참조 모델**: 미국 표준(후에 ISO/IEC 10181-3 과 정합)은 RBAC 을 **Core RBAC → Hierarchical RBAC → Constrained RBAC (Static SoD → Dynamic SoD)** 의 네 단계로 정의한다. Core 는 사용자·롤·권한·세션을 정의하고, Hierarchical 은 롤 간 상속을 도입하며, Constrained 는 **책임 분리(Separation of Duties, SoD)** 를 정적(상호 배타 롤 할당 금지)·동적(한 세션 내 동시 활성화 금지)으로 강제한다. [ANSI INCITS 359-2004]

실제 DBMS 에서는 이 모델들이 **혼합**된다. 예를 들어 PostgreSQL 은 기본적으로 DAC(`GRANT`/`REVOKE`) 이나, Row-Level Security(RLS)와 정책(Policy) 을 결합하면 ABAC 수준의 제어가 가능하다.

```sql
-- PostgreSQL Row-Level Security 예
ALTER TABLE emp ENABLE ROW LEVEL SECURITY;

CREATE POLICY emp_dept_policy ON emp
    FOR ALL
    TO dept_manager
    USING (dept_no = current_setting('app.dept_no')::int);
```

위 예에서 `dept_manager` 롤을 부여받은 사용자는 세션 설정(`app.dept_no`)과 일치하는 행만 볼 수 있다. 이는 DCL 의 `GRANT SELECT` 을 세밀화한 행 단위 제어이다. [PostgreSQL 18 Manual Ch 5.8 Row Security Policies]

### 9.4 신규 Mermaid 다이어그램 5종

#### 9.4.1 DAC/MAC/RBAC/ABAC 접근 제어 모델 분류

네 가지 주요 접근 제어 모델의 결정 주체와 관계를 비교한다. DCL 의 `GRANT`/`REVOKE` 는 기본적으로 DAC 에 속하며, PostgreSQL·Oracle 은 여기에 롤(RBAC) 과 RLS/Policy(ABAC) 를 쌓아 올린다.

```mermaid
flowchart TD
    AC["접근 제어(Access Control)"] --> DAC["DAC<br/>Discretionary<br/>(소유자 결정)"]
    AC --> MAC["MAC<br/>Mandatory<br/>(시스템 정책)"]
    AC --> RBAC["RBAC<br/>Role-Based<br/>(역할 기반)"]
    AC --> ABAC["ABAC<br/>Attribute-Based<br/>(속성 기반)"]
    DAC --> DAC1["SQL GRANT/REVOKE"]
    DAC --> DAC2["Unix chmod"]
    MAC --> MAC1["Bell-LaPadula<br/>(기밀성)"]
    MAC --> MAC2["Biba<br/>(무결성)"]
    MAC --> MAC3["Oracle Label<br/>Security"]
    RBAC --> RBAC1["ANSI INCITS<br/>359-2004"]
    RBAC --> RBAC2["CREATE ROLE<br/>GRANT role TO user"]
    ABAC --> ABAC1["NIST SP 800-162"]
    ABAC --> ABAC2["PostgreSQL RLS<br/>+ Policy"]
    ABAC --> ABAC3["XACML 3.0"]
```

다이어그램은 **DCL 이 DAC 의 구현이면서 RBAC 을 확장으로 수용**한다는 것을 시각화한다. Oracle Label Security(OLS)는 MAC 성격을, PostgreSQL RLS 는 ABAC 성격을 DBMS 내부에 내재화한 사례이다.

#### 9.4.2 PostgreSQL 역할(Role) 상속 계층

PostgreSQL 은 사용자(User)와 그룹(Group)을 **단일 개념인 Role** 로 통합한다. 9.0 이전에는 `CREATE USER`/`CREATE GROUP` 이 분리되어 있었으나, 9.0 이후부터는 `CREATE ROLE` 로 일원화되며 `LOGIN` 속성 유무가 "로그인 가능한 역할(User-like)" 과 "그룹 역할(Group-like)" 을 구분한다. 역할은 다른 역할을 **상속**(inherit)할 수 있다.

```mermaid
flowchart TD
    superuser["postgres<br/>(SUPERUSER)"] --> dba_role["dba_role<br/>(NOLOGIN)"]
    dba_role --> dev_role["dev_role<br/>(NOLOGIN)"]
    dba_role --> ops_role["ops_role<br/>(NOLOGIN)"]
    dev_role --> reader_role["reader_role<br/>(NOLOGIN)"]
    ops_role --> monitor_role["monitor_role<br/>(NOLOGIN)"]
    dev_role --> alice["alice<br/>(LOGIN)"]
    dev_role --> bob["bob<br/>(LOGIN)"]
    reader_role --> chris["chris<br/>(LOGIN)"]
    monitor_role --> dana["dana<br/>(LOGIN)"]
    reader_role -.->|"SELECT ON emp, dept"| obj1["테이블 권한"]
    dev_role -.->|"INSERT, UPDATE ON emp"| obj1
    ops_role -.->|"pg_read_all_settings"| obj2["시스템 권한"]
```

이 구조에서 `alice` 는 `dev_role` 의 모든 권한(자기 자신 + 상속받은 `reader_role` 의 SELECT)을 자동 획득한다. 역할 탈퇴는 `REVOKE dev_role FROM alice` 한 줄로 끝난다. [PostgreSQL 18 Manual Ch 22 Database Roles]

#### 9.4.3 SQL 표준 진화 타임라인과 DCL 도입

DCL 의 주요 문법은 SQL 표준 개정마다 조금씩 확장되었다. 각 표준이 도입한 DCL 관련 기능을 타임라인으로 정리한다.

```mermaid
timeline
    title "SQL 표준 진화와 DCL 핵심 변화"
    1970 : "Codd 관계 모델 제안"
    1974 : "IBM SEQUEL (SQL 전신)"
    1979 : "Oracle v2 — 최초 상용 SQL"
    1981 : "Jim Gray ACID 속성 정식화"
    1986 : "SQL-86 : GRANT/REVOKE 공식화"
    1989 : "SQL-89 : REFERENCES 권한 정비"
    1992 : "SQL-92 : WITH GRANT OPTION 연쇄"
    1999 : "SQL:1999 : CREATE ROLE·WITH ADMIN OPTION"
    2003 : "SQL:2003 : OLAP Window 함수"
    2008 : "SQL:2008 : TRUNCATE 권한·GRANT ON SCHEMA"
    2011 : "SQL:2011 : Temporal 테이블 권한"
    2016 : "SQL:2016 : Row Pattern Recognition"
    2023 : "SQL:2023 : Role Hierarchy 엄밀화"
```

DCL 의 핵심인 `GRANT`/`REVOKE` 는 SQL-86 에서 최초 표준화된 이래 30년이 넘도록 골격은 유지되며, 롤 개념이 SQL:1999 에서 추가되고 SQL:2023 에서 계층이 엄밀화된 점이 가장 중요한 이정표이다. [ISO/IEC 9075 series]

#### 9.4.4 GRANT/REVOKE 실행 시 시스템 카탈로그·권한 캐시 흐름

DCL 문이 실행되면 DBMS 는 시스템 카탈로그(System Catalog)에 권한을 기록하고, 이후 SQL 실행마다 캐시를 조회한다. 트랜잭션 경계와의 상호 작용도 중요하다.

```mermaid
sequenceDiagram
    participant DBA as 관리자
    participant Parser as 파서·실행기
    participant Cat as 시스템 카탈로그<br/>(pg_authid/pg_class)
    participant Cache as 권한 캐시<br/>(syscache)
    participant WAL as WAL(Write-Ahead Log)
    participant User as 일반 사용자

    DBA->>Parser: "BEGIN;"
    DBA->>Parser: "GRANT SELECT ON emp TO dev_role;"
    Parser->>Cat: "pg_class.relacl 갱신"
    Cat->>WAL: "변경 기록"
    WAL-->>Cat: "flush OK"
    Cat-->>Parser: "행 갱신 완료"
    DBA->>Parser: "COMMIT;"
    Parser->>Cache: "invalidation 메시지 broadcast"
    Cache-->>Parser: "모든 백엔드 캐시 무효화"
    Parser-->>DBA: "COMMIT OK"

    User->>Parser: "SELECT * FROM emp;"
    Parser->>Cache: "권한 확인(user → dev_role → emp.SELECT)"
    Cache-->>Parser: "허용"
    Parser->>Cat: "실제 데이터 조회"
    Cat-->>User: "결과"
```

PostgreSQL 의 경우 `pg_class.relacl`(Table ACL)과 `pg_authid`(Role ID) 카탈로그에 권한이 저장되며, 트랜잭션 커밋 시 **무효화 메시지(Invalidation Message)** 가 모든 백엔드 프로세스에 전파되어 `syscache`(시스템 캐시)를 갱신한다. 커밋 전에는 다른 세션이 변경을 보지 못한다(ACID 의 Isolation). [PostgreSQL 18 Ch 51.1.1 System Catalog Declarations, Ch 3.4 Transactions]

#### 9.4.5 감사(Audit) 파이프라인 — 권한·접근 로그 체인

DCL 의 권한 부여·회수 이력과 권한을 행사한 사용자의 접근 이력을 함께 기록해야 규제 준수(Compliance)가 가능하다. 일반적 감사 파이프라인은 다음과 같다.

```mermaid
flowchart LR
    subgraph "Database 내부"
        A["SQL 실행<br/>(GRANT/SELECT/UPDATE)"] --> B["실행기 후킹<br/>(Post-Parse)"]
        B --> C["감사 이벤트 생성<br/>(pgaudit/FGA/Unified Audit)"]
    end
    subgraph "Database 저장"
        C --> D["감사 테이블<br/>(pg_audit_log /<br/>AUDSYS.UNIFIED_AUDIT_TRAIL)"]
    end
    subgraph "외부 저장·분석"
        D --> E["SIEM 수집<br/>(Splunk/ELK)"]
        E --> F["상관 분석·알람"]
        F --> G["감사관<br/>(Auditor)"]
    end
    subgraph "무결성"
        D -. "해시 체인·WORM" .-> H["불변 저장소<br/>(S3 Object Lock /<br/>Blockchain Ledger)"]
    end
```

PostgreSQL 은 `pgaudit` 확장을, Oracle 은 12c 부터 **Unified Auditing(AUDSYS 스키마)** 를 표준으로 제공한다. SIEM(Security Information and Event Management) 과의 연동은 ISO/IEC 27001·PCI DSS·HIPAA 등 규제 체계가 요구하는 **감사 추적(Audit Trail)**을 충족하기 위해 필수이며, 감사 로그 자체의 **무결성(tamper-evident)** 보장을 위해 WORM(Write Once Read Many)·해시 체인이 결합된다. [ISO/IEC 27001:2022 A.8.15 Logging]

### 9.5 심화 박스

#### 💡 심화: 9.5.1 ISO/IEC 27001 과 접근 통제 — 정보보안 관리 체계의 DCL 맥락

ISO/IEC 27001 은 **정보보안 관리 체계(Information Security Management System, ISMS)** 의 국제 표준이다. 2022년 개정판(ISO/IEC 27001:2022)의 **부속서 A(Annex A)** 는 93개의 통제 항목을 조직(Organizational)·인적(People)·물리(Physical)·기술(Technological) 4개 테마로 재편했다. 이 중 **DCL 과 직결**되는 기술 통제는 다음과 같다.

- **A.5.15 접근 통제(Access Control)**: 접근 정책 수립 — RBAC/ABAC 채택, 최소 권한 원칙(Principle of Least Privilege).
- **A.5.16 신원 관리(Identity Management)**: 사용자 계정의 생성·변경·삭제 프로세스 — `CREATE USER`/`DROP USER` 의 절차화.
- **A.5.17 인증 정보(Authentication Information)**: 비밀번호 정책, MFA(다중 요소 인증).
- **A.5.18 접근 권한(Access Rights)**: 주기적 권한 검토(Access Review), 퇴사자 권한 즉시 회수 — `REVOKE` 의 자동화.
- **A.8.2 특권 접근 권한(Privileged Access Rights)**: DBA·SYSADMIN 권한의 분리·감시 — SoD(Separation of Duties) 적용.
- **A.8.3 정보 접근 제한(Information Access Restriction)**: 행·열 단위 접근 제한 — RLS, 컬럼 마스킹.
- **A.8.15 로깅(Logging)**: 모든 특권 행위·접근 시도 기록 — `pgaudit`/Oracle Unified Audit.
- **A.8.16 모니터링 활동(Monitoring Activities)**: 이상 행위 탐지 — 권한 부여 급증, 비업무 시간 접근.

**DCL 실무자는 A.5.18 "주기적 검토"** 를 가장 자주 마주친다. 분기마다 `SELECT * FROM pg_auth_members` 또는 `DBA_ROLE_PRIVS` 를 전수 조사하여, 퇴사·전보된 사용자의 잔여 권한을 `REVOKE` 해야 한다. 금융·의료 조직은 이를 **OCF(Officer Certification Form)** 절차로 문서화한다.

[ISO/IEC 27001:2022]

#### 💡 심화: 9.5.2 SECURITY DEFINER 함수 — 최소 권한 원칙의 실전 구현

사용자에게 테이블의 직접 `SELECT`/`INSERT` 권한을 주는 대신, **저장 프로시저(Stored Procedure) 에만 `EXECUTE` 권한을 부여**하는 패턴은 최소 권한 원칙의 고전적 구현이다. PostgreSQL 은 `SECURITY DEFINER` 절로 이를 지원한다.

```sql
-- 1) 테이블 소유자(admin)가 함수 작성
CREATE OR REPLACE FUNCTION issue_salary_raise(
    p_emp_id INT,
    p_pct NUMERIC
) RETURNS VOID
LANGUAGE plpgsql
SECURITY DEFINER       -- 작성자(admin) 권한으로 실행
SET search_path = public
AS $$
BEGIN
    UPDATE emp SET sal = sal * (1 + p_pct/100.0)
     WHERE emp_id = p_emp_id;
    INSERT INTO audit_log(actor, action, target)
    VALUES (session_user, 'RAISE', p_emp_id);
END;
$$;

-- 2) hr_manager 롤에는 EXECUTE 만 부여, SELECT/UPDATE 직접 부여 안 함
GRANT EXECUTE ON FUNCTION issue_salary_raise(INT, NUMERIC) TO hr_manager;
REVOKE ALL ON emp FROM hr_manager;     -- 직접 접근은 막음
REVOKE ALL ON audit_log FROM hr_manager;
```

이 패턴의 장점:

1. **권한 캡슐화**: `hr_manager` 는 `UPDATE sal = sal * 100` 같은 임의 SQL 을 실행할 수 없다. 미리 정의된 연산(`issue_salary_raise`)만 가능.
2. **감사 내장**: 함수 내부에서 `audit_log` 에 기록이 남는다. `session_user` 는 SECURITY DEFINER 에도 불구하고 **실제 호출자** 를 가리키므로 추적 가능.
3. **스키마 변경 격리**: `emp` 테이블 구조가 바뀌어도 함수 시그니처만 유지되면 호출자는 영향 없음.

**주의**: `SECURITY DEFINER` 는 `search_path` 조작으로 권한을 가로채는 공격(CVE-2018-10915 류)을 받을 수 있어 `SET search_path = ...` 를 반드시 명시해야 한다. Oracle 의 대응 기능은 `AUTHID DEFINER`(기본값) 이며, `AUTHID CURRENT_USER` 로 전환하면 SECURITY INVOKER 와 유사해진다. [PostgreSQL 18 Ch 41.3, Oracle 19c PL/SQL Language Reference]

#### 💡 심화: 9.5.3 Fine-Grained Audit(FGA) 과 pgaudit — 행·열 단위 감사

표준 `AUDIT` 문은 "테이블 단위" 가 일반적이나, **특정 컬럼·특정 조건에 대한 접근만 선별적으로 기록** 하고 싶을 때가 있다(예: 연봉 컬럼 조회 감사, WHERE 에 주민번호가 포함된 쿼리). Oracle 은 `DBMS_FGA.ADD_POLICY` 패키지로 FGA(Fine-Grained Auditing) 를 제공하고, PostgreSQL 은 `pgaudit` 확장 + `pgaudit.log='ddl,role,write,read'` 설정으로 근접한 기능을 구현한다.

```sql
-- Oracle FGA 예
BEGIN
  DBMS_FGA.ADD_POLICY(
    object_schema   => 'HR',
    object_name     => 'EMP',
    policy_name     => 'SALARY_ACCESS',
    audit_condition => 'SAL > 10000',
    audit_column    => 'SAL,COMM',
    statement_types => 'SELECT,UPDATE'
  );
END;
/

-- PostgreSQL pgaudit 예 (postgresql.conf)
-- shared_preload_libraries = 'pgaudit'
-- pgaudit.log = 'read, write, role, ddl'
-- pgaudit.log_catalog = off
-- pgaudit.log_parameter = on
```

FGA 의 진가는 **선택적 기록**에 있다. 모든 `SELECT * FROM emp` 을 기록하면 스토리지·성능 부담이 커지지만, `WHERE sal > 10000` 과 같이 **고연봉 조회만** 기록하면 실효적 감사가 가능하다. 조건식은 SQL 서브셋을 지원한다.

**성능 영향**: FGA/pgaudit 는 실행기 후킹이므로 I/O 와 CPU 오버헤드가 있다. 벤치마크에 따르면 pgaudit `read` 활성화 시 초당 쿼리(QPS)가 15~25 % 감소하는 경우가 보고된다. 따라서 프로덕션 배포는 **로그 선별 + 샘플링** 전략이 필수이다.

[Oracle 19c DBMS_FGA Package Reference, pgaudit 1.7 Documentation]

#### 💡 심화: 9.5.4 Zero Trust 와 Just-In-Time(JIT) Access — 롤의 일시 활성화

전통적 권한 부여는 **정적(static)** 이다. 사용자가 DBA 권한을 한번 받으면 퇴사 전까지 유지된다. 그러나 Zero Trust 모델(NIST SP 800-207)은 "절대 신뢰하지 않고 항상 검증" 을 원칙으로 하며, DB 권한도 **필요 시점에만 일시 활성화** 하는 JIT(Just-In-Time) Access 를 권고한다.

구현 접근:

- **Oracle**: `SET ROLE <role>` 으로 세션 내 활성화. 세션 종료 시 자동 비활성화. `SET ROLE NONE` 으로 즉시 박탈.
- **PostgreSQL**: `SET ROLE <role>` 로 세션 내 역할 전환. `RESET ROLE` 로 원상복귀.
- **HashiCorp Vault Database Secret Engine**: 요청 시 임시 DB 사용자 생성, TTL(Time To Live) 만료 시 자동 `DROP USER`.
- **AWS IAM Database Authentication**: IAM 토큰(15분 유효)으로 PostgreSQL/MySQL 접근. 정적 비밀번호 불필요.

**예: Vault 를 이용한 JIT DBA**:

```
1) 엔지니어가 티켓을 Vault 에 제출 (change-window-1234, 2h 요청)
2) Vault 가 PostgreSQL 에 CREATE USER v-eng-1234 PASSWORD '<random>' VALID UNTIL now() + 2h 실행
3) Vault 가 GRANT dba_role TO v-eng-1234 수행
4) 엔지니어가 반환받은 credential 로 접속
5) TTL 만료 후 Vault 가 REVOKE ALL + DROP USER 자동 실행
```

이 구조에서 DCL 의 `CREATE USER`·`GRANT`·`DROP USER` 가 **자동화·감사 가능한 형태**로 외부 시스템에 의해 발행되므로, DBA 가 수동으로 발급한 "영구 관리자 계정" 이 사라지고 모든 행위가 Vault audit log 에 남는다. [NIST SP 800-207, HashiCorp Vault Documentation]

### 9.6 추가 연습문제

#### 문제 6 (4지선다 — PostgreSQL 18 Documentation 출처)

다음은 PostgreSQL 에서 권한 부여 후 즉시 트랜잭션을 롤백한 시나리오이다. 최종 상태로 **가장 옳은** 것은?

```sql
-- 초기: scott 은 emp 테이블에 아무 권한도 없음
BEGIN;
GRANT SELECT ON emp TO scott;
ROLLBACK;

-- 같은 세션에서 이어서
\c - scott   -- scott 으로 접속 전환
SELECT * FROM emp;
```

① scott 이 `SELECT * FROM emp` 를 성공적으로 실행한다 — `GRANT` 는 DDL 이므로 암시적 커밋되기 때문이다.  
② scott 이 권한 부족(permission denied) 오류를 받는다 — PostgreSQL 은 `GRANT` 도 트랜잭션 내에서 롤백 가능하기 때문이다.  
③ `BEGIN` 구간에서 `GRANT` 자체가 구문 오류로 실행되지 않는다.  
④ 세션 재연결 시점에 권한이 자동 재부여된다.  

**[정답]** ②  
**해설:** PostgreSQL 18 Tutorial 3.4(Transactions)는 "PostgreSQL 은 모든 SQL 문을 트랜잭션 내에서 실행한다고 간주" 한다고 명시한다. `GRANT`/`REVOKE` 같은 DCL 문 역시 예외가 아니며, `BEGIN ... ROLLBACK` 블록 내에서 실행된 `GRANT` 는 `ROLLBACK` 과 함께 취소된다. 반면 **Oracle 은 DDL 에 암시적 COMMIT 이 걸리므로** 같은 시나리오에서 `GRANT` 가 보존된다는 차이가 있다(벤더 차이). 이 문제의 핵심은 PostgreSQL 의 **완전한 트랜잭션성 DDL/DCL** 특성이다.  
**근거:** PostgreSQL 18 Documentation — 3.4 Transactions

#### 문제 7 (4지선다 — ANSI INCITS 359-2004 RBAC 표준 출처)

ANSI INCITS 359-2004 (RBAC 참조 모델)가 정의하는 "제약 RBAC(Constrained RBAC)" 의 **정적 책임 분리(Static Separation of Duties, SSoD)** 에 가장 가까운 구현 예는?

① 같은 세션에서 `payment_maker` 롤과 `payment_approver` 롤을 동시에 `SET ROLE` 로 활성화할 수 없도록 DB 트리거로 강제한다.  
② `payment_maker` 롤과 `payment_approver` 롤은 **동일 사용자에게 동시에 부여될 수 없도록** 사용자 관리 시스템이 `GRANT` 요청 시점에 검증한다.  
③ `payment_maker` 롤의 사용자가 `INSERT INTO payment` 한 이후 2시간 동안 같은 테이블을 읽지 못하도록 RLS 정책을 건다.  
④ 관리자가 매 분기 모든 롤 할당을 수동으로 검토하고 불필요한 것을 회수한다.  

**[정답]** ②  
**해설:** ANSI INCITS 359-2004 는 SoD(Separation of Duties) 를 정적(SSoD)과 동적(DSoD)으로 구분한다. **정적 SoD(SSoD)**는 "상호 배타적인 두 롤이 **동일 사용자에게 할당되지 않도록**" 시스템이 **할당 시점에** 막는 통제이다(②). 반면 **동적 SoD(DSoD)**는 동일 사용자가 두 롤을 모두 보유하더라도 **동일 세션에서 동시에 활성화하지 못하도록** 막는 통제이다(①에 더 가까움). ③은 시간 기반(RuBAC) 성격, ④는 주기적 권한 검토(ISO 27001 A.5.18)에 해당한다.  
**근거:** ANSI INCITS 359-2004 RBAC — Section 5 Constrained RBAC

#### 문제 8 (SQL 작성형 — PostgreSQL Manual Ch 41 출처)

**문항:** 급여 정보가 들어있는 `emp(emp_id, name, dept_id, sal)` 테이블에 대해 `hr_manager` 롤만 연봉 인상 연산을 수행할 수 있도록 하라. 단, 다음 조건을 **모두** 만족해야 한다.

- (a) `hr_manager` 는 `emp` 테이블에 **직접 `SELECT`/`UPDATE` 권한을 가져서는 안 된다**.
- (b) 연봉 인상은 `raise_salary(p_emp_id INT, p_pct NUMERIC)` 저장 프로시저를 통해서만 가능하다.
- (c) 프로시저 내부에서는 `audit_log(actor, action, target, raised_at)` 에 기록을 남긴다.
- (d) 프로시저는 **소유자(admin) 권한** 으로 실행되어야 한다.
- (e) `search_path` 조작 공격을 막는 안전장치를 포함하라.

**[정답]**

```sql
-- 1) admin 으로 접속한 상태에서
CREATE TABLE audit_log (
    actor      NAME,
    action     TEXT,
    target     INT,
    raised_at  TIMESTAMPTZ DEFAULT now()
);

CREATE OR REPLACE FUNCTION public.raise_salary(
    p_emp_id INT,
    p_pct    NUMERIC
) RETURNS VOID
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
BEGIN
    IF p_pct < 0 OR p_pct > 100 THEN
        RAISE EXCEPTION 'Invalid raise percentage: %', p_pct;
    END IF;

    UPDATE emp
       SET sal = sal * (1 + p_pct/100.0)
     WHERE emp_id = p_emp_id;

    INSERT INTO audit_log(actor, action, target)
    VALUES (session_user, 'RAISE_' || p_pct || '%', p_emp_id);
END;
$$;

-- 2) hr_manager 롤에는 EXECUTE 만 부여
REVOKE ALL ON emp        FROM hr_manager;
REVOKE ALL ON audit_log  FROM hr_manager;
GRANT  EXECUTE ON FUNCTION public.raise_salary(INT, NUMERIC) TO hr_manager;

-- 3) 검증: hr_manager 로 접속한 세션에서
--   SELECT * FROM emp;                        -- permission denied
--   UPDATE emp SET sal = sal * 2;             -- permission denied
--   SELECT public.raise_salary(101, 5.0);     -- OK, audit_log 에 기록됨
```

**해설:** 조건 (a)~(e) 를 모두 만족한다. `SECURITY DEFINER` 로 함수 소유자(admin) 권한으로 실행되므로 hr_manager 가 `emp`/`audit_log` 에 직접 권한이 없어도 함수가 성공한다. `SET search_path = public, pg_temp` 가 search_path 조작 공격을 차단한다(PostgreSQL CVE-2018-10915 대응 권고). `session_user` 는 SECURITY DEFINER 내에서도 **실제 호출자**를 가리키므로 감사 추적이 정확하다. 만약 `current_user` 를 사용하면 함수 소유자(admin)가 로그에 남아 추적 불가능해진다.  
**근거:** PostgreSQL 18 Manual Ch 41.3 (PL/pgSQL Declarations), Ch 43.6 (SQL Functions — Security)

#### 문제 9 (개념 약술형 — TTA·ISO/IEC 9075·GfG 출처)

**문항:** 데이터 제어어(Data Control Language, DCL)와 트랜잭션 제어어(Transaction Control Language, TCL)의 관계를 다음 두 관점에서 비교 설명하시오.

- (1) **역사적 관점** (TTA·ISO/IEC 9075 표준 관점)
- (2) **현대 DBMS 실무 관점** (PostgreSQL·Oracle·MySQL)

**[정답]**

**(1) 역사적 관점**: TTA 정보통신용어사전(word_seq 056898-4)에 따르면 TCL 은 "DCL 에서 `COMMIT`, `ROLLBACK` 연산만을 별도로 분리한 언어" 이다. 즉 초기 SQL 표준화 논의에서는 권한 제어와 트랜잭션 제어가 **하나의 범주(DCL)** 에 속했으며, 이후 SQL-92·SQL:1999 표준 정비 과정에서 **별도 범주(TCL)** 로 분리되었다. ISO/IEC 9075 (SQL Language) 는 현재 두 범주를 독립적으로 다루지만, 뿌리가 같다는 역사적 배경을 남기고 있다. 정처산기 표준 분류도 이 분리를 따라 DCL = `GRANT`/`REVOKE`, TCL = `COMMIT`/`ROLLBACK`/`SAVEPOINT` 로 본다.

**(2) 현대 DBMS 실무 관점**: 세 DBMS 가 DCL 문의 트랜잭션 반응을 달리한다.

- **PostgreSQL**: `GRANT`/`REVOKE` 도 완전히 트랜잭션 내 실행이 가능. `BEGIN ... GRANT ... ROLLBACK` 이 동작하여 권한 변경이 취소된다(PostgreSQL 18 Tutorial 3.4). 이는 PostgreSQL 의 **MVCC 기반 카탈로그**가 갖는 독특한 강점이다.
- **Oracle**: 대다수 DDL 에 **암시적 COMMIT** 이 걸려 트랜잭션과 섞이지 않는다. `GRANT`/`REVOKE` 도 DDL 류로 취급되어 `ROLLBACK` 으로 취소 불가. 다만 즉시 시스템 카탈로그에 반영되어 동일 세션의 이후 SQL 에 영향을 준다.
- **MySQL/MariaDB**: `GRANT`/`REVOKE` 가 `mysql.user`·`mysql.tables_priv` 시스템 테이블에 즉시 반영되며, **암시적 COMMIT** 을 일으킨다. 과거 버전에서는 `FLUSH PRIVILEGES` 가 필요했지만 현재는 자동화되었다.

결론적으로 **용어 분류상** 은 DCL/TCL 이 분리되었으나, **실행 의미론** 은 벤더에 따라 달라 PostgreSQL 에서는 둘이 트랜잭션 내에서 조화롭게 공존하고, Oracle/MySQL 에서는 DCL 이 암시적 COMMIT 을 동반해 TCL 의 경계를 파괴한다. 실무자는 **마이그레이션 시** 이 차이로 인한 롤백 실패·중복 부여 이슈를 반드시 검증해야 한다.

**근거:** TTA 정보통신용어사전 (word_seq 056898-4), ISO/IEC 9075:2016 Part 2 §11 (Schema definition and manipulation), PostgreSQL 18 Tutorial 3.4, GeeksforGeeks DBMS Introduction (2026-04-17)

#### 문제 10 (시나리오 분석 — ISO/IEC 27001:2022·ANSI INCITS 359-2004 출처)

**문항:** 다음은 한 핀테크 회사의 DB 권한 운영 현황이다. ISO/IEC 27001:2022 Annex A 통제 항목을 기준으로 **위반 소지가 있는 3가지**를 지목하고, 각각에 대한 `GRANT`/`REVOKE`/`AUDIT` 기반 개선안을 제시하라.

상황:
- (a) 현재 재직자 50명 모두에게 `dba_role` 이 부여되어 있다 — "업무 편의상".
- (b) 신규 입사자는 `postgres` 슈퍼유저 비밀번호를 공유 메신저로 받는다.
- (c) 6개월 전 퇴사자 3명의 계정이 아직 `ACCOUNT UNLOCK` 상태로 남아 있고, 비밀번호 만료도 설정되어 있지 않다.
- (d) 감사 로그는 같은 DB 서버의 `audit_log` 테이블에 저장되며, DBA 도 `UPDATE`/`DELETE` 가능하다.
- (e) `payment_maker`(결제 등록)와 `payment_approver`(결제 승인) 롤이 같은 사용자 `finance_01` 에게 모두 부여되어 있다.

**[정답]**

세 가지 핵심 위반과 개선안:

1. **A.8.2 특권 접근 권한(Privileged Access Rights) 위반** — (a) 전사 50명이 `dba_role` 보유.
   - 위반 이유: ISO 27001 A.8.2 는 DBA·SYSADMIN 같은 특권 권한은 **최소 필요 인원에게만** 부여하도록 요구한다. 50명 전원 보유는 최소 권한 원칙(Principle of Least Privilege) 정면 위반.
   - 개선안: 직무별 롤(`analyst_role`, `developer_role`, `support_role`) 을 신규 정의하고 `REVOKE dba_role FROM <모든 사용자>;` 후 각자에게 맞는 롤만 재부여. DBA 권한은 실제 DBA 2~3명으로 축소. 또한 JIT(Just-In-Time) Access 도입으로 평시에는 DBA 롤을 비활성화하고 변경 창(change window)에만 활성화.

2. **A.5.18 접근 권한(Access Rights) — 권한 회수 위반** — (c) 퇴사자 3명의 계정 유지.
   - 위반 이유: A.5.18 은 **고용 관계 종료 시 즉시 접근 권한을 회수** 하도록 요구한다. 6개월 방치는 중대 위반.
   - 개선안: `REVOKE ALL PRIVILEGES FROM <퇴사자>; DROP USER <퇴사자>;` 를 즉시 실행. 향후를 위해 HR 시스템 연동 자동화(예: OFFBOARDING 웹훅 → DB `DROP USER` 자동 실행) 구축. 매달 `SELECT rolname FROM pg_roles WHERE rolvaliduntil < now()` 로 만료 계정 점검.

3. **ANSI INCITS 359-2004 SSoD(Static Separation of Duties) 위반** — (e) `payment_maker` 와 `payment_approver` 가 동일 사용자 `finance_01` 에 동시 부여.
   - 위반 이유: 결제 등록자와 승인자가 같은 사람이면 **부정·오류** 통제가 무력화된다. ISO 27001 A.5.3 (Segregation of Duties) 과 INCITS 359 SSoD 모두 상호 배타적 롤의 동시 보유를 금지한다.
   - 개선안: `REVOKE payment_approver FROM finance_01;` 후, 승인자는 다른 사용자(`finance_02`) 에게 부여. DB 레벨에서는 권한 부여 시 검증하는 트리거·함수 작성:
     ```sql
     CREATE OR REPLACE FUNCTION check_ssod()
     RETURNS EVENT_TRIGGER AS $$ /* pg_auth_members 검사 */ $$;
     ```
   또한 감사 로그 테이블(d)은 DB 분리(별도 서버) 또는 append-only 파티션 + 해시 체인으로 보호(A.8.15 Logging 의 무결성 요구).

**근거:** ISO/IEC 27001:2022 Annex A (A.5.3, A.5.18, A.8.2, A.8.15), ANSI INCITS 359-2004 §5 Constrained RBAC

### 9.7 추가 읽을거리

| 소스 | 형식 | 위치 | 본 문서 인용 위치 |
|---|---|---|---|
| PostgreSQL 18 Documentation — 3.4 Transactions | Web | https://www.postgresql.org/docs/current/tutorial-transactions.html | §9.1, 9.4.4, 문제 6·9 |
| PostgreSQL 18 Documentation — Chapter 41 PL/pgSQL | Web | https://www.postgresql.org/docs/current/plpgsql.html | §9.1, 9.5.2, 문제 8 |
| PostgreSQL 18 Documentation — Chapter 22 Database Roles | Web | https://www.postgresql.org/docs/current/user-manag.html | §9.4.2 |
| PostgreSQL 18 Documentation — Chapter 5.8 Row Security Policies | Web | https://www.postgresql.org/docs/current/ddl-rowsecurity.html | §9.3 |
| PostgreSQL 18 Documentation — Chapter 51 System Catalogs | Web | https://www.postgresql.org/docs/current/catalogs.html | §9.4.4 |
| TTA 정보통신용어사전 — SQL (ISO/IEC 9075) | 용어사전 | https://terms.tta.or.kr (word_seq 056898-4) | §9.1, 9.2, 문제 9 |
| GeeksforGeeks — Introduction of DBMS (Database Languages) | Web | https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/ | §9.1, 9.2, 문제 9 |
| GeeksforGeeks — SQL Tutorial | Web | https://www.geeksforgeeks.org/sql-tutorial/ | §9.2 (SQL 2025 트렌드) |
| ISO/IEC 9075 SQL 표준 시리즈 (1986 ~ 2023) | Spec | https://www.iso.org/standard/76583.html | §9.2, 문제 9 |
| ISO/IEC 27001:2022 — Information Security Management | Spec | https://www.iso.org/standard/27001 | §9.5.1, 문제 10 |
| ANSI INCITS 359-2004 — Role-Based Access Control | Spec | https://www.incits.org (CS1/BSR 359) | §9.3, 9.5.4, 문제 7·10 |
| NIST SP 800-162 — Guide to Attribute-Based Access Control | Web | https://csrc.nist.gov/publications/detail/sp/800-162/final | §9.3 |
| NIST SP 800-207 — Zero Trust Architecture | Web | https://csrc.nist.gov/publications/detail/sp/800-207/final | §9.5.4 |
| Oracle Database 19c PL/SQL Language Reference | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/ | §9.5.2 |
| Oracle Database 19c Security Guide — Fine-Grained Auditing | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/dbseg/ | §9.5.3 |
| pgaudit 1.7 Documentation | Web | https://github.com/pgaudit/pgaudit | §9.4.5, 9.5.3 |
| HashiCorp Vault — Database Secrets Engine | Web | https://developer.hashicorp.com/vault/docs/secrets/databases | §9.5.4 |
| Jim Gray (1981) The Transaction Concept: Virtues and Limitations | Paper | VLDB 1981 | §9.2 |

## 관련 항목

- [이전: DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
- [다음: TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
- **같은 중영역 항목**:
  - [DDL(Data Definition Language)](2_1_1_DDL_Data_Definition_Language.md)
  - [DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
  - [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
