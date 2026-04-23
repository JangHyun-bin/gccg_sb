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

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 §9는 본문 §1~§8의 수험 중심 설명을 "표준 문서가 실제로 뭐라고 쓰는지"라는 관점에서 한 겹 더 얹어 두는 보강 부록이다. 단순히 시험용 키워드를 외우는 것을 넘어 PostgreSQL 공식 매뉴얼 · ANSI/ISO SQL 표준 · GeeksforGeeks 교재 · TTA 용어사전 등 원전에서 DDL이 어떻게 정의되는지를 발췌·번역하고, 데이터베이스(Database) 도메인의 핵심 개념(인덱스·정규형·PL/pgSQL·트랜잭셔널 DDL)을 함께 시각화한다. 본문 §1~§8은 수험 관점에 최적화되어 있어 "그래서 실제 표준이 뭐라고 하는가"를 바로 연결하기 어렵다. §9는 그 연결 고리 역할을 한다.

### 9.1 PostgreSQL · ANSI SQL · GfG 핵심 발췌

본 절에서는 PostgreSQL 18 공식 매뉴얼 4개 챕터(Ch 5 Data Definition, Ch 11 Indexes, Ch 41 PL/pgSQL)와 GeeksforGeeks DBMS/SQL 튜토리얼에서 DDL 관련 원문을 발췌·번역한다. 각 블록은 "원문 · 번역 · 해설"의 3단 구조를 따른다.

#### 9.1.1 PostgreSQL Manual — Chapter 5.1 Table Basics

> **PostgreSQL 18 Manual — §5.1 Table Basics** (PostgreSQL 18.3 공식 문서 발췌·번역)
>
> 관계형 데이터베이스(Relational Database)의 테이블은 종이 위의 표와 매우 유사하다. 이는 행(Row)과 열(Column)로 구성되며, 열의 개수와 순서는 고정되어 있고 각 열은 이름을 갖는다. 행의 개수는 가변적이며, 현재 저장된 데이터 양을 반영한다. SQL은 테이블 내 행의 순서를 보장하지 않으며, 정렬(Sorting)을 명시적으로 요청하지 않는 한 테이블을 읽을 때 행이 임의의 순서로 나타날 수 있다. 또한 SQL은 행에 고유 식별자(Unique Identifier)를 부여하지 않으므로, 완전히 동일한 여러 행이 한 테이블에 존재할 수도 있다. 이는 SQL의 수학적 모델(집합 이론)의 결과이지만 일반적으로 바람직하지 않으며, 이후 장에서 이 문제를 다루는 방법(기본 키 제약 등)을 설명한다.
>
> *원문: "A table in a relational database is much like a table on paper: It consists of rows and columns. The number and order of the columns is fixed, and each column has a name. The number of rows is variable — it reflects how much data is stored at a given moment. SQL does not make any guarantees about the order of the rows in a table."*

이 원문은 본문 §1에서 설명한 "DDL이 만드는 것은 데이터가 아니라 틀(Structure)"이라는 주장을 표준 문서 차원에서 확인시켜준다. 특히 "SQL은 행에 고유 식별자를 부여하지 않는다"라는 문구는 기본 키(Primary Key, PK) 제약조건이 왜 필요한지를 설명하는 원전 근거가 된다. 관계형 모델이 수학적으로는 "중복 행 허용"을 전제하기 때문에, 실무에서 이를 막으려면 DDL 선언 단계에서 PK·UNIQUE 제약을 명시해야만 한다 [PostgreSQL 18 §5.1].

#### 9.1.2 PostgreSQL Manual — Chapter 11.2 Index Types

> **PostgreSQL 18 Manual — §11.2 Index Types** (PostgreSQL 18.3 공식 문서 발췌·번역)
>
> PostgreSQL은 여러 종류의 인덱스를 제공한다: B-tree, Hash, GiST, SP-GiST, GIN, BRIN, 그리고 확장 모듈인 bloom이다. 각 인덱스 유형은 서로 다른 유형의 인덱싱 가능한 절(Indexable Clause)에 가장 적합한 서로 다른 알고리즘을 사용한다. 기본적으로 `CREATE INDEX` 명령은 B-tree 인덱스를 생성하며, 이는 가장 일반적인 상황에 적합하다. 다른 인덱스 유형은 `USING` 키워드 다음에 인덱스 유형 이름을 작성하여 선택한다. 예를 들어 Hash 인덱스를 생성하려면 `CREATE INDEX name ON table USING HASH (column)` 형식을 사용한다.
>
> *원문: "PostgreSQL provides several index types: B-tree, Hash, GiST, SP-GiST, GIN, BRIN, and the extension bloom. Each index type uses a different algorithm that is best suited to different types of indexable clauses. By default, the CREATE INDEX command creates B-tree indexes, which fit the most common situations."*

본문 §5.7에서 언급한 `CREATE INDEX`는 시험 범위상 "B-tree 유일/비유일" 정도만 다뤘지만, 실제 PostgreSQL은 6종 + 확장 모듈을 지원한다. 특히 **B-tree는 등호·범위 연산자(`<`, `<=`, `=`, `>=`, `>`)와 `BETWEEN`·`IN`·`IS NULL`·전방 일치 `LIKE 'foo%'`에 사용 가능**하지만, 후방 일치 `LIKE '%bar'`에는 사용할 수 없다는 점이 실무 최적화의 핵심 원칙이다 [PostgreSQL 18 §11.2.1]. Hash 인덱스는 등호 비교(`=`)만 가능하고, GIN은 배열·JSON·전문 검색, BRIN은 물리 정렬이 상관된 시계열 데이터에 최적이다 [PostgreSQL 18 §11.2.2~§11.2.6]. 시험에서 "인덱스가 있는데 왜 Seq Scan이 나오는가?"라는 질문의 답은 대부분 "사용한 연산자가 해당 인덱스 유형과 맞지 않는다"이다.

#### 9.1.3 PostgreSQL Manual — Chapter 41 PL/pgSQL

> **PostgreSQL 18 Manual — Chapter 41 PL/pgSQL** (PostgreSQL 18.3 공식 문서 발췌·번역)
>
> PL/pgSQL은 PostgreSQL 데이터베이스 시스템을 위한 적재 가능한(Loadable) 절차적 언어(Procedural Language)다. PL/pgSQL의 설계 목표는 함수·프로시저·트리거를 작성할 수 있고, 제어 구조(Control Structure)를 언어에 추가하며, 복잡한 계산(Complex Computation)을 수행하고, SQL 함수를 상속받으며, 서버에서 사용할 수 있는 모든 데이터 타입·연산자·함수를 그대로 사용할 수 있는 프로시저 언어를 만드는 것이었다. PL/pgSQL은 플랜 캐싱(Plan Caching)과 `CREATE FUNCTION`·`CREATE PROCEDURE` DDL로 관리된다.
>
> *원문: "PL/pgSQL is a loadable procedural language for the PostgreSQL database system. Design goals: create a loadable procedural language that can be used to create functions, procedures and triggers, add control structures to the SQL language, can perform complex computations, inherits all user-defined types, functions, and operators."*

