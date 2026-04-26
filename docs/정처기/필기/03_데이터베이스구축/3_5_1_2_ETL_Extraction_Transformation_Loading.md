---
title: "ETL(Extraction,Transformation, Loading)"
subject: "정처기"
track: "필기"
대영역번호: 3
대영역: "데이터베이스구축"
중영역번호: 5
중영역: "데이터 전환"
세부번호: 1
세부명: "데이터 전환 기술"
세세번호: 2
세세명: "ETL(Extraction,Transformation, Loading)"
slug: "3_5_1_2_ETL_Extraction_Transformation_Loading"
prev: "3_5_1_1_초기데이터_구축"
next: "3_5_1_3_파일_처리_기술"
related_jeongcheosangi:
  - "1_1_1_데이터_타입"
  - "1_3_1_데이터_입출력"
  - "1_1_3_데이터_무결성"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- ETL의 세 단계(Extraction, Transformation, Loading)의 의미와 각 단계의 세부 활동을 설명할 수 있다.
- 다양한 Extraction 소스(RDBMS, FILE, API, MQ)와 Loading 방식(Truncate-Load, Append, Upsert, SCD)을 비교할 수 있다.
- Staging Area의 역할과 ETL 대표 도구(Apache NiFi, Talend, Informatica, AWS Glue, Airbyte, Fivetran)의 특징을 설명할 수 있다.
- ELT와 ETL의 차이를 설명하고 객관식 출제 함정(단계 순서, 도구 매핑)을 식별할 수 있다.

---

## 2. 개념 이해

### 2.1 정의

**ETL(Extract, Transform, Load)**은 이기종(異機種) 시스템이나 다양한 소스에서 데이터를 **추출(Extract)**하고, 타깃 시스템에 맞게 **변환(Transform)**한 후, 타깃 데이터베이스에 **적재(Load)**하는 데이터 통합 프로세스이다.

ETL은 다음 상황에서 필수적으로 사용된다:
- 레거시 시스템 → 신규 시스템 데이터 전환(Migration)
- 여러 운영 DB → 데이터웨어하우스(DW) 데이터 통합
- 외부 데이터 소스 → 내부 분석 DB 연동
- 실시간/배치 데이터 파이프라인 구성

### 2.2 ETL 3단계 개요

```
ETL 프로세스 흐름:

[Source Systems]              [Staging Area]         [Target System]
RDBMS (Oracle, MySQL) ─┐
FILE (CSV, JSON, XML) ─┤
API (REST, GraphQL)    ├──→ [E: Extraction] ──→ [Staging DB/Area]
Message Queue(Kafka)   ─┤       ↓
Legacy DB              ─┘   [T: Transformation]
                                 ↓ 정제, 변환, 표준화, 집계, 병합
                             [L: Loading]
                                 ↓
                         DW / DM / Operational DB
```

### 2.3 역사적 맥락

ETL 개념은 1970년대 데이터웨어하우스(DW) 아키텍처의 발전과 함께 등장하였다. Bill Inmon이 제안한 Enterprise DW 방식과 Ralph Kimball의 Dimensional Modeling이 대중화되면서, 여러 운영 시스템(OLTP)에서 DW(OLAP)로 데이터를 통합하는 ETL이 필수 구성요소가 되었다.

---

## 3. 심화

### 3.1 Extraction(추출) 단계

**Extraction**은 소스 시스템에서 필요한 데이터를 읽어오는 과정이다. 소스 유형에 따라 방법이 다양하다.

```mermaid
flowchart LR
    subgraph Extraction 소스 유형
        R[RDBMS\nOracle/MySQL/PostgreSQL\nJDBC/ODBC 연결]
        F[파일\nCSV/TSV/JSON/XML/Excel\n파일 시스템/SFTP/S3]
        A[API\nREST/GraphQL/SOAP\nHTTP 클라이언트]
        MQ[메시지 큐\nKafka/RabbitMQ/SQS\n스트리밍 소비]
        L[레거시\nMainframe/FTP/COBOL\n고정 길이 파일]
    end
    R & F & A & MQ & L --> Staging[Staging Area]
```

**추출 방식별 특징**:

| 추출 방식 | 설명 | 장점 | 단점 |
|---------|------|------|------|
| Full Extraction | 소스 전체 데이터를 매번 추출 | 단순, 소스 부담 없음 | 대용량 시 시간·비용 |
| Incremental Extraction | 마지막 추출 이후 변경분만 추출 | 효율적, 빠름 | 변경 감지 로직 필요 |
| CDC (Change Data Capture) | DB 트랜잭션 로그 기반 변경 감지 | 실시간, 소스 부담 최소 | 로그 접근 권한 필요 |
| API 폴링 (Polling) | API를 주기적으로 호출하여 신규 데이터 수집 | 외부 시스템 지원 | API 호출 한도·레이턴시 |
| 스트리밍 (Streaming) | Kafka 등에서 실시간 이벤트 소비 | 실시간, 낮은 레이턴시 | 복잡한 오류 처리 |

**Incremental Extraction 구현 예시**:

```sql
-- 타임스탬프 기반 증분 추출
SELECT *
FROM   source_orders
WHERE  updated_at > (
    SELECT COALESCE(MAX(etl_load_time), '1970-01-01')
    FROM   etl_watermark
    WHERE  table_name = 'orders'
)
ORDER  BY updated_at;

-- ETL 완료 후 워터마크 업데이트
UPDATE etl_watermark
SET    etl_load_time = NOW()
WHERE  table_name = 'orders';
```

### 3.2 Transformation(변환) 단계

**Transformation**은 추출된 데이터를 타깃 시스템의 요구사항에 맞게 변환하는 과정이다.

```mermaid
flowchart TD
    T0[추출 원시 데이터] --> T1[정제\nCleansing]
    T1 --> T2[표준화\nStandardization]
    T2 --> T3[변환\nConversion]
    T3 --> T4[집계\nAggregation]
    T4 --> T5[병합\nMerging & Joining]
    T5 --> T6[파생 컬럼 생성\nDerived Columns]
    T6 --> T7[최종 변환 데이터\nStaging Area 저장]
```

**변환 유형 상세**:

| 변환 유형 | 설명 | 예시 |
|---------|------|------|
| **정제(Cleansing)** | NULL 처리, 중복 제거, 오류 값 수정 | `COALESCE(phone, '미등록')`, 중복 고객 통합 |
| **변환(Conversion)** | 형식·타입 변환 | 날짜 `'20260101'→'2026-01-01'`, 코드 `'M'→'남성'` |
| **표준화(Standardization)** | 데이터 표현 방식 통일 | 대소문자 통일, 주소 표준화, 단위 통일(kg↔g) |
| **집계(Aggregation)** | 요약 통계 생성 | 월별 매출 합계, 고객별 주문 건수 |
| **병합(Merging)** | 여러 소스 데이터 통합 | 고객 정보 + SNS 정보 조인 |
| **파생 컬럼** | 기존 컬럼 조합으로 새 컬럼 생성 | `full_name = first_name || ' ' || last_name` |
| **필터링(Filtering)** | 불필요한 데이터 제거 | 테스트 계정, 삭제된 데이터 제외 |

**Python으로 구현하는 Transformation 예시**:

```python
import pandas as pd
import numpy as np

def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    """주문 데이터 변환"""
    
    # 1. 정제(Cleansing): NULL 처리
    df['customer_nm'].fillna('알 수 없음', inplace=True)
    df['phone'].fillna('미등록', inplace=True)
    
    # 2. 중복 제거: order_id 기준
    df = df.drop_duplicates(subset=['order_id'], keep='last')
    
    # 3. 형식 변환: 날짜 타입 표준화
    df['order_date'] = pd.to_datetime(df['order_date'], format='%Y%m%d')
    
    # 4. 코드 변환(Mapping)
    status_map = {
        'P': 'PENDING',
        'C': 'CONFIRMED',
        'S': 'SHIPPED',
        'D': 'DELIVERED',
        'X': 'CANCELLED'
    }
    df['status'] = df['status_cd'].map(status_map).fillna('UNKNOWN')
    
    # 5. 파생 컬럼 생성
    df['year_month'] = df['order_date'].dt.to_period('M').astype(str)
    df['total_with_tax'] = df['total_amt'] * 1.1  # 10% 부가세
    
    # 6. 집계: 고객별 월 주문 건수
    monthly_count = df.groupby(['customer_id', 'year_month']).size()\
                       .reset_index(name='monthly_order_cnt')
    df = df.merge(monthly_count, on=['customer_id', 'year_month'], how='left')
    
    # 7. 표준화: 이메일 소문자 통일
    df['email'] = df['email'].str.lower().str.strip()
    
    return df[['order_id', 'customer_id', 'order_date', 'year_month',
               'status', 'total_amt', 'total_with_tax', 'monthly_order_cnt']]
```

