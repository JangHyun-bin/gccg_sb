---
title: "쿼리(Query) 성능 측정"
subject: "정처기"
track: "필기"
대영역번호: 2
대영역: "소프트웨어개발"
중영역번호: 1
중영역: "데이터 입출력 구현"
세부번호: 3
세부명: "데이터 조작 프로시저최적화"
세세번호: 1
세세명: "쿼리(Query) 성능 측정"
slug: "2_1_3_1_쿼리_Query_성능_측정"
prev: "2_1_2_3_단위테스트_도구"
next: "2_1_3_2_소스코드_인스펙션"
related_jeongcheosangi: ["3_4_1_쿼리_성능_측정_도구"]
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

> (정처산기 [3_4_1_쿼리_성능_측정_도구](/jeongcheosangi/pilgi/3_4_1_쿼리_성능_측정_도구) 기반 + 정처기 출제 보강)

- **쿼리 성능 측정**의 목적과 주요 지표(응답 시간, 처리량, 자원 사용량)를 설명할 수 있다.
- `EXPLAIN` / `EXPLAIN ANALYZE` 명령으로 실행 계획을 읽고 병목 연산자를 식별할 수 있다.
- **CBO(비용 기반 최적화)** 와 **RBO(규칙 기반 최적화)** 의 차이를 구분하고, 통계 정보의 중요성을 설명할 수 있다.
- Oracle의 **TKPROF·AWR**, MySQL의 **slow query log**, PostgreSQL의 **pg_stat_statements** 등 DBMS별 도구를 구분할 수 있다.
- 인덱스 활용·조인 순서 조정·서브쿼리 재작성 등 핵심 튜닝 기법과 출제 함정 패턴을 식별할 수 있다.

---

## 2. 개념 이해

### 2.1 정의

**쿼리 성능 측정(Query Performance Measurement)** 은 SQL 문이 데이터베이스 엔진 내부에서 어떻게 실행되는지 관찰·계측하고, 응답 시간과 자원 사용량 등 정량 지표를 수집하여 최적화의 근거를 제공하는 일체의 메커니즘이다.

측정 대상은 단일 SQL 문뿐 아니라 저장 프로시저, 트리거, 배치 SQL 시퀀스까지 포함한다. 측정 없이 인덱스를 무분별하게 추가하거나 힌트(Hint)를 남발하면 오히려 성능이 저하되므로, 실무에서는 **"측정 → 변경 → 재측정"** 의 반복 사이클이 필수이다.

### 2.2 핵심 성능 지표(KPI)

| 지표 | 설명 | 측정 단위 |
|------|------|-----------|
| **응답 시간(Latency)** | 쿼리 제출~결과 수신까지 소요 시간 | ms, s (p50/p95/p99 퍼센타일) |
| **처리량(Throughput)** | 단위 시간당 완료 쿼리 수 | QPS (Queries Per Second) |
| **논리 읽기(Logical Read)** | 버퍼 풀에서 읽은 블록 수 | 블록 수 |
| **물리 읽기(Physical Read)** | 디스크에서 읽은 블록 수 | 블록 수 |
| **CPU 시간** | 쿼리 처리에 소비된 CPU 사이클 | ms |
| **임시 공간 사용** | 정렬·해시 조인에 쓰이는 디스크 공간 | MB |

응답 시간만 보면 장기 꼬리(Long-tail)를 놓치므로 **p95·p99 퍼센타일** 함께 확인해야 한다.

### 2.3 역사적 맥락

E. F. Codd(1970)의 관계형 모델은 사용자가 **무엇(What)** 을 원하는지만 선언하면 DBMS가 **어떻게(How)** 가져올지 결정하게 했다. 이 선언적 특성 덕분에 생산성이 향상되었지만, 동시에 동일한 SQL이 데이터 분포·인덱스 유무·통계 정보에 따라 수 ms에 끝나거나 수 시간이 걸리는 문제가 생겼다. 이를 해결하기 위해 각 DBMS는 실행 계획을 투명하게 공개하는 도구를 발전시켰다.

---

## 3. 심화

### 3.1 SQL 실행 파이프라인

사용자의 SQL은 여러 단계를 거쳐 결과로 반환된다.

```mermaid
flowchart TD
    Q["SQL 문 제출"] --> P["파서(Parser)\n구문 분석·토큰화"]
    P --> R["리라이터(Rewriter)\n뷰 확장·규칙 변환"]
    R --> O["옵티마이저(Optimizer)"]
    O --> C1["CBO: 비용 기반 최적화\n통계 정보 활용"]
    O --> C2["RBO: 규칙 기반 최적화\n고정 규칙 우선순위"]
    C1 --> PL["실행 계획(Execution Plan) 생성"]
    C2 --> PL
    PL --> EX["실행기(Executor): 플랜 수행"]
    EX --> BP["버퍼 풀 · 디스크 I/O"]
    BP --> RS["결과 반환(Result Set)"]
    PL -. EXPLAIN 조회 .-> EXPLAIN["EXPLAIN / EXPLAIN ANALYZE"]
    EX -. 계측 .-> TRC["Trace / slow log / AWR"]
```

- **파서**: SQL 구문을 검사하고 추상 구문 트리(AST) 생성
- **리라이터**: 뷰를 실제 테이블로 전개, 규칙 기반 질의 재작성
- **옵티마이저**: 여러 실행 계획 후보 중 비용 최소인 것 선택
- **실행기**: 선택된 계획에 따라 실제 데이터 읽기·가공·반환

### 3.2 CBO vs RBO

| 구분 | 비용 기반 최적화(CBO) | 규칙 기반 최적화(RBO) |
|------|----------------------|----------------------|
| **선택 기준** | 예상 비용(Cost) 수치 계산 | 사전 정의 규칙 우선순위 |
| **의존 정보** | 테이블 통계(행 수, 카디널리티, 히스토그램) | 인덱스 유무, SQL 구조 |
| **정확도** | 통계가 최신이면 매우 정확 | 데이터 분포 변화에 둔감 |
| **사용 DBMS** | Oracle 9i+, PostgreSQL, MySQL InnoDB, SQL Server | Oracle 8i 이하 (레거시) |
| **통계 갱신** | `ANALYZE`, `GATHER_TABLE_STATS` 필요 | 불필요 |

CBO 품질은 **통계 정보의 정확도**에 결정적으로 의존한다. 테이블에 대량 INSERT/DELETE 후 통계를 갱신하지 않으면 옵티마이저가 잘못된 계획을 선택할 수 있다.

### 3.3 실행 계획 주요 연산자

```mermaid
classDiagram
    class PlanNode {
        +estRows: long
        +estCost: double
        +actualRows: long
        +actualTime: double
    }
    class SeqScan {
        +relation: String
        +filter: Predicate
    }
    class IndexScan {
        +index: String
        +keyCondition: Predicate
    }
    class NestedLoop {
        +outer: PlanNode
        +inner: PlanNode
    }
    class HashJoin {
        +buildSide: PlanNode
        +probeSide: PlanNode
    }
    class MergeJoin {
        +sort_needed: boolean
    }
    PlanNode <|-- SeqScan
    PlanNode <|-- IndexScan
    PlanNode <|-- NestedLoop
    PlanNode <|-- HashJoin
    PlanNode <|-- MergeJoin
```

| 연산자 | 설명 | 적합 상황 |
|--------|------|-----------|
| **Seq Scan** (Full Scan) | 테이블 전 블록 순차 읽기 | 대부분 행 반환 시, 소형 테이블 |
| **Index Scan** | B-Tree 인덱스 경유 행 접근 | 선택도 높은 WHERE 조건 |
| **Index Only Scan** | 인덱스만으로 결과 반환 (Covering Index) | SELECT 컬럼 = 인덱스 컬럼 |
| **Nested Loop Join** | 외부 행마다 내부 인덱스 탐색 | 소결과 집합, 인덱스 있을 때 |
| **Hash Join** | 작은 쪽을 해시 테이블로 구축 | 대용량 동등 조인 |
| **Merge Join** | 양쪽 정렬 후 병합 | 이미 정렬된 컬럼, 대용량 |
| **Sort** | 정렬 연산 (ORDER BY, MERGE JOIN 준비) | 임시 공간 발생 가능 |
| **Hash Aggregate** | 해시 기반 집계 | GROUP BY 대용량 |

### 3.4 EXPLAIN / EXPLAIN ANALYZE

PostgreSQL 기준:

```sql
-- 예상 실행 계획만 출력 (실제 실행 안 함)
EXPLAIN SELECT * FROM orders WHERE customer_id = 123;

-- 실제 실행 후 예상값과 실제값 비교 출력
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 123;

-- 더 자세한 정보 (버퍼 통계 포함)
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) 
SELECT o.*, c.name
FROM orders o JOIN customers c ON o.customer_id = c.id
WHERE o.created_at >= '2026-01-01';
```

출력 해석 핵심:

| 항목 | 의미 |
|------|------|
| `cost=0.00..5.28` | 시작 비용..총 비용 (옵티마이저 추정) |
| `rows=10` | 예상 반환 행 수 |
| `actual time=0.1..2.3` | 실제 소요 ms |
| `actual rows=1500` | 실제 반환 행 수 — 예상과 크게 다르면 통계 부정확 |
| `loops=5` | 해당 노드가 반복 실행된 횟수 |
| `Buffers: shared hit=300 read=50` | 버퍼 캐시 히트/디스크 읽기 블록 수 |

**rows 예상 오류**가 크면 `ANALYZE` 실행하여 통계를 갱신한다.

---

## 4. 실무 적용

### 4.1 DBMS별 성능 측정 도구

```mermaid
flowchart LR
    subgraph PostgreSQL
        PG1["EXPLAIN ANALYZE"]
        PG2["pg_stat_statements\n누적 쿼리 통계"]
        PG3["auto_explain\n느린 쿼리 자동 계획 기록"]
        PG4["pgBadger\n로그 분석 리포트"]
    end
    subgraph MySQL
        MY1["EXPLAIN / EXPLAIN FORMAT=JSON"]
        MY2["slow_query_log\nlong_query_time 초과 기록"]
        MY3["performance_schema\n런타임 계측"]
        MY4["pt-query-digest\n(Percona Toolkit)"]
    end
    subgraph Oracle
        OR1["AUTOTRACE\nSQL*Plus 실행 계획"]
        OR2["TKPROF\nTrace Kernel Profiler\n세션 트레이스 분석"]
        OR3["AWR\nAutomatic Workload Repository\n스냅샷 기반 성능 통계"]
        OR4["DBMS_XPLAN.DISPLAY_CURSOR"]
    end
    subgraph SQLServer["SQL Server"]
        SS1["SET STATISTICS IO ON"]
        SS2["쿼리 실행 계획 GUI"]
        SS3["Query Store\n쿼리 성능 이력 저장"]
        SS4["Extended Events"]
    end
```

#### Oracle TKPROF 사용 절차

```sql
-- 1. 세션 트레이스 활성화
ALTER SESSION SET SQL_TRACE = TRUE;

-- 2. 쿼리 실행
SELECT * FROM large_table WHERE status = 'ACTIVE';

-- 3. 세션 트레이스 비활성화
ALTER SESSION SET SQL_TRACE = FALSE;

-- 4. 쉘에서 TKPROF로 트레이스 파일 분석
-- tkprof oracle_trace_file.trc output.txt explain=scott/tiger
```

TKPROF 출력에는 **parse/execute/fetch** 각 단계별 CPU·elapsed·physical reads·logical reads 가 표시된다.

#### Oracle AWR (Automatic Workload Repository)

AWR은 일정 주기(기본 1시간)로 **성능 스냅샷**을 자동 수집하여 유지하는 Oracle 자체 저장소이다. 스냅샷 간 차이 리포트(AWR Report)로 시간대별 Top SQL, 대기 이벤트, 시스템 통계를 확인할 수 있다.

```sql
-- AWR 스냅샷 수동 생성
EXEC DBMS_WORKLOAD_REPOSITORY.CREATE_SNAPSHOT();

-- 두 스냅샷 사이의 AWR 리포트 (HTML 형식)
SELECT * FROM TABLE(
    DBMS_WORKLOAD_REPOSITORY.AWR_REPORT_HTML(
        l_dbid     => &dbid,
        l_inst_num => 1,
        l_bid      => &begin_snap,
        l_eid      => &end_snap
    )
);
```

#### MySQL slow query log

```ini
# my.cnf 설정
slow_query_log = 1
slow_query_log_file = /var/log/mysql/slow.log
long_query_time = 1      # 1초 초과 쿼리 기록
log_queries_not_using_indexes = 1
```

수집된 로그는 `mysqldumpslow` 또는 Percona Toolkit의 `pt-query-digest`로 분석한다:

```bash
pt-query-digest /var/log/mysql/slow.log > report.txt
```

### 4.2 쿼리 튜닝 핵심 기법

#### 기법 1: 인덱스 활용

```sql
-- 인덱스 미사용 (함수 적용으로 인덱스 무력화)
SELECT * FROM emp WHERE UPPER(name) = 'HONG';

-- 인덱스 사용 가능 (Function-Based Index 또는 조건 변경)
SELECT * FROM emp WHERE name = 'hong';  -- 또는 FBI 생성 후
```

| 인덱스 무력화 패턴 | 설명 |
|--------------------|------|
| `WHERE UPPER(col) = 'X'` | 컬럼에 함수 적용 |
| `WHERE col + 1 = 100` | 컬럼에 산술 연산 |
| `WHERE col LIKE '%keyword'` | 앞에 % 패턴 |
| `WHERE col IS NOT NULL` (선택도 낮을 때) | 대부분 행 반환 시 Full Scan이 유리 |

#### 기법 2: 조인 순서 및 방식 제어

```sql
-- 힌트(Oracle)로 Hash Join 강제
SELECT /*+ USE_HASH(o c) */ o.order_id, c.name
FROM orders o JOIN customers c ON o.customer_id = c.id
WHERE o.order_date >= '2026-01-01';

-- PostgreSQL: enable_hashjoin 파라미터
SET enable_hashjoin = off;  -- 임시 비활성화 테스트
```

#### 기법 3: 서브쿼리 재작성

```sql
-- 서브쿼리 (매 행마다 실행될 수 있음)
SELECT * FROM orders
WHERE customer_id IN (
    SELECT id FROM customers WHERE grade = 'VIP'
);

-- JOIN으로 재작성 (대개 더 효율적)
SELECT o.*
FROM orders o
JOIN customers c ON o.customer_id = c.id
WHERE c.grade = 'VIP';
```

#### 기법 4: 파티션 프루닝(Partition Pruning)

파티션된 테이블에서 WHERE 조건이 파티션 키와 일치하면 해당 파티션만 스캔한다:

```sql
-- 날짜 기준 파티션 테이블 — 2026년 1분기만 스캔
SELECT * FROM sales_partitioned
WHERE sale_date BETWEEN '2026-01-01' AND '2026-03-31';
```

### 4.3 성능 측정 도구 비교

| 도구 | DBMS | 주요 기능 | 비용 |
|------|------|-----------|------|
| EXPLAIN ANALYZE | PostgreSQL | 실시간 실행 계획·실제 통계 | 무료 |
| pg_stat_statements | PostgreSQL | 누적 쿼리 통계 Extension | 무료 |
| slow_query_log | MySQL | 임계값 초과 쿼리 로그 | 무료 |
| TKPROF | Oracle | 세션 트레이스 분석 | Oracle 포함 |
| AWR | Oracle | 스냅샷 기반 시스템·SQL 통계 | Enterprise 유료 |
| Query Store | SQL Server | 쿼리 성능 이력 관리 | 포함 |
| pt-query-digest | MySQL/MariaDB | slow log 집계·분석 | 무료(Percona) |
| pgBadger | PostgreSQL | 로그 시각화 HTML 보고서 | 무료 |

---

## 5. 오개념 정복

### 오개념 1: EXPLAIN vs EXPLAIN ANALYZE 혼동

❌ 잘못된 이해: `EXPLAIN`을 실행하면 실제 쿼리도 실행된다.

✅ 정확한 구분:
- `EXPLAIN`: 쿼리를 **실행하지 않고** 옵티마이저의 예상 계획만 출력
- `EXPLAIN ANALYZE`: 쿼리를 **실제 실행**하고 예상값과 실제값을 모두 출력 (DML에서는 트랜잭션 롤백 필요)

🎯 출제 함정: "EXPLAIN으로 실행 시간을 측정한다"는 선지는 오답이다.

### 오개념 2: CBO가 항상 RBO보다 우수

❌ 잘못된 이해: CBO는 항상 최적의 계획을 선택한다.

✅ 정확한 구분: CBO는 **통계 정보가 최신이어야** 정확하다. 오래된 통계(Stale Statistics)로는 오히려 더 나쁜 계획을 선택한다. 따라서 대량 데이터 변경 후 `ANALYZE` / `GATHER_TABLE_STATS` 실행이 필수이다.

🎯 출제 함정: "통계 갱신 없이 CBO를 적용하면 성능이 항상 향상된다" → 틀림.

### 오개념 3: 인덱스가 많을수록 조회 성능이 좋아진다

❌ 잘못된 이해: 인덱스를 많이 생성하면 모든 SELECT가 빨라진다.

✅ 정확한 구분: 인덱스는 INSERT/UPDATE/DELETE 시 **추가 유지 비용**이 발생한다. 또한 인덱스가 너무 많으면 옵티마이저가 잘못된 인덱스를 선택할 가능성이 높아진다. **선택도(Selectivity)가 높은 컬럼**에만 선별적으로 인덱스를 생성해야 한다.

🎯 출제 함정: 인덱스 생성이 DML 성능에 미치는 영향을 묻는 문제에서 혼동 유발.

### 오개념 4: TKPROF와 AWR의 차이

❌ 잘못된 이해: TKPROF와 AWR은 같은 도구이다.