PL/pgSQL은 Oracle PL/SQL과 문법적으로 매우 유사한 벤더 확장이지만, PostgreSQL 특유의 **트랜잭셔널 DDL**(§9.5.1 참고) 특성 덕분에 `CREATE FUNCTION` · `CREATE PROCEDURE` 같은 DDL을 트랜잭션 안에서 실행하고 `ROLLBACK`으로 되돌릴 수 있다는 고유한 장점을 갖는다 [PostgreSQL 18 Ch 41.1]. 시험에서는 "PL/SQL은 Oracle, PL/pgSQL은 PostgreSQL, T-SQL은 SQL Server"라는 매핑만 기억하면 되지만, 실무에서는 이 세 언어의 트랜잭션·커밋 처리 방식이 미묘하게 달라 포팅(Porting) 시 유의해야 한다.

#### 9.1.4 GeeksforGeeks — Database Languages

> **GeeksforGeeks DBMS Tutorial — Database Languages** (2026-04-17 갱신)
>
> 데이터베이스 언어(Database Language)는 데이터베이스 내에서 데이터를 정의·조작·제어하는 데 사용되는 특수한 명령과 지시의 집합이다. 각 언어 유형은 데이터베이스 관리에서 고유한 역할을 수행하며, 데이터의 효율적 저장·검색·보안을 보장한다. 주요 데이터베이스 언어는 DDL(Data Definition Language) — `CREATE` · `ALTER` · `DROP` · `TRUNCATE` · `COMMENT` · `RENAME`, DML(Data Manipulation Language) — `INSERT` · `UPDATE` · `DELETE` · `MERGE` · `CALL` · `EXPLAIN PLAN` · `LOCK TABLE`, DCL(Data Control Language) — `GRANT` · `REVOKE`, TCL(Transaction Control Language) — `ROLLBACK` · `COMMIT` · `SAVEPOINT`, 그리고 DQL(Data Query Language) — `SELECT`의 5종으로 분류된다.
>
> *원문: "Database languages are specialized sets of commands and instructions used to define, manipulate and control data within a database. Each language type plays a distinct role in database management."*

본문 §4.1은 "DDL 5명령(CREATE · ALTER · DROP · RENAME · TRUNCATE)"을 강조했지만, GeeksforGeeks는 여기에 **`COMMENT`**(데이터 사전에 주석 추가)를 DDL에 포함한다 [GfG — DBMS Intro]. 이는 분류 경계가 교재마다 약간씩 다른 전형적인 예로, 시험에서는 주로 "CREATE/ALTER/DROP"의 3종 핵심에서 출제된다. 또한 GfG는 `EXPLAIN PLAN` · `LOCK TABLE`을 DML로 분류하는데, 이는 Oracle 교재의 전통적 분류를 따른 것이다. 반대로 ANSI/ISO SQL 표준은 이러한 구분 자체가 표준 용어가 아니며, "실행 목적에 따른 관례적 분류"일 뿐이라는 점도 기억해야 한다.

### 9.2 ANSI/ISO SQL 표준 진화와 DDL

ANSI/ISO SQL 표준(ISO/IEC 9075)은 1986년 SQL-86(ANSI X3.135-1986)으로 최초 제정된 이래 지금까지 9차례 개정되었다. DDL은 SQL의 가장 오래된 구성 요소이며, 표준의 각 판마다 새로운 DDL 명령·객체·제약이 추가되어 왔다. 이 절에서는 SQL-86부터 SQL:2023까지 DDL의 표준 진화를 정리한다.

**SQL-86(SQL1)**은 `CREATE TABLE` · `CREATE VIEW` · `CREATE INDEX`(사실은 구현 정의)와 기본 5개 데이터 타입(`CHAR`, `NUMERIC`, `DECIMAL`, `INTEGER`, `SMALLINT`, `FLOAT`)을 정의했다. 당시에는 외래키(Foreign Key, FK)·참조 무결성·제약조건 이름 부여가 없었고, `ALTER TABLE`조차 표준화되지 않아 구현체마다 문법이 달랐다. **SQL-89**는 참조 무결성을 표준화했고, `PRIMARY KEY` · `FOREIGN KEY` · `UNIQUE` · `CHECK` · `DEFAULT`의 5대 제약이 표준에 편입되었다 [ANSI X3.135-1989].

**SQL-92(SQL2)**는 현대 SQL의 모습을 확립한 분기점이다. `CREATE SCHEMA` · `CREATE DOMAIN` · `CREATE ASSERTION` · `CREATE CHARACTER SET` · `CREATE COLLATION` · `CREATE TRANSLATION` 같은 다양한 객체가 표준화되었고, 특히 본문 §5.1에서 인용한 `CREATE SCHEMA AUTHORIZATION` 형식이 여기서 기원한다. 또한 외부 조인(`LEFT OUTER JOIN`), `CASE` 표현식, `VARCHAR(n)`, 확장 `CHECK`, `CONNECT`/`DISCONNECT` 등이 모두 SQL-92의 산물이다 [ANSI X3.135-1992].

**SQL:1999(SQL3)**는 객체-관계형 확장이 중심이었다. `CREATE TYPE`(사용자 정의 타입, User-Defined Type, UDT) · `CREATE TRIGGER` · `CREATE ROLE`이 새로 추가되었고, 재귀 공통 테이블 식 `WITH RECURSIVE`, BOOLEAN 데이터 타입, 배열·행·LOB 타입이 표준화되었다. **SQL:2003**은 시퀀스 객체(`CREATE SEQUENCE`)·IDENTITY 컬럼·`MERGE` 문·윈도우 함수(`OVER`)·XML 타입을 표준화했다. 본문 §5.7에서 다룬 `MERGE`가 바로 이 판부터 공식 DML로 편입된 것이다 [ISO/IEC 9075:2003].

**SQL:2008**은 `TRUNCATE TABLE`을 드디어 공식 표준으로 편입했다(그 전까지는 사실상 벤더 확장). 본문 §4.3의 "TRUNCATE는 DDL"이라는 명제는 SQL:2008에서 표준화된 것이다. **SQL:2011**은 시간 테이블(Temporal Table) — `PERIOD FOR SYSTEM_TIME` · `AS OF` 절 — 을 도입했다. **SQL:2016**은 JSON 지원·다형 테이블 함수(Polymorphic Table Function, PTF)·행 패턴 매칭(`MATCH_RECOGNIZE`)을 추가했고, 가장 최근인 **SQL:2023**은 `CREATE TABLE LIKE`·속성 그래프(Property Graph)·다차원 배열 표준화·`ANY_VALUE` 집계·`GREATEST`/`LEAST` 함수를 포함한다 [ISO/IEC 9075:2023].