### 3.3 Loading(적재) 단계

**Loading**은 변환된 데이터를 타깃 DB에 적재하는 방식으로, 적재 전략에 따라 다양한 방식이 있다.

| 적재 방식 | 설명 | SQL 패턴 | 장점 | 단점 |
|---------|------|---------|------|------|
| **Truncate-Load** | 타깃 테이블 전체 삭제 후 전체 재적재 | `TRUNCATE; INSERT` | 단순, 일관성 보장 | 처리 중 데이터 불가용 |
| **Append** | 기존 데이터 유지, 신규 데이터만 추가 | `INSERT` | 빠름 | 중복 가능 |
| **Upsert** | 존재하면 UPDATE, 없으면 INSERT | `INSERT ON DUPLICATE KEY UPDATE` | 중복 방지 | 성능 오버헤드 |
| **SCD (Slowly Changing Dimension)** | 이력 관리 포함 차원 업데이트 | 별도 SCD 처리 | 이력 보존 | 복잡도 높음 |

**Upsert 구현**:

```sql
-- MySQL: INSERT ON DUPLICATE KEY UPDATE
INSERT INTO CUSTOMER_DW
    (customer_id, customer_nm, email, updated_at)
VALUES
    (1001, '홍길동', 'hong@example.com', NOW())
ON DUPLICATE KEY UPDATE
    customer_nm = VALUES(customer_nm),
    email       = VALUES(email),
    updated_at  = NOW();

-- PostgreSQL: INSERT ... ON CONFLICT DO UPDATE (UPSERT)
INSERT INTO customer_dw (customer_id, customer_nm, email, updated_at)
VALUES (1001, '홍길동', 'hong@example.com', NOW())
ON CONFLICT (customer_id) DO UPDATE
SET customer_nm = EXCLUDED.customer_nm,
    email       = EXCLUDED.email,
    updated_at  = NOW();

-- SQL Server: MERGE (Upsert)
MERGE INTO customer_dw AS target
USING (SELECT 1001 AS customer_id, '홍길동' AS customer_nm) AS src
ON target.customer_id = src.customer_id
WHEN MATCHED THEN
    UPDATE SET customer_nm = src.customer_nm, updated_at = GETDATE()
WHEN NOT MATCHED THEN
    INSERT (customer_id, customer_nm, updated_at)
    VALUES (src.customer_id, src.customer_nm, GETDATE());
```

**SCD(Slowly Changing Dimension) Type 2**:

```sql
-- SCD Type 2: 이력 보존 (현재 행 만료 + 신규 행 삽입)
-- 고객 주소 변경 이력 관리
CREATE TABLE CUSTOMER_SCD2 (
    sk_customer_id  INT PRIMARY KEY AUTO_INCREMENT,  -- 서로게이트 키
    customer_id     INT NOT NULL,                    -- 비즈니스 키
    customer_nm     VARCHAR(100),
    address         VARCHAR(300),
    valid_from      DATE NOT NULL,
    valid_to        DATE DEFAULT '9999-12-31',       -- 현재 유효 레코드
    is_current      CHAR(1) DEFAULT 'Y'
);

-- 주소 변경 시 SCD Type 2 처리
START TRANSACTION;
-- 기존 행 만료
UPDATE CUSTOMER_SCD2
SET    valid_to = CURDATE() - INTERVAL 1 DAY,
       is_current = 'N'
WHERE  customer_id = 1001 AND is_current = 'Y';

-- 신규 행 삽입
INSERT INTO CUSTOMER_SCD2
    (customer_id, customer_nm, address, valid_from, valid_to, is_current)
VALUES
    (1001, '홍길동', '서울시 강남구 새주소', CURDATE(), '9999-12-31', 'Y');
COMMIT;
```

### 3.4 Staging Area

**Staging Area**는 소스에서 추출한 원시 데이터를 임시 저장하고, 변환 작업의 중간 단계를 수행하는 버퍼 영역이다.

```
Staging Area의 역할:
1. 소스 시스템 부하 분리: 원시 데이터를 먼저 복사 → 소스 DB 부하 최소화
2. 변환 작업 격리: 변환 오류가 소스·타깃에 영향 미치지 않음
3. 재처리 가능: Staging 데이터를 보관하면 오류 시 재변환 가능
4. 데이터 감사: 원시 데이터 보존으로 변환 전/후 비교 가능

Staging Area 위치:
Source DB → [Staging DB / Flat Files / S3 버킷] → DW/타깃 DB
```

---

## 4. 실무 적용

### 4.1 ETL 도구 비교

```mermaid
flowchart LR
    subgraph On-Premise ETL
        NiFi["Apache NiFi\n오픈소스, 실시간 플로우 기반"]
        Talend["Talend\n상용+오픈소스, GUI 기반"]
        Informatica["Informatica PowerCenter\n엔터프라이즈 상용"]
        Pentaho["Pentaho PDI\n오픈소스, Kettle"]
    end
    subgraph Cloud ETL
        Glue["AWS Glue\nServerless, PySpark 기반"]
        ADF["Azure Data Factory\nVisual 파이프라인, 클라우드 통합"]
        GCP_DT["Google Cloud Dataflow\nApache Beam 기반"]
    end
    subgraph SaaS EL+T
        Airbyte["Airbyte\n오픈소스 EL 커넥터"]
        Fivetran["Fivetran\n관리형 SaaS 커넥터"]
        Stitch["Stitch\n개발자 친화적 SaaS"]
    end
```

**주요 ETL 도구 특징**:

| 도구 | 유형 | 강점 | 약점 | 추천 환경 |
|------|------|------|------|---------|
| Apache NiFi | 오픈소스 | 실시간 데이터 플로우, 시각적 파이프라인, 백프레셔(Back-pressure) | 학습 곡선, 복잡한 변환 어려움 | 실시간 데이터 흐름 |
| Talend | 상용+OSS | GUI 기반, 다양한 커넥터, 코드 생성 | 라이선스 비용 | 엔터프라이즈 ETL |
| Informatica | 상용 | 엔터프라이즈 안정성, MDM 연계 | 고비용 | 대형 금융/통신 |
| AWS Glue | Cloud | 서버리스, Apache Spark 기반, S3 통합 | AWS 종속 | AWS 환경 |
| Airbyte | OSS | 300+ 커넥터, 오픈소스, Docker 배포 | 변환 기능 약함 | EL (Extract-Load) 중심 |
| Fivetran | SaaS | 관리형, 자동 스키마 변환 | 비용, 커스터마이징 제한 | 빠른 파이프라인 구축 |

### 4.2 Apache NiFi 데이터 플로우 예시

```
Apache NiFi 플로우 예시: MySQL → S3 → Redshift

[GetDatabaseTable Processor]  (MySQL에서 증분 추출)
    ↓
[ConvertRecord Processor]  (JSON → CSV 변환)
    ↓
[PutS3Object Processor]  (S3 버킷 적재)
    ↓
[ExecuteScript Processor]  (Redshift COPY 명령 실행)
    ↓
[PutDatabaseRecord Processor]  (적재 결과 로그 DB 저장)

핵심 개념:
- Processor: 개별 데이터 처리 단위
- FlowFile: NiFi에서 이동하는 데이터 단위 (내용 + 속성)
- Connection Queue: Processor 간 플로우 버퍼
- Back-pressure: 큐가 일정 크기 이상이면 상위 Processor 자동 일시 정지
```

### 4.3 AWS Glue PySpark ETL 예시

```python
# AWS Glue PySpark ETL Job 예시
import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# E: Extract - S3에서 원시 데이터 읽기
orders_df = glueContext.create_dynamic_frame.from_catalog(
    database="shopdb",
    table_name="raw_orders"
).toDF()

customers_df = glueContext.create_dynamic_frame.from_catalog(
    database="shopdb",
    table_name="raw_customers"
).toDF()

# T: Transform
# 1. 날짜 형식 변환
orders_df = orders_df.withColumn(
    "order_date",
    F.to_date(F.col("order_date_str"), "yyyyMMdd")
)

# 2. NULL 처리
orders_df = orders_df.fillna({
    "total_amt": 0.0,
    "status": "UNKNOWN"
})

# 3. 조인 (고객 정보 결합)
enriched_df = orders_df.join(
    customers_df.select("customer_id", "customer_nm", "region_cd"),
    on="customer_id",
    how="left"
)

# 4. 집계: 월별 고객 주문 요약
monthly_summary = enriched_df.groupBy(
    F.date_format("order_date", "yyyy-MM").alias("year_month"),
    "customer_id",
    "customer_nm"
).agg(
    F.count("order_id").alias("order_cnt"),
    F.sum("total_amt").alias("total_sales")
)

# L: Load - S3 Parquet으로 적재 (파티셔닝)
glueContext.write_dynamic_frame.from_options(
    frame=DynamicFrame.fromDF(monthly_summary, glueContext, "monthly_summary"),
    connection_type="s3",
    connection_options={
        "path": "s3://my-dw-bucket/monthly_sales/",
        "partitionKeys": ["year_month"]
    },
    format="parquet"
)

job.commit()
```