✅ 정확한 구분:
- **TKPROF**: 특정 **세션의 트레이스 파일**을 분석하는 명령행 도구. 단일 세션의 상세 SQL 실행 통계.
- **AWR**: 데이터베이스 **전체 시스템**의 성능 스냅샷을 주기적으로 수집하는 Oracle 레포지토리. 시스템 수준 분석.

🎯 출제 함정: "특정 쿼리의 parse/execute/fetch 단계별 시간을 분석하는 Oracle 도구"는 TKPROF이다.

### 오개념 5: Nested Loop이 항상 Hash Join보다 느리다

❌ 잘못된 이해: Hash Join이 Nested Loop보다 항상 빠르다.

✅ 정확한 구분:
- **Nested Loop**: 내부 테이블에 인덱스가 있고 **결과 집합이 소량**일 때 빠름
- **Hash Join**: 인덱스 없이 **대용량 동등 조인** 시 빠름
- **Merge Join**: 양쪽이 **이미 정렬**되어 있거나 정렬 비용을 감수할 때

🎯 출제 함정: 상황별 적합 조인 방식을 선택하는 문제 자주 출제.

---

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 `EXPLAIN ANALYZE` 명령에 대한 설명으로 옳은 것은?

1. 쿼리를 실제로 실행하지 않고 예상 실행 계획만 출력한다.
2. 쿼리를 실제로 실행하며 예상값과 실제 실행 통계를 모두 출력한다.
3. 인덱스 생성 구문에만 사용 가능하다.
4. Oracle 전용 명령어로 다른 DBMS에서는 사용할 수 없다.
5. 실행 계획을 변경하는 힌트를 포함한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: `EXPLAIN ANALYZE`는 쿼리를 실제로 실행하고, 옵티마이저의 **예상값(est rows, cost)**과 **실제 실행 통계(actual rows, actual time)**를 함께 출력한다. `EXPLAIN`만 사용하면 실제 실행 없이 예상 계획만 출력된다. 이 차이가 핵심 구분점이다.

</details>

### 문제 2 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 비용 기반 최적화(CBO)와 규칙 기반 최적화(RBO)에 대한 설명으로 옳지 않은 것은?

1. CBO는 테이블의 통계 정보(행 수, 카디널리티 등)를 활용하여 실행 계획을 선택한다.
2. RBO는 사전 정의된 우선순위 규칙에 따라 인덱스 유무 등을 기준으로 계획을 선택한다.
3. CBO는 통계 정보가 오래되면 최적이 아닌 실행 계획을 선택할 수 있다.
4. 현대 대부분의 DBMS는 CBO를 기본 최적화 방식으로 채택한다.
5. RBO는 데이터 분포가 변해도 통계 갱신 없이 항상 최적의 계획을 선택한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 5

**해설**: RBO는 사전 정의 규칙 기반이므로 **데이터 분포 변화를 반영하지 못한다**. 대용량 INSERT 후에도 예전 규칙 그대로 적용되어 비효율적 계획을 선택할 수 있다. CBO가 통계 최신화가 전제되어야 한다는 5번 설명이 RBO에 잘못 적용된 오답이다.

</details>

### 문제 3 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 Oracle에서 특정 세션의 SQL 트레이스 파일을 분석하여 parse/execute/fetch 단계별 CPU 시간과 논리 읽기 수를 출력하는 도구는?

1. AWR (Automatic Workload Repository)
2. EXPLAIN PLAN
3. TKPROF (Trace Kernel Profiler)
4. ASH (Active Session History)
5. ADDM (Automatic Database Diagnostic Monitor)

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: **TKPROF**는 Oracle 세션 트레이스 파일(`.trc`)을 사람이 읽기 쉬운 형태로 변환하는 명령행 도구로, 각 SQL의 parse/execute/fetch 단계별 CPU 시간, elapsed time, 논리/물리 읽기 수를 상세히 출력한다. AWR은 시스템 전체 스냅샷 기반 도구이다.

</details>

### 문제 4 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 MySQL에서 지정된 임계값(long_query_time)을 초과하는 SQL을 자동으로 파일에 기록하는 기능은?

1. EXPLAIN ANALYZE
2. slow query log
3. performance_schema
4. binary log
5. general log

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: MySQL의 **slow query log**는 `long_query_time` 설정값(초)보다 실행 시간이 긴 쿼리를 자동으로 로그 파일에 기록하는 기능이다. `log_queries_not_using_indexes` 옵션으로 인덱스 미사용 쿼리도 추가로 기록할 수 있다.

</details>

### 문제 5 (변형, 공식 출제기준 2-1-3-1 기반)

다음 실행 계획 출력 내용에서 예상 행 수(est rows)와 실제 행 수(actual rows)의 차이가 매우 클 때 취해야 할 가장 적절한 조치는?

```
Seq Scan on orders (cost=0.00..8.50 rows=10 width=8)
                   (actual time=0.014..0.050 rows=8500 loops=1)
```

1. 인덱스를 추가한다.
2. 테이블 통계를 갱신(ANALYZE)한다.
3. 파티션을 설정한다.
4. 쿼리를 서브쿼리로 재작성한다.
5. Hash Join으로 변경한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: 예상 rows=10 vs 실제 rows=8500의 큰 차이는 **통계 정보가 오래되었음**을 나타낸다. 옵티마이저가 잘못된 비용 계산으로 비효율적 계획을 선택하게 된다. 먼저 `ANALYZE` 명령(PostgreSQL) 또는 `DBMS_STATS.GATHER_TABLE_STATS`(Oracle)로 통계를 최신화해야 한다.

</details>

### 문제 6 (변형, 공식 출제기준 2-1-3-1 기반)

다음 SQL 중 인덱스를 가장 잘 활용할 수 있는 형태는? (컬럼 `name`에 B-Tree 인덱스가 존재한다고 가정)

1. `WHERE UPPER(name) = 'HONG'`
2. `WHERE name || '님' = '홍길동님'`
3. `WHERE name = '홍길동'`
4. `WHERE SUBSTR(name, 1, 2) = '홍길'`
5. `WHERE name IS NOT NULL`

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: B-Tree 인덱스는 컬럼에 **함수·연산자가 적용되면 무력화**된다. `UPPER(name)`, `name || '님'`, `SUBSTR(name, 1, 2)` 모두 인덱스를 사용하지 못한다. `WHERE name = '홍길동'`처럼 컬럼을 있는 그대로 비교해야 인덱스 스캔이 가능하다.

</details>

### 문제 7 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 대용량 테이블 간 **동등 조인(equi-join)**에서 양쪽에 인덱스가 없고 결과 집합이 클 때 가장 적합한 조인 알고리즘은?

1. Nested Loop Join
2. Cross Join
3. Hash Join
4. Semi Join
5. Merge Join (정렬 비용 포함 시)

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: **Hash Join**은 작은 쪽 테이블을 해시 테이블로 구축(build phase)하고 큰 쪽 테이블로 탐색(probe phase)하는 방식으로, 인덱스가 없는 대용량 동등 조인에서 가장 효율적이다. Nested Loop은 내부 테이블에 인덱스가 있을 때, Merge Join은 양쪽이 이미 정렬되어 있을 때 적합하다.

</details>

### 문제 8 (변형, 공식 출제기준 2-1-3-1 기반)

Oracle AWR(Automatic Workload Repository)에 대한 설명으로 옳지 않은 것은?

1. 일정 주기(기본 1시간)로 데이터베이스 성능 스냅샷을 자동 수집한다.
2. 두 스냅샷 간 차이 리포트로 Top SQL, 대기 이벤트, 시스템 통계를 확인할 수 있다.
3. Oracle Enterprise Edition에서 유료 옵션으로 제공된다.
4. 특정 세션의 트레이스 파일을 파싱하여 개별 SQL의 parse/execute/fetch를 분석한다.
5. `DBMS_WORKLOAD_REPOSITORY.CREATE_SNAPSHOT()`으로 수동 스냅샷 생성이 가능하다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: 세션 트레이스 파일을 파싱하여 parse/execute/fetch를 분석하는 도구는 **TKPROF**이다. AWR은 데이터베이스 **전체 시스템** 수준의 성능 스냅샷을 주기적으로 수집·보관하는 레포지토리이며, 특정 세션 단위 분석은 TKPROF 또는 ASH(Active Session History)의 역할이다.

</details>

### 문제 9 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 쿼리 성능 측정의 **핵심 원칙**으로 가장 적절하지 않은 것은?

1. 변경 전·후 성능을 측정하여 개선 효과를 정량적으로 확인한다.
2. 평균 응답 시간만이 아니라 p95, p99 퍼센타일 지표도 함께 분석한다.
3. 인덱스를 최대한 많이 생성하면 조회 성능이 선형적으로 향상된다.
4. 통계 정보가 최신인지 확인 후 실행 계획을 분석한다.
5. 논리 읽기 수를 줄이는 것이 물리 읽기 수를 줄이는 것보다 우선이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: 인덱스를 과도하게 생성하면 INSERT/UPDATE/DELETE 시 인덱스 유지 비용이 증가하고, 옵티마이저가 잘못된 인덱스를 선택할 가능성도 높아진다. 인덱스는 **선택도(Selectivity)가 높은 컬럼**에 선별적으로 생성해야 한다.