한편 **표준 vs 벤더 확장**의 간극은 DDL에서 특히 크다. Oracle의 `VARCHAR2`(본문 §5.8 참고) · `NUMBER(p, s)` · `CREATE SYNONYM` · `CREATE DATABASE LINK`는 표준에 없는 Oracle 전용 DDL이며, SQL Server의 `CREATE PROCEDURE ... AS BEGIN ... END` · PostgreSQL의 `CREATE INDEX CONCURRENTLY` · MySQL의 `AUTO_INCREMENT`도 모두 벤더 확장이다. 정처산기 시험은 대체로 "Oracle + SQL-92" 관습을 따르므로 `VARCHAR2` · `NUMBER(10, 2)` · `DEFAULT SYSDATE` 같은 Oracle 문법이 표준처럼 제시된다는 점에 유의해야 한다.

**ACID 트랜잭션 모델**도 SQL 표준의 핵심 개념이다. Codd가 1981년 제안한 ACID(Atomicity · Consistency · Isolation · Durability)는 SQL-92에서 4개 격리수준(`READ UNCOMMITTED` · `READ COMMITTED` · `REPEATABLE READ` · `SERIALIZABLE`)으로 표준화되었다. DDL은 대부분의 RDBMS에서 묵시적 커밋을 일으키므로 트랜잭션 경계와 밀접하게 연관되며(본문 §5.6 참고), PostgreSQL만이 예외적으로 DDL도 트랜잭션에 포함할 수 있다(§9.5.1 참고) [ISO/IEC 9075:1992 §4.28].

**SQL 격리수준과 이상 현상**을 표로 정리하면 다음과 같다.

| 격리수준 | Dirty Read | Non-repeatable Read | Phantom Read | Lost Update | 성능 |
|---|---|---|---|---|---|
| `READ UNCOMMITTED` | 허용 | 허용 | 허용 | 허용 | 최고 |
| `READ COMMITTED` (PostgreSQL · Oracle 기본) | 차단 | 허용 | 허용 | 허용 | 높음 |
| `REPEATABLE READ` (MySQL InnoDB 기본) | 차단 | 차단 | 허용(표준)·차단(InnoDB) | 일부 차단 | 중간 |
| `SERIALIZABLE` | 차단 | 차단 | 차단 | 차단 | 낮음 |

PostgreSQL은 `REPEATABLE READ`를 사실상 스냅샷 격리(Snapshot Isolation)로 구현하여 팬텀 리드까지 차단하며, `SERIALIZABLE`은 SSI(Serializable Snapshot Isolation)로 구현된다. 이로 인해 PostgreSQL의 격리수준은 이론적인 ANSI 모델보다 한 단계 더 강한 보장을 제공한다 [PostgreSQL 18 §13.2 Transaction Isolation]. DDL은 원칙적으로 모든 격리수준과 독립적이지만, 장시간 실행되는 `ALTER TABLE`은 MVCC 체인을 길게 만들어 성능에 영향을 줄 수 있다.

### 9.3 CREATE/ALTER/DROP · TRUNCATE · RENAME 상세 비교

본문 §4.1은 DDL 5명령의 개요를 제시했고 §4.3은 `TRUNCATE`와 `DELETE`·`DROP`을 비교했다. 여기서는 그 비교를 PostgreSQL · Oracle · MySQL · SQL Server의 네 DBMS 관점에서 확장하여 각 명령이 어떤 시스템 효과를 일으키는지, 그리고 표준과 어떻게 다른지를 한눈에 볼 수 있는 종합 비교표를 제공한다. 이 표는 특히 실무 배포 스크립트 작성 시 체크리스트로 활용할 수 있다.

| 명령 | 대상 객체 | 락(Lock) 수준 | 트랜잭셔널 | 묵시 커밋 | 롤백 | WAL/REDO | 표준 여부 |
|---|---|---|---|---|---|---|---|
| `CREATE TABLE` | 스키마 객체 | ACCESS EXCLUSIVE (PostgreSQL) · 없음(Oracle은 DDL 잠금) | PostgreSQL ✓ / Oracle ✗ / MySQL 8.0+ Atomic DDL · SQL Server ✓ | Oracle · MySQL(암묵적) | PostgreSQL 가능, 타 DBMS 불가 | 최소 로깅 | SQL-86 표준 |
| `ALTER TABLE ... ADD COLUMN` | 테이블 | ACCESS EXCLUSIVE (PostgreSQL 11+ NULL 추가는 빠름) | PostgreSQL ✓ | Oracle · MySQL | PostgreSQL 가능 | 컬럼 추가만 최소 로깅 | SQL-92 표준 |
| `ALTER TABLE ... DROP COLUMN` | 테이블 | ACCESS EXCLUSIVE | PostgreSQL ✓ | Oracle · MySQL | PostgreSQL 가능 | 카탈로그만 수정(물리 공간은 지연 회수) | SQL-92 표준 |
| `DROP TABLE` | 스키마 객체 | ACCESS EXCLUSIVE | PostgreSQL ✓ | Oracle · MySQL | PostgreSQL 가능 (타 DBMS는 Flashback/휴지통) | 최소 로깅 | SQL-86 표준 |
| `TRUNCATE TABLE` | 테이블 | ACCESS EXCLUSIVE (PostgreSQL) · ROW EXCLUSIVE (MySQL) | PostgreSQL ✓ / Oracle ✗ | Oracle · MySQL · SQL Server | PostgreSQL 가능 | 최소 로깅(테이블 전체 재할당) | SQL:2008 표준 |
| `RENAME` / `ALTER TABLE RENAME TO` | 테이블 · 컬럼 · 인덱스 | ACCESS EXCLUSIVE | PostgreSQL ✓ | Oracle · MySQL | PostgreSQL 가능 | 카탈로그만 수정 | SQL-92 표준 |
| `CREATE INDEX CONCURRENTLY` | 인덱스 | SHARE UPDATE EXCLUSIVE (DML 허용) | PostgreSQL 전용 ✗ (트랜잭션 불가) | ✓(PostgreSQL) | 중단 시 INVALID 인덱스 남음 | 두 번 테이블 스캔 | 벤더 확장 |

이 표의 핵심 함의는 세 가지다. 첫째, **PostgreSQL은 거의 모든 DDL이 트랜잭셔널**이다. 이는 $\textit{타 RDBMS}$와 크게 다른 특징으로, 마이그레이션 스크립트를 하나의 큰 트랜잭션으로 감싸 원자적으로 적용할 수 있게 해준다. 둘째, `CREATE INDEX CONCURRENTLY`는 역으로 트랜잭션에 포함할 수 없는 유일한 예외인데, 이는 다른 세션의 DML과 교차하며 두 번 테이블을 스캔해야 하기 때문이다 [PostgreSQL 18 §11.6]. 셋째, **TRUNCATE는 SQL:2008에서 표준화**되었지만 각 DBMS의 묵시 커밋·트랜잭션 처리는 여전히 상이하다.