### 4.4 ETL vs ELT 비교

```mermaid
flowchart LR
    subgraph ETL 아키텍처
        E_src1["Source DB"] --> E_e["Extract"]
        E_e --> E_stage["Staging"]
        E_stage --> E_t["Transform"]
        E_t --> E_l["Load"]
        E_l --> E_dw["DW"]
    end
    subgraph ELT 아키텍처
        L_src1["Source DB"] --> L_e["Extract"]
        L_e --> L_l["Load (Raw)"]
        L_l --> L_dw["DW/Data Lake\n(Raw Zone)"]
        L_dw --> L_t["Transform\n(SQL/DBT)"]
        L_t --> L_dw2["DW Curated Zone"]
    end
```

**ETL vs ELT 비교**:

| 구분 | ETL | ELT |
|------|-----|-----|
| **변환 위치** | 소스와 타깃 사이(중간) | 타깃(DW/Data Lake) 내부 |
| **변환 시점** | 적재 전 변환 | 적재 후 변환 |
| **타깃 저장** | 변환된 데이터만 저장 | 원시 데이터 + 변환 데이터 모두 저장 |
| **적합 환경** | 전통적 DW (Teradata, Oracle) | 클라우드 DW (BigQuery, Snowflake, Redshift) |
| **장점** | 타깃 저장 공간 효율 | 원시 데이터 재활용, 스키마 변경 유연 |
| **단점** | 원시 데이터 소실, 재변환 어려움 | 타깃 저장 공간 증가 |
| **대표 도구** | Informatica, Talend, SSIS | dbt, BigQuery, Spark SQL |

---

## 5. 오개념 정복

### 오개념 1: ETL 순서 혼동 — ELT와 혼동

❌ 잘못된 이해: ETL에서 T(변환)가 L(적재) 이후에 수행된다.
✅ 정확한 구분:
- **ETL**: Extract → **Transform** → **Load** (변환 후 적재)
- **ELT**: Extract → **Load** → **Transform** (적재 후 변환)
🎯 출제 함정: "다음 중 ETL의 올바른 처리 순서는?" → T는 L 이전

### 오개념 2: Staging Area = 최종 타깃 DB

❌ 잘못된 이해: Staging Area가 최종 사용자가 조회하는 DW와 같다.
✅ 정확한 구분: Staging Area는 **중간 임시 저장소**로, 소스에서 추출한 원시 데이터를 임시 보관하고 변환 작업을 수행하는 버퍼 역할이다. 최종 사용자는 변환·적재가 완료된 DW/DM을 조회한다.
🎯 출제 함정: "Staging Area의 역할은?" → 임시 저장 및 변환 버퍼, 최종 서비스 DB가 아님

### 오개념 3: SCD Type 2 = 단순 UPDATE

❌ 잘못된 이해: SCD Type 2가 기존 레코드를 UPDATE하는 방식이다.
✅ 정확한 구분: SCD Type 2는 기존 레코드를 만료(valid_to 설정, is_current='N')하고 **신규 레코드를 INSERT**하여 이력을 보존한다.
- SCD Type 1: 단순 UPDATE (이력 없음)
- SCD Type 2: 기존 만료 + 신규 INSERT (이력 보존)
- SCD Type 3: 별도 컬럼에 이전 값 보존
🎯 출제 함정: "이력 보존이 가능한 SCD 유형은?" → Type 2

### 오개념 4: Full Extraction이 항상 더 안전하다

❌ 잘못된 이해: Full Extraction이 Incremental보다 항상 더 정확하고 안전하다.
✅ 정확한 구분: Full Extraction은 단순하지만 소스 시스템에 대용량 부하를 유발하고 처리 시간이 길다. 실시간 데이터 동기화나 대용량 테이블에서는 Incremental 추출 또는 CDC가 필수적이다.
🎯 출제 함정: "다음 중 소스 DB 부하를 최소화하는 추출 방식은?" → CDC 또는 Incremental

### 오개념 5: Airbyte/Fivetran = ETL 도구

❌ 잘못된 이해: Airbyte, Fivetran이 완전한 ETL 도구라고 오해한다.
✅ 정확한 구분: Airbyte, Fivetran은 주로 **EL(Extract-Load)** 중심 도구로, 데이터를 소스에서 데이터 레이크/DW에 복제하는 역할을 한다. 복잡한 T(변환)는 dbt, Spark 등 별도 도구를 추가로 사용한다.
🎯 출제 함정: "다음 중 EL(Extract-Load) 중심 도구가 아닌 것은?" → Informatica PowerCenter(전통 ETL 도구)

---

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **ETL**의 올바른 처리 순서로 옳은 것은?

1. Extraction → Loading → Transformation
2. Transformation → Extraction → Loading
3. Loading → Transformation → Extraction
4. Extraction → Transformation → Loading
5. Transformation → Loading → Extraction

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: ETL은 **E**xtract(추출) → **T**ransform(변환) → **L**oad(적재) 순서이다. ELT는 Extract → Load → Transform 순서로 ETL과 L, T의 순서가 반대이다.

</details>

### 문제 2 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 ETL의 **Transformation(변환)** 단계에서 수행하는 활동으로 옳지 않은 것은?

1. NULL 값 처리 및 중복 데이터 제거 (정제)
2. 날짜 형식 `'20260101'`을 `'2026-01-01'`로 변환
3. 소스 DB에서 JDBC로 데이터를 읽어오기
4. 여러 소스의 데이터를 조인하여 통합 (병합)
5. 월별 매출 합계 계산 (집계)

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: 소스 DB에서 JDBC로 데이터를 읽어오는 것은 **Extraction(추출)** 단계이다. Transformation 단계에서는 정제, 형식 변환, 병합, 집계, 표준화, 파생 컬럼 생성 등의 활동을 수행한다.

</details>

### 문제 3 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **Staging Area**의 역할로 옳지 않은 것은?

1. 소스 시스템에 대한 부하를 분리하여 원시 데이터를 임시 보관한다.
2. 변환 작업 중 오류가 발생해도 소스·타깃 시스템에 영향을 미치지 않도록 격리한다.
3. 오류 발생 시 원시 데이터를 보관하여 재처리를 가능하게 한다.
4. 최종 사용자가 데이터를 직접 조회하는 공식 운영 DB이다.
5. 변환 전/후 데이터를 비교하는 감사(Audit) 목적으로 활용된다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: Staging Area는 ETL 중간 단계의 임시 저장소로, 최종 사용자가 직접 조회하는 공식 운영 DB나 DW가 아니다. 실제 최종 데이터는 Staging에서 변환·정제 후 타깃 DW/데이터마트에 적재된다.

</details>

### 문제 4 (변형, 공식 출제기준 3-5-1-2 기반)

다음 Loading 방식 중 **이력을 보존하는 차원 테이블 업데이트 방식**으로 옳은 것은?

1. Truncate-Load
2. Append
3. SCD (Slowly Changing Dimension)
4. Full Refresh
5. Bulk Insert

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: SCD(Slowly Changing Dimension)는 차원 테이블의 속성 변경 시 이력을 관리하는 방식이다. 특히 SCD Type 2는 기존 레코드를 만료 처리하고 신규 레코드를 INSERT하여 변경 이력을 완전히 보존한다.

</details>

### 문제 5 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **ETL과 ELT의 가장 중요한 차이점**으로 옳은 것은?

1. ETL은 클라우드 환경에서만 사용 가능하고, ELT는 온프레미스 전용이다.
2. ETL은 소스에서 직접 타깃으로 적재하고, ELT는 중간 Staging을 반드시 사용한다.
3. ETL은 적재 전 변환을 수행하고, ELT는 타깃에 원시 데이터를 적재한 후 변환을 수행한다.
4. ETL은 실시간 처리만 지원하고, ELT는 배치 처리만 지원한다.
5. ETL과 ELT는 적재 순서만 다를 뿐 기능적으로 동일하다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: ETL은 소스에서 추출 → 중간에서 변환 → 타깃에 변환된 데이터 적재 순서이다. ELT는 소스에서 추출 → 타깃(DW/Data Lake)에 원시 데이터 먼저 적재 → 타깃 내부에서 SQL/Spark로 변환하는 순서이다. 클라우드 DW(BigQuery, Snowflake)의 강력한 처리 능력으로 ELT가 확산되고 있다.