</details>

### 문제 10 (변형, 공식 출제기준 2-1-3-1 기반)

다음 중 **파티션 프루닝(Partition Pruning)**에 대한 설명으로 옳은 것은?

1. 파티션된 테이블에서 WHERE 조건이 파티션 키와 일치하면 해당 파티션만 스캔한다.
2. 모든 파티션을 스캔하여 조건에 맞는 결과를 필터링한다.
3. 파티션 프루닝은 해시 파티션에서만 지원된다.
4. 파티션 키가 WHERE 절에 없어도 자동으로 적용된다.
5. 파티션 프루닝을 사용하면 인덱스가 불필요해진다.

<details>
<summary>정답 및 해설</summary>

**정답**: 1

**해설**: **파티션 프루닝**은 파티션된 테이블에서 쿼리의 WHERE 조건이 파티션 키와 일치할 때, **불필요한 파티션을 스캔에서 제외**하여 I/O를 줄이는 최적화 기법이다. 파티션 키가 WHERE 절에 포함되어야 동작하며, 범위·리스트·해시 파티션 모두에서 지원된다.

</details>

---

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| 쿼리 성능 측정 | SQL 실행 지표 수집·분석으로 최적화 근거 제공 |
| 실행 계획(Execution Plan) | 옵티마이저가 SQL 실행 순서를 결정한 단계별 트리 |
| EXPLAIN | 실행 계획 조회 명령 (PostgreSQL, MySQL) |
| EXPLAIN ANALYZE | 실제 실행 후 예상·실제 통계 비교 출력 |
| CBO (Cost-Based Optimizer) | 예상 비용 계산으로 최적 계획 선택 |
| RBO (Rule-Based Optimizer) | 사전 규칙 우선순위로 계획 선택 (Oracle 구버전) |
| 통계 정보(Statistics) | 행 수·카디널리티·히스토그램 등 CBO 판단 근거 |
| ANALYZE | PostgreSQL 통계 갱신 명령 |
| GATHER_TABLE_STATS | Oracle 테이블 통계 수집 프로시저 |
| 응답 시간(Latency) | 쿼리 제출~결과 수신 소요 시간 |
| 처리량(Throughput, QPS) | 초당 완료 쿼리 수 |
| 논리 읽기(Logical Read) | 버퍼 풀에서 읽은 블록 수 |
| 물리 읽기(Physical Read) | 디스크에서 읽은 블록 수 |
| Seq Scan (Full Scan) | 테이블 전체 블록 순차 스캔 |
| Index Scan | B-Tree 인덱스 경유 행 접근 |
| Index Only Scan | Covering Index로 인덱스만 스캔 |
| Nested Loop Join | 외부 행마다 내부 인덱스 탐색 조인 |
| Hash Join | 작은 쪽 해시 테이블 구축 후 탐색 조인 |
| Merge Join | 양쪽 정렬 후 병합 조인 |
| Sort | ORDER BY·Merge Join 준비 정렬 연산 |
| Hash Aggregate | 해시 기반 GROUP BY 집계 |
| TKPROF | Oracle 세션 트레이스 파일 분석 도구 |
| AWR | Oracle 주기적 성능 스냅샷 레포지토리 |
| slow query log | MySQL 임계값 초과 쿼리 자동 기록 |
| long_query_time | slow query log 임계값 설정 파라미터 |
| pg_stat_statements | PostgreSQL 누적 쿼리 통계 Extension |
| pt-query-digest | Percona Toolkit MySQL slow log 분석 |
| pgBadger | PostgreSQL 로그 시각화 리포트 도구 |
| Query Store | SQL Server 쿼리 성능 이력 저장 기능 |
| 파티션 프루닝 | 파티션 키 조건으로 불필요 파티션 제외 |
| 선택도(Selectivity) | 조건 적용 후 반환 비율 — 높을수록 인덱스 효과적 |
| 카디널리티(Cardinality) | 컬럼의 고유값 수 — 높을수록 인덱스 효과적 |
| 힌트(Hint) | 옵티마이저 계획에 개발자가 직접 개입하는 지시 |
| 인덱스 무력화 | 컬럼에 함수·연산 적용으로 인덱스 사용 불가 |
| Covering Index | SELECT·WHERE 컬럼 모두 포함한 인덱스 |
| 서브쿼리 재작성 | IN 서브쿼리를 JOIN으로 변환하는 튜닝 기법 |
| 스칼라 서브쿼리 | SELECT 절 서브쿼리 — 매 행마다 실행될 수 있음 |
| p95/p99 퍼센타일 | 95/99% 응답 시간 지표 — 장기 꼬리 탐지 |
| AUTOTRACE | Oracle SQL*Plus 실행 계획·통계 출력 옵션 |
| DBMS_XPLAN | Oracle 실행 계획 출력 패키지 |
| 버퍼 풀(Buffer Pool) | 디스크 블록을 메모리에 캐시하는 영역 |
| 병렬 처리(Parallel Query) | 다중 CPU로 쿼리를 분산 실행 |

---

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 중빈도 — 실행 계획 읽기, CBO/RBO 구분, EXPLAIN 기본 개념 출제 (추정)
- **2025년**: 중빈도 — slow query log 설정, 인덱스 무력화 패턴, 조인 알고리즘 출제 (추정)
- **2026년 (적용 회차)**: 중~고빈도 예상 — 클라우드 DB 환경에서의 성능 도구(Query Store, Performance Insights) 관련 신규 출제 가능성 (추정)

### 7.2 출제 형식 변화

- 초기: "EXPLAIN의 역할을 고르시오" 같은 단순 정의형
- 최근: 실행 계획 출력 샘플 제시 후 "병목 원인·해결 방법" 묻는 시나리오형 증가 (추정)
- DBMS별 도구 이름 매핑(TKPROF=Oracle 세션 분석, AWR=Oracle 시스템 스냅샷)을 정확히 연결시키는 문제 자주 출제 (추정)

### 7.3 향후 예상

- 클라우드 관리형 DB(Aurora, RDS, Cloud SQL)의 내장 성능 도구 출제 가능성 증가
- AI/ML 기반 자동 튜닝(Oracle Autonomous DB, Azure SQL Automatic Tuning) 신기술 영역 등장 예상

### 7.4 학습 우선순위

- **★★★ 최우선**: EXPLAIN vs EXPLAIN ANALYZE 차이, CBO/RBO 구분, 인덱스 무력화 패턴 암기
- **★★ 권장**: TKPROF vs AWR 역할 구분, slow query log 설정 파라미터, 조인 알고리즘 적합 상황
- **★ 보조**: pg_stat_statements, pt-query-digest, pgBadger 등 서드파티 도구 이름

---

## 연습문제

### 연습 1

다음 괄호 안에 알맞은 용어를 쓰시오.

PostgreSQL에서 쿼리를 실제로 실행하고 예상 행 수와 실제 행 수를 함께 출력하는 명령은 ( ① ) 이며, 통계 정보가 오래된 경우 이를 갱신하는 명령은 ( ② ) 이다.

<details>
<summary>정답</summary>

① `EXPLAIN ANALYZE`
② `ANALYZE` (테이블명)

</details>

### 연습 2

다음 중 인덱스를 **무력화**하지 않는 SQL 조건식을 모두 고르시오. (테이블 `orders`, 컬럼 `amount` NUMBER에 B-Tree 인덱스)

(a) `WHERE amount = 10000`
(b) `WHERE amount * 1.1 > 11000`
(c) `WHERE amount BETWEEN 9000 AND 11000`
(d) `WHERE TO_CHAR(amount) = '10000'`
(e) `WHERE amount > 5000 AND amount < 15000`

<details>
<summary>정답</summary>

인덱스를 무력화하지 않는 것: **(a), (c), (e)**

(b) 컬럼에 곱셈 연산 적용 → 무력화
(d) TO_CHAR() 함수 적용 → 무력화

</details>

### 연습 3

Oracle에서 AWR Report를 생성하기 위한 선행 조건과 보고서에서 확인 가능한 정보 2가지를 서술하시오.

<details>
<summary>정답</summary>

**선행 조건**: 두 개의 AWR 스냅샷이 존재해야 한다 (begin_snap, end_snap).

**확인 가능한 정보**:
1. Top SQL (실행 횟수, CPU 시간, I/O 기준 상위 쿼리)
2. 대기 이벤트(Wait Events) — 시스템 병목의 원인 파악

(추가: DB Time 구성, 시스템 통계, 세그먼트 통계 등)

</details>

### 연습 4

다음 실행 계획에서 문제가 있는 부분을 지적하고 원인·해결책을 서술하시오.

```
Seq Scan on orders
  (cost=0.00..500.00 rows=5 width=50)
  (actual time=0.5..980.0 rows=450000 loops=1)
```

<details>
<summary>정답</summary>

**문제**: 예상 rows=5 vs 실제 rows=450,000으로 차이가 극단적으로 크다. 옵티마이저가 5행 반환을 예상하여 Seq Scan(Full Scan)을 선택했지만 실제로는 45만 행을 스캔한다.