**참조 동작(Referential Action) 비교** — `ON DELETE`·`ON UPDATE` 뒤에 올 수 있는 5가지 옵션을 DBMS별로 비교하면 다음과 같다.

| 옵션 | 의미 | PostgreSQL | Oracle | MySQL(InnoDB) | SQL Server |
|---|---|---|---|---|---|
| `CASCADE` | 부모 변경을 자식에 전파 | ✓ | ✓ | ✓ | ✓ |
| `SET NULL` | 자식 FK를 NULL로 설정 (자식 컬럼이 NULL 허용 필요) | ✓ | ✓ | ✓ | ✓ |
| `SET DEFAULT` | 자식 FK를 DEFAULT 값으로 설정 | ✓ | ✓ (12c+) | ✓(구문만, 실제로는 RESTRICT처럼 동작) | ✓ |
| `RESTRICT` | 자식이 참조 중이면 변경 거부 (즉시 검사) | ✓ | ✗ | ✓ | ✗ |
| `NO ACTION` | 변경 후 트랜잭션 끝에서 검사 (기본값) | ✓ | ✓ (기본) | ✓ | ✓ (기본) |

이 표에서 특히 **Oracle은 `RESTRICT`를 지원하지 않고 `NO ACTION`이 기본**이라는 점을 기억해야 한다. 시험 지문에서 "Oracle에서 `ON DELETE RESTRICT`로 선언한다"는 지문은 사실상 거짓이며, Oracle은 `NO ACTION`만 허용한다 [Oracle 19c SQL Language Reference §Referential]. PostgreSQL은 `RESTRICT`와 `NO ACTION`을 모두 지원하되, 전자는 즉시 검사, 후자는 트랜잭션 말미 검사로 미묘한 차이가 있다 [PostgreSQL 18 §5.4.5].

### 9.4 신규 Mermaid 다이어그램 5종

본문 §3.2에서는 DDL 객체의 계층 관계를 클래스 다이어그램으로 보여줬다. 여기서는 데이터베이스 도메인의 고유한 5가지 관점을 추가로 시각화한다. 각 다이어그램은 "수험생 관점"이 아닌 "실무·표준 관점"에서 그려졌다는 점이 핵심이다.

#### 9.4.1 ER → 릴레이션 변환 (erDiagram)

ER 모델(Entity-Relationship Model)의 개체·속성·관계를 관계형 릴레이션으로 변환하는 과정은 정보처리기사·산업기사 필기의 단골 출제 주제이다. 아래 `erDiagram`은 "사원(Employee) — 부서(Department)" 관계를 실제 DDL로 변환한 결과를 보여준다. N:1 관계는 자식 측(Employee)에 FK를 추가하고, M:N 관계는 별도의 교차 테이블(Bridge Table)을 만든다.

```mermaid
erDiagram
    DEPARTMENT ||--o{ EMPLOYEE : "소속(1:N)"
    EMPLOYEE }o--o{ PROJECT : "할당(M:N)"
    EMPLOYEE ||--o{ EMP_PROJECT : "참여"
    PROJECT  ||--o{ EMP_PROJECT : "할당"

    DEPARTMENT {
        CHAR(4) DEPT_ID PK
        VARCHAR(50) DEPT_NAME
        VARCHAR(100) LOCATION
    }
    EMPLOYEE {
        CHAR(7) EMP_NO PK
        VARCHAR(30) EMP_NAME
        CHAR(4) DEPT_ID FK
        NUMBER SALARY
        DATE HIRE_DATE
    }
    PROJECT {
        CHAR(5) PROJ_ID PK
        VARCHAR(100) PROJ_NAME
        DATE START_DATE
    }
    EMP_PROJECT {
        CHAR(7) EMP_NO PK "FK"
        CHAR(5) PROJ_ID PK "FK"
        NUMBER ROLE
    }
```

M:N 관계인 "사원 — 프로젝트"는 교차 테이블 `EMP_PROJECT`로 분해되며, 이 테이블의 기본 키는 `(EMP_NO, PROJ_ID)` 복합 키이다. 본문 §5.1.3에서 "복합 키는 반드시 테이블 수준으로 선언"해야 한다고 했는데, 그 구체적 예가 바로 이 교차 테이블이다 [PostgreSQL 18 §5.4.5].

#### 9.4.2 정규화 단계 (비정규형 → BCNF)

정규화(Normalization)는 함수 종속(Functional Dependency, FD)을 근거로 테이블을 분해하여 삽입·갱신·삭제 이상(Anomaly)을 제거하는 기법이다. 아래 `flowchart LR`은 비정규형부터 BCNF까지의 각 단계에서 어떤 이상이 제거되는지를 시각화한다.

```mermaid
flowchart LR
    UNF["비정규형<br/>(Unnormalized Form)<br/>반복 그룹·복합 속성"] --> NF1["1NF<br/>원자 값(Atomic)"]
    NF1 --> NF2["2NF<br/>부분 함수 종속 제거"]
    NF2 --> NF3["3NF<br/>이행 함수 종속 제거"]
    NF3 --> BCNF["BCNF<br/>(Boyce-Codd)<br/>모든 결정자가 후보 키"]
    BCNF --> NF4["4NF<br/>다치 종속 제거"]
    NF4 --> NF5["5NF<br/>조인 종속 제거"]

    NF1 -.제거.-> A1["반복 그룹 이상"]
    NF2 -.제거.-> A2["부분 종속 이상"]
    NF3 -.제거.-> A3["이행 종속 이상"]
    BCNF -.제거.-> A4["결정자 종속 이상"]
```

1NF는 "각 속성이 원자값을 가져야 한다"는 조건이며, 전화번호를 쉼표로 묶어 하나의 컬럼에 저장하는 형태가 대표적 위반 사례이다. 2NF는 "부분 함수 종속 제거"로, 복합 키의 일부에만 종속되는 속성을 분리한다. 3NF는 "이행 함수 종속 제거"로, 키가 아닌 속성이 다른 키 아닌 속성에 종속되는 경우를 분리한다. BCNF는 "모든 결정자(Determinant)가 후보 키여야 한다"는 더 엄격한 조건이며, 3NF와 BCNF가 다른 드문 경우가 "다중 후보 키 + 겹침"일 때 발생한다. 4NF·5NF는 다치 종속(Multi-Valued Dependency, MVD)과 조인 종속(Join Dependency)을 다루며 실무에서는 드물다 [GfG — Normal Forms in DBMS].

#### 9.4.3 B-Tree 인덱스 구조

B-Tree(정확히는 B+Tree)는 PostgreSQL의 기본 인덱스 유형이다 [PostgreSQL 18 §11.2.1]. 루트 노드 → 내부 노드 → 리프 노드로 구성되며, 리프 노드에만 실제 데이터(또는 TID·RowID)가 저장된다. 아래 `flowchart TD`는 3단계 B+Tree 구조를 시각화한다.