</details>

### 문제 6 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **CDC(Change Data Capture)**에 대한 설명으로 옳은 것은?

1. 소스 테이블의 전체 데이터를 매번 추출하는 방식이다.
2. DB 트랜잭션 로그를 분석하여 변경된 데이터만 실시간으로 캡처하는 기술이다.
3. 타깃 테이블의 데이터를 삭제하고 전체 재적재하는 방식이다.
4. 데이터를 Staging Area에 임시 저장하는 방법이다.
5. 주기적인 API 폴링으로 소스 데이터를 수집하는 방식이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: CDC(Change Data Capture)는 DB의 트랜잭션 로그(binlog, WAL 등)를 분석하여 INSERT/UPDATE/DELETE가 발생한 변경 데이터만 실시간으로 캡처하는 기술이다. 소스 DB 부하 최소화, 실시간 동기화, 정확한 변경 감지가 장점이다.

</details>

### 문제 7 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **Apache NiFi**의 핵심 특징으로 옳은 것은?

1. 관계형 DB에서만 데이터를 추출할 수 있다.
2. 서버리스 환경에서만 동작한다.
3. 시각적 데이터 플로우 설계와 Back-pressure 메커니즘을 지원하는 오픈소스 도구이다.
4. Scala/Java 코드만으로 파이프라인을 구성한다.
5. SQL Server 전용 ETL 도구이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Apache NiFi는 시각적(GUI)으로 데이터 플로우를 설계하고, Back-pressure로 큐 오버플로를 방지하는 오픈소스 데이터 통합 도구이다. RDBMS, 파일, API, Kafka 등 다양한 소스를 지원한다.

</details>

### 문제 8 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **Upsert(Merge)** 적재 방식의 특징으로 옳은 것은?

1. 타깃 테이블을 완전히 비우고 전체 데이터를 재적재한다.
2. 기존 데이터를 유지하고 새로운 데이터만 추가한다.
3. 레코드가 이미 존재하면 UPDATE, 없으면 INSERT를 수행한다.
4. 모든 레코드를 항상 INSERT한다.
5. 타깃 테이블의 최신 레코드를 DELETE한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Upsert는 "Update + Insert"의 합성어로, PK 등 키 컬럼 기준으로 레코드가 이미 존재하면 UPDATE, 없으면 INSERT를 수행한다. MySQL의 `INSERT ON DUPLICATE KEY UPDATE`, PostgreSQL의 `INSERT ON CONFLICT DO UPDATE`, SQL Server의 `MERGE`로 구현한다.

</details>

### 문제 9 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **AWS Glue**의 특징으로 옳은 것은?

1. 온프레미스 환경에서만 동작하는 서버 기반 ETL 도구이다.
2. SQL Server 전용 ETL 서비스이다.
3. Apache Spark 기반 서버리스 ETL 서비스로 AWS 인프라와 통합된다.
4. 시각적 플로우 기반의 오픈소스 도구로 Docker로 배포한다.
5. 관계형 DB 간 동기화 전용으로 사용된다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: AWS Glue는 Amazon Web Services에서 제공하는 서버리스(Serverless) ETL 서비스로, 내부적으로 Apache Spark를 사용하여 대용량 데이터를 처리한다. S3, RDS, DynamoDB, Redshift 등 AWS 인프라와 긴밀하게 통합된다.

</details>

### 문제 10 (변형, 공식 출제기준 3-5-1-2 기반)

다음 중 **SCD Type 2**의 처리 방법으로 옳은 것은?

1. 기존 레코드를 단순히 UPDATE하여 새로운 값으로 덮어쓴다.
2. 별도 컬럼에 이전 값을 보존하고 현재 값을 UPDATE한다.
3. 기존 레코드에 만료일을 설정하고 신규 레코드를 INSERT하여 이력을 보존한다.
4. 변경된 레코드를 DELETE하고 새로운 레코드를 INSERT한다.
5. 변경 이력을 별도 히스토리 테이블에만 저장하고 원본은 수정하지 않는다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: SCD Type 2는 기존 레코드의 `valid_to` 날짜를 현재 날짜로 업데이트(만료)하고 `is_current='N'`으로 변경한 뒤, 새로운 값을 가진 신규 레코드를 INSERT하여 완전한 변경 이력을 보존하는 방식이다.

</details>

---

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| ETL | Extract(추출)→Transform(변환)→Load(적재) 데이터 통합 프로세스 |
| ELT | Extract→Load(원시 적재)→Transform(타깃 내 변환) |
| Extraction | 소스 시스템에서 데이터를 읽어오는 ETL 첫 단계 |
| Transformation | 추출 데이터를 타깃 요구사항에 맞게 변환하는 ETL 두 번째 단계 |
| Loading | 변환 데이터를 타깃 DB에 적재하는 ETL 세 번째 단계 |
| Staging Area | ETL 중간 임시 저장 버퍼 영역 |
| Full Extraction | 소스 전체 데이터 매번 추출 |
| Incremental Extraction | 마지막 추출 이후 변경분만 추출 |
| CDC | Change Data Capture, DB 로그 기반 실시간 변경 캡처 |
| 정제(Cleansing) | NULL 처리, 중복 제거, 오류 값 수정 |
| 표준화(Standardization) | 데이터 형식·단위·표현 방식 통일 |
| 집계(Aggregation) | 요약 통계 생성 (SUM, COUNT 등) |
| 병합(Merging) | 여러 소스 데이터 통합 (조인) |
| Truncate-Load | 전체 삭제 후 전체 재적재 방식 |
| Append | 기존 유지 + 신규 행만 추가 |
| Upsert | 존재 시 UPDATE, 없으면 INSERT |
| SCD | Slowly Changing Dimension, 차원 이력 관리 |
| SCD Type 1 | 단순 UPDATE, 이력 없음 |
| SCD Type 2 | 기존 만료 + 신규 INSERT, 완전 이력 보존 |
| SCD Type 3 | 이전 값 컬럼 별도 보존 |
| 서로게이트 키 | SCD2에서 사용하는 시스템 생성 대리 PK |
| valid_from / valid_to | SCD2 유효 기간 컬럼 |
| Apache NiFi | 오픈소스 실시간 데이터 플로우 ETL 도구 |
| Back-pressure | NiFi 큐 초과 시 상위 Processor 자동 일시 정지 |
| Talend | GUI 기반 상용+OSS ETL 도구 |
| Informatica | 엔터프라이즈 상용 ETL 도구 |
| AWS Glue | AWS 서버리스 Apache Spark 기반 ETL 서비스 |
| Airbyte | 오픈소스 EL 중심 커넥터 도구 (300+ 소스) |
| Fivetran | 관리형 SaaS EL 커넥터 서비스 |
| dbt | 타깃 내 SQL 기반 Transform 도구 (ELT에 적합) |
| JDBC/ODBC | RDBMS 연결 표준 인터페이스 |
| 워터마크(Watermark) | 증분 추출의 마지막 처리 시점 기준값 |
| INSERT ON DUPLICATE KEY UPDATE | MySQL Upsert 문법 |
| INSERT ON CONFLICT DO UPDATE | PostgreSQL Upsert 문법 |
| MERGE | SQL Server/Oracle Upsert 문법 |

---

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — ETL 3단계 순서, Transformation 활동 분류 (추정)
- **2025년**: 고빈도 — ETL vs ELT 차이, Loading 방식(Truncate/Append/Upsert/SCD) 구분 (추정)
- **2026년 (적용 회차)**: 고빈도 예상 — ETL 도구 특징(NiFi/Glue/Airbyte), SCD Type 구분, CDC 개념 (추정)

### 7.2 출제 형식 변화

- 초기: ETL 단순 정의 → 최근: 각 단계 활동 분류, 시나리오 기반 도구 선택 (추정)
- 클라우드 ETL 서비스(AWS Glue, Azure ADF) 관련 문제 증가 (추정)
- ELT 패턴(dbt + Snowflake/BigQuery)의 중요성 증가 (추정)

### 7.3 향후 예상