**원인**: 테이블 통계가 오래되어 카디널리티 추정이 부정확하다.

**해결책**: `ANALYZE orders;` (PostgreSQL) 또는 `EXEC DBMS_STATS.GATHER_TABLE_STATS('schema', 'ORDERS');` (Oracle)로 통계를 갱신한다. 통계 갱신 후에도 Full Scan이면 적절한 컬럼에 인덱스 추가를 검토한다.

</details>

### 연습 5

다음 MySQL 설정에서 slow query log에 기록되는 쿼리의 조건 2가지를 서술하시오.

```ini
slow_query_log = 1
slow_query_log_file = /var/log/mysql/slow.log
long_query_time = 2
log_queries_not_using_indexes = 1
```

<details>
<summary>정답</summary>

1. 실행 시간이 **2초(long_query_time)**를 초과하는 쿼리
2. **인덱스를 사용하지 않는 쿼리** (log_queries_not_using_indexes = 1로 활성화)

</details>

### 연습 6

Hash Join이 Nested Loop Join보다 유리한 상황을 2가지 서술하시오.

<details>
<summary>정답</summary>

1. **내부 테이블(inner table)에 인덱스가 없을 때**: Nested Loop은 내부 테이블 인덱스 탐색에 의존하므로 인덱스 없으면 비효율적이다.
2. **결과 집합이 대용량일 때**: Hash Join은 해시 테이블 구축 비용이 있지만 대량 데이터 동등 조인에서 선형 시간(O(N))에 가깝게 처리된다.

</details>

### 연습 7

"쿼리 성능 측정의 제1원칙"을 한 문장으로 서술하고, 그 이유를 설명하시오.

<details>
<summary>정답</summary>

**제1원칙**: "먼저 측정하고, 다음에 변경하고, 다시 측정하라(Measure, Change, Re-measure)."

**이유**: 측정 없이 추측으로 인덱스 추가나 힌트를 적용하면 실제로 병목이 아닌 곳에 자원을 낭비하거나 오히려 성능을 저하시킬 수 있다. 정량적 측정으로 병목 원인을 특정한 후 변경하고, 다시 측정하여 개선 효과를 검증해야 한다.

</details>

---

## 부록 A. 실행 계획 심화 분석

### A.1 PostgreSQL EXPLAIN 출력 전체 해석

```sql
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON e.dept_id = d.id
WHERE e.salary > 5000000
ORDER BY e.name;
```

출력 예시:
```
Sort  (cost=1200.45..1215.60 rows=6060 width=48)
      (actual time=89.2..91.4 rows=5820 loops=1)
  Sort Key: e.name
  Sort Method: quicksort  Memory: 652kB
  Buffers: shared hit=450 read=220
  ->  Hash Join  (cost=320.00..820.10 rows=6060 width=48)
                 (actual time=12.5..78.3 rows=5820 loops=1)
        Hash Cond: (e.dept_id = d.id)
        Buffers: shared hit=450 read=220
        ->  Seq Scan on employees e  (cost=0.00..400.00 rows=8500 width=32)
                                      (actual time=0.02..25.1 rows=8500 loops=1)
              Filter: (salary > 5000000)
              Rows Removed by Filter: 1500
              Buffers: shared hit=300 read=200
        ->  Hash  (cost=200.00..200.00 rows=9600 width=20)
                  (actual time=8.3..8.3 rows=9600 loops=1)
              Buckets: 16384  Batches: 1  Memory Usage: 612kB
              Buffers: shared hit=150 read=20
              ->  Seq Scan on departments d  (cost=0.00..200.00 rows=9600 width=20)
                                             (actual time=0.01..4.2 rows=9600 loops=1)
                  Buffers: shared hit=150 read=20
Planning Time: 3.2 ms
Execution Time: 93.8 ms
```

**해석 포인트**:

| 항목 | 값 | 의미 |
|------|-----|------|
| `Sort Method: quicksort Memory: 652kB` | 메모리 내 정렬 | work_mem 충분 → 디스크 스필 없음 |
| `shared hit=450 read=220` | 히트/물리 읽기 | 히트율 ≈ 67% → 캐시 추가 고려 |
| `Rows Removed by Filter: 1500` | 필터링된 행 수 | salary 인덱스 고려 가능 |
| `Batches: 1` | 해시 조인 배치 | 1 = 메모리 내 완료, >1 이면 디스크 스필 |

### A.2 MySQL EXPLAIN FORMAT=JSON 심화

```sql
EXPLAIN FORMAT=JSON
SELECT * FROM orders
WHERE status = 'PENDING'
AND created_at >= '2026-01-01';
```

JSON 출력 주요 필드:

| 필드 | 설명 |
|------|------|
| `access_type` | ALL=풀스캔, ref=인덱스 참조, range=범위 스캔, const=상수 조건 |
| `key` | 실제 사용된 인덱스 이름 |
| `key_len` | 인덱스에서 사용된 바이트 수 |
| `rows` | 예상 검사 행 수 |
| `filtered` | WHERE 조건 후 남는 비율(%) |
| `Extra` | Using index(커버링), Using filesort(파일 정렬), Using temporary(임시 테이블) |

**Extra 필드 중요 값**:

| Extra 값 | 의미 | 조치 |
|----------|------|------|
| `Using index` | 커버링 인덱스 — 인덱스만으로 완료 | 최선 |
| `Using where` | WHERE 조건 추가 필터링 | 인덱스 선택도 확인 |
| `Using filesort` | 파일 기반 정렬 발생 | ORDER BY 컬럼 인덱스 추가 |
| `Using temporary` | 임시 테이블 생성 | GROUP BY 또는 ORDER BY 최적화 |
| `Using join buffer` | 조인 버퍼 사용 | 조인 컬럼 인덱스 추가 |

### A.3 Oracle AUTOTRACE 활용

```sql
-- SQL*Plus에서 AUTOTRACE 활성화
SET AUTOTRACE ON EXPLAIN STATISTICS;

SELECT e.employee_id, e.last_name, d.department_name
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE e.salary > 8000;

-- 출력: 결과 + 실행 계획 + 통계
-- Statistics 섹션:
--    recursive calls: 재귀 SQL 수
--    db block gets: 현재 모드 블록 읽기
--    consistent gets: 일관성 모드 읽기 (= 논리 읽기)
--    physical reads: 디스크 읽기
--    redo size: 생성된 redo 크기
--    rows processed: 처리된 행 수
```

**핵심**: `consistent gets` (논리 읽기)를 줄이는 것이 최우선 튜닝 목표이다.

---

## 부록 B. 고급 인덱스 전략

### B.1 복합 인덱스(Composite Index) 설계 원칙

```sql
-- 잘못된 순서: 선택도 낮은 컬럼을 먼저
CREATE INDEX idx_wrong ON orders(year, status);
-- year는 선택도 낮음 (2023, 2024, 2025만 존재)

-- 올바른 순서: 선택도 높은 컬럼을 먼저
CREATE INDEX idx_right ON orders(status, year);
-- status는 수천 가지 값 → 선택도 높음
```

**복합 인덱스 사용 가능 조건**:

```sql
-- idx ON t(a, b, c) 있을 때:
WHERE a = 1                    -- OK: 선두 컬럼 사용
WHERE a = 1 AND b = 2          -- OK: 선두+두번째
WHERE a = 1 AND b = 2 AND c=3  -- OK: 전체 사용
WHERE b = 2                    -- ❌: 선두 컬럼 누락
WHERE a = 1 AND c = 3          -- Partial OK: a만 사용 (b 스킵)
```

### B.2 부분 인덱스(Partial Index) — PostgreSQL

```sql
-- 활성 주문만 인덱싱 (status = 'ACTIVE'인 행만)
CREATE INDEX idx_active_orders ON orders(created_at)
WHERE status = 'ACTIVE';
-- 전체 행이 아니라 조건에 맞는 행만 인덱스에 포함
-- 인덱스 크기 대폭 감소, 특정 쿼리 패턴에서 매우 효과적
```

### B.3 함수 기반 인덱스(Function-Based Index)

```sql
-- Oracle
CREATE INDEX idx_upper_name ON emp(UPPER(name));
-- 이제 다음 쿼리가 인덱스 사용 가능:
SELECT * FROM emp WHERE UPPER(name) = 'HONG';

-- PostgreSQL
CREATE INDEX idx_lower_email ON users(lower(email));
SELECT * FROM users WHERE lower(email) = 'user@example.com';
```

### B.4 인덱스 선택도(Selectivity) 계산

```sql
-- PostgreSQL: 컬럼별 선택도 확인
SELECT
    attname AS column_name,
    n_distinct,
    CASE WHEN n_distinct > 0
         THEN round((n_distinct / reltuples::numeric) * 100, 2)
         ELSE round((-n_distinct * 100)::numeric, 2)
    END AS selectivity_pct
FROM pg_stats s
JOIN pg_class c ON c.relname = s.tablename
WHERE tablename = 'orders';
```

| 선택도 | 인덱스 효용 | 권장 |
|--------|------------|------|
| > 95% | 매우 높음 | 인덱스 적극 권장 |
| 20~95% | 보통 | 쿼리 패턴에 따라 결정 |
| < 5% | 낮음 (예: 성별 M/F) | Full Scan이 유리할 수 있음 |