```mermaid
flowchart TD
    ROOT["Root Node<br/>(키: 50, 100)"]
    ROOT --> IN1["Internal<br/>(키: 20, 35)"]
    ROOT --> IN2["Internal<br/>(키: 70, 85)"]
    ROOT --> IN3["Internal<br/>(키: 120, 150)"]

    IN1 --> L1["Leaf<br/>10, 15 → TID"]
    IN1 --> L2["Leaf<br/>25, 30 → TID"]
    IN1 --> L3["Leaf<br/>40, 45 → TID"]
    IN2 --> L4["Leaf<br/>55, 60 → TID"]
    IN2 --> L5["Leaf<br/>75, 80 → TID"]
    IN2 --> L6["Leaf<br/>90, 95 → TID"]
    IN3 --> L7["Leaf<br/>110, 115 → TID"]
    IN3 --> L8["Leaf<br/>130, 140 → TID"]
    IN3 --> L9["Leaf<br/>160, 180 → TID"]

    L1 -.연결.-> L2
    L2 -.연결.-> L3
    L3 -.연결.-> L4
    L4 -.연결.-> L5
    L5 -.연결.-> L6
```

B+Tree의 핵심은 **(1) 모든 리프가 같은 깊이**에 있어 조회 성능이 균일하고, **(2) 리프 노드들이 이중 연결 리스트로 이어져** 있어 범위 스캔(`WHERE age BETWEEN 20 AND 40`)이 효율적이며, **(3) 등호·범위·전방 일치·`IS NULL` 검색 모두 지원**한다는 점이다 [PostgreSQL 18 §11.2.1]. 반대로 후방 일치(`LIKE '%bar'`)는 어떤 B+Tree로도 가속할 수 없으며, 이때는 `pg_trgm` + GIN 인덱스가 필요하다.

#### 9.4.4 DDL 트랜잭션과 묵시적 커밋 (sequenceDiagram)

본문 §5.6은 "DDL 앞뒤로 묵시적 커밋이 발생한다"고 설명했다. 아래 `sequenceDiagram`은 Oracle · MySQL의 전통적 묵시 커밋 모델과 PostgreSQL의 트랜잭셔널 DDL 모델을 대조하여 시각화한다.

```mermaid
sequenceDiagram
    autonumber
    participant U as 사용자 세션
    participant T as 트랜잭션 매니저
    participant C as 카탈로그

    Note over U,C: (a) Oracle / MySQL — 묵시 커밋
    U->>T: INSERT INTO t VALUES (...)
    T-->>U: OK (미커밋)
    U->>T: CREATE TABLE u (...)
    T->>T: 묵시적 COMMIT (직전 INSERT 확정)
    T->>C: 카탈로그 갱신
    T->>T: 묵시적 COMMIT (DDL 확정)
    T-->>U: "Table created"

    Note over U,C: (b) PostgreSQL — 트랜잭셔널 DDL
    U->>T: BEGIN
    U->>T: INSERT INTO t VALUES (...)
    U->>T: CREATE TABLE u (...)
    T->>C: 카탈로그 갱신 (트랜잭션 안)
    U->>T: ROLLBACK
    T->>C: 카탈로그 복원 (DDL 취소)
    T-->>U: "ROLLBACK" (INSERT · CREATE 모두 취소)
```

이 대조가 중요한 이유는 시험에서 "DDL은 롤백 가능한가?"라는 질문의 답이 **DBMS에 따라 다르다**는 점이다. 정처산기 시험은 주로 Oracle 관습을 따르므로 "사실상 불가"가 정답이지만, 실무에서는 PostgreSQL 마이그레이션 도구(Flyway · Liquibase · Alembic)가 이 트랜잭셔널 DDL 특성을 적극 활용한다 [PostgreSQL 18 Ch 13].

#### 9.4.5 CREATE TABLE 실행 파이프라인과 옵티마이저

본문 §3.3의 시퀀스 다이어그램은 `CREATE TABLE`의 실행 흐름을 보여줬다. 여기서는 그것을 확장하여 SQL 실행의 전체 파이프라인(파서 → 분석기 → 옵티마이저 → 실행기)이 DDL과 DML에서 어떻게 다른지를 시각화한다.

```mermaid
flowchart TD
    SQL["SQL 입력<br/>(CREATE / SELECT / INSERT)"]
    SQL --> P["Parser<br/>(구문 분석)"]
    P --> A["Analyzer<br/>(의미 분석·객체명 확인)"]
    A --> BR{"문장 유형"}

    BR -->|DDL| DDL_PATH["DDL Processor<br/>(카탈로그 직접 갱신)"]
    DDL_PATH --> CAT["시스템 카탈로그<br/>pg_class · pg_attribute"]
    DDL_PATH --> COMMIT_D["묵시적 COMMIT<br/>(Oracle) 또는 트랜잭션 유지(PG)"]

    BR -->|DML| RW["Rewriter<br/>(뷰·규칙 확장)"]
    RW --> PLAN["Planner / Optimizer<br/>(Cost-Based)"]
    PLAN --> STAT["통계 정보 참조<br/>pg_stats · ANALYZE"]
    PLAN --> EXEC["Executor<br/>(실행 계획 실행)"]
    EXEC --> DATA["힙·인덱스 접근"]
```

**DDL과 DML의 파이프라인 차이**는 다음과 같다. DDL은 옵티마이저를 거치지 않고 **직접 카탈로그를 갱신**하는 반면, DML은 **Rewriter(뷰·규칙 전개) → Planner(비용 기반 최적화) → Executor**의 3단계를 거친다. 이 때문에 DDL은 실행 계획이 없고 `EXPLAIN` 대상도 아니다. 또한 옵티마이저는 통계 정보(PostgreSQL의 경우 `pg_stats`, Oracle의 경우 `DBA_TAB_STATISTICS`)를 참조하여 비용을 계산하므로, `CREATE INDEX` 후에는 반드시 `ANALYZE`를 실행하여 옵티마이저가 새 인덱스를 고려하도록 유도해야 한다 [PostgreSQL 18 §14.2].

### 9.5 심화 박스

#### 9.5.1 심화: PostgreSQL 트랜잭셔널 DDL

PostgreSQL의 가장 독특한 특성 중 하나는 **거의 모든 DDL이 트랜잭션 안에서 실행되며 `ROLLBACK` 가능**하다는 점이다. 이는 MVCC(Multi-Version Concurrency Control) 구현과 시스템 카탈로그 자체가 일반 테이블로 구현되어 있기 때문에 가능하다. Oracle · MySQL · SQL Server는 DDL 실행 시 암묵적 커밋을 강제하므로 이 기능을 제공할 수 없다. 예를 들어 아래 트랜잭션은 PostgreSQL에서만 동작한다.

```sql
BEGIN;
CREATE TABLE trial (id SERIAL PRIMARY KEY, name TEXT);
INSERT INTO trial (name) VALUES ('test');
ALTER TABLE trial ADD COLUMN email TEXT;
-- 문제 발견 → 전체 롤백
ROLLBACK;
-- trial 테이블 자체가 존재하지 않음 (카탈로그 복원)
```