- 실시간 스트리밍 ETL(Kafka + Flink) 개념 출제 가능성 (추정)
- CDC 기반 실시간 데이터 동기화 문제 증가 예상
- 데이터 레이크하우스(Databricks Delta Lake, Apache Iceberg) 관련 ETL 개념 출제 가능성 (추정)

### 7.4 학습 우선순위

- **★★★ 최우선**: ETL 3단계 순서(E→T→L), ELT와의 차이(T와 L 순서), Transformation 활동 유형(정제/변환/표준화/집계/병합)
- **★★ 권장**: Loading 방식 4종(Truncate-Load/Append/Upsert/SCD), SCD Type 1/2/3 구분, Staging Area 역할
- **★ 보조**: 도구별 특징(NiFi=시각적 플로우, Glue=서버리스 Spark, Airbyte=EL커넥터), CDC 개념

---

## 연습문제

### 연습 1

ETL과 ELT의 차이를 Transform의 위치를 중심으로 설명하시오.

<details>
<summary>정답</summary>

- **ETL**: Extract(소스 추출) → Transform(중간 Staging에서 변환) → Load(타깃 적재). 변환이 적재 이전에 수행되어 타깃에는 이미 정제된 데이터만 적재된다.
- **ELT**: Extract(소스 추출) → Load(타깃 DW/Data Lake에 원시 데이터 적재) → Transform(타깃 내부에서 SQL/Spark로 변환). 클라우드 DW의 강력한 처리 능력을 활용하여 타깃 내부에서 변환이 수행된다.

</details>

### 연습 2

SCD Type 1, Type 2, Type 3의 차이를 이력 보존 관점에서 설명하시오.

<details>
<summary>정답</summary>

- **Type 1**: 기존 레코드를 단순 UPDATE. 이력이 사라져 과거 값 조회 불가. 가장 단순.
- **Type 2**: 기존 레코드 만료(valid_to 설정) + 신규 레코드 INSERT. 모든 변경 이력 완전 보존. 복잡하지만 완전한 이력 관리.
- **Type 3**: 별도 "이전 값" 컬럼 추가(예: prev_address, current_address). 직전 1회의 변경 이력만 보존. Type 1과 Type 2의 절충안.

</details>

### 연습 3

Incremental Extraction(증분 추출)이 Full Extraction보다 유리한 상황을 설명하시오.

<details>
<summary>정답</summary>

- 테이블 크기가 수억 건 이상으로 Full 추출 시 시간·비용이 과다한 경우
- 소스 DB의 부하를 최소화해야 하는 운영 시간대 배치 작업
- 변경 건수가 전체의 소수(%)에 불과한 경우 (대부분의 OLTP 테이블)
- 실시간 또는 준실시간(Near-realtime) 데이터 동기화가 필요한 경우

타임스탬프(updated_at) 기반 워터마크를 사용하여 마지막 추출 이후 변경분만 SELECT한다.

</details>

### 연습 4

다음 중 Transformation 단계에서 수행해야 할 작업을 모두 고르시오.

_A: RDBMS에서 JDBC로 데이터 읽기, B: 날짜 형식 통일, C: 중복 제거, D: 타깃 테이블에 LOAD, E: 코드값 매핑(M→남성), F: 월별 집계 계산_

<details>
<summary>정답</summary>

**B, C, E, F** — 모두 Transformation 활동이다.

- A: Extraction 단계 (소스에서 읽기)
- D: Loading 단계 (타깃에 적재)
- B: Transformation — 표준화 (날짜 형식 변환)
- C: Transformation — 정제 (중복 제거)
- E: Transformation — 변환 (코드 매핑)
- F: Transformation — 집계 (월별 요약)

</details>

### 연습 5

Upsert와 Append 방식의 차이를 설명하고, 각각이 적합한 상황을 예시로 드시오.

<details>
<summary>정답</summary>

- **Append**: 기존 데이터를 유지하고 새로운 행만 추가(INSERT만 수행). 중복 처리 없음.
  - 적합 상황: 로그 데이터, 이벤트 기록처럼 중복이 없고 순수 누적만 필요한 경우.

- **Upsert**: PK 기준으로 이미 존재하면 UPDATE, 없으면 INSERT.
  - 적합 상황: 고객 정보 동기화처럼 기존 고객의 주소가 바뀌면 UPDATE하고 신규 고객은 INSERT해야 하는 경우.

</details>

---

## 부록 A. ETL 심화 — Extraction 기법 상세

### A.1 추출 유형 4가지 비교

| 추출 유형 | 설명 | 장점 | 단점 | 적합한 경우 |
|-----------|------|------|------|------------|
| Full Extraction | 전체 데이터를 매번 추출 | 단순, 구현 쉬움 | 대용량에서 느림, 부하 큼 | 소규모 테이블, 초기 이행 |
| Incremental Extraction | 변경된 데이터만 추출 (타임스탬프) | 부하 적음, 빠름 | 누락 위험, 컬럼 필요 | 일배치, 주기적 동기화 |
| CDC (Change Data Capture) | DB 로그 기반 변경 추출 | 실시간, 정확 | 구축 복잡, 로그 접근 필요 | 실시간 데이터 동기화 |
| Streaming Extraction | 이벤트 스트림에서 연속 추출 | 초저지연 | 순서 보장 어려움 | 클릭스트림, IoT, 로그 |

### A.2 증분 추출 구현 패턴

```python
import pymysql
from datetime import datetime, timedelta

def incremental_extract(last_run_time: datetime) -> list:
    """타임스탬프 기반 증분 추출"""
    conn = pymysql.connect(host='source-db', user='etl', password='pw', database='shop')
    try:
        with conn.cursor() as cur:
            sql = """
                SELECT order_id, member_id, total_price, status, updated_at
                FROM ORDERS
                WHERE updated_at > %s
                ORDER BY updated_at
            """
            cur.execute(sql, (last_run_time,))
            return cur.fetchall()
    finally:
        conn.close()

def save_watermark(timestamp: datetime):
    """마지막 실행 시각 저장 (Watermark)"""
    with open('etl_watermark.txt', 'w') as f:
        f.write(timestamp.isoformat())

def load_watermark() -> datetime:
    """이전 실행 시각 로드"""
    try:
        with open('etl_watermark.txt') as f:
            return datetime.fromisoformat(f.read().strip())
    except FileNotFoundError:
        return datetime(2000, 1, 1)  # 최초 실행 시 전체 추출
```

### A.3 CDC(Change Data Capture) 아키텍처

CDC는 데이터베이스의 트랜잭션 로그(binlog, WAL, redo log)를 읽어 변경 이벤트를 추출한다.

```
소스 DB (MySQL)
    binlog (binary log)
         │
         ▼
  Debezium Connector ──────► Kafka Topic (orders.changes)
                                      │
                          ┌───────────┼───────────┐
                          ▼           ▼           ▼
                     DW 적재     캐시 갱신    알림 발송
                   (Snowflake)  (Redis)    (이메일/Slack)
```

**CDC 이벤트 구조 (Debezium 예시)**:
```json
{
  "op": "u",              // c=insert, u=update, d=delete, r=read(snapshot)
  "ts_ms": 1714000000000,
  "before": {"order_id": 1001, "status": "PAID"},
  "after":  {"order_id": 1001, "status": "SHIPPING"},
  "source": {
    "db": "shop",
    "table": "orders",
    "file": "mysql-bin.000001",
    "pos": 12345
  }
}
```

---

## 부록 B. ETL 심화 — Transform 기법 상세

### B.1 데이터 정제(Cleansing) 패턴

```python
import pandas as pd
import re

def cleanse_phone(phone: str) -> str:
    """전화번호 정제: 숫자만 추출 후 표준 형식으로"""
    if not phone:
        return None
    digits = re.sub(r'\D', '', phone)  # 숫자 이외 제거
    if len(digits) == 11:
        return f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"
    return None  # 유효하지 않은 형식

def cleanse_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """데이터프레임 전체 정제"""
    # 1. 공백 제거
    str_cols = df.select_dtypes(include='object').columns
    df[str_cols] = df[str_cols].apply(lambda col: col.str.strip())
    
    # 2. 이메일 형식 검증
    email_pattern = r'^[^@]+@[^@]+\.[^@]+$'
    df['email_valid'] = df['email'].str.match(email_pattern, na=False)
    
    # 3. 전화번호 정제
    df['phone'] = df['phone'].apply(cleanse_phone)
    
    # 4. 날짜 표준화
    df['birth_date'] = pd.to_datetime(df['birth_date'], errors='coerce')
    
    # 5. 중복 제거 (최신 updated_at 기준)
    df = df.sort_values('updated_at', ascending=False)
    df = df.drop_duplicates(subset='member_id', keep='first')
    
    return df
```