---

## 부록 C. 클라우드 DB 성능 도구

### C.1 AWS RDS Performance Insights

```
Performance Insights 대시보드:
┌─────────────────────────────────────────────────────┐
│  DB Load (Average Active Sessions)                  │
│  ┌───────────────────────────────────────────────┐  │
│  │ SQL   ████████████████  55%                   │  │
│  │ Lock  ████████          28%                   │  │
│  │ I/O   ████              12%                   │  │
│  │ CPU   █                  5%                   │  │
│  └───────────────────────────────────────────────┘  │
│                                                     │
│  Top SQL (지난 1시간)                               │
│  1. SELECT * FROM orders WHERE... (43% DB Load)     │
│  2. UPDATE customers SET...       (18% DB Load)     │
└─────────────────────────────────────────────────────┘
```

- **DB Load**: 평균 활성 세션 수 — vCPU 수보다 크면 병목
- **Top SQL**: DB Load 기여도 높은 쿼리 자동 식별
- **최대 보존 기간**: 무료(7일), 유료(최대 2년)

### C.2 Azure SQL Query Performance Insight

| 기능 | 설명 |
|------|------|
| Top resource-consuming queries | CPU·기간·실행 횟수 기준 상위 쿼리 |
| Query details | 특정 쿼리의 시간별 성능 추이 |
| Query store | 자동 계획 회귀(Plan Regression) 감지·수정 |
| Automatic tuning | 인덱스 자동 추천·생성·검증 |

### C.3 GCP Cloud SQL Insights

```mermaid
flowchart LR
    APP["애플리케이션"] --> CS["Cloud SQL\n(MySQL/PostgreSQL)"]
    CS --> INS["Cloud SQL Insights"]
    INS --> QP["쿼리 계획\n자동 수집"]
    INS --> TP["태그 기반\n쿼리 그룹화"]
    INS --> WAIT["대기 이벤트\n분석"]
    QP --> DASH["통합 대시보드"]
    TP --> DASH
    WAIT --> DASH
```

---

## 부록 D. 쿼리 성능 측정 종합 워크플로

### D.1 성능 문제 진단 체크리스트

```
1단계: 증상 파악
  □ 언제부터 느려졌는가? (데이터 증가? 배포? 통계 갱신 없음?)
  □ 특정 쿼리인가, 전체적인가?
  □ 응답 시간 분포: 평균 vs p95 vs p99

2단계: 실행 계획 수집
  □ EXPLAIN (ANALYZE, BUFFERS) 실행
  □ 예상 rows vs 실제 rows 오차 확인
  □ Full Scan 발생 여부 확인
  □ 조인 알고리즘 적합성 확인

3단계: 통계 정보 확인
  □ 마지막 ANALYZE 실행 시점 확인
  □ 테이블 dead tuple 비율 확인
  □ 필요 시 ANALYZE 실행

4단계: 인덱스 검토
  □ WHERE·JOIN·ORDER BY 컬럼 인덱스 존재 여부
  □ 인덱스 무력화 패턴(함수·연산) 확인
  □ 복합 인덱스 컬럼 순서 적합성

5단계: 쿼리 재작성
  □ IN 서브쿼리 → JOIN 변환 검토
  □ 스칼라 서브쿼리 → JOIN/WITH 변환
  □ 불필요한 DISTINCT·GROUP BY 제거

6단계: 변경 후 재측정
  □ 동일 조건에서 EXPLAIN ANALYZE 재실행
  □ 응답 시간 p50/p95/p99 비교
  □ 프로덕션 배포 후 모니터링
```

### D.2 튜닝 효과 정량 비교

| 튜닝 항목 | Before | After | 개선율 |
|-----------|--------|-------|--------|
| Full Scan → Index Scan | 980ms | 12ms | 98.8% |
| 통계 갱신 (Stale Stats) | 2400ms | 85ms | 96.5% |
| 서브쿼리 → JOIN | 450ms | 38ms | 91.6% |
| 복합 인덱스 순서 최적화 | 320ms | 28ms | 91.3% |
| 커버링 인덱스 적용 | 180ms | 8ms | 95.6% |

### D.3 DBMS별 핵심 명령어 총정리

```sql
-- PostgreSQL
\d orders                         -- 테이블 구조 확인
SELECT * FROM pg_indexes WHERE tablename = 'orders';  -- 인덱스 목록
SELECT * FROM pg_stat_user_tables WHERE relname = 'orders';  -- 테이블 통계
VACUUM ANALYZE orders;            -- dead tuple 정리 + 통계 갱신
SELECT * FROM pg_stat_statements ORDER BY total_time DESC LIMIT 10;

-- MySQL
SHOW INDEX FROM orders;           -- 인덱스 목록
SHOW TABLE STATUS LIKE 'orders';  -- 테이블 통계
ANALYZE TABLE orders;             -- 통계 갱신
SELECT * FROM performance_schema.events_statements_summary_by_digest
ORDER BY sum_timer_wait DESC LIMIT 10;

-- Oracle
SELECT * FROM USER_INDEXES WHERE TABLE_NAME = 'ORDERS';
SELECT * FROM ALL_TAB_STATISTICS WHERE TABLE_NAME = 'ORDERS';
EXEC DBMS_STATS.GATHER_TABLE_STATS('HR', 'ORDERS');
SELECT * FROM V$SQL ORDER BY ELAPSED_TIME DESC FETCH FIRST 10 ROWS ONLY;
```

---

## 부록 E. 심화 연습문제

### 심화 연습 1

다음 PostgreSQL 실행 계획을 분석하여 (1) 비효율적인 연산, (2) 원인, (3) 개선 방법을 서술하시오.

```
Hash Join  (cost=5000.00..25000.00 rows=100000 width=80)
           (actual time=450.0..8900.0 rows=100000 loops=1)
  Hash Cond: (o.customer_id = c.id)
  ->  Seq Scan on orders o  (cost=0.00..15000.00 rows=500000 width=60)
                             (actual time=0.01..320.0 rows=500000 loops=1)
  ->  Hash  (cost=2500.00..2500.00 rows=200000 width=20)
             (actual time=120.0..120.0 rows=200000 loops=1)
        Buckets: 131072  Batches: 4  Memory Usage: 4096kB
```

<details>
<summary>정답</summary>

**(1) 비효율적인 연산**:
- `Seq Scan on orders`: 50만 행 전체 스캔
- `Batches: 4`: 해시 조인 시 디스크 스필 발생 (메모리 부족)

**(2) 원인**:
- `orders.customer_id` 컬럼에 인덱스가 없어 Full Scan 발생
- `work_mem` 설정이 부족하여 해시 테이블이 메모리에 맞지 않아 4번 디스크 I/O 배치 발생

**(3) 개선 방법**:
- `CREATE INDEX ON orders(customer_id);` — 인덱스 추가로 Index Scan 또는 Nested Loop으로 전환
- `SET work_mem = '64MB';` — 세션 수준 work_mem 증가로 Batches=1 (메모리 내 완료)
- 통계 갱신 후 플래너 재선택 확인

</details>

### 심화 연습 2

다음 Oracle AWR 리포트의 Top 5 Wait Events를 보고 주요 병목을 분석하시오.

```
Top 5 Timed Events                             Avg Wait(ms)
~~~~~~~~~~~~~~
  db file sequential read         4,523,842    0.8    I/O
  log file sync                   1,234,567    2.1    Commit
  db file scattered read            456,789    3.2    I/O
  latch: cache buffers chains       123,456    0.01   Concurrency
  CPU time                        8,901,234    N/A    CPU
```

<details>
<summary>정답</summary>

**분석**:

1. **db file sequential read (0.8ms × 4.5M = 단일 블록 읽기)**: 인덱스 스캔 시 발생. 발생 횟수가 많지만 평균 대기는 짧음 → 인덱스는 충분하나 히트율 개선(버퍼 캐시 증가) 검토

2. **log file sync (2.1ms × 1.2M)**: COMMIT 시 redo 로그 플러시 대기. 발생 횟수 많으면 과도한 커밋(auto-commit 남용) 또는 디스크 I/O 병목 → 배치 커밋 전략 검토, Redo log 디스크를 SSD로 이전

3. **db file scattered read (3.2ms × 456K)**: Full Scan 시 다중 블록 읽기. 발생 시 Full Scan 쿼리 식별·인덱스 추가 검토

4. **latch: cache buffers chains (0.01ms)**: 대기 극히 짧음 — 문제 없음

5. **CPU time이 Top**: CPU가 병목이면 논리 읽기 감소(인덱스, 파티셔닝)가 최우선

</details>

### 심화 연습 3

다음 MySQL slow query log 항목을 분석하여 최적화 방안을 서술하시오.

