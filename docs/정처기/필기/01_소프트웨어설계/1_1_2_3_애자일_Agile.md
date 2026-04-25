---
title: "애자일(Agile)"
subject: 정처기
track: 필기
과목: "소프트웨어설계"
과목번호: 1
대영역: "요구사항 확인"
대영역번호: 1
중영역: "요구사항 확인"
중영역번호: 2
세부명: "요구사항 확인"
세세명: "애자일(Agile)"
세부번호: 2
세세번호: 3
slug: "1_1_2_3_애자일_Agile"
related_jeongcheosangi: []
prev: "1_1_2_2_UML"
next: "1_1_3_1_모델링_기법"
tags: ["정처기", "필기", "소프트웨어설계", "애자일", "스크럼", "XP", "칸반"]
status: generated
generated_by: claude-sonnet-4-6
generated_at: "2026-04-25"
---

## 1. 학습 목표

- **애자일(Agile)** 의 정의와 전통적 폭포수 모델과의 근본적 차이를 설명할 수 있다.
- 애자일 선언(Agile Manifesto)의 4가지 가치와 12가지 원칙을 암기하고 시험 보기형으로 식별할 수 있다.
- **스크럼(Scrum)**, **XP(eXtreme Programming)**, **칸반(Kanban)**, **FDD** 등 주요 애자일 방법론의 특징을 비교·구분할 수 있다.
- 스크럼의 역할(Product Owner, Scrum Master, 개발팀), 이벤트(Sprint, Daily Scrum 등), 산출물(Product Backlog, Sprint Backlog, Increment)을 열거할 수 있다.
- 애자일 출제 패턴(선언 가치 순서 함정, 스크럼 역할 혼동, XP 프랙티스 오인)을 식별할 수 있다.

---

## 2. 개념 이해

### 2.1 애자일이란?

**애자일(Agile)** 은 소프트웨어 개발에서 변화하는 요구사항에 유연하게 대응하기 위해 짧은 반복 주기(Iteration)로 작동하는 **경량(Lightweight) 소프트웨어 개발 방법론의 집합**이다. 2001년 17인의 소프트웨어 전문가들이 작성한 **애자일 선언(Agile Manifesto)** 을 기반으로 한다.

> "우리는 소프트웨어를 개발하고, 또 다른 사람의 개발을 도우면서 소프트웨어 개발의 더 나은 방법들을 찾아가고 있다."
> — Agile Manifesto (2001), 변형 요약

#### 기존 방법론과의 비교

| 구분 | 전통적 개발(폭포수) | 애자일 |
|------|------------------|--------|
| 계획 | 선행 상세 계획 | 적응형·반복 계획 |
| 요구사항 | 초기 고정 | 변화 수용 |
| 배포 | 완성 후 1회 배포 | 반복적 소규모 배포 |
| 팀 구조 | 전문 역할 분리 | 교차기능(Cross-functional) 팀 |
| 문서화 | 포괄적 문서 | 최소 필수 문서 |
| 고객 참여 | 요구 수집 후 검수 | 지속적 협업 |

### 2.2 애자일 선언(Agile Manifesto)의 4가지 가치

> **시험 필수 암기**: 왼쪽 항목이 오른쪽 항목보다 더 가치 있음 (오른쪽을 완전히 부정하는 것이 아님)

1. **개인과 상호작용** > 프로세스와 도구
2. **작동하는 소프트웨어** > 포괄적인 문서
3. **고객과의 협력** > 계약 협상
4. **변화에 대응** > 계획을 따르기

#### 12가지 애자일 원칙 (핵심 7개)

| 번호 | 원칙 요약 |
|------|----------|
| 1 | 가치있는 소프트웨어를 조기·지속적으로 인도하여 고객 만족 |
| 2 | 개발 후반부라도 요구사항 변경을 환영 |
| 3 | 수주(몇 주~몇 개월)마다 작동하는 소프트웨어 인도 |
| 4 | 비즈니스 팀과 개발팀이 매일 함께 협력 |
| 5 | 동기부여된 개인 중심으로 팀 구성, 신뢰 기반 환경 제공 |
| 6 | 정보 전달의 가장 효율적 방법은 대면 대화 |
| 7 | 작동하는 소프트웨어가 진척도의 주요 척도 |

### 2.3 애자일 방법론의 분류

주요 애자일 방법론은 다음과 같이 분류된다.

```mermaid
mindmap
  root((애자일 방법론))
    반복개발형
      스크럼(Scrum)
      DSDM
      Crystal
    엔지니어링 중심
      XP(eXtreme Programming)
      TDD
    흐름 기반
      칸반(Kanban)
      린(Lean)
    기능 중심
      FDD(Feature Driven Development)
      ATDD
    대규모
      SAFe
      LeSS
```

---

## 3. 심화

### 3.1 스크럼(Scrum)

스크럼은 가장 널리 사용되는 애자일 프레임워크로, 투명성(Transparency), 검사(Inspection), 적응(Adaptation)의 3가지 기둥 위에 서 있다.

#### 스크럼의 구성 요소

```mermaid
flowchart LR
    PB["Product Backlog\n(제품 요구사항 목록)"] --> SP["Sprint Planning\n(1-4주 단위)"]
    SP --> SB["Sprint Backlog\n(스프린트 작업 목록)"]
    SB --> DS["Daily Scrum\n(15분, 매일)"]
    DS --> INC["Increment\n(작동하는 소프트웨어)"]
    INC --> SR["Sprint Review\n+ Retrospective"]
    SR --> PB
    style PB fill:#e8f4fd,stroke:#2196F3
    style INC fill:#e8f5e9,stroke:#4CAF50
```

#### 스크럼의 3가지 역할(Roles)

| 역할 | 책임 | 주요 활동 |
|------|------|----------|
| **Product Owner(PO)** | 제품 가치 극대화, Product Backlog 관리 | Backlog Refinement, 우선순위 결정 |
| **Scrum Master(SM)** | 스크럼 프로세스 보호·코칭, 방해 요소 제거 | 이벤트 퍼실리테이션, 팀 보호 |
| **개발팀(Dev Team)** | 작동하는 Increment 전달 | 자기 조직화, 교차기능 |

#### 스크럼의 5가지 이벤트(Events)

| 이벤트 | 목적 | 시간 박스 |
|--------|------|----------|
| **Sprint** | 1-4주 개발 주기 | 1-4주 |
| **Sprint Planning** | 스프린트 목표·작업 계획 수립 | 최대 8시간(4주 기준) |
| **Daily Scrum** | 24시간 계획 점검 및 장애 확인 | 15분 |
| **Sprint Review** | Increment 검토, 이해관계자 피드백 | 최대 4시간(4주 기준) |
| **Sprint Retrospective** | 프로세스 개선 방법 도출 | 최대 3시간(4주 기준) |

#### 스크럼의 3가지 산출물(Artifacts)

| 산출물 | 설명 | 관리 주체 |
|--------|------|----------|
| **Product Backlog** | 제품에 필요한 모든 기능·개선의 우선순위 목록 | Product Owner |
| **Sprint Backlog** | 스프린트 목표 달성을 위한 작업 목록 | 개발팀 |
| **Increment** | Done 정의를 충족한 작동하는 소프트웨어 | 개발팀 |

### 3.2 XP(eXtreme Programming)

XP는 기술 프랙티스(Practice)를 극한으로 적용하는 것을 특징으로 하는 애자일 방법론이다.

#### XP의 5가지 가치

1. **의사소통(Communication)**: 팀원 간 지속적 대화
2. **단순성(Simplicity)**: 현재 필요한 것만 구현
3. **피드백(Feedback)**: 빠른 피드백 루프
4. **용기(Courage)**: 리팩토링, 변경 수용
5. **존중(Respect)**: 팀원 상호 존중

#### XP의 12가지 프랙티스(Practices)