### B.2 SCD(Slowly Changing Dimension) 구현

```sql
-- SCD Type 2: 이력 보존형 — 기존 행 만료 후 신규 행 삽입

-- Step 1: 변경된 고객 탐지
CREATE TEMPORARY TABLE changed_customers AS
SELECT s.customer_id, s.name, s.address, s.email
FROM staging.CUSTOMER s
JOIN dw.DIM_CUSTOMER d ON s.customer_id = d.customer_id
WHERE d.is_current = 1
  AND (s.address != d.address OR s.email != d.email);

-- Step 2: 기존 행 만료 처리
UPDATE dw.DIM_CUSTOMER d
JOIN changed_customers c ON d.customer_id = c.customer_id
SET d.end_date = CURRENT_DATE - INTERVAL 1 DAY,
    d.is_current = 0
WHERE d.is_current = 1;

-- Step 3: 신규(변경) 행 삽입
INSERT INTO dw.DIM_CUSTOMER (customer_id, name, address, email,
                              start_date, end_date, is_current)
SELECT c.customer_id, c.name, c.address, c.email,
       CURRENT_DATE, '9999-12-31', 1
FROM changed_customers c;

-- Step 4: 신규 고객 삽입
INSERT INTO dw.DIM_CUSTOMER (customer_id, name, address, email,
                              start_date, end_date, is_current)
SELECT s.customer_id, s.name, s.address, s.email,
       CURRENT_DATE, '9999-12-31', 1
FROM staging.CUSTOMER s
WHERE NOT EXISTS (
    SELECT 1 FROM dw.DIM_CUSTOMER d
    WHERE d.customer_id = s.customer_id
);
```

---

## 부록 C. ETL 도구 심화 비교

### C.1 오픈소스 vs 상용 ETL 도구

| 구분 | 도구 | 라이선스 | 특징 | 장점 | 단점 |
|------|------|----------|------|------|------|
| 오픈소스 | Apache NiFi | Apache 2.0 | 웹 UI 기반 데이터 플로우 | 무료, 실시간 처리 | 대규모 운영 복잡 |
| 오픈소스 | Airbyte | ELv2 | 300+ 커넥터, 셀프호스트 | 커넥터 풍부, 무료 | 엔터프라이즈 기능 유료 |
| 상용 SaaS | Fivetran | 구독 | 완전 관리형, 자동 스키마 | 운영 부담 없음 | 비용 높음 |
| 상용 SaaS | Informatica | 구독 | 엔터프라이즈급, 데이터 거버넌스 | 기능 풍부, 지원 | 매우 고가 |
| 클라우드 | AWS Glue | 사용량 | Spark 기반, S3 통합 | AWS 생태계 통합 | AWS 종속 |
| 클라우드 | Azure Data Factory | 사용량 | Azure 통합, 코드 없음 | 친숙한 UI | Azure 종속 |

### C.2 Apache NiFi 핵심 개념

```
NiFi 구성 요소:
├── FlowFile: 데이터 단위 (Content + Attributes)
├── Processor: 처리 단위 (GetFile, PutDatabase, RouteOnAttribute...)
├── Connection: Processor 연결 큐
├── Process Group: Processor 묶음 단위 (재사용 가능)
└── Controller Service: 공유 서비스 (DB 커넥션 풀 등)

NiFi 주요 Processor:
GetFile → SplitText → ConvertRecord → PutDatabaseRecord
ExecuteSQL → ConvertRecord → PutS3Object
GetHTTP → EvaluateJsonPath → ReplaceText → PutKafka
```

### C.3 AWS Glue ETL 파이프라인 구조

```python
# AWS Glue PySpark ETL Job 예시
from awsglue.context import GlueContext
from awsglue.transforms import *
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Extract: S3에서 데이터 읽기
datasource = glueContext.create_dynamic_frame.from_catalog(
    database="raw_db",
    table_name="orders_raw"
)

# Transform: 필터링, 타입 변환
from awsglue.transforms import Filter, ApplyMapping

filtered = Filter.apply(
    frame=datasource,
    f=lambda x: x["status"] != "CANCELLED"
)

mapped = ApplyMapping.apply(
    frame=filtered,
    mappings=[
        ("order_id",     "long",   "order_id",    "long"),
        ("total_price",  "string", "total_price",  "double"),
        ("created_at",   "string", "order_date",   "date"),
    ]
)

# Load: Redshift에 쓰기
glueContext.write_dynamic_frame.from_jdbc_conf(
    frame=mapped,
    catalog_connection="redshift-conn",
    connection_options={"dbtable": "dw.fact_orders", "database": "analytics"},
    redshift_tmp_dir="s3://my-bucket/tmp/"
)
```

---

## 부록 D. ETL 아키텍처 패턴

### D.1 Lambda 아키텍처 (Batch + Streaming)

```
원본 데이터
    │
    ├─── Batch Layer ──────► HDFS/S3 (대용량 과거 데이터)
    │    (일배치, 전수)           │
    │                            └─► Batch View
    │
    └─── Speed Layer ──────► Kafka → Flink → Redis (실시간)
         (스트리밍, 즉시)                        │
                                                └─► Real-time View
                                                        │
                                                Serving Layer ─► 클라이언트
                                                (Batch View + Real-time View 병합)
```

### D.2 Kappa 아키텍처 (Streaming Only)

```
원본 데이터 ─► Kafka (영구 보존, 재처리 가능)
                  │
                  ├─► Flink/Spark Streaming ─► DW/DL
                  │   (실시간 처리)
                  │
                  └─► 재처리: 동일 스트림을 다시 읽어 배치 대체
```

> **Lambda vs Kappa**: Lambda는 배치+스트리밍 두 경로를 유지하여 복잡하지만 안정적. Kappa는 스트리밍 단일 경로로 단순하지만 재처리 보장이 중요.

### D.3 ELT와 데이터 레이크하우스

```
전통 ETL:
  Source → Transform(외부) → Load → DW

ELT (클라우드 DW 등장 이후):
  Source → Load(원본 유지) → DW → Transform(DW 내부)
  예: Fivetran으로 Snowflake 적재 → dbt로 변환

데이터 레이크하우스 (Delta Lake, Iceberg):
  Source → Data Lake (S3, HDFS) → SQL Engine (Spark, Presto)
  → ACID 트랜잭션 + 스키마 관리 + 시간여행 쿼리
```

---

## 부록 E. 변형 기출문제 추가

### 추가 변형 문제 1

ETL에서 **Staging Area**의 역할로 옳지 않은 것은?

1. 원본 데이터를 임시 보관하여 소스 시스템 부하를 줄인다.
2. 중간 변환/정제 작업을 위한 작업 공간을 제공한다.
3. 실패 시 원본 데이터 재추출 없이 재처리할 수 있게 한다.
4. 최종 사용자가 직접 쿼리하는 분석용 데이터 저장소이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: Staging Area는 ETL 처리의 중간 작업 공간으로, 원본 추출 데이터를 임시 저장하고 변환 작업을 수행하는 곳이다. 최종 사용자가 직접 접근하는 분석용 저장소는 Data Warehouse 또는 Data Mart이다.

</details>

### 추가 변형 문제 2

다음 중 **SCD Type 2**에 대한 설명으로 옳은 것은?

1. 변경 시 기존 데이터를 덮어씌워 이력을 남기지 않는다.
2. 새 컬럼을 추가하여 변경 이전/이후 값을 같은 행에 보관한다.
3. 변경 시 기존 행을 만료 처리하고 새 행을 삽입하여 이력을 보존한다.
4. 변경 빈도가 매우 높은 속성에 가장 적합한 방식이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**:
- **SCD Type 1**: 기존 데이터 덮어쓰기 (이력 없음)
- **SCD Type 2**: 새 행 삽입 + 기존 행 만료 → **이력 완전 보존** (start_date, end_date, is_current 컬럼 사용)
- **SCD Type 3**: 새 컬럼 추가 (이전값/현재값 2개만 유지)
- Type 2는 이력 보존이 중요한 경우에 사용하며, 변경이 잦으면 테이블이 커질 수 있다.

</details>

### 추가 변형 문제 3

다음 중 **CDC(Change Data Capture)** 에 대한 설명으로 옳은 것은?