이 특성 덕분에 PostgreSQL은 **Flyway · Liquibase · Alembic** 같은 마이그레이션 도구에서 "스크립트가 실패하면 전체 스키마 변경을 원자적으로 되돌릴 수 있는" 유일한 RDBMS로 평가된다. 단, 예외가 하나 있는데 바로 **`CREATE INDEX CONCURRENTLY`**이다. 이 명령은 다른 세션의 DML을 차단하지 않기 위해 두 번 테이블을 스캔하는데, 이 과정이 단일 트랜잭션 안에 들어갈 수 없어 트랜잭션 밖에서만 실행된다 [PostgreSQL 18 §11.6].

#### 9.5.2 심화: MVCC와 스냅샷 격리

PostgreSQL · Oracle · SQL Server가 모두 채택한 **MVCC(Multi-Version Concurrency Control)**는 "읽는 쪽은 쓰는 쪽을 차단하지 않고, 쓰는 쪽도 읽는 쪽을 차단하지 않는다"는 원칙에 기반한다. 각 행은 버전 정보(`xmin`, `xmax`)를 가지며, 트랜잭션은 시작 시점의 스냅샷(Snapshot)을 기준으로 데이터를 본다. 이를 통해 `READ COMMITTED` 수준에서 팬텀(Phantom)·넌리피터블 리드(Non-repeatable Read) 중 일부를 해소하고, `REPEATABLE READ`(PostgreSQL에서는 실제로 Snapshot Isolation)·`SERIALIZABLE`(SSI: Serializable Snapshot Isolation) 격리를 효율적으로 구현한다.

DDL과 MVCC의 상호작용은 미묘하다. `CREATE TABLE`은 카탈로그(`pg_class`)에 새 튜플을 INSERT하는 것이고, `DROP TABLE`은 UPDATE + DELETE이다. 이 모든 것이 MVCC 규칙을 따르기 때문에 트랜잭션 안에서 DDL을 자유롭게 섞어 쓸 수 있다 [PostgreSQL 18 §13.2].

#### 9.5.3 심화: ALTER TABLE...USING과 LOCKING

PostgreSQL의 `ALTER TABLE ... ALTER COLUMN ... SET DATA TYPE ... USING ...`는 강력하지만 위험한 명령이다. `USING` 절로 데이터 변환 표현식을 지정할 수 있으나, 이 명령은 **`ACCESS EXCLUSIVE` 락**을 획득하여 해당 테이블의 모든 DML(SELECT 포함)을 차단하고 **전체 테이블을 재작성**한다. 수천만 행 테이블에서는 수 시간의 다운타임이 발생할 수 있다.

실무에서는 이를 회피하기 위해 "새 컬럼 추가 → 백그라운드 데이터 마이그레이션 → 애플리케이션 전환 → 기존 컬럼 DROP"의 4단계 Expand-Contract 패턴을 사용한다. PostgreSQL 11+는 컬럼 추가 시 `DEFAULT` 값이 있어도 테이블 재작성을 하지 않는 최적화(fast default)를 도입하여 이 패턴의 필요성을 일부 완화했다 [PostgreSQL 18 §14.9].

#### 9.5.4 심화: 분산 DDL과 Two-Phase Commit

분산 RDBMS(CockroachDB · Google Spanner · Citus)는 DDL을 여러 노드에 걸쳐 원자적으로 실행해야 한다. 이때 사용되는 프로토콜이 **2PC(Two-Phase Commit)**이다. Prepare 단계에서 각 노드가 "DDL을 적용할 준비가 되었다"고 투표하고, Commit 단계에서 코디네이터가 최종 커밋을 지시한다. 이는 본문 §5.6에서 "DDL은 트랜잭션 경계에서 자동 커밋된다"고 한 설명의 분산 버전이라 할 수 있다.

반면 NoSQL(MongoDB · Cassandra)은 "스키마리스(Schemaless)" 또는 "유동 스키마"를 채택하여 DDL의 필요성 자체를 줄이거나 없애고, BASE(Basically Available, Soft state, Eventually consistent) 모델로 가용성을 우선시한다. 이는 ACID 기반 DDL과 철학적으로 반대되는 접근이다.

NewSQL 진영(CockroachDB · Google Spanner · YugabyteDB · TiDB)은 이 두 진영의 장점을 모두 취하려 한다. 분산 확장성(NoSQL의 장점)과 강한 일관성·ACID·표준 SQL(RDBMS의 장점)을 동시에 제공하며, 내부적으로는 Raft·Paxos 같은 합의 알고리즘과 Hybrid Logical Clock(HLC)·Truetime을 사용하여 분산 트랜잭션을 직렬화한다. DDL 역시 이 합의 계층 위에서 실행되므로 "하나의 노드에서 `CREATE TABLE`을 실행하면 전체 클러스터에 원자적으로 반영"되는 것이 가능하다 [CockroachDB Docs — Online Schema Changes].

#### 9.5.5 심화: CREATE TYPE · CREATE DOMAIN · 스키마 확장

PostgreSQL은 SQL:1999 이후 표준화된 `CREATE TYPE`·`CREATE DOMAIN` 명령을 충실히 구현한다. 이는 정처산기 출제 범위를 벗어나지만, 실무 스키마 설계에서는 매우 유용한 DDL이다.

- **`CREATE DOMAIN`**: 기존 타입에 `CHECK` · `DEFAULT` · `NOT NULL`을 미리 바인딩한 "제약이 강화된 타입 별칭". 예: `CREATE DOMAIN email AS VARCHAR(255) CHECK (VALUE ~ '^[^@]+@[^@]+\.[^@]+$')`.
- **`CREATE TYPE ... AS ENUM`**: 열거형 타입. 예: `CREATE TYPE grade AS ENUM ('A', 'B', 'C', 'D', 'F')`. CHECK 제약보다 성능이 좋고 ORDER BY가 선언 순서대로 동작한다.
- **`CREATE TYPE ... AS (...)`**: 복합(Composite) 타입. 예: `CREATE TYPE address AS (street TEXT, city TEXT, zip CHAR(5))`.
- **`CREATE TYPE ... AS RANGE`**: 범위 타입. 예: `CREATE TYPE timerange AS RANGE (SUBTYPE = timestamp)`.

이러한 확장 타입은 PostgreSQL이 "Object-Relational DBMS(ORDBMS)"로 불리는 이유이며, 순수 관계형을 넘어 객체지향 특성을 일부 수용한 설계다 [PostgreSQL 18 §43 User-Defined Types].

#### 9.5.6 심화: 통계·옵티마이저 · ANALYZE