| 카테고리 | 프랙티스 | 설명 |
|----------|----------|------|
| 팀 전체 | 온사이트 고객(On-site Customer) | 고객이 개발팀과 함께 상주 |
| 계획 | 계획 게임(Planning Game) | 이야기(Story) 기반 반복 계획 |
| 설계 | 시스템 메타포(System Metaphor) | 공통 메타포로 아키텍처 공유 |
| | 단순 설계(Simple Design) | YAGNI(You Aren't Gonna Need It) |
| | 리팩토링(Refactoring) | 코드 구조 지속 개선 |
| 코딩 | 코딩 표준(Coding Standards) | 공통 코딩 규칙 준수 |
| | 집단 소유권(Collective Ownership) | 누구나 코드 수정 가능 |
| | 지속적 통합(Continuous Integration) | 하루 여러 번 통합·빌드 |
| | 짝 프로그래밍(Pair Programming) | 두 명이 한 PC에서 개발 |
| 테스트 | 테스트 주도 개발(TDD) | 테스트 먼저 작성 후 코드 구현 |
| 팀 | 주 40시간 근무(40-Hour Week) | 지속 가능한 속도 유지 |
| | 소규모 릴리즈(Small Releases) | 빈번하고 소규모 배포 |

### 3.3 칸반(Kanban)

칸반은 도요타 생산 방식(Toyota Production System)에서 유래한 흐름 기반 방법론이다.

#### 칸반의 핵심 원칙

1. **흐름 시각화**: 칸반 보드(To Do → In Progress → Done)로 작업 흐름 가시화
2. **WIP 제한(Work In Progress Limit)**: 동시 진행 작업 수 제한으로 흐름 최적화
3. **흐름 관리**: 사이클 타임(Cycle Time), 처리량(Throughput) 측정
4. **명시적 프로세스 정책**: 각 단계 전환 기준 명확화
5. **피드백 루프**: 정기 검토 회의

#### 스크럼 vs 칸반 비교

| 구분 | 스크럼 | 칸반 |
|------|--------|------|
| 반복 주기 | 고정 Sprint(1-4주) | 연속적 흐름(없음) |
| 역할 | PO, SM, 개발팀 명시 | 명시적 역할 없음 |
| WIP 제한 | Sprint Backlog 내 | 각 열(Column)별 명시 |
| 변경 | Sprint 중 변경 불가 | 언제든지 변경 가능 |
| 주요 지표 | Velocity | Cycle Time, Lead Time |

### 3.4 FDD(Feature Driven Development)

FDD는 기능(Feature) 중심의 반복 개발 방법론이다.

#### FDD의 5단계 프로세스

1. **전체 모델 개발(Develop Overall Model)**: 객체 모델 수준의 전체 설계
2. **기능 목록 작성(Build Feature List)**: `<동사> <결과> <객체>` 형식의 기능 목록
3. **기능별 계획(Plan by Feature)**: 기능별 개발 우선순위·일정
4. **기능별 설계(Design by Feature)**: 2주 내 기능 단위 상세 설계
5. **기능별 구현(Build by Feature)**: 단위 테스트·코드 검사·통합

### 3.5 DSDM(Dynamic Systems Development Method)

DSDM은 타임박스(Timebox)와 MoSCoW 우선순위 기법을 핵심으로 하는 방법론이다.

#### MoSCoW 우선순위 기법

| 레벨 | 의미 | 처리 방식 |
|------|------|----------|
| **Must Have** | 반드시 포함(필수) | 최우선 구현 |
| **Should Have** | 중요하지만 필수는 아님 | 가능하면 구현 |
| **Could Have** | 있으면 좋음 | 여유 시 구현 |
| **Won't Have** | 이번 릴리즈에 포함 안 함 | 다음 릴리즈로 연기 |

### 3.6 Crystal 방법론

Crystal은 Alistair Cockburn이 개발한 애자일 방법론 계열로, 팀 규모와 프로젝트 중요도에 따라 다른 변형을 사용하는 것이 특징이다.

#### Crystal 색상 분류

| 명칭 | 팀 규모 | 특징 |
|------|--------|------|
| **Crystal Clear** | 1-6명 | 가장 경량, 최소 프로세스 |
| **Crystal Yellow** | 7-20명 | 일부 문서화 추가 |
| **Crystal Orange** | 21-40명 | 더 많은 조율 필요 |
| **Crystal Red** | 40-80명 | 공식 프로세스 추가 |

Crystal의 7가지 특성:
1. **빈번한 배포(Frequent Delivery)**: 2개월 이내 배포
2. **반성적 개선(Reflective Improvement)**: 정기적 회고
3. **직접 소통(Osmotic Communication)**: 팀원 간 자연스러운 정보 공유
4. **개인 안전(Personal Safety)**: 비판 없는 발언 자유
5. **집중(Focus)**: 방해 최소화
6. **접근 가능한 전문가(Easy Access to Expert Users)**: 고객 접근성
7. **기술 환경(Technical Environment)**: 자동화 테스트, 형상 관리

### 3.7 린 소프트웨어 개발(Lean Software Development)

린은 도요타의 린 제조(Lean Manufacturing) 철학을 소프트웨어에 적용한 것으로, Mary and Tom Poppendieck이 체계화하였다.

#### 7가지 린 원칙

| 원칙 | 내용 | SW 적용 |
|------|------|--------|
| **낭비 제거(Eliminate Waste)** | 가치 없는 활동 제거 | 불필요한 코드·기능·문서 제거 |
| **품질 내재화(Build Quality In)** | 품질을 프로세스에 내장 | TDD, CI, 코드 리뷰 |
| **지식 창조(Create Knowledge)** | 실험·반복으로 학습 | 프로토타이핑, 회고 |
| **결정 연기(Defer Commitment)** | 최후 가능 순간까지 결정 | 점진적 설계·아키텍처 |
| **빠른 인도(Deliver Fast)** | 가치를 빠르게 전달 | 소규모 릴리즈, 자동화 |
| **사람 존중(Respect People)** | 팀원 역량 활용 | 자기 조직화, 권한 위임 |
| **전체 최적화(Optimize the Whole)** | 부분 아닌 전체 최적화 | 가치 흐름(Value Stream) |

#### 린의 7가지 낭비(Muda)

| 제조업 낭비 | SW 개발 대응 |
|-----------|-------------|
| 과잉 생산 | 미사용 기능, 과잉 엔지니어링 |
| 재고(Inventory) | 미완성 작업(WIP), 대기 중인 요구사항 |
| 운반(Transportation) | 과도한 인수인계, 문서 전달 지연 |
| 대기(Waiting) | 승인 대기, 통합 대기 |
| 동작(Motion) | 불필요한 회의, 중복 작업 |
| 결함(Defects) | 버그, 재작업 |
| 과잉 처리(Over-processing) | 과도한 문서화, 불필요한 테스트 |

### 3.8 애자일 생명주기(Agile Lifecycle) vs 전통적 생명주기

```mermaid
flowchart TD
    subgraph Traditional["전통적 생명주기 (폭포수)"]
        T1[요구사항 분석] --> T2[설계]
        T2 --> T3[구현]
        T3 --> T4[테스트]
        T4 --> T5[배포]
        T5 --> T6[유지보수]
    end
    subgraph Agile["애자일 생명주기"]
        direction LR
        S1[Sprint 1\n분석+설계+구현+테스트] --> S2[Sprint 2\n분석+설계+구현+테스트]
        S2 --> S3[Sprint 3\n분석+설계+구현+테스트]
        S3 --> SN[Sprint N\n...릴리즈]
    end
    style Traditional fill:#fff3e0,stroke:#ff9800
    style Agile fill:#e8f5e9,stroke:#4CAF50
```

#### 접근 방법 비교

| 특성 | 폭포수 | 나선형 | 애자일 |
|------|--------|--------|--------|
| 요구사항 확정 시점 | 초기 완전 확정 | 단계별 점증 | 지속적 변화 수용 |
| 위험 관리 | 약함 | 강함(위험 분석 반복) | 빠른 피드백으로 위험 완화 |
| 고객 참여 | 초기·검수 시점 | 각 사이클 검토 시 | 지속적 |
| 주요 산출물 | 단계별 문서 | 각 루프별 프로토타입 | 작동하는 소프트웨어 |
| 적합 프로젝트 | 요구사항 안정, 대규모 | 위험 높은 복잡한 프로젝트 | 요구사항 변화 잦은 프로젝트 |

---

## 4. 실무 적용

### 4.1 애자일 도입 시 실제 적용 패턴

#### 스크럼 실제 적용 예시

**사용자 스토리(User Story) 형식:**

```
As a <역할>, I want to <기능>, so that <가치/목적>.
예시: As a 고객, I want to 장바구니에 상품을 추가, so that 나중에 구매할 수 있다.
```

**Backlog Refinement 예시:**

```
Story: 주문 내역 조회 기능
  - Acceptance Criteria:
    1. 최근 30일 주문 목록 표시
    2. 주문 상태별 필터링 가능
    3. 페이지당 20건 표시
  - Story Points: 5
  - Priority: Must Have
```

#### 스프린트 번다운 차트(Burndown Chart)

```mermaid
xychart-beta
  title "Sprint Burndown"
  x-axis ["Day1", "Day2", "Day3", "Day4", "Day5", "Day6", "Day7", "Day8", "Day9", "Day10"]
  y-axis "남은 작업(SP)" 0 --> 50
  line [50, 45, 40, 33, 28, 20, 15, 10, 5, 0]
```

### 4.2 정처기 맥락에서의 애자일

정처기 필기 시험에서 애자일은 다음 맥락으로 출제된다.

1. **소프트웨어 생명주기 모델** 중 하나로 폭포수·나선형과 비교
2. **요구사항 확인** 맥락에서 변경관리 방식
3. **품질 관리** 맥락에서 지속적 통합(CI) 연결
4. **프로젝트 관리** 맥락에서 WBS 대신 Backlog 활용

### 4.3 도구 비교

| 도구 | 용도 | 특징 |
|------|------|------|
| **Jira** | 이슈 추적, Backlog 관리, Sprint 관리 | 스크럼/칸반 보드, Epic-Story-Task 계층 |
| **Trello** | 칸반 보드, 경량 업무 관리 | 시각적 카드 시스템, 소팀 적합 |
| **Azure DevOps** | MS 생태계 통합 애자일 | 보드, 파이프라인, 저장소 통합 |
| **GitLab** | 개발·CI/CD 통합 | Milestone, Issue Board |
| **Notion** | 팀 지식·스프린트 통합 | 유연한 데이터베이스 |

### 4.4 정보처리기사 시험 관련 규모 산정과 애자일

애자일 환경에서도 비용 산정이 필요하다. 주로 사용되는 방법:

- **스토리 포인트(Story Points)**: 상대적 복잡도·노력 단위 (피보나치: 1,2,3,5,8,13,...)
- **플래닝 포커(Planning Poker)**: 팀원 합의 기반 추정
- **벨로시티(Velocity)**: 팀이 스프린트당 완료하는 스토리 포인트 평균

```python
# 릴리즈 예상 스프린트 수 계산 (개념 코드)
def estimate_sprints(total_story_points, velocity):
    """
    total_story_points: Product Backlog의 총 스토리 포인트
    velocity: 스프린트당 평균 완료 스토리 포인트
    """
    import math
    return math.ceil(total_story_points / velocity)

# 예시
total_sp = 200      # Product Backlog 총 200 SP
team_velocity = 40  # 팀 평균 velocity: 40 SP/Sprint

sprints_needed = estimate_sprints(total_sp, team_velocity)
print(f"예상 스프린트 수: {sprints_needed}회")  # 5회
print(f"예상 기간(2주 스프린트): {sprints_needed * 2}주")  # 10주
```

### 4.5 애자일 확장 프레임워크

대규모 조직에서 애자일을 적용하기 위한 프레임워크:

| 프레임워크 | 설명 | 적합 규모 |
|----------|------|----------|
| **SAFe (Scaled Agile Framework)** | Program/Portfolio 계층 추가, ART(Agile Release Train) | 수백 명 |
| **LeSS (Large-Scale Scrum)** | 스크럼 원칙을 확장, 단순성 강조 | 수십~수백 명 |
| **Nexus** | 스크럼 공식 확장, 3-9 팀 | 소-중규모 |
| **Disciplined Agile** | 상황 기반 도구 선택 | 다양 |

### 4.6 애자일 테스팅 전략

애자일 개발에서 테스팅은 개발과 동시에 이루어진다.

#### 애자일 테스팅 사분면(Agile Testing Quadrants)

Brian Marick이 제안한 애자일 테스팅 분류 프레임워크:

| 사분면 | 유형 | 목적 | 기법 |
|--------|------|------|------|
| **Q1** (기술적, 팀 지원) | 단위 테스트, 컴포넌트 테스트 | 코드 품질 검증 | TDD, API 테스트 |
| **Q2** (비즈니스, 팀 지원) | 기능 테스트, 예제 | 기능 검증 | ATDD, BDD, 스토리 테스트 |
| **Q3** (비즈니스, 제품 비평) | 탐색적 테스트, 사용성 | 사용자 관점 검증 | 탐색적 테스팅, 사용자 수용 테스트 |
| **Q4** (기술적, 제품 비평) | 성능, 부하, 보안 | 비기능 요구사항 | JMeter, OWASP ZAP |

#### TDD(Test Driven Development) — Red-Green-Refactor 사이클

```
1. Red (실패하는 테스트 작성)
   → 테스트 먼저 작성, 아직 구현 없으므로 실패

2. Green (최소 코드로 테스트 통과)
   → 테스트를 통과하는 최소한의 코드 작성

3. Refactor (코드 개선)
   → 테스트를 유지하면서 코드 품질 개선

4. 반복
   → 다음 기능의 테스트 작성
```

```python
# TDD 예시: 금액 검증 기능
import unittest

class TestPaymentValidator(unittest.TestCase):
    
    # Step 1: Red — 실패하는 테스트 먼저 작성
    def test_valid_amount_returns_true(self):
        validator = PaymentValidator()
        self.assertTrue(validator.is_valid_amount(100))
    
    def test_negative_amount_returns_false(self):
        validator = PaymentValidator()
        self.assertFalse(validator.is_valid_amount(-1))
    
    def test_zero_amount_returns_false(self):
        validator = PaymentValidator()
        self.assertFalse(validator.is_valid_amount(0))
    
    def test_over_limit_returns_false(self):
        validator = PaymentValidator()
        self.assertFalse(validator.is_valid_amount(10_000_001))  # 1천만원 초과

# Step 2: Green — 최소 구현
class PaymentValidator:
    MAX_AMOUNT = 10_000_000  # 1천만원
    
    def is_valid_amount(self, amount: int) -> bool:
        return 0 < amount <= self.MAX_AMOUNT

# Step 3: Refactor — 필요 시 코드 개선 (이미 충분히 단순)
```

### 4.7 애자일과 DevOps의 관계

```mermaid
flowchart LR
    subgraph DEV["개발 (Dev) — 애자일 영역"]
        PL[계획] --> CD[코딩]
        CD --> BL[빌드]
        BL --> TS[테스트]
    end
    subgraph OPS["운영 (Ops) — DevOps 확장"]
        RL[릴리즈] --> DP[배포]
        DP --> OP[운영]
        OP --> MN[모니터링]
    end
    TS --> RL
    MN -->|피드백| PL
    style DEV fill:#e3f2fd,stroke:#2196F3
    style OPS fill:#e8f5e9,stroke:#4CAF50
```

| 개념 | 애자일 | DevOps |
|------|--------|--------|
| 초점 | 개발 프로세스 개선 | 개발-운영 통합 |
| 주요 원칙 | 반복적 개발, 고객 협업 | 자동화, 지속적 모니터링 |
| 팀 경계 | 개발팀 내 | 개발+운영 통합 |
| 핵심 도구 | Jira, 스크럼 보드 | Jenkins, Docker, Kubernetes |
| 피드백 루프 | Sprint 내 | 배포 후 운영 지표 |

XP의 **지속적 통합(CI)** 프랙티스가 DevOps의 CI/CD 파이프라인으로 진화하였다.

### 4.8 스크럼 스프린트 계획의 실제 사례

**온라인 쇼핑몰 장바구니 기능 Sprint 예시:**

```
=== Sprint 3 계획 (2주) ===
Sprint Goal: 장바구니 기본 기능 완성

Product Backlog Items (PBI):
1. REQ-01: 장바구니에 상품 추가          [8 SP] → Sprint 3
2. REQ-02: 장바구니 상품 삭제            [5 SP] → Sprint 3
3. REQ-03: 장바구니 수량 변경            [3 SP] → Sprint 3
4. REQ-04: 장바구니 총액 계산            [5 SP] → Sprint 3
5. REQ-05: 장바구니 저장(로그아웃 유지)  [13 SP] → Sprint 4 (이월)

Sprint 3 총 Story Points: 21 SP
팀 Velocity: 20-25 SP/Sprint → 적절

Sprint Backlog (Task 분해):
REQ-01 상품 추가:
  ├── [T-001] 장바구니 DB 스키마 설계         2h
  ├── [T-002] 장바구니 API (POST /cart/items) 4h
  ├── [T-003] 단위 테스트 작성                2h
  └── [T-004] 프론트엔드 연동                 3h
```

---

## 5. 오개념 정복

### 오개념 0: 애자일과 소프트웨어 생명주기 모델의 관계

❌ 잘못된 이해: 애자일은 소프트웨어 생명주기 모델이 아니다.
✅ 정확한 구분: 애자일(특히 스크럼)은 소프트웨어 개발 방법론이자 생명주기 모델 중 하나이다. 정처기 시험에서는 폭포수 모델, 나선형 모델, V 모델과 함께 **반복적(Iterative) / 점증적(Incremental) 생명주기 모델**의 대표 예시로 출제된다.
🎯 출제 함정: "반복적 개발 모델에 해당하는 것은?" → 스크럼, XP (폭포수·V 모델은 순차적 모델).

### 오개념 1: 애자일 선언 가치의 "더 가치 있다"는 의미

❌ 잘못된 이해: "작동하는 소프트웨어 > 포괄적인 문서" → 문서는 필요 없다.
✅ 정확한 구분: 왼쪽이 더 가치 있지만, 오른쪽 항목(프로세스, 문서, 계약, 계획)도 여전히 가치가 있다. "그러나(While)"로 연결되는 구조.
🎯 출제 함정: "애자일은 문서화를 하지 않는다" → 오답. "최소 필수 문서는 작성한다"가 정답.

### 오개념 2: Scrum Master vs Product Owner 역할 혼동

❌ 잘못된 이해: Scrum Master가 팀 리더이자 프로젝트 관리자다.
✅ 정확한 구분: Scrum Master는 프로세스 코치이고 팀 관리 권한이 없다. Product Owner가 비즈니스 우선순위를 결정하며, 개발팀은 자기 조직화(Self-organizing)한다.
🎯 출제 함정: "Product Backlog를 관리하는 역할은?" → Product Owner (Scrum Master가 아님).

### 오개념 3: Sprint 중 요구사항 변경

❌ 잘못된 이해: 애자일이므로 Sprint 진행 중에도 새 요구사항을 자유롭게 추가할 수 있다.
✅ 정확한 구분: Sprint 중에는 Sprint Goal이 고정된다. 요구사항 변경은 Product Backlog에 추가하고 다음 Sprint Planning에서 반영한다. 예외는 Sprint 취소(Sprint Cancellation) 뿐이다.
🎯 출제 함정: "스크럼에서 진행 중인 스프린트에 요구사항을 추가할 수 있는가?" → 원칙적으로 불가(Sprint Goal 고정).

### 오개념 4: XP의 짝 프로그래밍(Pair Programming)

❌ 잘못된 이해: 짝 프로그래밍은 인력 낭비로 생산성이 절반이 된다.
✅ 정확한 구분: 짝 프로그래밍은 실시간 코드 리뷰로 결함을 조기 발견하며, 장기적으로 재작업 비용이 줄어 전체 생산성은 향상된다. 지식 공유 효과도 있다.
🎯 출제 함정: XP 프랙티스에서 "두 명이 한 컴퓨터에서 개발하는 기법은?" → 짝 프로그래밍(Pair Programming).

### 오개념 5: 칸반의 WIP 제한

❌ 잘못된 이해: WIP 제한은 팀원 수와 동일하게 설정한다.
✅ 정확한 구분: WIP 제한은 열(Column)별로 설정하며, 병목 구간을 찾아 흐름을 최적화하는 데 목적이 있다. 팀 상황에 따라 실험적으로 조정한다.
🎯 출제 함정: "칸반에서 작업 흐름을 통제하는 핵심 메커니즘은?" → WIP 제한(Work In Progress Limit).

---

## 심화 보충: 애자일 12원칙 전체 목록

정처기 시험에서 12원칙 전체가 출제될 수 있으므로 완전한 목록을 숙지한다.

| 번호 | 원칙 전문 요약 | 핵심 키워드 |
|------|-------------|-----------|
| 1 | 고객 만족 — 조기·지속적으로 가치 있는 소프트웨어 인도 | 고객 만족, 조기 인도 |
| 2 | 변경 환영 — 개발 후반부라도 요구사항 변경 환영. 고객의 경쟁 우위 지원 | 변경 환영, 경쟁 우위 |
| 3 | 빈번한 인도 — 수주에서 수개월 주기로 작동하는 소프트웨어 인도. 짧은 주기 선호 | 빈번한 인도, 짧은 주기 |
| 4 | 협력 — 비즈니스 팀과 개발자가 프로젝트 기간 동안 매일 함께 일함 | 매일 협력, 비즈니스-개발 |
| 5 | 동기부여 — 동기부여된 개인 중심 팀 구성, 신뢰하는 환경·지원 제공 | 동기부여, 신뢰 |
| 6 | 직접 대화 — 정보 전달의 가장 효율적인 방법은 직접 대화(대면) | 직접 대화, 대면 소통 |
| 7 | 작동하는 SW — 진척도의 주요 척도는 작동하는 소프트웨어 | 작동하는 소프트웨어, 진척도 |
| 8 | 지속 가능한 개발 — 스폰서·개발자·사용자 모두 일정한 속도 유지 가능 | 지속 가능, 일정한 속도 |
| 9 | 기술적 탁월성 — 지속적 기술 탁월성과 좋은 설계에 대한 주의가 민첩성을 강화 | 기술 탁월성, 좋은 설계 |
| 10 | 단순성 — 하지 않아도 되는 작업량의 최대화. 단순성 핵심 | 단순성, YAGNI |
| 11 | 자기 조직화 — 최선의 아키텍처·요구사항·설계는 자기 조직화 팀에서 나옴 | 자기 조직화, 팀 자율 |
| 12 | 정기 반성 — 정기적으로 팀 효율성 향상 방법을 반성하고 조정 | 정기 반성, 지속 개선 |

### 스크럼 세부 — Sprint Planning 2부(Two Parts)

Sprint Planning은 두 부분으로 구성된다:

**1부: 무엇(What)을 할 것인가?**
- Product Owner가 Product Backlog 항목 소개
- 팀이 Sprint에 가져올 항목 선택
- Sprint Goal 정의

**2부: 어떻게(How) 할 것인가?**
- 개발팀이 선택한 PBI를 Task로 분해
- 각 Task 추정 (시간 단위)
- Sprint Backlog 작성

### 스크럼 세부 — Done의 정의(Definition of Done, DoD)

DoD는 Increment가 "완성(Done)"되었다고 볼 수 있는 조건의 목록이다.

**일반적인 DoD 예시:**
- [ ] 단위 테스트 작성 완료 (커버리지 80% 이상)
- [ ] 코드 리뷰 승인 (최소 1명)
- [ ] 정적 분석 경고 0건
- [ ] 기능 테스트 통과
- [ ] 릴리즈 노트 업데이트
- [ ] 문서 업데이트 완료
- [ ] 개발, QA, 스테이징 환경에서 정상 동작 확인

DoD를 충족하지 않은 작업은 Increment에 포함될 수 없다.

### XP 세부 — 프랙티스 상세 설명

**① 계획 게임(Planning Game) 세부:**

```
이터레이션 계획 게임 절차:
1. 고객(Product Owner)이 스토리 카드 작성
2. 개발자가 각 스토리의 비용(Story Points) 추정
3. 고객이 비즈니스 가치 기준으로 우선순위 결정
4. 개발자 속도(Velocity) 기준으로 이터레이션 범위 결정
5. 개발자가 구현 가능 스토리 약속(Commitment)
```

**② 소규모 릴리즈(Small Releases) 효과:**

| 비교 항목 | 대규모 릴리즈 | 소규모 릴리즈 |
|----------|------------|------------|
| 피드백 시점 | 늦음 (6~12개월 후) | 빠름 (2~4주 후) |
| 위험 | 높음 (한 번에 큰 변경) | 낮음 (작은 변경 단위) |
| 롤백 용이성 | 어려움 | 쉬움 |
| 고객 가치 | 지연 | 조기 가치 인도 |

**③ 지속적 통합(CI) 세부 절차:**

```
개발자 작업 흐름:
1. Feature 브랜치에서 코드 개발
2. 로컬에서 단위 테스트 실행 (전체 통과 확인)
3. 메인 브랜치로 병합(Merge/Push)
4. CI 서버 자동 트리거:
   a. 빌드 (컴파일)
   b. 단위 테스트 자동 실행
   c. 정적 분석 실행
   d. 빌드 결과 팀 알림 (성공/실패)
5. 실패 시: 즉시 수정 (최우선)
6. 성공 시: 다음 작업 진행
```

### 칸반 세부 — 흐름 메트릭

칸반에서 성능을 측정하는 주요 지표:

| 지표 | 정의 | 계산 방법 | 활용 |
|------|------|---------|------|
| **사이클 타임(Cycle Time)** | 작업 시작 ~ 완료 시간 | 완료일 - 시작일 | 프로세스 효율성 측정 |
| **리드 타임(Lead Time)** | 요청 접수 ~ 인도 시간 | 인도일 - 요청일 | 고객 응답 시간 |
| **처리량(Throughput)** | 단위 시간당 완료 항목 수 | 주/월별 완료 티켓 수 | 팀 생산성 |
| **CFD(누적 흐름 다이어그램)** | 시간별 각 상태의 작업 수 변화 | 시각화 | 병목 식별 |

**리틀의 법칙(Little's Law):**

```
WIP = Throughput × Cycle Time
(진행 중 작업 수) = (처리량) × (사이클 타임)

예시:
- 팀이 주당 10개 완료 (Throughput = 10/주)
- WIP = 20개
- Cycle Time = 20 / 10 = 2주

WIP를 10개로 줄이면:
- Cycle Time = 10 / 10 = 1주 (절반으로 감소)
```

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| 애자일(Agile) | 변화 수용·반복 인도 기반의 경량 소프트웨어 개발 방법론 집합 |
| 애자일 선언(Agile Manifesto) | 2001년 17인 작성, 4가지 가치·12가지 원칙 |
| 4가지 가치 | 개인/상호작용, 작동하는SW, 고객협력, 변화대응 |
| 스크럼(Scrum) | 고정 Sprint 기반 반복 개발 프레임워크 |
| Product Owner | Product Backlog 관리, 비즈니스 가치 극대화 역할 |
| Scrum Master | 스크럼 프로세스 코치, 방해 요소 제거 역할 |
| Sprint | 1-4주 고정 반복 개발 주기 |
| Sprint Planning | 스프린트 목표와 작업을 계획하는 이벤트 |
| Daily Scrum | 매일 15분, 장애 확인 및 24시간 계획 이벤트 |
| Sprint Review | Increment를 이해관계자에게 시연·검토하는 이벤트 |
| Sprint Retrospective | 프로세스 개선을 논의하는 이벤트 |
| Product Backlog | 제품 요구사항 전체 우선순위 목록 (PO 관리) |
| Sprint Backlog | 스프린트 작업 목록 (개발팀 관리) |
| Increment | Sprint 완료 후 작동하는 소프트웨어 |
| Velocity | 팀이 Sprint당 완료하는 스토리 포인트 평균 |
| Story Points | 기능의 상대적 크기·복잡도를 나타내는 단위 |
| 사용자 스토리(User Story) | As a/I want/So that 형식의 요구사항 표현 |
| Done 정의(Definition of Done) | Increment 완성 기준 합의 체크리스트 |
| XP(eXtreme Programming) | 기술 프랙티스 극한 적용 애자일 방법론 |
| 짝 프로그래밍(Pair Programming) | 두 명이 한 PC에서 실시간 코드 리뷰 개발 |
| TDD(Test Driven Development) | 테스트 코드 먼저 작성 후 구현 |
| 지속적 통합(CI) | 하루 여러 번 통합·빌드·테스트 |
| 리팩토링(Refactoring) | 기능 변경 없이 코드 구조 개선 |
| 집단 소유권 | 누구나 모든 코드를 수정 가능한 XP 원칙 |
| 온사이트 고객 | 고객이 개발팀 내 상주하는 XP 프랙티스 |
| 칸반(Kanban) | 흐름 기반, WIP 제한 핵심 방법론 |
| WIP 제한 | 진행 중 작업 수 제한으로 흐름 최적화 |
| Cycle Time | 작업 시작부터 완료까지 걸린 시간 |
| Lead Time | 요청 접수부터 인도까지 걸린 시간 |
| FDD(Feature Driven Development) | 기능 중심 반복 개발, 5단계 프로세스 |
| DSDM | 타임박스·MoSCoW 우선순위 기반 방법론 |
| MoSCoW | Must/Should/Could/Won't 우선순위 기법 |
| Burndown Chart | Sprint 남은 작업량 추적 시각화 도구 |
| 타임박스(Timebox) | 고정 시간 제한 안에서 목표 달성 원칙 |
| SAFe | 대규모 조직 애자일 확장 프레임워크 |
| 자기 조직화(Self-organizing) | 팀이 스스로 작업 방식을 결정하는 원칙 |
| 교차기능팀(Cross-functional) | 개발·테스트·기획 등 다기능 통합 팀 |
| 플래닝 포커 | 팀 합의 기반 스토리 포인트 추정 기법 |
| Backlog Refinement | 백로그 항목을 구체화·추정하는 지속적 활동 |
| Sprint Goal | 스프린트에서 달성할 목표 (Sprint 중 고정) |
| 투명성(Transparency) | 스크럼 3기둥 중 하나, 모든 정보 공개 |
| 검사(Inspection) | 스크럼 3기둥 중 하나, 주기적 점검 |
| 적응(Adaptation) | 스크럼 3기둥 중 하나, 개선 조치 |

---

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 1-1-2-3 기반)

다음 중 애자일 선언(Agile Manifesto)의 4가지 핵심 가치로 옳은 것은?

1. 포괄적인 문서 > 작동하는 소프트웨어
2. 계약 협상 > 고객과의 협력
3. 프로세스와 도구 > 개인과 상호작용
4. **변화에 대응 > 계획을 따르기**
5. 계획을 따르기 > 변화에 대응

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: 애자일 선언의 4가지 가치는 각각 (1) 개인과 상호작용 > 프로세스와 도구, (2) 작동하는 소프트웨어 > 포괄적인 문서, (3) 고객과의 협력 > 계약 협상, (4) 변화에 대응 > 계획을 따르기 이다. 보기 1~3, 5는 순서가 뒤집혔거나 잘못된 표현이다.

</details>

### 문제 2 (변형, 공식 출제기준 1-1-2-3 기반)

스크럼(Scrum)에서 Product Backlog를 관리하고 제품 가치를 극대화할 책임을 가진 역할은?

1. Scrum Master
2. **Product Owner**
3. 팀 리드(Team Lead)
4. 아키텍트(Architect)
5. 개발팀(Development Team)

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: Product Owner(PO)는 Product Backlog를 소유·관리하고 비즈니스 가치 극대화를 책임진다. Scrum Master는 프로세스 코치 역할이며, 개발팀은 Increment를 개발한다. 스크럼에는 팀 리드나 아키텍트라는 공식 역할이 없다.

</details>

### 문제 3 (변형, 공식 출제기준 1-1-2-3 기반)

스크럼의 이벤트 중 매일 15분 동안 진행되며, 어제 한 일, 오늘 할 일, 장애물을 공유하는 이벤트는?

1. Sprint Planning
2. Sprint Review
3. Sprint Retrospective
4. **Daily Scrum**
5. Backlog Refinement

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: Daily Scrum은 매일 같은 시간·장소에서 15분 이내로 진행되는 이벤트로, 개발팀이 Sprint Goal 달성 계획을 점검한다. Sprint Review는 Increment를 시연하는 이벤트, Sprint Retrospective는 프로세스를 개선하는 이벤트이다.

</details>

### 문제 4 (변형, 공식 출제기준 1-1-2-3 기반)

XP(eXtreme Programming)의 12가지 프랙티스 중 두 명의 개발자가 하나의 컴퓨터에서 함께 코드를 작성하는 기법은?

1. TDD(Test Driven Development)
2. 지속적 통합(Continuous Integration)
3. **짝 프로그래밍(Pair Programming)**
4. 집단 소유권(Collective Ownership)
5. 리팩토링(Refactoring)

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: 짝 프로그래밍(Pair Programming)은 두 명이 하나의 컴퓨터에서 한 명이 코드 작성(Driver), 다른 한 명이 검토(Navigator)하는 XP 프랙티스이다. TDD는 테스트 먼저 작성, CI는 빈번한 통합·빌드이다.

</details>

### 문제 5 (변형, 공식 출제기준 1-1-2-3 기반)

칸반(Kanban) 방법론의 핵심 메커니즘으로, 동시에 진행 중인 작업의 수를 제한하여 흐름을 최적화하는 개념은?

1. Velocity
2. Story Points
3. Timebox
4. Sprint Goal
5. **WIP 제한(Work In Progress Limit)**

<details>
<summary>정답 및 해설</summary>

**정답**: 5

**해설**: WIP(Work In Progress) 제한은 칸반의 핵심 메커니즘으로, 각 열(Column)에서 동시에 진행할 수 있는 작업 수를 제한한다. 이를 통해 병목 지점을 드러내고 전체 흐름을 최적화한다. Velocity는 스크럼의 지표이다.

</details>

### 문제 6 (변형, 공식 출제기준 1-1-2-3 기반)

다음 중 FDD(Feature Driven Development)의 5단계 프로세스로 옳지 않은 것은?

1. 전체 모델 개발(Develop Overall Model)
2. 기능 목록 작성(Build Feature List)
3. 기능별 계획(Plan by Feature)
4. **스프린트 실행(Sprint Execution)**
5. 기능별 구현(Build by Feature)

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: FDD의 5단계는 (1) 전체 모델 개발, (2) 기능 목록 작성, (3) 기능별 계획, (4) 기능별 설계(Design by Feature), (5) 기능별 구현이다. "스프린트 실행"은 스크럼의 용어로, FDD에는 해당 단계가 없다.

</details>

### 문제 7 (변형, 공식 출제기준 1-1-2-3 기반)

DSDM에서 사용하는 MoSCoW 우선순위 기법에서 "이번 릴리즈에는 포함하지 않지만 향후 고려할 수 있다"는 항목은?

1. Must Have
2. Should Have
3. Could Have
4. **Won't Have**
5. Would Have

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: MoSCoW 기법에서 Won't Have는 현재 릴리즈에 포함하지 않을 기능을 의미한다. Must Have(필수), Should Have(중요하지만 필수 아님), Could Have(여유 시 구현), Won't Have(이번 릴리즈 제외)의 4단계이다.

</details>

### 문제 8 (변형, 공식 출제기준 1-1-2-3 기반)

다음 중 스크럼과 칸반의 비교로 옳지 않은 것은?

1. 스크럼은 고정된 Sprint 주기(1-4주)를 사용하지만, 칸반은 연속적 흐름을 사용한다.
2. 스크럼은 Product Owner, Scrum Master 등 명시적 역할이 있지만, 칸반은 명시적 역할이 없다.
3. 스크럼의 주요 지표는 Velocity이고, 칸반의 주요 지표는 Cycle Time이다.
4. **칸반은 Sprint 단위로 작업 변경이 불가하다.**
5. 스크럼은 Sprint 중 Sprint Goal이 고정되지만, 칸반은 언제든지 항목을 추가·변경할 수 있다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: 칸반은 Sprint 개념이 없으며, 언제든지 작업 항목을 추가·변경·우선순위 조정할 수 있다. Sprint 중 변경이 제한되는 것은 스크럼의 특성이다. 보기 1, 2, 3, 5는 모두 스크럼과 칸반의 올바른 비교이다.

</details>

### 문제 9 (변형, 공식 출제기준 1-1-2-3 기반)

XP의 가치 중 "현재 필요한 것만 구현하고, 나중에 필요할 수도 있다는 이유로 미리 구현하지 않는다"는 원칙과 가장 관련 깊은 가치는?

1. 의사소통(Communication)
2. 피드백(Feedback)
3. 용기(Courage)
4. **단순성(Simplicity)**
5. 존중(Respect)

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: XP의 단순성(Simplicity) 가치는 YAGNI(You Aren't Gonna Need It) 원칙과 연결된다. 현재 필요하지 않은 기능을 미리 구현하지 않는 것이 단순한 설계(Simple Design) 프랙티스의 핵심이다.

</details>

### 문제 10 (변형, 공식 출제기준 1-1-2-3 기반)

대규모 조직에서 여러 스크럼 팀이 하나의 제품을 개발할 때 적용하는 애자일 확장 프레임워크 중 ART(Agile Release Train) 개념을 도입한 것은?

1. LeSS(Large-Scale Scrum)
2. Nexus
3. Disciplined Agile
4. Crystal
5. **SAFe(Scaled Agile Framework)**

<details>
<summary>정답 및 해설</summary>

**정답**: 5

**해설**: SAFe(Scaled Agile Framework)는 Team, Program, Portfolio 계층으로 구성되며, 여러 애자일 팀이 동기화된 PI(Program Increment)를 함께 수행하는 ART(Agile Release Train) 개념을 도입하였다. LeSS는 스크럼을 단순하게 확장하며, Nexus는 3-9 팀 규모에 적합하다.

</details>

---

## 추가 심화: 애자일 관련 주요 개념 보충

### 애자일 계약 유형

전통적 프로젝트에서 사용하는 고정 가격(Fixed Price) 계약과 달리, 애자일에는 유연한 계약 유형이 적합하다.

| 계약 유형 | 설명 | 장점 | 단점 |
|----------|------|------|------|
| **고정 가격(Fixed Price)** | 범위·비용·일정 고정 | 예산 예측 가능 | 요구사항 변경 어려움 |
| **시간·재료(T&M)** | 시간당 단가 청구 | 유연한 범위 변경 | 비용 예측 어려움 |
| **상한선 T&M** | T&M에 최대 예산 설정 | 균형 잡힌 유연성 | 상한 내 품질 압박 |
| **고정 가격 반복(FP per Sprint)** | 스프린트당 고정 가격 | 예측 가능 + 유연 | 협상 복잡 |
| **애자일 고정 가격** | 기능 범위·품질은 가변, 비용·일정 고정 | 비용 확정 + 애자일 | 범위 관리 중요 |

### 애자일 프로젝트 측정 지표

| 지표 | 정의 | 계산 방법 | 의미 |
|------|------|---------|------|
| **Velocity** | Sprint당 완료 SP | 완료 SP 합계 / Sprint 수 | 팀 생산성 |
| **Sprint Burndown** | Sprint 남은 작업 추이 | 날별 남은 SP | 진척도 |
| **Release Burndown** | 릴리즈 남은 SP 추이 | 스프린트별 남은 Total SP | 릴리즈 일정 예측 |
| **Cumulative Flow** | 각 상태별 작업 수 누적 | 상태별 WIP 추이 | 흐름 안정성 |
| **Cycle Time** | 작업 시작~완료 기간 | 완료일 - 시작일 | 개별 작업 속도 |
| **Escaped Defects** | 운영 배포 후 발견 결함 | 운영 중 결함 수 | 품질 |

### Scrum of Scrums — 다팀 스크럼 조율

여러 스크럼 팀이 병렬 개발할 때 조율하는 방법:

```
Scrum of Scrums 구조:

팀 1          팀 2          팀 3
  ↓              ↓              ↓
[Daily Scrum]  [Daily Scrum]  [Daily Scrum]
  ↓              ↓              ↓
  └──────────────┴──────────────┘
                 ↓
      [Scrum of Scrums (주 2-3회)]
      대표자 1명씩 참여, 15-30분
      
다루는 내용:
- 팀 간 의존성 관리
- 공통 장애물 해소
- 통합 이슈 조율
```

### 행동 주도 개발(BDD: Behavior Driven Development)

TDD를 비즈니스 가치와 연결하는 접근법. Given-When-Then 형식 사용:

```
Feature: 사용자 로그인
  As a 등록된 사용자
  I want to 이메일과 비밀번호로 로그인하기를
  So that 내 계정에 접근할 수 있다

Scenario: 정상 로그인 성공
  Given 등록된 이메일 "user@example.com" 과 비밀번호 "P@ssword1" 이 있다
  When 로그인 폼에 해당 정보를 입력하고 제출한다
  Then 메인 대시보드로 이동한다
  And 화면에 "Welcome, User" 메시지가 표시된다

Scenario: 잘못된 비밀번호
  Given 등록된 이메일 "user@example.com" 이 있다
  When 잘못된 비밀번호 "wrongPass" 로 로그인을 시도한다
  Then "이메일 또는 비밀번호가 올바르지 않습니다" 오류 메시지가 표시된다
```

**BDD 도구:**
- **Cucumber**: Java/다언어 Gherkin 문법 지원
- **SpecFlow**: .NET BDD 프레임워크
- **Behave**: Python BDD 프레임워크

### 인수 테스트 주도 개발(ATDD: Acceptance TDD)

ATDD는 수용 기준을 먼저 정의하고 개발하는 접근법:

```
ATDD 사이클:
1. 고객·개발자·QA가 함께 수용 기준(Acceptance Criteria) 정의
2. 수용 테스트 먼저 작성
3. 수용 테스트 실패 확인 (RED)
4. 단위 테스트 → TDD 사이클로 구현
5. 수용 테스트 통과 (GREEN)
6. 리팩토링
7. 다음 기능으로 반복
```

### 애자일 측정의 함정

| 함정 | 설명 | 올바른 접근 |
|------|------|------------|
| **Velocity를 생산성 지표로 남용** | 팀 간 velocity 비교, 목표로 설정 | Velocity는 계획 도구 (비교 금지) |
| **Story Points 인플레이션** | 목표 달성 위해 의도적 high 추정 | 팀 내부 일관성에 집중 |
| **Done 정의 타협** | 마감 압박 시 DoD 기준 낮춤 | DoD는 협상 불가 (품질 보증) |
| **번다운을 퍼포먼스로 판단** | 번다운이 이상적이지 않으면 비판 | 번다운은 학습 도구 |
| **회고 없는 스크럼** | 이벤트만 진행, 개선 없음 | 회고 = 스크럼 핵심 가치 |

---

## 심화 보완: 애자일 방법론 비교 분석

### 방법론별 적용 시나리오 결정 기준

정처기 시험에서는 주어진 프로젝트 상황에 맞는 방법론을 선택하는 문제가 자주 출제된다. 아래 시나리오별 적합 방법론을 정리한다.

| 프로젝트 특성 | 적합 방법론 | 이유 |
|-------------|------------|------|
| 요구사항이 자주 변경됨, 단기 반복 | **Scrum** | 2~4주 Sprint, 매 Sprint마다 요구사항 재검토 |
| 소수 정예 팀, 고품질 코드 | **XP** | 페어 프로그래밍·TDD로 결함 최소화 |
| 운영 중 유지보수, 흐름 최적화 | **Kanban** | WIP 제한으로 병목 가시화, 릴리즈 주기 유연 |
| 객체지향 설계 중심, 기능 단위 개발 | **FDD** | 기능 단위 설계·개발·검사 5단계 |
| 빠른 프로토타입, 사용자 참여 | **DSDM** | MoSCoW 우선순위, 타임박스 |
| 팀 규모·환경에 따라 유연하게 | **Crystal** | 팀 색깔(Clear/Yellow/Orange/Red) 선택 |
| 낭비 제거, 린 사고방식 | **Lean SW Dev** | 7가지 원칙, 가치 흐름 최적화 |
| 수백 명 이상 대규모 조직 | **SAFe / LeSS** | ART(SAFe) 또는 다중 팀 조정(LeSS) |

### 스크럼 심화: Sprint 계획 수립 과정

```mermaid
sequenceDiagram
    participant PO as Product Owner
    participant SM as Scrum Master
    participant DEV as Development Team

    PO->>DEV: Product Backlog 항목 설명 (우선순위 상위)
    DEV->>PO: 추정치(Story Points) 산정 (Planning Poker)
    DEV-->>SM: Sprint 목표(Sprint Goal) 도출
    SM->>DEV: Sprint 용량(Capacity) 확인
    DEV->>DEV: Sprint Backlog 작성 (Task 분해)
    Note over DEV: Sprint 목표 확정, Sprint 시작
```

Sprint 계획은 **Part 1(무엇을 할 것인가?)** + **Part 2(어떻게 할 것인가?)** 두 파트로 나뉜다.
- Part 1: PO가 최우선 PBI(Product Backlog Item)를 제시, 팀이 Sprint Goal 합의
- Part 2: 팀이 선택한 PBI를 세부 Task로 분해 (1일 이하 단위 권장)

### XP 심화: TDD 사이클 상세

```mermaid
flowchart LR
    R[🔴 Red\n실패 테스트 작성] --> G[🟢 Green\n최소 코드로 통과]
    G --> RF[🔵 Refactor\n코드 개선]
    RF --> R
    style R fill:#ffcdd2,stroke:#c62828
    style G fill:#c8e6c9,stroke:#2e7d32
    style RF fill:#bbdefb,stroke:#1565c0
```

TDD 3원칙 (Uncle Bob 정의):
1. 실패하는 단위 테스트가 없으면 실제 코드를 작성하지 않는다.
2. 컴파일 실패를 포함한 실패 이상으로 테스트를 작성하지 않는다.
3. 현재 실패하는 테스트를 통과하는 것 이상으로 실제 코드를 작성하지 않는다.

TDD의 부수 효과:
- **설계 개선**: 테스트 가능한 코드는 자연스럽게 낮은 결합도를 가짐
- **회귀 방지**: 리팩터링 시 기존 테스트 스위트가 자동으로 안전망 역할
- **문서화**: 테스트 코드가 "살아있는 명세서" 역할

### 애자일 계획 계층 구조 (Agile Planning Onion)

```mermaid
graph TD
    L1["🌍 전략 계획 (Product Vision)\n1~3년"]
    L2["📋 로드맵 계획 (Release Roadmap)\n분기~6개월"]
    L3["🏃 릴리즈 계획 (Release Plan)\n2~4개월"]
    L4["⚡ Sprint 계획\n2~4주"]
    L5["📅 일일 계획 (Daily Standup)\n24시간"]

    L1 --> L2 --> L3 --> L4 --> L5
    style L1 fill:#fff3e0
    style L2 fill:#fce4ec
    style L3 fill:#e8f5e9
    style L4 fill:#e3f2fd
    style L5 fill:#f3e5f5
```

각 계획 계층은 상위 계층의 방향성을 구체화하며, 하위로 갈수록 불확실성이 감소한다.

### 사용자 스토리 작성 기준: INVEST 원칙

| 원칙 | 설명 | 위반 예시 |
|------|------|----------|
| **I**ndependent | 다른 스토리에 의존하지 않음 | "DB 구축 후 로그인 구현" |
| **N**egotiable | 세부 구현은 협상 가능 | 구현 방식까지 고정한 스토리 |
| **V**aluable | 사용자·고객에게 가치 전달 | "DB 인덱스 추가" (기술 태스크) |
| **E**stimable | 추정 가능한 크기 | "시스템 성능 개선" (범위 불명) |
| **S**mall | 하나의 Sprint 내 완료 가능 | 수백 시간 작업 스토리 |
| **T**estable | 완료 조건을 테스트로 검증 가능 | "사용하기 쉬운 UI 만들기" |

INVEST를 위반하는 스토리는 Epic으로 분류하고 더 작은 스토리로 분해한다.

### 번다운 차트 vs 번업 차트 비교

```mermaid
xychart-beta
    title "Sprint 번다운 차트 예시"
    x-axis ["Day1", "Day2", "Day3", "Day4", "Day5", "Day6", "Day7", "Day8", "Day9", "Day10"]
    y-axis "남은 스토리 포인트" 0 --> 50
    line [50, 45, 38, 38, 30, 22, 22, 14, 7, 0]
    line [50, 45, 40, 35, 30, 25, 20, 15, 10, 0]
```

- **번다운(Burndown)**: 남은 작업량의 감소 추이 → 목표 대비 지연/초과 즉시 가시화
- **번업(Burnup)**: 완료 작업량의 증가 추이 → 스코프 변경도 함께 표시 가능
- 스코프 크리프가 잦은 프로젝트는 번업 차트가 더 정확한 상황 파악에 유리

### 정처기 빈출 숫자 총정리

| 항목 | 숫자 | 의미 |
|------|------|------|
| Scrum Sprint 기간 | 2~4주 | 타임박스 고정 |
| Scrum 3 역할 | 3 | PO, SM, Dev Team |
| Scrum 5 이벤트 | 5 | Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective, Sprint 자체 |
| Scrum 3 산출물 | 3 | Product Backlog, Sprint Backlog, Increment |
| Daily Scrum 시간 | 15분 | 시간 제한 |
| XP 12 실천방법 | 12 | (일부 시험에서 10 또는 12로 출제) |
| FDD 단계 | 5 | 전체 모델 개발, 기능 목록, 계획, 기능별 설계, 기능별 구현 |
| Agile Manifesto 가치 | 4 | 개인과 상호작용, 작동하는 소프트웨어, 고객과의 협력, 변화에 대응 |
| Agile Manifesto 원칙 | 12 | 12가지 원칙 |
| Crystal 팀 규모 임계값 | 6/20/40/80 | Clear/Yellow/Orange/Red |

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — 스크럼 역할·이벤트·산출물, 애자일 선언 가치 (추정)
- **2025년**: 고빈도 — 스크럼 vs 칸반 비교, XP 프랙티스 식별 (추정)
- **2026년 (적용 회차)**: 고빈도 유지 예상 — 대규모 애자일 확장 프레임워크(SAFe 등) 신규 출제 가능성 (추정)

### 7.2 출제 형식 변화

- 초기: 애자일 정의·선언 단순 암기형
- 중기: 스크럼 역할/이벤트/산출물 식별 → 스크럼 vs 칸반 비교형으로 심화
- 최근: 시나리오 제시 후 적합한 애자일 방법론 선택형, MoSCoW 우선순위 적용형 (추정)

### 7.3 향후 예상

- DevOps와 연계한 CI/CD, 지속적 배포 맥락에서 XP 프랙티스 출제 증가 예상 (추정)
- SAFe, LeSS 등 대규모 애자일 비교 문제 등장 가능 (추정)
- 애자일과 전통적 방법론(폭포수, 나선형)의 장단점 비교 지속 출제 예상 (추정)

### 7.4 학습 우선순위

- **★★★ 최우선**: 애자일 선언 4가지 가치(순서 포함), 스크럼 3역할·5이벤트·3산출물, WIP 제한(칸반)
- **★★ 권장**: XP 12가지 프랙티스(짝 프로그래밍, TDD, CI), MoSCoW 기법, FDD 5단계
- **★ 보조**: SAFe/LeSS/Nexus 비교, Burndown Chart, 스토리 포인트·Velocity 계산

---

## 심화 학습: 애자일 vs 폭포수 상세 비교

### 소프트웨어 개발 방법론 전체 비교표

| 구분 | 폭포수(Waterfall) | V 모델 | 나선형(Spiral) | 애자일 |
|------|----------------|--------|--------------|--------|
| 개발 방식 | 순차적 선형 | 순차적 + 검증 | 반복적 위험 중심 | 반복·점증적 |
| 요구사항 변경 | 어려움 (동결) | 어려움 | 각 사이클 수용 | 지속적 수용 |
| 위험 관리 | 약함 | 약함 | 강함 (위험 분석) | 반복으로 완화 |
| 고객 참여 | 초기·검수 | 초기·검수 | 각 사이클 | 지속적 |
| 테스트 시점 | 구현 이후 | 각 단계 병행 | 각 사이클 | 개발과 동시 |
| 문서화 | 포괄적 문서 | 포괄적 문서 | 중간 수준 | 최소 필수 |
| 인도(Delivery) | 완성 후 1회 | 완성 후 1회 | 프로토타입 반복 | 반복적 소규모 |
| 적합 상황 | 요구사항 안정·명확 | 의료·항공 규제 산업 | 대규모·위험도 높음 | 변화 잦은 프로젝트 |

### V 모델 — 검증(Verification) vs 확인(Validation)

V 모델에서 각 개발 단계와 테스트 단계가 대응된다.

```
요구사항 분석 ────────────────────── 수용 테스트(UAT)
    시스템 설계 ──────────────── 시스템 테스트
        상세 설계 ──────── 통합 테스트
            코딩 ─── 단위 테스트
```

| 개발 단계 | 대응 테스트 | 검증 내용 |
|----------|-----------|----------|
| 요구사항 분석 | 수용 테스트(UAT) | 사용자 요구사항 충족 여부 |
| 시스템 설계 | 시스템 테스트 | 시스템 전체 동작 |
| 상세 설계 | 통합 테스트 | 컴포넌트 간 인터페이스 |
| 코딩 | 단위 테스트 | 개별 모듈 기능 |

### 나선형 모델(Spiral Model) — Boehm

나선형 모델은 각 이터레이션마다 4개의 사분면을 거친다.

```mermaid
flowchart LR
    Q1["1사분면\n목표 결정\n(What to achieve)"] --> Q2["2사분면\n위험 분석\n(Risk Analysis)"]
    Q2 --> Q3["3사분면\n개발 및 검증\n(Development)"]
    Q3 --> Q4["4사분면\n계획 수립\n(Next Iteration Planning)"]
    Q4 -->|다음 나선| Q1
```

| 사분면 | 활동 | 산출물 |
|--------|------|--------|
| **1. 목표 결정** | 목표·대안·제약 식별 | 목표 정의서 |
| **2. 위험 분석·해소** | 위험 식별, 프로토타이핑으로 해소 | 위험 분석서, 프로토타입 |
| **3. 개발·검증** | 요구사항~테스트, 설계 | 소프트웨어 릴리즈 |
| **4. 계획 수립** | 다음 이터레이션 계획 | 계획서 |

### 애자일 도입 성숙도 모델

조직의 애자일 성숙도를 측정하는 모델들:

| 수준 | 설명 | 특징 |
|------|------|------|
| **Level 1: 혼돈(Chaos)** | 일관된 프로세스 없음 | 임기응변식 개발 |
| **Level 2: 반응적(Reactive)** | 문제 발생 후 대응 | 일부 스크럼 관행 적용 |
| **Level 3: 정의(Defined)** | 표준 애자일 프로세스 정의·적용 | 스크럼 완전 적용 |
| **Level 4: 측정(Measured)** | 메트릭으로 성과 측정·개선 | Velocity, Cycle Time 추적 |
| **Level 5: 최적화(Optimizing)** | 지속적 개선, 실험 문화 | 린·DevOps 통합 |

### 스크럼 팀 크기와 구성 원칙

**팀 크기:**
- 최적: **3-9명** (일반적으로 5-7명)
- 너무 작으면(2명 이하): 충분한 기술 다양성 부족
- 너무 크면(10명 이상): 의사소통 복잡도 급증

**두 피자 법칙(Jeff Bezos):**
> "팀을 먹이는 데 두 판의 피자로 충분해야 한다" — 소통 가능한 팀 크기 원칙

**자기 조직화 팀의 특성:**
- 누가 어떤 작업을 할지 스스로 결정
- 기술적 접근 방법 스스로 선택
- 관리자가 작업을 지시하지 않음
- 팀 내 전문성 공유와 성장 추구

### 제품 백로그(Product Backlog) 관리 심화

**좋은 사용자 스토리의 조건 — INVEST**

| 글자 | 의미 | 설명 |
|------|------|------|
| **I** | Independent (독립적) | 다른 스토리와 독립적으로 개발 가능 |
| **N** | Negotiable (협상 가능) | 세부 사항은 팀과 협상 가능 |
| **V** | Valuable (가치 있음) | 사용자·고객에게 가치 제공 |
| **E** | Estimable (추정 가능) | 스토리 포인트 추정 가능 |
| **S** | Small (작음) | 한 Sprint 내 완료 가능 규모 |
| **T** | Testable (테스트 가능) | 수용 기준으로 검증 가능 |

**나쁜 사용자 스토리 예시와 개선:**

```
❌ 나쁜 스토리: "시스템 성능을 향상시킨다"
   - 모호함 (가치 불명확)
   - 추정 불가 (범위 불명확)
   - 테스트 불가 (기준 없음)

✅ 개선된 스토리: "As a 고객, I want 상품 목록 페이지가 2초 이내에 로드되기를, 
   so that 빠른 쇼핑 경험을 할 수 있다"
   수용 기준:
   - 100명 동시 접속 시 P95 응답 시간 2초 이내
   - Lighthouse 성능 점수 85점 이상
   - 크롬 개발자도구 LCP 2.5초 이내
```

### 애자일 회의 퍼실리테이션

스크럼 이벤트의 효과적 진행 방법:

**Daily Scrum 3가지 질문:**
1. 어제 Sprint Goal 달성을 위해 무엇을 했는가?
2. 오늘 Sprint Goal 달성을 위해 무엇을 할 것인가?
3. Sprint Goal 달성을 방해하는 장애물이 있는가?

**Sprint Retrospective 기법:**

| 기법 | 방법 | 특징 |
|------|------|------|
| **Start/Stop/Continue** | 시작할·중단할·계속할 사항 목록화 | 단순·직관적 |
| **Mad/Sad/Glad** | 화나는·슬픈·기쁜 사항 공유 | 감정 중심 |
| **4Ls (Liked/Learned/Lacked/Longed for)** | 4가지 관점으로 회고 | 구조적 |
| **Speed Boat** | 배를 앞으로 미는 힘 vs 닻 | 시각적·창의적 |
| **5 Whys** | 문제의 근본 원인 추적 | 원인 분석 |

## 애자일 실무 사례 연구

### 사례 1: 스타트업에서의 스크럼 도입

**상황**: 5명 개발팀의 핀테크 스타트업, 모바일 결제 앱 개발

**도입 전 문제:**
- 요구사항이 수시로 변경되어 개발 혼란
- 개발 진척 상황 파악 어려움
- 기능 완성 후 고객 불만 속출

**스크럼 도입 결과:**
- 2주 스프린트로 정기 시연 → 고객 피드백 조기 반영
- Sprint Backlog로 진척 투명화
- Velocity 측정으로 릴리즈 일정 예측 정확도 향상

```
도입 3개월 성과:
- 릴리즈 예측 오차: 40% → 15%
- 고객 만족도: 3.2점 → 4.1점 (5점 척도)
- 버그 재발생률: 30% → 12%
- Sprint Velocity 안정화: 20-25 SP/Sprint
```

### 사례 2: 대기업에서의 SAFe 도입

**상황**: 300명 규모 금융회사, 차세대 뱅킹 시스템 개발

**도전 과제:**
- 15개 스크럼 팀의 병렬 개발 조율
- 규제 준수 요구사항과 애자일 유연성 균형
- 레거시 시스템과의 통합

**SAFe 적용:**
```
Portfolio Level:
  - 전략적 로드맵, 예산 배분
  - Lean Portfolio Management

Program Level (ART):
  - PI Planning (분기별, 2일)
  - 팀 간 의존성 조율
  - 공통 Sprint 목표

Team Level:
  - 각 팀 스크럼 (2주 Sprint)
  - 팀별 Sprint 목표 달성
```

### 애자일 도입 실패 요인

| 실패 요인 | 설명 | 예방책 |
|----------|------|--------|
| **불완전한 스크럼 도입** | 역할·이벤트 일부만 적용 | 스크럼 전체 프레임워크 적용 |
| **경영진 지원 부재** | 애자일 가치 미이해 | 임원 애자일 코칭 |
| **거짓 애자일(Fake Agile)** | 형식만 따르고 가치 무시 | 정기 아질리스트(Agilist) 평가 |
| **변경 저항** | 기존 방식을 고수 | 변화 관리, 교육 |
| **불충분한 기술 역량** | TDD, CI 등 기술 프랙티스 미적용 | XP 프랙티스 병행 |
| **고객 참여 부족** | Product Owner 권한 부재 | PO 권한 명확화 |

### 애자일 성공 요인 (성숙한 애자일 팀의 특성)

| 특성 | 설명 |
|------|------|
| **심리적 안전감(Psychological Safety)** | 실패를 학습 기회로, 비판 없는 아이디어 공유 |
| **기술적 탁월성** | TDD, 코드 리뷰, CI/CD 일상화 |
| **지속적 개선 문화** | 회고에서 도출된 개선 사항 실제 적용 |
| **비즈니스-개발 협력** | Product Owner의 실질적 권한과 참여 |
| **지속 가능한 속도** | 초과 근무 없는 일정한 Velocity 유지 |
| **투명성** | 진척·장애·리스크 즉각 공유 |

### 정처기 시험 출제 핵심 요약

**반드시 암기할 내용:**

```
[애자일 선언 4가지 가치 — 순서 포함]
1. 개인과 상호작용 > 프로세스와 도구
2. 작동하는 소프트웨어 > 포괄적인 문서
3. 고객과의 협력 > 계약 협상
4. 변화에 대응 > 계획을 따르기

[스크럼 3-5-3 법칙]
3 역할: Product Owner, Scrum Master, 개발팀
5 이벤트: Sprint, Planning, Daily, Review, Retrospective
3 산출물: Product Backlog, Sprint Backlog, Increment

[XP 5가지 가치]
의사소통, 단순성, 피드백, 용기, 존중

[칸반 핵심]
WIP 제한, 흐름 시각화, 지속적 흐름(Sprint 없음)

[FDD 5단계]
전체모델개발 → 기능목록작성 → 기능별계획 → 기능별설계 → 기능별구현

[MoSCoW]
Must Have > Should Have > Could Have > Won't Have
```

## 연습문제

### 연습 1

애자일 방법론 중 타임박스(Timebox)를 기반으로 하며 MoSCoW 우선순위 기법을 사용하는 방법론의 이름은?

<details>
<summary>정답</summary>

DSDM(Dynamic Systems Development Method)

</details>

### 연습 2

스크럼에서 Sprint 완료 후 팀이 협업 방식, 도구, 프로세스를 검토하고 개선 방안을 도출하는 이벤트는?

<details>
<summary>정답</summary>

Sprint Retrospective(스프린트 회고)

</details>

### 연습 3

XP의 프랙티스 중 코드에 대한 소유권이 특정 개발자에게 귀속되지 않고 팀 전체가 모든 코드를 수정할 수 있는 원칙은?

<details>
<summary>정답</summary>

집단 소유권(Collective Ownership)

</details>

### 연습 4

칸반 보드에서 각 열(Column)에 진행 중인 작업 수를 제한하는 목적은 무엇인가?

<details>
<summary>정답</summary>

WIP(Work In Progress) 제한으로 병목 지점을 드러내고 전체 작업 흐름을 최적화(Optimize Flow)하기 위함이다.

</details>

### 연습 5

스크럼의 Product Backlog, Sprint Backlog, Increment 중 Scrum Master가 주로 관리하는 산출물은?

<details>
<summary>정답</summary>

스크럼에서 Scrum Master는 산출물을 직접 관리하지 않는다. Product Backlog는 Product Owner, Sprint Backlog와 Increment는 개발팀이 관리한다. Scrum Master는 프로세스를 코칭하는 역할이다.

</details>

### 연습 6

FDD에서 기능(Feature)을 `<동사> <결과> <객체>` 형식으로 표현하는 단계는?

<details>
<summary>정답</summary>

기능 목록 작성(Build Feature List) 단계

</details>

### 연습 7

애자일 팀에서 팀이 Sprint당 평균적으로 완료하는 스토리 포인트의 양을 무엇이라 하는가?

<details>
<summary>정답</summary>

Velocity(벨로시티)

</details>

### 연습 8

SAFe(Scaled Agile Framework)에서 여러 애자일 팀이 동기화되어 함께 개발하는 조직 단위를 무엇이라 하는가?

<details>
<summary>정답</summary>

ART(Agile Release Train, 애자일 릴리즈 트레인)

</details>