```
# Time: 2026-04-25T14:23:45.123456Z
# User@Host: app_user[app_user] @ 192.168.1.10 []
# Query_time: 45.123456  Lock_time: 0.000123
# Rows_sent: 1  Rows_examined: 2345678
SELECT o.*, c.name, c.email
FROM orders o
JOIN customers c ON o.customer_id = c.id
WHERE o.status = 'COMPLETED'
  AND YEAR(o.created_at) = 2025
  AND c.region = 'SEOUL'
ORDER BY o.total_amount DESC
LIMIT 1;
```

<details>
<summary>정답</summary>

**문제 분석**:
- `Query_time: 45s` + `Rows_examined: 2,345,678` + `Rows_sent: 1` → 엄청난 비효율
- `Rows_examined / Rows_sent = 2,345,678` 배 → 거의 전체 테이블 스캔 후 1행 반환

**인덱스 무력화 문제**:
- `YEAR(o.created_at) = 2025` → `created_at` 컬럼에 함수 적용으로 인덱스 무력화

**개선 방안**:

```sql
-- 1. YEAR() 함수 제거 → 범위 조건으로 변경
WHERE o.status = 'COMPLETED'
  AND o.created_at >= '2025-01-01'
  AND o.created_at < '2026-01-01'
  AND c.region = 'SEOUL'

-- 2. 복합 인덱스 추가
CREATE INDEX idx_orders_status_created ON orders(status, created_at, total_amount);
CREATE INDEX idx_customers_region ON customers(region, id);

-- 3. ORDER BY + LIMIT 최적화를 위한 인덱스
-- total_amount 내림차순 정렬 + LIMIT 1 → 인덱스 포함
```

**예상 효과**: Rows_examined 수십만 → 수천으로 감소, Query_time 45초 → 수십ms

</details>

---

## 부록 F. SQL 쿼리 최적화 패턴 모음

### F.1 집계 쿼리 최적화

```sql
-- ❌ 비효율: 전체 테이블 집계 후 HAVING 필터
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 10;

-- ✅ 개선: WHERE로 미리 필터링 + 적절한 인덱스
CREATE INDEX idx_orders_customer_date ON orders(customer_id, created_at);

SELECT customer_id, COUNT(*) AS order_count
FROM orders
WHERE created_at >= '2026-01-01'  -- WHERE로 범위 제한
GROUP BY customer_id
HAVING COUNT(*) > 10;
```

### F.2 페이지네이션 최적화

```sql
-- ❌ 비효율: OFFSET이 클수록 느려짐 (10만 행 건너뛰기 = 10만 행 스캔)
SELECT * FROM products
ORDER BY id
LIMIT 20 OFFSET 100000;

-- ✅ 개선: Keyset Pagination (커서 기반)
SELECT * FROM products
WHERE id > 100020  -- 이전 페이지 마지막 id
ORDER BY id
LIMIT 20;
-- 항상 O(1) 수준으로 빠름, 인덱스 활용
```

### F.3 N+1 쿼리 문제 해결

```sql
-- N+1 문제: 주문 10건 조회 후 각 주문의 고객 정보를 1건씩 10번 조회
-- 총 11번 쿼리 실행

-- ❌ ORM 기본 동작 (Lazy Loading)
orders = Order.findAll(limit=10)
for order in orders:
    customer = Customer.findById(order.customer_id)  -- 10번 반복!

-- ✅ JOIN으로 1번에 해결 (Eager Loading)
SELECT o.*, c.name, c.email
FROM orders o
JOIN customers c ON o.customer_id = c.id
LIMIT 10;

-- JPA/Hibernate: @EntityGraph 또는 fetch join
List<Order> orders = em.createQuery(
    "SELECT o FROM Order o JOIN FETCH o.customer", Order.class
).setMaxResults(10).getResultList();
```

### F.4 윈도우 함수 vs 서브쿼리

```sql
-- ❌ 비효율: 각 직원의 부서 내 급여 순위 — 상관 서브쿼리 (O(n²))
SELECT employee_id, salary,
       (SELECT COUNT(*) + 1 FROM employees e2
        WHERE e2.department_id = e1.department_id
        AND e2.salary > e1.salary) AS rank_in_dept
FROM employees e1;

-- ✅ 개선: 윈도우 함수 (단일 스캔)
SELECT employee_id, salary,
       RANK() OVER (
           PARTITION BY department_id
           ORDER BY salary DESC
       ) AS rank_in_dept
FROM employees;
```

### F.5 임시 테이블 vs CTE (Common Table Expression)

```sql
-- CTE: 복잡한 쿼리를 단계적으로 분해
WITH monthly_sales AS (
    SELECT 
        DATE_TRUNC('month', order_date) AS month,
        SUM(amount) AS total
    FROM orders
    WHERE order_date >= '2025-01-01'
    GROUP BY 1
),
growth_rate AS (
    SELECT 
        month,
        total,
        LAG(total) OVER (ORDER BY month) AS prev_month,
        ROUND((total - LAG(total) OVER (ORDER BY month)) 
              / LAG(total) OVER (ORDER BY month) * 100, 2) AS growth_pct
    FROM monthly_sales
)
SELECT *
FROM growth_rate
WHERE growth_pct < 0
ORDER BY month;
```

---

## 부록 G. 성능 모니터링 자동화

### G.1 pg_stat_statements 활용

```sql
-- 활성화 (postgresql.conf)
-- shared_preload_libraries = 'pg_stat_statements'

-- 상위 10개 느린 쿼리 조회
SELECT 
    round(total_exec_time::numeric, 2) AS total_ms,
    calls,
    round(mean_exec_time::numeric, 2) AS avg_ms,
    round(stddev_exec_time::numeric, 2) AS stddev_ms,
    round((total_exec_time / sum(total_exec_time) OVER ()) * 100, 2) AS pct_total,
    left(query, 100) AS query_preview
FROM pg_stat_statements
WHERE calls > 10                     -- 10번 이상 실행된 쿼리만
ORDER BY total_exec_time DESC
LIMIT 10;

-- 캐시 히트율 확인
SELECT 
    sum(heap_blks_read) AS disk_reads,
    sum(heap_blks_hit) AS cache_hits,
    round(sum(heap_blks_hit)::numeric / 
          NULLIF(sum(heap_blks_hit) + sum(heap_blks_read), 0) * 100, 2) AS hit_rate
FROM pg_statio_user_tables;
-- hit_rate < 90% → shared_buffers 증가 또는 인덱스 추가 검토
```

### G.2 MySQL performance_schema 활용

```sql
-- 전체 실행 시간 기준 상위 쿼리
SELECT 
    DIGEST_TEXT AS query,
    COUNT_STAR AS executions,
    ROUND(SUM_TIMER_WAIT / 1e9, 2) AS total_sec,
    ROUND(AVG_TIMER_WAIT / 1e9, 4) AS avg_sec,
    SUM_ROWS_EXAMINED AS rows_scanned,
    SUM_ROWS_SENT AS rows_returned
FROM performance_schema.events_statements_summary_by_digest
WHERE DIGEST_TEXT IS NOT NULL
ORDER BY SUM_TIMER_WAIT DESC
LIMIT 10;

-- 인덱스 미사용 테이블 확인
SELECT OBJECT_NAME, COUNT_READ, COUNT_WRITE
FROM performance_schema.table_io_waits_summary_by_table
ORDER BY COUNT_READ DESC
LIMIT 20;
```

### G.3 모니터링 대시보드 구성 (예시)

```
Grafana + Prometheus + PostgreSQL Exporter:

┌────────────────────────────────────────────────────────┐
│                   DB Performance Dashboard              │
├──────────────┬──────────────┬────────────┬─────────────┤
│ 응답 시간     │ QPS          │ 캐시 히트율 │ 활성 연결   │
│ p50: 5ms     │ 1,234/s      │ 97.3%      │ 45/100      │
│ p95: 45ms    │ Peak: 3,456  │ (목표: 95%+) │ (최대 100) │
│ p99: 280ms   │              │             │             │
├──────────────┴──────────────┴────────────┴─────────────┤
│ Slow Queries (>100ms, 최근 1시간)                      │
│ 1. SELECT * FROM orders WHERE... (23회, avg 340ms)     │
│ 2. UPDATE inventory SET...       (5회, avg 180ms)      │
│ 3. DELETE FROM logs WHERE...     (2회, avg 150ms)      │
└────────────────────────────────────────────────────────┘
```

---

## 부록 H. 최종 종합 정리표

### H.1 DBMS별 도구 완전 매핑

| 목적 | PostgreSQL | MySQL | Oracle | SQL Server |
|------|-----------|-------|--------|-----------|
| 실행 계획 | EXPLAIN | EXPLAIN | EXPLAIN PLAN | SET SHOWPLAN_ALL ON |
| 실제 실행 분석 | EXPLAIN ANALYZE | EXPLAIN ANALYZE | DBMS_XPLAN | 실행 계획 GUI |
| 통계 갱신 | ANALYZE | ANALYZE TABLE | DBMS_STATS | UPDATE STATISTICS |
| 세션 프로파일러 | auto_explain | performance_schema | TKPROF | Extended Events |
| 시스템 스냅샷 | pg_stat_statements | performance_schema | AWR | Query Store |
| 슬로우 쿼리 | log_min_duration_statement | slow_query_log | sql_trace | Extended Events |
| 연결 모니터 | pg_stat_activity | SHOW PROCESSLIST | V$SESSION | sys.dm_exec_sessions |
| 인덱스 통계 | pg_stat_user_indexes | information_schema.STATISTICS | USER_IND_STATISTICS | sys.dm_db_index_usage_stats |