DDL로 테이블과 인덱스를 만들었다고 해서 옵티마이저가 즉시 최적 경로를 찾는 것은 아니다. 옵티마이저는 **통계 정보(Statistics)**를 참조하여 비용을 계산하는데, 이 통계가 없거나 오래되면 비효율적인 실행 계획이 선택된다. PostgreSQL은 `pg_stats` 시스템 뷰에 히스토그램·최빈값(MCV)·NULL 비율·선택도(Selectivity)를 저장하며, 이를 갱신하려면 `ANALYZE` 명령을 실행해야 한다.

```sql
-- 특정 테이블 통계 갱신
ANALYZE orders;

-- 전체 DB 통계 갱신(autovacuum이 하지만 수동 실행 가능)
ANALYZE;

-- VACUUM과 함께(디스크 정리 + 통계 갱신)
VACUUM ANALYZE orders;
```

실무에서 "인덱스를 만들었는데 EXPLAIN에서 여전히 Seq Scan이 나온다"라는 문제의 80%는 **통계 미갱신** 또는 **비용 추정이 Seq Scan이 더 싸다고 판단**했기 때문이다. 대용량 데이터 로드 후에는 반드시 `ANALYZE`를 실행해야 한다 [PostgreSQL 18 §14.2 Statistics Used by the Planner].

### 9.6 추가 연습문제

#### 문제 6 (4지선다 — PostgreSQL 18 Manual 출처)

다음 중 PostgreSQL의 인덱스 유형에 대한 설명으로 **옳지 않은 것**은?

① B-tree 인덱스는 `<`, `<=`, `=`, `>=`, `>` 연산자와 `BETWEEN`·`IN`·`IS NULL`·전방 일치 `LIKE 'foo%'`에 사용할 수 있다.  
② Hash 인덱스는 32비트 해시 코드를 저장하며 등호(`=`) 비교에만 사용할 수 있다.  
③ GIN 인덱스는 배열·JSON 같은 다중 구성 요소를 가진 데이터에 적합한 역인덱스(Inverted Index)이다.  
④ BRIN 인덱스는 컬럼의 임의 순서 값에 대해 최소/최대값을 유지하므로 물리 정렬과 무관하게 효율적이다.

**[정답]** ④  
**해설:** BRIN(Block Range INdex)은 "물리적으로 인접한 블록 범위에 대해 최소/최대값 요약"을 저장하는 인덱스다. 따라서 **컬럼 값이 테이블의 물리 순서와 잘 상관되어 있을 때만** 효율적이다. 시계열·로그 데이터처럼 시간 순으로 쌓이는 테이블에 적합하며, 임의 순서에 대해서는 거의 도움이 되지 않는다. ①·②·③은 모두 PostgreSQL 공식 문서의 기술과 일치한다.  
**근거:** PostgreSQL 18 Manual §11.2.6 (BRIN)

#### 문제 7 (4지선다 — ANSI SQL 표준 출처)

다음 SQL 기능이 표준에 도입된 판(Version)을 올바르게 짝지은 것은?

① `CREATE VIEW` — SQL:1999, `MERGE` — SQL-92  
② `CREATE TRIGGER` — SQL:1999, `TRUNCATE TABLE` — SQL:2008  
③ `WITH RECURSIVE` — SQL-92, `CREATE DOMAIN` — SQL:1999  
④ JSON 지원 — SQL:2003, IDENTITY 컬럼 — SQL-92

**[정답]** ②  
**해설:** `CREATE VIEW`는 SQL-86부터 존재했고, `MERGE`는 SQL:2003에서 표준화되었다(①은 반대). `CREATE TRIGGER`는 SQL:1999, `TRUNCATE TABLE`은 SQL:2008에서 정식 표준이 되었다(②가 정답). `WITH RECURSIVE`는 SQL:1999, `CREATE DOMAIN`은 SQL-92에 속한다(③은 반대). JSON 지원은 SQL:2016, IDENTITY 컬럼은 SQL:2003에 추가되었다(④는 틀림). 시험 빈도는 낮지만 연대순 매칭은 깊이 있는 문제에서 종종 등장한다.  
**근거:** ISO/IEC 9075:2008 Part 2 (SQL/Foundation) §18 TRUNCATE TABLE

#### 문제 8 (약술형 — 정규화)

**문항:** 아래 비정규형 테이블 `STUDENT_COURSE`를 1NF → 2NF → 3NF로 단계별 분해하시오.

```
STUDENT_COURSE (
    학번,
    이름,
    학과코드,
    학과명,
    수강과목들 (예: "DB, OS, Network" — 쉼표 구분),
    과목별_점수 (예: "DB:85, OS:90, Network:75")
)
```

**[정답]**

**1NF 변환** — 반복 그룹 제거, 원자 값 보장:

```sql
CREATE TABLE STUDENT_COURSE_1NF (
    학번 CHAR(7) NOT NULL,
    이름 VARCHAR2(30),
    학과코드 CHAR(4),
    학과명 VARCHAR2(50),
    과목 VARCHAR2(10) NOT NULL,
    점수 NUMBER(3),
    CONSTRAINT PK_SC_1NF PRIMARY KEY (학번, 과목)
);
```

**2NF 변환** — 부분 함수 종속 제거. `{학번}` → `{이름, 학과코드, 학과명}`은 기본 키의 일부(학번)에만 의존하므로 분리:

```sql
CREATE TABLE STUDENT (
    학번 CHAR(7) NOT NULL,
    이름 VARCHAR2(30),
    학과코드 CHAR(4),
    학과명 VARCHAR2(50),
    CONSTRAINT PK_STUDENT PRIMARY KEY (학번)
);

CREATE TABLE ENROLLMENT (
    학번 CHAR(7) NOT NULL,
    과목 VARCHAR2(10) NOT NULL,
    점수 NUMBER(3),
    CONSTRAINT PK_ENROLL PRIMARY KEY (학번, 과목),
    CONSTRAINT FK_ENROLL_STU FOREIGN KEY (학번) REFERENCES STUDENT(학번)
);
```

**3NF 변환** — 이행 함수 종속 제거. `학번 → 학과코드 → 학과명`은 이행 종속이므로 학과 테이블로 분리:

```sql
CREATE TABLE DEPARTMENT (
    학과코드 CHAR(4) NOT NULL,
    학과명 VARCHAR2(50) NOT NULL,
    CONSTRAINT PK_DEPT PRIMARY KEY (학과코드)
);

CREATE TABLE STUDENT (
    학번 CHAR(7) NOT NULL,
    이름 VARCHAR2(30),
    학과코드 CHAR(4),
    CONSTRAINT PK_STUDENT PRIMARY KEY (학번),
    CONSTRAINT FK_STUDENT_DEPT FOREIGN KEY (학과코드) REFERENCES DEPARTMENT(학과코드)
);

CREATE TABLE ENROLLMENT (
    학번 CHAR(7) NOT NULL,
    과목 VARCHAR2(10) NOT NULL,
    점수 NUMBER(3),
    CONSTRAINT PK_ENROLL PRIMARY KEY (학번, 과목),
    CONSTRAINT FK_ENROLL_STU FOREIGN KEY (학번) REFERENCES STUDENT(학번)
);
```

