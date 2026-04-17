---
title: "DDL(Data Definition Language)"
subject: 정처산기
track: 필기
과목: "데이터베이스 활용"
과목번호: 3
대영역: "SQL 활용"
대영역번호: 2
중영역: "기본 SQL 작성"
중영역번호: 1
세세번호: 1
slug: "2_1_1_DDL_Data_Definition_Language"
outline_path: "docs/정처산기/필기/03_데이터베이스활용/_outline.md"
prev: 1_3_1_물리_데이터저장소.md
next: 2_1_2_DML_Data_Manipulation_Language.md
related:
  - 2_1_2_DML_Data_Manipulation_Language.md
  - 2_1_3_DCL_Data_Control_Language.md
  - 2_1_4_TCL_Transaction_Control_Language.md
est_read_min: 26
word_count_target: 9000
tags: ["정처산기", "필기", "데이터베이스활용", "SQL", "DDL"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- SQL을 DDL·DML·DCL·TCL로 분류하는 기준을 설명하고 각 분류에 속하는 명령어를 구분할 수 있는가?
- `CREATE`, `ALTER`, `DROP`, `RENAME`, `TRUNCATE` 각각의 역할과 문법적 차이점을 설명할 수 있는가?
- `CREATE TABLE` 문에서 컬럼 선언과 다섯 종류의 제약조건(PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT)을 정확하게 작성할 수 있는가?
- `TRUNCATE`와 `DELETE`의 차이를 트랜잭션 처리, 로그 기록, 수행 속도 측면에서 설명할 수 있는가?
- DDL이 자동 커밋(AUTOCOMMIT)과 어떻게 상호작용하며 그것이 실무와 시험에서 어떤 함정을 만드는지 설명할 수 있는가?

## 1. 개념 정의

**데이터 정의어(Data Definition Language, DDL)**는 데이터베이스를 구성하는 객체(Object)의 구조를 **정의(Define)**, **변경(Modify)**, **삭제(Drop)** 하기 위해 사용하는 SQL 명령어의 집합이다. 여기서 객체란 데이터베이스 관리 시스템(DataBase Management System, DBMS)이 스키마(Schema) 단위로 관리하는 테이블(Table), 뷰(View), 인덱스(Index), 시퀀스(Sequence), 시노님(Synonym), 사용자(User), 스키마(Schema) 등을 뜻한다. DDL은 실제 데이터(Row) 자체를 조작하지 않으며, 데이터가 저장되고 검색될 **틀(Structure)** 또는 **그릇(Container)** 을 만드는 명령이라는 점에서 데이터를 다루는 DML과 구분된다.

DDL로 작성된 명령은 실행 즉시 데이터 사전(Data Dictionary) 또는 시스템 카탈로그(System Catalog)에 메타데이터로 기록된다. 즉, DDL의 결과물은 **데이터가 아니라 스키마 정보**이며, 그 변경 결과는 이후 수행되는 모든 DML·DCL 문장이 참조하는 "참의 원천(Single Source of Truth)" 역할을 한다. 따라서 DDL은 잘못 수행하면 데이터 자체의 손실로 직결될 수 있으므로 실무와 시험 모두에서 그 작동 방식과 부작용을 정확히 이해해야 한다.

## 2. 배경과 필요성

관계형 데이터베이스(Relational DataBase, RDB)가 정립되기 이전의 파일 처리 시스템(File Processing System)은 데이터의 구조를 각 응용 프로그램이 직접 관리했다. 그 결과 동일한 데이터라도 프로그램마다 다른 레이아웃으로 저장되어 **데이터 종속성(Data Dependency)** 과 **데이터 중복(Data Redundancy)** 문제가 심각했다. 1970년 E. F. Codd가 제안한 관계 모델(Relational Model)은 이 문제를 해결하기 위해 데이터의 논리적 구조를 응용 프로그램과 분리하는 **데이터 독립성(Data Independency)** 원칙을 내세웠고, 이 원칙을 실제 언어 차원에서 구현한 것이 바로 SQL의 DDL이다.

DDL이 존재함으로써 DBMS는 다음과 같은 기능을 제공할 수 있게 되었다. 첫째, **데이터 표준화**다. 동일 스키마를 모든 응용이 공유하므로 중복이 제거된다. 둘째, **무결성 보장**이다. 제약조건을 DDL 선언에 포함시키면 이후 어떤 경로로 데이터가 입력되어도 DBMS가 규칙 위반을 차단한다. 셋째, **보안 분리**다. 객체를 먼저 정의해야 해당 객체에 대한 권한을 DCL로 부여할 수 있다. 넷째, **물리·논리 분리**다. 테이블스페이스·저장 파라미터 같은 물리 설계가 뷰·인덱스 같은 논리 설계와 별개로 진화할 수 있다. 이처럼 DDL은 관계형 DBMS가 현업 시스템의 기반이 되게 만든 언어적 토대이다.

## 3. 원리와 구성요소

DDL의 핵심은 "명령이 실행되면 즉시 시스템 카탈로그가 갱신되고 그 갱신이 커밋(Commit)된다"는 점이다. 대부분의 상용 DBMS는 DDL 문장 직전에 암묵적으로 이전까지의 트랜잭션을 커밋하고, DDL 자체의 효과도 직후 자동 커밋하는 방식으로 동작한다. 이를 **묵시적 커밋(Implicit Commit)** 이라고 부른다. 따라서 DDL은 되돌릴 수 있는 "단순 문장"이 아니라 세션 단위의 트랜잭션 경계를 강제로 닫아버리는 "상태 변경 지점"이다.

### 3.1. SQL 명령 분류와 DDL의 위치

SQL은 실행 목적에 따라 일반적으로 네 가지로 분류된다. **DDL**은 구조 정의, **DML**은 데이터 조작, **DCL**은 권한과 보안 관리, **TCL**은 트랜잭션 제어를 담당한다. 이 분류는 표준이 강제하는 고정된 구분이 아니라, 동작 특성에 따른 **교재·실무의 관례적 분류**이며 시험에서 자주 묻는 기본 지식이다.

```mermaid
flowchart TD
    SQL["SQL<br/>(Structured Query Language)"] --> DDL["DDL<br/>데이터 정의어"]
    SQL --> DML["DML<br/>데이터 조작어"]
    SQL --> DCL["DCL<br/>데이터 제어어"]
    SQL --> TCL["TCL<br/>트랜잭션 제어어"]

    DDL --> DDL_CMD["CREATE / ALTER / DROP<br/>RENAME / TRUNCATE"]
    DML --> DML_CMD["SELECT / INSERT<br/>UPDATE / DELETE"]
    DCL --> DCL_CMD["GRANT / REVOKE"]
    TCL --> TCL_CMD["COMMIT / ROLLBACK<br/>SAVEPOINT"]

    DDL_CMD --> OBJ["데이터 사전<br/>(System Catalog)"]
    DML_CMD --> DATA["테이블의 튜플"]
    DCL_CMD --> AUTH["권한 정보"]
    TCL_CMD --> TRX["트랜잭션 로그"]
```

### 3.2. DDL 명령과 관리 객체의 관계

DDL이 다루는 객체는 서로 계층적·연관 관계를 갖는다. 테이블은 데이터베이스·스키마 안에 존재하고, 인덱스·뷰·제약조건은 테이블을 참조하며, 시퀀스·시노님·사용자는 스키마 수준에서 독립적으로 존재한다. 아래 클래스 다이어그램은 이 관계를 단순화해 보여준다.

```mermaid
classDiagram
    class DDL {
        +CREATE()
        +ALTER()
        +DROP()
        +RENAME()
        +TRUNCATE()
    }
    class Database
    class Schema
    class Table
    class Index
    class View
    class Sequence
    class Synonym
    class User
    class Constraint

    DDL ..> Database : 생성·삭제
    DDL ..> Schema : 생성·삭제
    DDL ..> Table : 생성·변경·삭제
    DDL ..> Index : 생성·삭제
    DDL ..> View : 생성·삭제
    DDL ..> Sequence : 생성·삭제
    DDL ..> Synonym : 생성·삭제
    DDL ..> User : 생성·삭제

    Database "1" o-- "*" Schema
    Schema "1" o-- "*" Table
    Schema "1" o-- "*" View
    Schema "1" o-- "*" Sequence
    Schema "1" o-- "*" Synonym
    Table "1" o-- "*" Index
    Table "1" o-- "*" Constraint
```

### 3.3. CREATE TABLE의 실행 흐름

DDL이 실행될 때 DBMS 내부에서 벌어지는 일은 단순히 "표를 만드는 것"이 아니다. 구문 분석기가 명령을 파싱해 객체 이름과 컬럼 정보를 추출하고, 카탈로그 매니저가 기존 객체와 충돌하는지 검사하며, 스토리지 매니저가 세그먼트·익스텐트를 할당한다. 제약조건은 제약조건 매니저가 별도의 시스템 표에 등록하고, 필요하면 암묵적 인덱스(Primary Key, Unique)를 함께 생성한다. 그 뒤 암묵적 커밋이 일어난다.

```mermaid
sequenceDiagram
    autonumber
    participant U as 사용자 세션
    participant P as 파서(Parser)
    participant C as 카탈로그 매니저
    participant S as 스토리지 매니저
    participant X as 제약조건 매니저
    participant T as 트랜잭션 매니저

    U->>P: CREATE TABLE ... 전송
    P->>P: 구문/의미 분석
    P->>C: 객체명 중복·권한 확인
    C-->>P: 확인 OK
    P->>S: 세그먼트·블록 할당 요청
    S-->>P: 할당 완료
    P->>X: PK/UNIQUE 제약 등록
    X->>C: 시스템 표에 기록, 암묵적 인덱스 생성
    P->>T: 묵시적 COMMIT 요청
    T-->>U: "Table created" 결과 반환
```

## 4. 분류·종류·비교

### 4.1. DDL 주요 명령 한눈 보기

| 명령 | 대상 | 주요 용도 | 대표 옵션 |
|---|---|---|---|
| `CREATE` | DATABASE·SCHEMA·TABLE·VIEW·INDEX·SEQUENCE·SYNONYM·USER 등 | 객체 신규 생성 | `OR REPLACE`(뷰), `IF NOT EXISTS` |
| `ALTER` | TABLE·VIEW·INDEX·USER 등 | 기존 객체의 정의 변경 | `ADD` / `DROP` / `MODIFY` / `RENAME` |
| `DROP` | TABLE·VIEW·INDEX 등 | 객체 완전 삭제 | `CASCADE` / `RESTRICT` |
| `RENAME` | TABLE·컬럼·인덱스 | 이름 변경 | `TO` |
| `TRUNCATE` | TABLE | 모든 행을 즉시 제거(구조 유지) | `REUSE STORAGE` / `DROP STORAGE` |

### 4.2. SQL 분류별 대표 명령

| 분류 | 한국어 명칭 | 주요 명령 | 주 관심 대상 |
|---|---|---|---|
| DDL | 데이터 정의어 | CREATE, ALTER, DROP, RENAME, TRUNCATE | 스키마 객체 |
| DML | 데이터 조작어 | SELECT, INSERT, UPDATE, DELETE | 튜플(Row) |
| DCL | 데이터 제어어 | GRANT, REVOKE | 권한·보안 |
| TCL | 트랜잭션 제어어 | COMMIT, ROLLBACK, SAVEPOINT | 트랜잭션 경계 |

> 자료에 따라 `COMMIT`·`ROLLBACK`을 DCL에 포함시키는 분류도 있으나, 정처산기 출제기준과 주요 교재에서는 TCL을 별도 분류로 채택한다. 시험 지문에서도 이 관례가 기본 전제가 된다.

### 4.3. TRUNCATE vs DELETE vs DROP

| 구분 | TRUNCATE | DELETE | DROP |
|---|---|---|---|
| 분류 | DDL | DML | DDL |
| 대상 | 테이블의 모든 행 | 조건에 해당하는 행 | 테이블 자체 |
| `WHERE` 절 | 불가 | 가능 | 불가 |
| 구조(스키마) | 유지 | 유지 | 제거 |
| 자동 커밋 | 발생(묵시적) | 발생하지 않음 | 발생(묵시적) |
| 롤백(ROLLBACK) | 사실상 불가 | 가능 | 사실상 불가 |
| 로그 기록량 | 매우 적음(최소 로깅) | 많음(행 단위 로깅) | 적음 |
| 수행 속도 | 매우 빠름 | 상대적으로 느림 | 빠름 |
| 저장 공간 | 초기화·반환 | 유지 | 반환 |
| 트리거(TRIGGER) 실행 | 실행되지 않음 | 실행됨 | 해당 없음 |
| 식별열(AUTO_INCREMENT) | 초기화 | 유지 | 해당 없음 |

TRUNCATE와 DELETE의 차이는 필기 시험에 반드시 한 번씩 등장한다고 봐도 될 만큼 중요한 비교표이며, 특히 "롤백 가능성", "WHERE 가능 여부", "수행 속도 차이의 원인"이 단골 출제 포인트다.

## 5. 상세 설명

### 5.1. CREATE: 객체의 생성

`CREATE` 문은 DDL의 출발점이다. 시험에서 자주 묻는 객체는 다음과 같다.

- **CREATE DATABASE**: 데이터베이스 인스턴스 단위의 독립 공간을 만든다. DBMS 제품마다 세부 구현이 다르며(Oracle의 경우 인스턴스 ≈ DB), 정처산기에서는 "데이터베이스를 생성하는 문"이라는 수준으로 출제된다.
- **CREATE SCHEMA**: 한 사용자가 소유하는 테이블·뷰·권한의 논리적 묶음을 생성한다. 표준 SQL의 `CREATE SCHEMA AUTHORIZATION` 형태가 교재에 자주 인용된다.
- **CREATE TABLE**: 가장 많이 사용되는 명령으로 컬럼과 제약조건을 함께 선언한다.
- **CREATE INDEX**: 검색 속도 향상을 위한 추가 접근 경로를 만든다. 유일 인덱스(`UNIQUE`)와 비유일 인덱스로 구분된다.
- **CREATE VIEW**: 하나 이상의 테이블 또는 뷰를 기반으로 가상 테이블을 정의한다.
- **CREATE SEQUENCE**: 일련번호를 발생시키는 객체로, 기본키 값 생성에 널리 쓰인다.
- **CREATE SYNONYM**: 객체에 별칭(Alias)을 부여해 접근 경로를 단순화한다. 공용(PUBLIC)과 비공용(PRIVATE)으로 구분된다.
- **CREATE USER**: 데이터베이스 사용자(계정)를 생성한다. 이후 DCL로 권한을 부여해야 실제로 작업할 수 있다.

#### 5.1.1. CREATE TABLE 완전한 예시

아래는 사원(`EMPLOYEE`) 테이블을 생성하는 완전한 SQL이다. 모든 주요 자료형과 제약조건을 포함하고 있다.

```sql
-- 부서 테이블: 외래키 참조 대상 먼저 생성
CREATE TABLE DEPARTMENT (
    DEPT_ID     CHAR(4)         NOT NULL,
    DEPT_NAME   VARCHAR2(50)    NOT NULL,
    LOCATION    VARCHAR2(100),
    CONSTRAINT PK_DEPT PRIMARY KEY (DEPT_ID)
);

-- 사원 테이블
CREATE TABLE EMPLOYEE (
    EMP_NO      CHAR(7)         NOT NULL,
    EMP_NAME    VARCHAR2(30)    NOT NULL,
    DEPT_ID     CHAR(4),
    SALARY      NUMBER(10, 2)   DEFAULT 0        NOT NULL,
    HIRE_DATE   DATE            DEFAULT SYSDATE  NOT NULL,
    EMAIL       VARCHAR2(100),
    GRADE       CHAR(1),
    RESUME      CLOB,
    CONSTRAINT PK_EMP        PRIMARY KEY (EMP_NO),
    CONSTRAINT UK_EMP_EMAIL  UNIQUE (EMAIL),
    CONSTRAINT CK_EMP_GRADE  CHECK (GRADE IN ('A', 'B', 'C', 'D')),
    CONSTRAINT CK_EMP_SALARY CHECK (SALARY >= 0),
    CONSTRAINT FK_EMP_DEPT   FOREIGN KEY (DEPT_ID)
        REFERENCES DEPARTMENT (DEPT_ID)
        ON DELETE SET NULL
);
```

이 예시에는 여섯 가지 주요 요소가 모두 들어 있다. 첫째, 컬럼에 대한 **자료형** 선언(`CHAR`, `VARCHAR2`, `NUMBER`, `DATE`, `CLOB`). 둘째, **NOT NULL 제약조건**(필수 입력). 셋째, `DEFAULT` 값의 지정. 넷째, **PRIMARY KEY**, **UNIQUE**, **CHECK**, **FOREIGN KEY** 네 가지 제약조건을 `CONSTRAINT 이름` 형태로 선언. 다섯째, **참조 동작(Referential Action)** 인 `ON DELETE SET NULL`. 여섯째, 부모 테이블을 먼저 생성하고 자식 테이블이 이를 참조하는 **생성 순서**이다.

#### 5.1.2. 자료형(데이터 타입)의 종류

자료형은 DBMS마다 구체적 이름과 허용 범위가 조금씩 다르지만, 교재에서는 공통적으로 다음과 같이 분류한다.

| 대분류 | 대표 타입 | 설명 |
|---|---|---|
| 숫자형 | `NUMBER(p, s)`, `NUMERIC`, `DECIMAL`, `INTEGER`, `SMALLINT`, `FLOAT`, `REAL`, `DOUBLE PRECISION` | 정수와 실수, 고정/부동 소수점 |
| 문자형 | `CHAR(n)`, `VARCHAR2(n)`, `VARCHAR(n)`, `NCHAR(n)`, `NVARCHAR2(n)` | 고정·가변 길이 문자열 |
| 날짜·시간형 | `DATE`, `TIME`, `TIMESTAMP`, `INTERVAL` | 날짜·시간 또는 기간 |
| LOB형 | `CLOB`, `NCLOB`, `BLOB`, `BFILE` | 대용량 문자·이진 데이터 |
| 기타 | `BOOLEAN`, `ROWID`, `XML`, `JSON` 등 | 제품별 확장 타입 |

`CHAR`는 길이가 부족하면 공백으로 채우는 **고정 길이**이고, `VARCHAR2`는 **가변 길이**로 실제 입력된 바이트만 저장한다. 시험에서는 "CHAR와 VARCHAR의 차이"가 자주 나온다. `NUMBER(10, 2)`는 전체 10자리 중 소수부 2자리를 의미한다. 정수만 저장하려면 `NUMBER(10)` 또는 `NUMBER(10, 0)`으로 선언한다.

#### 5.1.3. 제약조건(Constraint) 선언

제약조건은 컬럼 수준(Column Level)과 테이블 수준(Table Level) 어느 쪽에서도 선언할 수 있다. 여러 컬럼을 묶는 복합 키나 복합 UNIQUE처럼 둘 이상의 컬럼에 걸쳐 있는 제약은 반드시 **테이블 수준**에서 선언해야 한다. 대표적인 여섯 가지는 다음과 같다.

- **PRIMARY KEY**: 기본키. 유일하고 NULL을 허용하지 않는다. 테이블당 한 개만 선언할 수 있으며, 대부분의 DBMS는 암묵적으로 유일 인덱스를 함께 만든다.
- **FOREIGN KEY**: 외래키. 다른 테이블의 기본키 또는 UNIQUE 키를 참조하여 참조 무결성(Referential Integrity)을 강제한다. `ON DELETE`·`ON UPDATE` 뒤에 `CASCADE`, `SET NULL`, `SET DEFAULT`, `RESTRICT`, `NO ACTION` 같은 참조 동작을 지정할 수 있다.
- **UNIQUE**: 유일성만 요구하고 NULL은 허용한다(NULL이 유일한지 여부는 구현마다 다르지만 표준은 "여러 개 허용"이다).
- **NOT NULL**: 해당 컬럼에 NULL 입력 금지.
- **CHECK**: 값의 도메인을 제한하는 조건. 예: `CHECK (GRADE IN ('A','B','C','D'))`.
- **DEFAULT**: 입력이 생략되었을 때 적용할 기본값. 엄밀히는 "제약"이 아니라 "기본값 절"이지만 정처산기 범위에서는 제약조건과 함께 묶어 출제된다.

**컬럼 수준 vs 테이블 수준 선언 위치 비교**

| 구분 | 컬럼 수준(Column Level) | 테이블 수준(Table Level) |
| --- | --- | --- |
| 선언 위치 | 컬럼 정의 줄 끝에 바로 붙임 | 모든 컬럼 선언 뒤, 별도 절로 기술 |
| 예시 | `student_id CHAR(7) PRIMARY KEY` | `CONSTRAINT pk_student PRIMARY KEY (student_id)` |
| 단일 컬럼 제약 | 가능 (PK/UK/NOT NULL/CHECK/DEFAULT) | 가능 |
| 복합 키·복합 UNIQUE | **불가** | **필수** |
| 복수 컬럼 CHECK | 불가(한 행의 속성 조합은 테이블 수준에서) | 가능 |
| 제약조건 이름 부여 | 관례상 생략 많음 | `CONSTRAINT 이름` 으로 명시 권장 |
| 장점 | 간결, 1컬럼 제약에 적합 | 복합 제약·이후 `ALTER ... DROP CONSTRAINT` 관리 용이 |

시험·실무 공통 원칙: 기본 키와 UNIQUE가 **두 컬럼 이상에 걸쳐 있으면** 반드시 테이블 수준으로 선언하고, 가능한 한 `CONSTRAINT 이름` 을 부여해 후속 `ALTER`로 개별 제약을 추가·삭제할 수 있게 한다.

### 5.2. ALTER: 기존 객체의 변경

`ALTER TABLE`은 테이블의 정의를 수정하는 명령이다. 기억할 기본 패턴은 **컬럼 조작**, **제약조건 조작**, **테이블 이름 변경** 세 가지다.

```sql
-- 1) 컬럼 추가
ALTER TABLE EMPLOYEE
    ADD PHONE VARCHAR2(20);

-- 2) 컬럼 자료형 변경
ALTER TABLE EMPLOYEE
    MODIFY EMP_NAME VARCHAR2(50) NOT NULL;

-- 3) 컬럼 삭제
ALTER TABLE EMPLOYEE
    DROP COLUMN EMAIL;

-- 4) 컬럼 이름 변경
ALTER TABLE EMPLOYEE
    RENAME COLUMN PHONE TO MOBILE;

-- 5) 제약조건 추가
ALTER TABLE EMPLOYEE
    ADD CONSTRAINT UK_EMP_MOBILE UNIQUE (MOBILE);

-- 6) 제약조건 제거
ALTER TABLE EMPLOYEE
    DROP CONSTRAINT UK_EMP_MOBILE;

-- 7) 테이블 이름 변경 (ALTER 변형)
ALTER TABLE EMPLOYEE RENAME TO STAFF;
```

교재에 따라 컬럼 추가·변경 키워드는 `ADD` / `MODIFY`(Oracle) / `ALTER COLUMN`(SQL Server·PostgreSQL) 등으로 다르다. 정처산기 시험에서는 **Oracle 계열의 `ADD`·`MODIFY`·`DROP COLUMN` 패턴**이 가장 빈번하게 등장한다.

컬럼 삭제는 데이터까지 같이 사라진다. 제약조건을 제거하기 위해서는 반드시 **제약조건 이름**이 필요하므로, 앞서 `CONSTRAINT` 키워드로 이름을 붙여둔 이유가 여기서 드러난다. 이름 없이 선언된 제약은 시스템이 자동 생성한 이름을 카탈로그에서 조회해야 한다.

### 5.3. DROP: 객체의 제거

`DROP`은 객체 자체를 스키마에서 지운다. 가장 단순한 형태는 다음과 같다.

```sql
DROP TABLE EMPLOYEE;
DROP VIEW  V_EMP_DEPT;
DROP INDEX IX_EMP_NAME;
```

`DROP TABLE`은 행만 지우는 것이 아니라 테이블 정의, 데이터, 인덱스, 제약조건, 트리거, 권한까지 모두 없앤다. 이 때 자식 테이블이 외래키로 참조하고 있으면 DBMS가 삭제를 거부한다. 이 충돌을 어떻게 해결할지 지시하는 옵션이 `CASCADE` / `RESTRICT`이다.

| 옵션 | 의미 |
|---|---|
| `RESTRICT` | 다른 객체가 참조 중이면 삭제 거부. 기본값으로 간주되는 경우가 많다. |
| `CASCADE` | 참조하는 객체까지 연쇄적으로 삭제 또는 참조 제약을 함께 제거. |

Oracle에서는 외래키 충돌 해결을 위해 `DROP TABLE DEPARTMENT CASCADE CONSTRAINTS;` 형태로 사용한다. SQL 표준의 `DROP ... CASCADE`와 철학은 같다.

> 참고: 일부 DBMS는 `DROP TABLE` 시 데이터를 즉시 소거하지 않고 휴지통(Recycle Bin) 같은 복구 공간으로 옮기기도 한다. 그러나 시험에서는 "`DROP`은 구조까지 삭제한다"는 원칙만 기억하면 된다.

### 5.4. TRUNCATE: 모든 행의 즉시 삭제

`TRUNCATE`는 테이블의 모든 행을 한 번에 제거하지만 테이블 자체는 유지한다는 점에서 `DROP`과 구분되고, `WHERE` 절을 쓸 수 없다는 점에서 `DELETE`와 구분된다.

```sql
TRUNCATE TABLE EMPLOYEE;
```

TRUNCATE는 DDL로 분류되므로 묵시적 커밋을 일으키고, 로그를 행 단위로 남기지 않아 수행 속도가 매우 빠르다. 대량의 데이터를 초기화하는 배치 작업, 개발 환경의 테이블 초기화, 임시 테이블 비우기 등에 적합하다. 반대로 "조심스럽게 일부 행만 지우거나 롤백 가능성이 필요한" 경우에는 반드시 DML인 `DELETE`를 써야 한다. 이 비교는 [4.3절](#43-truncate-vs-delete-vs-drop)에 정리해 두었다.

### 5.5. RENAME: 이름 변경

테이블·컬럼·인덱스 등 객체의 이름을 바꾸는 명령이다. Oracle은 독립 명령 `RENAME ... TO ...`을 지원하며, 대부분의 상용 DBMS는 `ALTER TABLE ... RENAME TO ...` 형태로 같은 기능을 제공한다.

```sql
-- 독립 RENAME 명령
RENAME EMPLOYEE TO STAFF;

-- ALTER 를 이용한 동등한 명령
ALTER TABLE EMPLOYEE RENAME TO STAFF;

-- 컬럼 이름 변경
ALTER TABLE STAFF RENAME COLUMN EMP_NAME TO STAFF_NAME;
```

RENAME은 객체 자체를 건드리지 않고 이름만 바꾸므로 데이터 손실이 없다. 그러나 해당 객체를 참조하던 뷰·프로시저·시노님은 **무효화(Invalid)** 될 수 있어, 이후 재컴파일이 필요하다.

### 5.6. 자동 커밋(AUTOCOMMIT)과 DDL

DDL이 DML과 가장 크게 다른 점은 **트랜잭션 경계에서 벗어나 자동으로 커밋된다**는 사실이다. 구체적으로 아래 두 가지 묵시적 동작이 일어난다.

1. **직전 DML의 묵시적 커밋**: 같은 세션에서 DDL 직전에 수행된 모든 DML이 함께 커밋된다. 따라서 "아직 커밋하지 않은 `INSERT`가 있는 상태에서 `CREATE TABLE`을 하면 `INSERT`까지 확정된다."
2. **DDL 결과의 묵시적 커밋**: DDL 스스로의 효과 역시 직후 커밋된다. `ROLLBACK`으로 되돌릴 수 없다.

이 때문에 실무에서 "실수로 `DROP TABLE`을 했는데 되돌릴 수 있느냐"는 질문의 답은 원칙상 "아니오"다. 물론 제품에 따라 플래시백(Flashback), 휴지통, 백업 복구 같은 대안이 있지만 그것은 DDL 문장 자체의 특성이 아니라 별도 기능이다.

```mermaid
flowchart LR
    A["세션 시작"] --> B["INSERT / UPDATE<br/>(미커밋)"]
    B --> C{"다음 명령 종류"}
    C -->|DML 계속| B
    C -->|COMMIT/ROLLBACK| D["트랜잭션 종료"]
    C -->|DDL 실행| E["묵시적 COMMIT"]
    E --> F["DDL 적용"]
    F --> G["묵시적 COMMIT"]
    G --> H["새 트랜잭션 시작"]
```

### 5.7. 그 밖의 CREATE 예시들

다음 예시는 자주 출제되는 나머지 객체의 기본 생성 구문이다.

```sql
-- 인덱스
CREATE INDEX IX_EMP_NAME
    ON EMPLOYEE (EMP_NAME);

-- 유일 인덱스
CREATE UNIQUE INDEX UX_EMP_EMAIL
    ON EMPLOYEE (EMAIL);

-- 뷰
CREATE OR REPLACE VIEW V_EMP_DEPT AS
SELECT E.EMP_NO, E.EMP_NAME, D.DEPT_NAME
  FROM EMPLOYEE  E
  JOIN DEPARTMENT D
    ON E.DEPT_ID = D.DEPT_ID;

-- 시퀀스
CREATE SEQUENCE SEQ_EMP_NO
    START WITH 1
    INCREMENT BY 1
    MAXVALUE 9999999
    NOCYCLE
    NOCACHE;

-- 시노님
CREATE SYNONYM EMP FOR HR.EMPLOYEE;

-- 사용자
CREATE USER APP_USER IDENTIFIED BY "P@ssw0rd";
```

각 객체의 상세 사용법(뷰의 `WITH CHECK OPTION`, 인덱스의 종류, 시퀀스의 `NEXTVAL`·`CURRVAL` 등)은 상위 항목 또는 고급 SQL 항목에서 다시 다룬다. 이 세세항목에서는 "DDL의 한 명령으로 무엇을 만들 수 있는가"만 정리해 두면 충분하다.

### 5.7. SQL 명령어 분류 — MERGE 와 TRUNCATE 의 함정

SQL 명령어는 전통적으로 **DDL/DML/DCL/TCL** 4가지로 분류하지만, 경계가 미묘한 문장들이 있다. 시험에서 함정으로 자주 출제된다.

| 명령어 | 분류 | 설명 |
|---|---|---|
| `SELECT`, `INSERT`, `UPDATE`, `DELETE` | **DML** | 기본 데이터 조작 |
| `CREATE`, `ALTER`, `DROP`, `RENAME` | **DDL** | 스키마 정의 |
| `GRANT`, `REVOKE` | **DCL** | 권한 제어 |
| `COMMIT`, `ROLLBACK`, `SAVEPOINT` | **TCL** | 트랜잭션 제어 |
| **`MERGE`** | **DML** | ANSI/ISO SQL:2003 의 공식 **DML** 문. UPSERT(있으면 UPDATE, 없으면 INSERT). SELECT·INSERT·UPDATE·DELETE 와 함께 DML 5대 문장에 포함된다 |
| **`TRUNCATE`** | **DDL** | 형식은 DML 같지만 **DDL** — 대부분 DBMS 에서 자동 커밋, 롤백 불가, 개별 행 트리거 미발동, 시스템 카탈로그 재초기화 |

**MERGE 예시 (Oracle · PostgreSQL 15+ · SQL Server)**:

```sql
MERGE INTO 대상테이블 t
USING 원본테이블 s ON (t.id = s.id)
WHEN MATCHED THEN
    UPDATE SET t.값 = s.값, t.수정일 = SYSDATE
WHEN NOT MATCHED THEN
    INSERT (id, 값, 수정일) VALUES (s.id, s.값, SYSDATE);
```

**시험 포인트**: "다음 중 DDL 에 속하지 않는 것은?" 보기에 `MERGE` 가 등장하면 **MERGE 는 DML** 임을 반드시 기억해야 한다. 반대로 `TRUNCATE` 는 WHERE 절을 못 쓰고 자동 커밋되므로 "DML 이 아닌 것은?"의 답으로 자주 출제된다.

### 5.8. VARCHAR vs VARCHAR2 vs CHAR

문자열 타입의 미묘한 차이를 DBMS 별로 정리한다.

| 타입 | 길이 | 패딩 | DBMS 지원 |
|---|---|---|---|
| **`CHAR(n)`** | **고정 길이 n** | 남는 자리 공백 패딩 | 모든 DBMS |
| **`VARCHAR(n)`** | 가변 길이, 최대 n | 패딩 없음 | 모든 DBMS (SQL 표준) |
| **`VARCHAR2(n)`** | 가변 길이, 최대 n | 패딩 없음 | **Oracle 전용** |
| **`NVARCHAR(n)`** | 가변 길이 유니코드 | 패딩 없음 | SQL Server, Oracle |
| **`TEXT`** | 무제한 가변 | 패딩 없음 | PostgreSQL, MySQL, SQL Server |

**Oracle 의 `VARCHAR` vs `VARCHAR2`**: Oracle 은 역사적 이유로 `VARCHAR` 를 예약해 두고 "언젠가 ANSI SQL 표준과 다른 의미가 될 수 있다" 는 경고와 함께 **`VARCHAR2` 사용을 권장** 한다. 현재는 실질적으로 동일하지만 Oracle 코드에서는 `VARCHAR2` 가 관습이며, 다른 DBMS 에는 `VARCHAR2` 자체가 없다.

**`CHAR` 비교의 함정**:

```sql
-- CHAR(5) 컬럼에 저장된 'A' 는 실제로 'A    ' (공백 4개 패딩)
-- SQL 표준: 비교 연산자는 trailing space 무시
SELECT * FROM t WHERE name = 'A';      -- 매치 (대부분 DBMS)

-- LIKE 는 공백을 문자로 취급
SELECT * FROM t WHERE name LIKE 'A';   -- 'A' 만 매치 (공백 제외)
SELECT * FROM t WHERE name LIKE 'A%';  -- 'A    ' 도 매치
```

**선택 기준**:

- **고정 길이가 확실**: `CHAR` — 국가 코드(`KR`, `US`), 성별(`M`/`F`)처럼 길이가 고정된 코드
- **가변 길이**: `VARCHAR`/`VARCHAR2` — 이름·이메일·짧은 설명
- **대용량 텍스트**: `TEXT`, `CLOB` — 본문, JSON 문서

**공간 효율**: VARCHAR 는 저장 시 **길이 접두사**(보통 1~2 바이트)를 추가로 저장하지만, 평균적으로 CHAR 보다 공간 효율적이다. CHAR 는 패딩 공간까지 모두 저장한다.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

DDL은 대영역 2 "SQL 활용"의 첫머리를 차지하기 때문에 매 회차 거의 확실히 1~2문항이 출제된다. 전통적으로 다음 다섯 가지 관점에서 문제가 나온다.

1. **SQL 명령의 분류**: `SELECT`·`INSERT`·`COMMIT`·`CREATE` 등을 제시하고 DDL/DML/DCL/TCL로 분류하도록 요구한다. `CREATE`·`ALTER`·`DROP`·`RENAME`·`TRUNCATE`가 DDL임을 반드시 외워야 한다.
2. **TRUNCATE vs DELETE**: "WHERE 절 사용 가능 여부", "로그 기록량", "롤백 가능 여부", "자동 커밋 여부", "구조 유지 여부" 중 최소 하나가 매 회차 단골로 등장한다.
3. **제약조건**: 다섯 가지 제약조건의 이름과 의미를 묻는 문항이 빈번하다. 특히 "NULL을 허용하는가"가 PRIMARY KEY와 UNIQUE를 구별하는 포인트다.
4. **DROP의 CASCADE/RESTRICT**: 외래키 충돌 시 삭제 동작의 차이를 묻는 문제가 출제된다.
5. **자료형 구분**: `CHAR` vs `VARCHAR`, `NUMBER(10,2)`의 해석 등은 간단하지만 의외로 자주 나온다.

선택지 패턴에서는 다음 함정을 조심해야 한다. 첫째, 정답이 분류상 DDL이 아닌 명령(예: `SELECT`, `GRANT`)이 포함된 보기. 둘째, "TRUNCATE는 데이터와 테이블을 모두 삭제한다"는 지문처럼 사실을 반만 맞게 기술한 보기. 셋째, "TRUNCATE에 WHERE 절을 붙일 수 있다"는 명백한 거짓 보기. 넷째, "PRIMARY KEY는 NULL을 허용한다"는 거짓 진술. 다섯째, "DDL은 롤백할 수 있다"는 거짓 진술.

### 6.2. 실무 활용

실무에서 DDL은 대개 **마이그레이션(Migration) 스크립트** 형태로 형상 관리 시스템에 저장된다. 개발자는 테이블 변경이 필요할 때 새로운 DDL 파일을 추가하고, 배포 파이프라인(CI/CD)이 이 파일을 순서대로 적용한다. 이렇게 함으로써 여러 환경(개발·스테이징·운영)의 스키마를 동일하게 유지하고, 언제 누가 어떤 변경을 가했는지 추적할 수 있다.

또 한 가지 실무 원칙은 "운영 중 테이블에 대한 `ALTER`·`DROP`은 최소화한다"는 것이다. DDL은 묵시적 커밋과 테이블 잠금을 유발하기 때문에, 트래픽이 몰리는 상황에서 섣부른 DDL은 서비스 중단으로 이어질 수 있다. 대형 서비스에서는 **온라인 스키마 변경(Online Schema Change)** 도구를 사용해 잠금을 최소화한 채 ALTER를 수행하기도 한다. 시험 범위를 벗어나지만, DDL의 "묵시적 커밋·잠금"이 어떤 실무 문제를 낳는지 배경지식으로 알아두면 좋다.

## 7. 자주 틀리는 점 · 암기 포인트

- **DDL 5인방 암기**: `CREATE` / `ALTER` / `DROP` / `RENAME` / `TRUNCATE`. 정처산기에서는 "`MERGE`는 DDL이다"와 같은 거짓 보기가 종종 등장한다. `MERGE`는 DML이다.
- **TRUNCATE는 DDL**: WHERE 절이 없고, 묵시적 커밋이 발생하며, 로그 기록량이 적어 빠르다. 그러나 트리거는 실행되지 않는다. 이 네 가지를 세트로 외운다.
- **DELETE vs TRUNCATE vs DROP**: "행만 지움"(DELETE), "행만 지우되 구조 유지"(TRUNCATE), "행·구조·권한까지 지움"(DROP). 세 단어만 외워도 객관식 지문의 절반이 풀린다.
- **PRIMARY KEY vs UNIQUE**: 유일성은 동일하지만 PK는 **NOT NULL**이 강제되며 테이블당 **한 개**만 둘 수 있다. UNIQUE는 NULL을 허용하고 여러 개 선언 가능.
- **FOREIGN KEY의 동작**: `CASCADE`, `SET NULL`, `SET DEFAULT`, `RESTRICT`, `NO ACTION`. "참조 무결성"이라는 용어와 함께 기억한다.
- **CHECK vs DEFAULT**: CHECK는 값의 유효성을 검사하고, DEFAULT는 입력이 없을 때 값을 채워준다. 이 둘을 같은 제약조건으로 착각하기 쉽다.
- **암묵적 커밋의 방향**: DDL 앞뒤 모두에서 커밋이 일어난다. "DDL 이전의 DML까지 함께 커밋된다"가 핵심.
- **RENAME은 DDL**: 단순히 이름만 바꾸는 것처럼 보여도 시스템 카탈로그를 수정하므로 DDL로 분류한다.

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 DDL(Data Definition Language)에 속하는 명령만으로 묶인 것은?

① SELECT, INSERT, UPDATE, DELETE  
② CREATE, ALTER, DROP, RENAME  
③ GRANT, REVOKE, COMMIT, ROLLBACK  
④ COMMIT, ROLLBACK, SAVEPOINT, MERGE

**[정답]** ②  
**해설:** ①은 모두 DML이다. ③의 GRANT·REVOKE는 DCL, COMMIT·ROLLBACK은 TCL이다. ④의 COMMIT·ROLLBACK·SAVEPOINT는 TCL이고, MERGE는 DML이다. 따라서 DDL로만 묶인 보기는 `CREATE`, `ALTER`, `DROP`, `RENAME`이 함께 제시된 ②이다. TRUNCATE까지 포함한 5인방을 함께 기억해 두면 변형 문제에도 대응할 수 있다.

### 문제 2 (4지선다)

다음 중 `TRUNCATE`와 `DELETE`에 대한 설명으로 옳지 않은 것은?

① `TRUNCATE`는 `WHERE` 절을 사용할 수 없으나 `DELETE`는 사용할 수 있다.  
② `TRUNCATE`는 DDL이며 대개 자동 커밋되지만, `DELETE`는 DML이므로 명시적 커밋 전까지 롤백할 수 있다.  
③ `TRUNCATE`는 대상 테이블의 구조까지 함께 삭제하여 이후 `INSERT` 할 수 없다.  
④ 일반적으로 대용량 테이블을 전부 비울 때는 `TRUNCATE`가 `DELETE`보다 빠르다.

**[정답]** ③  
**해설:** `TRUNCATE`는 모든 행을 제거하지만 테이블의 **구조(스키마)는 유지**한다. 구조까지 함께 제거하는 명령은 `DROP`이다. 따라서 ③이 잘못된 설명이다. ①·②·④는 모두 사실이다. 특히 ②의 "DDL은 묵시적 커밋, DML은 명시적 커밋 전까지 롤백 가능"이라는 구분은 빈출 포인트다.

### 문제 3 (4지선다)

다음 `CREATE TABLE` 문에서 선언된 제약조건 중 **포함되지 않은 것**은?

```sql
CREATE TABLE ORDERS (
    ORDER_ID   CHAR(10)     NOT NULL,
    CUST_ID    CHAR(5)      NOT NULL,
    AMOUNT     NUMBER(10,2) DEFAULT 0 NOT NULL,
    STATUS     CHAR(1),
    CONSTRAINT PK_ORDERS       PRIMARY KEY (ORDER_ID),
    CONSTRAINT CK_ORDERS_STAT  CHECK (STATUS IN ('N','P','C')),
    CONSTRAINT FK_ORDERS_CUST  FOREIGN KEY (CUST_ID) REFERENCES CUSTOMER(CUST_ID)
);
```

① NOT NULL  
② PRIMARY KEY  
③ UNIQUE  
④ FOREIGN KEY

**[정답]** ③  
**해설:** 본문에서 확인할 수 있는 제약조건은 `NOT NULL`(ORDER_ID·CUST_ID·AMOUNT), `DEFAULT`(AMOUNT), `PRIMARY KEY`(PK_ORDERS), `CHECK`(CK_ORDERS_STAT), `FOREIGN KEY`(FK_ORDERS_CUST) 다섯 종류다. `UNIQUE` 제약은 어디에도 없으므로 정답은 ③이다. 여섯 가지 제약조건의 이름을 암기한 뒤 "어느 것이 빠졌는가"를 묻는 형태로 변형 출제될 수 있으니 본문 예시를 다시 한 번 읽어 두자.

### 문제 4 (약술형)

**문항:** `DROP TABLE`과 `TRUNCATE TABLE`, 그리고 `DELETE FROM` 세 명령의 차이점을 (1) SQL 분류, (2) WHERE 절 사용 가능 여부, (3) 테이블 구조 유지 여부, (4) 롤백 가능 여부의 네 가지 관점에서 각각 한 줄로 비교하여 설명하시오.

**[정답]**

| 관점 | `DROP TABLE` | `TRUNCATE TABLE` | `DELETE FROM` |
|---|---|---|---|
| (1) SQL 분류 | DDL | DDL | DML |
| (2) WHERE 절 | 사용 불가 | 사용 불가 | 사용 가능 |
| (3) 구조 유지 | 구조·데이터 모두 삭제 | 구조 유지, 데이터만 삭제 | 구조 유지, 데이터만 삭제 |
| (4) 롤백 가능 | 묵시적 커밋으로 사실상 불가 | 묵시적 커밋으로 사실상 불가 | 트랜잭션 안에서 가능 |

`DROP`은 객체 자체를 제거하므로 이후 다시 `CREATE` 해야 한다. `TRUNCATE`는 모든 행을 빠르게 비우고 싶을 때 사용하며 WHERE 조건이 없다. `DELETE`는 조건을 걸어 일부 행만 선택적으로 지울 수 있고, 트랜잭션을 열어 놓은 상태에서 `ROLLBACK`할 수 있다는 점에서 가장 유연하다. 이 세 가지 명령의 분류와 동작 차이는 시험에 가장 자주 나오는 비교 포인트이다.

### 문제 5 (약술형)

**문항:** 아래 요구사항을 만족하는 `STUDENT` 테이블을 `CREATE TABLE` 문으로 작성하시오.

- 학번(`STU_ID`)은 길이 9의 고정 길이 문자이며 기본키이다.
- 이름(`STU_NAME`)은 최대 30자 가변 길이 문자이며 NULL을 허용하지 않는다.
- 이메일(`EMAIL`)은 최대 100자 가변 길이 문자이고 유일해야 한다(NULL은 허용).
- 학년(`GRADE`)은 1, 2, 3, 4 중 하나의 정수만 허용한다.
- 입학일(`ADM_DATE`)은 날짜 타입이며 기본값은 시스템 현재 시각이다.
- 학과 코드(`DEPT_CODE`)는 `DEPARTMENT(DEPT_CODE)` 테이블을 참조한다.

**[정답]**

```sql
CREATE TABLE STUDENT (
    STU_ID     CHAR(9)      NOT NULL,
    STU_NAME   VARCHAR2(30) NOT NULL,
    EMAIL      VARCHAR2(100),
    GRADE      NUMBER(1)    NOT NULL,
    ADM_DATE   DATE         DEFAULT SYSDATE NOT NULL,
    DEPT_CODE  CHAR(4),
    CONSTRAINT PK_STUDENT        PRIMARY KEY (STU_ID),
    CONSTRAINT UK_STUDENT_EMAIL  UNIQUE (EMAIL),
    CONSTRAINT CK_STUDENT_GRADE  CHECK (GRADE IN (1, 2, 3, 4)),
    CONSTRAINT FK_STUDENT_DEPT   FOREIGN KEY (DEPT_CODE)
        REFERENCES DEPARTMENT (DEPT_CODE)
);
```

해설: 요구사항의 각 항목이 어떤 제약조건과 자료형으로 표현되는지 확인하자. 학번은 고정 길이이므로 `CHAR(9)`, 이름·이메일은 가변 길이이므로 `VARCHAR2`를 사용한다. "NULL을 허용하지 않는다"는 `NOT NULL`, "유일해야 한다"는 `UNIQUE`, "값의 목록을 제한한다"는 `CHECK`, "기본값"은 `DEFAULT`, "다른 테이블 참조"는 `FOREIGN KEY ... REFERENCES`로 표현된다. 참조 테이블이 먼저 존재해야 FK가 유효하다는 점도 기억해 두자.

## 관련 항목

- [이전: 물리 데이터저장소](1_3_1_물리_데이터저장소.md)
- [다음: DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
- **같은 중영역 항목**:
  - [DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
  - [DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
  - [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