1. 전체 테이블을 매번 읽어 이전 스냅샷과 비교하여 변경을 감지한다.
2. 데이터베이스의 트랜잭션 로그를 읽어 변경 이벤트를 추출한다.
3. 타임스탬프 컬럼을 기준으로 변경된 행만 추출한다.
4. 애플리케이션 코드에서 직접 변경 사항을 ETL 시스템에 푸시한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: CDC는 DB의 트랜잭션 로그(MySQL binlog, PostgreSQL WAL, Oracle redo log)를 읽어 INSERT/UPDATE/DELETE 이벤트를 실시간으로 추출한다. Debezium이 대표적인 CDC 도구이다. 스냅샷 비교는 Snapshot Comparison, 타임스탬프 기반은 Incremental Extraction이다.

</details>

---

## 부록 F. ETL 핵심 요약 및 암기 체크리스트

### F.1 ETL 3단계 핵심 정리

| 단계 | 영문 | 핵심 키워드 | 주요 기술 |
|------|------|------------|-----------|
| 추출 | Extraction | Full/Incremental/CDC/Streaming | SQL, API, Kafka, binlog |
| 변환 | Transformation | 정제/변환/표준화/집계/병합 | pandas, Spark, dbt |
| 적재 | Loading | Truncate-Load/Append/Upsert/SCD | SQL, Spark, DW 커넥터 |

### F.2 SCD 3가지 비교

| Type | 방식 | 이력 보존 | 컬럼 추가 | 용도 |
|------|------|-----------|-----------|------|
| Type 1 | 덮어쓰기 | 없음 | 불필요 | 오류 수정, 이력 불필요 시 |
| Type 2 | 신규 행 삽입 | 완전 보존 | start/end/is_current | 이력 추적 필수 시 |
| Type 3 | 컬럼 추가 | 이전값 1개 | prev_xxx 컬럼 | 최근 변경만 필요 시 |

### F.3 시험 빈출 암기 체크리스트

- [ ] ETL 순서: Extract → Transform → Load
- [ ] ELT vs ETL: ELT는 먼저 적재 후 DW 내부에서 변환
- [ ] Staging Area: 중간 임시 저장소, 소스 부하 감소 + 재처리 용이
- [ ] Full Extraction vs Incremental: 전체 vs 변경분만 추출
- [ ] CDC: 트랜잭션 로그 기반, 실시간, Debezium 대표 도구
- [ ] SCD Type 2: 신규 행 삽입, start_date/end_date/is_current
- [ ] Truncate-Load: 전체 삭제 후 재적재, 단순하지만 Down-time 발생
- [ ] Upsert: PK 기준 존재하면 UPDATE, 없으면 INSERT
- [ ] Append: 기존 데이터 유지, 새 행만 추가 (로그성 데이터)
- [ ] ETL 도구: NiFi(오픈소스), Talend(오픈소스), Informatica(상용), AWS Glue(클라우드)

---

> ETL의 핵심은 **"데이터 품질은 Transform 단계에서 결정된다"** 는 점이다. 추출한 원본이 얼마나 더럽더라도 변환 단계에서 정제·표준화·검증을 철저히 수행해야 DW에 신뢰할 수 있는 데이터가 쌓인다.

---

## 부록 G. ETL 실무 설계 패턴

### G.1 멱등성 ETL 파이프라인 설계

ETL 파이프라인은 장애 발생 시 재실행해도 동일한 결과를 보장해야 한다.

```python
from datetime import date, timedelta
import hashlib

class IdempotentETL:
    """멱등성 ETL: 동일 파라미터로 재실행해도 결과 동일"""
    
    def __init__(self, target_conn):
        self.target = target_conn
    
    def upsert_batch(self, table: str, rows: list, key_col: str):
        """키 컬럼 기준 Upsert — 멱등성 보장"""
        if not rows:
            return
        
        cols = list(rows[0].keys())
        placeholders = ', '.join(['%s'] * len(cols))
        update_parts = ', '.join([
            f"{c} = VALUES({c})" for c in cols if c != key_col
        ])
        
        sql = f"""
            INSERT INTO {table} ({', '.join(cols)})
            VALUES ({placeholders})
            ON DUPLICATE KEY UPDATE {update_parts}
        """
        
        with self.target.cursor() as cur:
            cur.executemany(sql, [tuple(r.values()) for r in rows])
        self.target.commit()
    
    def partition_load(self, table: str, partition_date: date, rows: list):
        """파티션 단위 Truncate-Load — 멱등성 보장"""
        with self.target.cursor() as cur:
            # 해당 파티션 데이터만 삭제
            cur.execute(
                f"DELETE FROM {table} WHERE DATE(etl_date) = %s",
                (partition_date,)
            )
            if rows:
                cols = list(rows[0].keys())
                placeholders = ', '.join(['%s'] * len(cols))
                cur.executemany(
                    f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders})",
                    [tuple(r.values()) for r in rows]
                )
        self.target.commit()
```

### G.2 ETL 오류 처리 및 재처리 전략

```python
import logging
from enum import Enum
from dataclasses import dataclass

class ETLStatus(Enum):
    PENDING   = 'PENDING'
    RUNNING   = 'RUNNING'
    SUCCESS   = 'SUCCESS'
    FAILED    = 'FAILED'
    SKIPPED   = 'SKIPPED'

@dataclass
class ETLJob:
    job_id:     str
    job_name:   str
    target_date: str
    status:     ETLStatus = ETLStatus.PENDING
    error_msg:  str = None
    retry_count: int = 0
    MAX_RETRY:  int = 3

def run_with_retry(job: ETLJob, etl_func):
    """ETL 실행 + 재시도 로직"""
    while job.retry_count <= job.MAX_RETRY:
        try:
            logging.info(f"[{job.job_name}] 실행 시작 (시도 {job.retry_count + 1})")
            job.status = ETLStatus.RUNNING
            
            etl_func(job.target_date)
            
            job.status = ETLStatus.SUCCESS
            logging.info(f"[{job.job_name}] 성공")
            return True
            
        except Exception as e:
            job.retry_count += 1
            job.error_msg = str(e)
            logging.error(f"[{job.job_name}] 오류: {e} (재시도 {job.retry_count}/{job.MAX_RETRY})")
            
            if job.retry_count > job.MAX_RETRY:
                job.status = ETLStatus.FAILED
                # 슬랙/이메일 알림 발송
                send_alert(job)
                return False
```

### G.3 데이터 품질 검증 프레임워크

ETL 완료 후 DW에 적재된 데이터의 품질을 검증하는 패턴이다.

```python
class DataQualityChecker:
    """ETL 후 데이터 품질 검증"""
    
    def __init__(self, conn):
        self.conn = conn
        self.results = []
    
    def check_row_count(self, table: str, expected_min: int):
        """최소 행 수 검증"""
        with self.conn.cursor() as cur:
            cur.execute(f"SELECT COUNT(*) FROM {table}")
            actual = cur.fetchone()[0]
        passed = actual >= expected_min
        self.results.append({
            'check': f'{table} 행 수',
            'expected': f'>= {expected_min:,}',
            'actual': f'{actual:,}',
            'passed': passed
        })
        return passed
    
    def check_null_rate(self, table: str, column: str, max_null_pct: float = 0.01):
        """NULL 비율 검증 (기본: 1% 이하)"""
        with self.conn.cursor() as cur:
            cur.execute(f"""
                SELECT COUNT(*) total,
                       SUM(CASE WHEN {column} IS NULL THEN 1 ELSE 0 END) nulls
                FROM {table}
            """)
            total, nulls = cur.fetchone()
        null_pct = (nulls / total) if total > 0 else 0
        passed = null_pct <= max_null_pct
        self.results.append({
            'check': f'{table}.{column} NULL 비율',
            'expected': f'<= {max_null_pct*100:.1f}%',
            'actual': f'{null_pct*100:.2f}%',
            'passed': passed
        })
        return passed
    
    def check_referential_integrity(self, child_table: str, parent_table: str,
                                     fk_col: str, pk_col: str):
        """참조 무결성 검증"""
        with self.conn.cursor() as cur:
            cur.execute(f"""
                SELECT COUNT(*) FROM {child_table} c
                LEFT JOIN {parent_table} p ON c.{fk_col} = p.{pk_col}
                WHERE p.{pk_col} IS NULL
            """)
            orphan_count = cur.fetchone()[0]
        passed = orphan_count == 0
        self.results.append({
            'check': f'{child_table}.{fk_col} → {parent_table}.{pk_col}',
            'expected': '0 고아 레코드',
            'actual': f'{orphan_count} 고아 레코드',
            'passed': passed
        })
        return passed
    
    def report(self):
        """검증 결과 출력"""
        print(f"\n{'='*60}")
        print(f"{'항목':<35} {'기댓값':<15} {'실제값':<15} 결과")
        print(f"{'='*60}")
        for r in self.results:
            status = '✓ PASS' if r['passed'] else '✗ FAIL'
            print(f"{r['check']:<35} {r['expected']:<15} {r['actual']:<15} {status}")
        
        failed = sum(1 for r in self.results if not r['passed'])
        print(f"\n총 {len(self.results)}건 검증, {failed}건 실패")
        return failed == 0
```