해설: 각 단계에서 제거된 이상은 1NF에서는 "반복 그룹 이상"(한 셀에 여러 값), 2NF에서는 "부분 종속 이상"(학번만으로 결정되는 이름·학과정보가 여러 행에 중복), 3NF에서는 "이행 종속 이상"(학과코드 → 학과명이 학생 테이블에 중복)이다. 시험에서는 "다음 중 3NF이지만 BCNF가 아닌 경우는?" 같은 고난도 변형도 출제되므로 각 정규형의 정확한 조건을 외워 두어야 한다.  
**근거:** PostgreSQL 18 Manual §5.1 Table Basics + GfG Normal Forms in DBMS

#### 문제 9 (4지선다 — 트랜잭셔널 DDL)

다음 중 **PostgreSQL 18**에서만 가능하고 Oracle 19c · MySQL 8.0 · SQL Server 2022에서는 불가능한 DDL 처리 동작은?

① `CREATE TABLE` 실행 시 자동 커밋이 발생한다.  
② `ALTER TABLE ADD COLUMN` 후 `ROLLBACK`으로 트랜잭션 전체(DDL 포함)를 되돌린다.  
③ `DROP TABLE`은 해당 테이블의 인덱스·제약조건·권한을 함께 제거한다.  
④ `TRUNCATE TABLE`은 `WHERE` 절을 사용할 수 없다.

**[정답]** ②  
**해설:** PostgreSQL은 거의 모든 DDL이 트랜잭셔널이어서 `BEGIN ... DDL ... ROLLBACK`으로 DDL을 되돌릴 수 있다. Oracle · MySQL · SQL Server는 DDL 실행 시 묵시적 커밋이 강제되므로 롤백 불가다. ①은 Oracle · MySQL에서 참이지만 PostgreSQL에서는 거짓이므로 "모든 DBMS에서 공통"은 아니다. ③·④는 표준 DDL 동작으로 모든 DBMS에서 동일하다. 따라서 PostgreSQL 고유 동작은 ②이다.  
**근거:** PostgreSQL 18 Manual Ch 13 Concurrency Control + Oracle 19c Concepts §10.1

#### 문제 10 (약술형 — DDL 파이프라인)

**문항:** `CREATE TABLE ORDERS (...)`를 실행할 때 DBMS 내부에서 수행되는 단계를 (1) 구문 분석 → (2) 의미 분석 → (3) 카탈로그 갱신 → (4) 스토리지 할당 → (5) 제약조건 등록 → (6) 커밋의 6단계로 나누어 각 단계에서 일어나는 일을 간단히 설명하시오.

**[정답]**

1. **구문 분석(Parser)**: SQL 텍스트를 토큰화하여 예약어·식별자·리터럴로 분리하고, CREATE TABLE 문법에 맞는지 검증한다. 예: `(`, `)`, `,` 같은 구두점의 균형, 컬럼 정의의 순서 등을 확인한다. 오류 시 ORA-00942, 42P01 같은 SQLSTATE를 반환한다.
2. **의미 분석(Analyzer)**: 객체 이름 중복 여부(동일 스키마에 같은 이름의 테이블이 이미 있는가), 데이터 타입 유효성(`VARCHAR2(5000)`처럼 DBMS 최대값 초과는 거부), 사용자 권한(CREATE TABLE 권한이 있는가)을 검사한다.
3. **카탈로그 갱신**: 시스템 카탈로그 테이블 — PostgreSQL의 `pg_class`, `pg_attribute`, `pg_constraint` · Oracle의 `DBA_TABLES`, `DBA_TAB_COLUMNS`, `DBA_CONSTRAINTS` — 에 새 테이블의 메타데이터를 INSERT한다.
4. **스토리지 할당**: 새 테이블의 힙(Heap) 공간·초기 익스텐트를 스토리지 매니저가 할당한다. PostgreSQL은 `data/base/<oid>` 디렉터리에 파일을 생성하고, Oracle은 테이블스페이스의 초기 세그먼트를 할당한다.
5. **제약조건 등록**: `PRIMARY KEY`·`UNIQUE` 제약에 대해 암묵적 유일 인덱스를 생성하고, `FOREIGN KEY`는 참조 테이블 존재 여부를 검사한 뒤 제약조건 메타데이터를 `pg_constraint`에 등록한다. `CHECK`는 컴파일된 표현식 형태로 저장된다.
6. **커밋**: Oracle · MySQL은 묵시적 COMMIT으로 DDL 효과를 즉시 영속화한다. PostgreSQL은 트랜잭션이 명시적으로 BEGIN된 경우 COMMIT 시까지 대기하고, 아닌 경우 자동 커밋한다.

이 6단계는 DDL의 모든 명령에 공통 적용되며, DML이 지나가는 Rewriter·Planner·Executor 단계를 완전히 건너뛴다. 따라서 DDL은 `EXPLAIN` 대상이 아니며 실행 계획도 없다.  
**근거:** PostgreSQL 18 Manual §52.1 + GfG DBMS Intro (Components of DBMS)

### 9.7 추가 읽을거리

| 소스 | 형식 | 위치 |
|---|---|---|
| PostgreSQL 18 Documentation — Ch 5 Data Definition | Web | https://www.postgresql.org/docs/current/ddl.html |
| PostgreSQL 18 Documentation — Ch 11 Indexes | Web | https://www.postgresql.org/docs/current/indexes-types.html |
| PostgreSQL 18 Documentation — Ch 41 PL/pgSQL | Web | https://www.postgresql.org/docs/current/plpgsql.html |
| Oracle Database 19c SQL Language Reference | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/ |
| Oracle Database 19c Concepts Guide | Web | https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/ |
| ANSI SQL Standard (ISO/IEC 9075) | Spec | https://www.iso.org/standard/76583.html |
| ANSI SQL:2008 (TRUNCATE 표준화) | Spec | https://www.iso.org/standard/38640.html |
| ANSI SQL:2016 (JSON 지원) | Spec | https://www.iso.org/standard/63555.html |
| GeeksforGeeks — DBMS Tutorial | Web | https://www.geeksforgeeks.org/introduction-of-dbms-database-management-system-set-1/ |
| GeeksforGeeks — SQL Tutorial | Web | https://www.geeksforgeeks.org/sql-tutorial/ |
| Use The Index, Luke! — SQL Performance Guide | Web | https://use-the-index-luke.com |
| TTA 정보통신용어사전 | Web | https://terms.tta.or.kr |

## 관련 항목

- [이전: 물리 데이터저장소](1_3_1_물리_데이터저장소.md)
- [다음: DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
- **같은 중영역 항목**:
  - [DML(Data Manipulation Language)](2_1_2_DML_Data_Manipulation_Language.md)
  - [DCL(Data Control Language)](2_1_3_DCL_Data_Control_Language.md)
  - [TCL(Transaction Control Language)](2_1_4_TCL_Transaction_Control_Language.md)