### H.2 조인 알고리즘 선택 가이드

```mermaid
flowchart TD
    START["조인 알고리즘 선택"] --> EQ{"동등 조인\n(equi-join)?"}
    EQ -- "Yes" --> IDX{"내부 테이블에\n인덱스 존재?"}
    EQ -- "No (θ-join)" --> NESTED["Nested Loop Join\n(항상 인덱스 없이)"]
    IDX -- "Yes" --> SIZE{"결과 집합\n크기?"}
    IDX -- "No" --> SORTED{"양쪽 정렬\n가능?"}
    SIZE -- "소량" --> NL["Nested Loop Join"]
    SIZE -- "대량" --> HASH["Hash Join"]
    SORTED -- "Yes (정렬 비용 감수)" --> MERGE["Merge Join"]
    SORTED -- "No" --> HASH2["Hash Join"]
```

### H.3 인덱스 사용 가능·불가능 패턴 총정리

| 패턴 | 인덱스 사용 | 이유 |
|------|:----------:|------|
| `WHERE col = 'value'` | ✅ | 직접 비교 |
| `WHERE col > 100` | ✅ | 범위 스캔 |
| `WHERE col BETWEEN 1 AND 100` | ✅ | 범위 스캔 |
| `WHERE col LIKE 'ABC%'` | ✅ | 전방 일치 |
| `WHERE col IN (1, 2, 3)` | ✅ | 목록 비교 |
| `WHERE UPPER(col) = 'VALUE'` | ❌ | 함수 적용 |
| `WHERE col + 1 = 100` | ❌ | 산술 연산 |
| `WHERE col LIKE '%ABC'` | ❌ | 후방 % 패턴 |
| `WHERE col != 'value'` | ❌ | 부정 조건 (대부분) |
| `WHERE col IS NULL` | 조건부 | 선택도에 따라 |

---

## 부록 I. 실전 시험 대비 총정리

### I.0 주요 용어 한영 정리

| 한국어 | 영어 | 약어 |
|--------|------|------|
| 쿼리 성능 측정 | Query Performance Measurement | QPM |
| 실행 계획 | Execution Plan | — |
| 비용 기반 최적화 | Cost-Based Optimizer | CBO |
| 규칙 기반 최적화 | Rule-Based Optimizer | RBO |
| 논리 읽기 | Logical Read | — |
| 물리 읽기 | Physical Read | — |
| 순차 스캔 | Sequential Scan | Seq Scan |
| 인덱스 스캔 | Index Scan | — |
| 중첩 루프 조인 | Nested Loop Join | NLJ |
| 해시 조인 | Hash Join | HJ |
| 병합 조인 | Merge Join | MJ |
| 선택도 | Selectivity | — |
| 카디널리티 | Cardinality | — |
| 파티션 프루닝 | Partition Pruning | — |
| 커버링 인덱스 | Covering Index | — |
| 슬로우 쿼리 | Slow Query | — |

### I.4 관련 법칙 및 원칙 요약

**아므달의 법칙(Amdahl's Law)**: 쿼리의 병렬화 가능한 부분이 제한적이면 CPU 추가의 효과가 감소. 직렬 병목(Full Scan 등)을 먼저 제거해야 한다.

**파레토 원칙(80/20 법칙)**: 일반적으로 전체 쿼리의 20%가 전체 DB 부하의 80%를 차지한다. Top SQL에 집중하는 것이 효율적.

**측정 우선 원칙**: "추측하지 말고 측정하라(Don't guess, measure)." — 직관에 의존한 튜닝보다 EXPLAIN ANALYZE와 프로파일러 결과를 기반으로 한 튜닝이 훨씬 효과적.

**인덱스 선택 원칙**: 카디널리티(고유값 수)가 높은 컬럼에 인덱스를 생성하라. 성별(M/F) 같은 낮은 카디널리티 컬럼의 인덱스는 오히려 성능을 저하시킬 수 있다.

**통계 갱신 원칙**: 대량 데이터 변경(INSERT/DELETE 30% 이상) 후에는 반드시 통계를 갱신하라. 오래된 통계는 CBO를 기만하여 최악의 실행 계획을 선택하게 한다.

**조기 최적화 경고**: "조기 최적화는 모든 악의 근원이다(Premature optimization is the root of all evil)." — Donald Knuth. 측정 없이 임의로 최적화하면 코드 가독성만 떨어뜨린다.

### I.5 실전 적용 워크플로 요약

**1단계 — 증상 파악**: 어느 쿼리가 느린가? `pg_stat_statements`, `slow_query_log`, `AWR Top SQL`로 식별.

**2단계 — 실행 계획 수집**: `EXPLAIN (ANALYZE, BUFFERS)` 실행. 예상 rows vs 실제 rows 오차, Full Scan 여부, 조인 알고리즘 확인.

**3단계 — 원인 진단**: 통계 오류인가? 인덱스 없는가? 인덱스 무력화가 있는가? 잘못된 조인 알고리즘인가?

**4단계 — 처방**: 통계 오류 → `ANALYZE`. 인덱스 없음 → `CREATE INDEX`. 무력화 → SQL 재작성. 조인 → `work_mem` 조정 또는 인덱스 추가.

**5단계 — 재측정**: 동일 쿼리로 EXPLAIN ANALYZE 재실행. 응답 시간 비교. 프로덕션 배포 후 모니터링.

### I.1 자주 출제되는 비교 문제

**EXPLAIN vs EXPLAIN ANALYZE**:
- `EXPLAIN`: 쿼리 실행 **없이** 예상 계획만 출력. 비용·예상 행 수.
- `EXPLAIN ANALYZE`: 쿼리 **실제 실행** 후 예상값과 실제값 함께 출력. DML은 트랜잭션으로 감싸야 안전.

**CBO vs RBO 핵심 구분**:
- CBO → 통계 정보(Statistics) 기반 → 정확하려면 `ANALYZE` 필요
- RBO → 규칙 우선순위 → 데이터 분포 무관 → Oracle 8i 이하, 현재 레거시

**TKPROF vs AWR 핵심 구분**:
- TKPROF → 특정 **세션** 트레이스 파일 분석 → 단일 SQL 상세 (parse/execute/fetch)
- AWR → 데이터베이스 **전체 시스템** 주기적 스냅샷 → Top SQL, 대기 이벤트

**Nested Loop vs Hash Join vs Merge Join**:
- Nested Loop: 소결과 + 내부 인덱스 있을 때
- Hash Join: 대용량 + 동등 조인 + 인덱스 없을 때
- Merge Join: 양쪽 이미 정렬 + 동등 조인

### I.2 기출 유형 패턴 분석

**유형 1** — 실행 계획 출력 해석:
```
출력에서 "actual rows"가 "rows"와 크게 다를 때 조치는?
→ 통계 정보 갱신 (ANALYZE)
```

**유형 2** — 인덱스 무력화 판별:
```
다음 중 인덱스를 무력화하지 않는 것은?
→ UPPER(), SUBSTR(), 산술연산, LIKE '%abc' = 무력화
→ col = 'value', col BETWEEN a AND b, col LIKE 'abc%' = 사용 가능
```

**유형 3** — DBMS별 도구 매핑:
```
Oracle에서 세션 트레이스 파일을 분석하는 도구는?
→ TKPROF
MySQL에서 느린 쿼리를 파일에 자동 기록하는 기능은?
→ slow query log (long_query_time 임계값)
PostgreSQL에서 누적 쿼리 통계를 확인하는 Extension은?
→ pg_stat_statements
```

**유형 4** — 조인 알고리즘 상황별 선택:
```
인덱스 없고 대용량 동등 조인 → Hash Join
내부 테이블 인덱스 있고 소결과 → Nested Loop Join
양쪽 이미 정렬되어 있고 동등 조인 → Merge Join
```

### I.3 연관 개념 네트워크

```
쿼리 성능 측정
    ├── 실행 계획
    │   ├── EXPLAIN / EXPLAIN ANALYZE
    │   ├── 연산자: SeqScan, IndexScan, NestedLoop, HashJoin, MergeJoin
    │   └── 통계 정보 (CBO 핵심)
    ├── DBMS별 도구
    │   ├── Oracle: TKPROF(세션), AWR(시스템)
    │   ├── MySQL: slow query log, performance_schema
    │   └── PostgreSQL: pg_stat_statements, auto_explain
    ├── 튜닝 기법
    │   ├── 인덱스 추가 (선택도 높은 컬럼)
    │   ├── 인덱스 무력화 패턴 제거
    │   ├── 서브쿼리 → JOIN 재작성
    │   └── 파티션 프루닝
    └── 성능 지표
        ├── 응답 시간 (Latency) p50/p95/p99
        ├── 처리량 (Throughput, QPS)
        ├── 논리 읽기 / 물리 읽기
        └── CPU 시간
```