---

## 부록 H. 클라우드 데이터 파이프라인 아키텍처

### H.1 현대적 클라우드 ETL 스택 비교

```
전통적 ETL 스택:
  Oracle → Informatica → Oracle DW
  (온프레미스, 고비용, 스케일 어려움)

현대 클라우드 ELT 스택:
  다양한 소스 → Fivetran/Airbyte (E+L) → Snowflake/BigQuery (T with dbt)
  (SaaS, 탄력적, 유지보수 최소)

하이브리드 스택 (빅데이터):
  소스 → Kafka (스트리밍 버퍼) → Spark/Flink (처리) → S3 (데이터 레이크) → Athena/Presto (쿼리)
```

### H.2 dbt(data build tool)를 활용한 ELT 변환

```sql
-- models/staging/stg_orders.sql
-- Staging: 원본 데이터 정제 + 타입 변환

SELECT
    order_id,
    member_id,
    CAST(total_price AS DECIMAL(15,2)) AS total_price,
    CASE status
        WHEN 'P' THEN 'PENDING'
        WHEN 'D' THEN 'DELIVERED'
        ELSE status
    END AS status,
    CAST(created_at AS TIMESTAMP) AS created_at
FROM {{ source('raw', 'orders') }}
WHERE order_id IS NOT NULL

-- models/marts/fct_daily_sales.sql
-- Mart: 분석용 집계

SELECT
    DATE(o.created_at)          AS sale_date,
    p.category_name,
    COUNT(DISTINCT o.order_id)  AS order_count,
    SUM(oi.quantity)            AS total_qty,
    SUM(oi.unit_price * oi.quantity) AS total_revenue
FROM {{ ref('stg_orders') }} o
JOIN {{ ref('stg_order_items') }} oi ON o.order_id = oi.order_id
JOIN {{ ref('stg_products') }} p ON oi.product_id = p.product_id
WHERE o.status = 'DELIVERED'
GROUP BY 1, 2
```

### H.3 스트리밍 ETL — Apache Flink 예시

```java
// Flink DataStream API: 주문 이벤트 실시간 집계
StreamExecutionEnvironment env = StreamExecutionEnvironment.getExecutionEnvironment();

// Kafka 소스
FlinkKafkaConsumer<OrderEvent> source = new FlinkKafkaConsumer<>(
    "orders",
    new OrderEventDeserializationSchema(),
    kafkaProps
);

DataStream<OrderEvent> orderStream = env.addSource(source);

// 1분 윈도우 집계
DataStream<SalesSummary> summary = orderStream
    .filter(e -> "PAID".equals(e.getStatus()))
    .keyBy(OrderEvent::getCategoryId)
    .window(TumblingProcessingTimeWindows.of(Time.minutes(1)))
    .aggregate(new SalesAggregator());

// Sink: Elasticsearch에 저장
summary.addSink(new ElasticsearchSink<>(esSinkBuilder));

env.execute("Realtime Sales Aggregation");
```

---

## 부록 I. 최종 연습문제 및 정리

### 추가 연습 문제 (단답형)

ETL 파이프라인에서 소스 시스템의 부하를 줄이고 재처리를 용이하게 하기 위해 사용하는 중간 임시 저장 영역을 무엇이라 하는가?

<details>
<summary>정답</summary>

**스테이징 영역(Staging Area)**

스테이징 영역은 원본 데이터를 소스 시스템에서 한 번만 추출하여 임시 보관하는 공간이다. 이를 통해 소스 시스템 반복 접근을 차단하고, 변환 실패 시 재추출 없이 스테이징 데이터로 재처리할 수 있다.

</details>

### ETL 개념 연결 맵

```
ETL (Extract-Transform-Load)
├── Extract (추출)
│   ├── Full Extraction ──────── 전체 데이터
│   ├── Incremental ──────────── 타임스탬프 기반 변경분
│   ├── CDC ──────────────────── 트랜잭션 로그 기반 (Debezium)
│   └── Streaming ─────────────── Kafka/Kinesis 실시간
│
├── Transform (변환)
│   ├── Cleansing ─────────────── NULL/형식 오류 처리
│   ├── Conversion ─────────────── 타입/포맷 변환
│   ├── Standardization ─────────── 코드 표준화 (M→남성)
│   ├── Aggregation ─────────────── SUM, COUNT, AVG
│   └── Merging ──────────────────── 여러 소스 병합
│
├── Load (적재)
│   ├── Truncate-Load ─────────── 전체 삭제 후 재적재
│   ├── Append ───────────────── 기존 유지 + 신규 추가
│   ├── Upsert ───────────────── 존재하면 UPDATE, 없으면 INSERT
│   └── SCD Type 1/2/3 ──────── 차원 이력 관리
│
└── Staging Area ───────────────── E와 T 사이 임시 저장소
```

### 도구 생태계 요약

| 카테고리 | 도구 | 특징 |
|----------|------|------|
| 오픈소스 ETL | Apache NiFi | 시각적 플로우, 실시간 |
| 오픈소스 ETL | Talend Open Studio | Java 기반, 풍부한 커넥터 |
| 상용 ETL | Informatica | 엔터프라이즈, 데이터 거버넌스 |
| 클라우드 ETL | AWS Glue | Spark 기반, S3/Redshift 통합 |
| SaaS EL | Fivetran | 완전 관리형, 자동 스키마 드리프트 대응 |
| SaaS EL | Airbyte | 오픈소스+SaaS, 300+ 커넥터 |
| Transform | dbt | SQL 기반 DW 내부 변환 |
| 스트리밍 | Apache Kafka | 메시지 버퍼, 높은 처리량 |
| 스트리밍 처리 | Apache Flink | 상태 기반 스트리밍 처리 |
| CDC | Debezium | DB 로그 기반 변경 이벤트 캡처 |

---

## 부록 J. ETL vs ELT 심층 비교 및 선택 기준

### J.1 ETL vs ELT 상세 비교

| 구분 | ETL | ELT |
|------|-----|-----|
| 변환 위치 | 적재 전 (외부 Transform 엔진) | 적재 후 (DW 내부 SQL) |
| 변환 도구 | Informatica, Talend, NiFi | dbt, Spark SQL, Snowflake SQL |
| 소스 데이터 보존 | 변환 후 원본 소실 가능 | 원본 전체 DW에 보존 |
| 유연성 | 낮음 (재변환 시 재추출 필요) | 높음 (원본에서 재변환 가능) |
| 컴퓨팅 | 외부 서버 필요 | DW 컴퓨팅 활용 |
| 적합 환경 | 온프레미스, 레거시 | 클라우드 DW (Snowflake, BigQuery, Redshift) |
| 보안 | DW 외부에서 처리 — 민감 데이터 주의 | DW 내부 처리 — 보안 경계 단순 |

### J.2 선택 기준

```
온프레미스 환경이거나 레거시 DW → ETL 선택
클라우드 DW (Snowflake/BigQuery/Redshift) → ELT 선택
실시간 처리 필요 → Streaming ETL (Kafka + Flink)
빠른 구축, 커넥터 다양성 → Fivetran/Airbyte (SaaS EL)
비용 절감, 내부 통제 → Airbyte 셀프호스트 + dbt
```

### J.3 최종 암기 포인트

**ETL 3단계 연상법**: "**추변적**" = **추**출(Extract) → **변**환(Transform) → **적**재(Load)

**SCD 타입 연상법**:
- Type 1 = **"덮어쓰기"** (1번 쓴다)
- Type 2 = **"2행"** (기존+신규 2개 행)  
- Type 3 = **"3컬럼"** (이전값/현재값 컬럼 추가)

**CDC 핵심**: 트랜잭션 **로그** 기반 → **실시간** → Debezium → Kafka

**Staging Area 역할**: ① 소스 부하 감소 ② 재처리 용이 ③ 변환 전 원본 임시 보관 ④ 오류 격리

**Upsert 문법 비교**:
- MySQL: `INSERT ... ON DUPLICATE KEY UPDATE`
- PostgreSQL: `INSERT ... ON CONFLICT DO UPDATE`
- SQL Server: `MERGE INTO ... USING ... ON ...`

**적재 전략 선택**:
- 전체 대체 필요 → Truncate-Load
- 누적 이력 필요 → Append
- 최신 상태 동기화 → Upsert
- 역사 추적 필요 → SCD Type 2
