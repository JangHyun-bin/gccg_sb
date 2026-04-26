---
title: "보안 Framework"
subject: "정처기"
track: "필기"
대영역번호: 5
대영역: "정보시스템구축관리"
중영역번호: 4
중영역: "시스템 보안 구축"
세부번호: 1
세부명: "시스템 보안 설계"
세세번호: 5
세세명: "보안 Framework"
slug: "5_4_1_5_보안_Framework"
prev: "5_4_1_4_보안_아키텍처"
next: "5_4_2_1_로그_분석"
related_jeongcheosangi:
  - "2_1_1_설계_모델링_개념"
  - "2_4_1_보안_취약성_개념"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- NIST Cybersecurity Framework(CSF)의 5개 기능(Identify·Protect·Detect·Respond·Recover)과 각 기능의 역할을 설명할 수 있다.
- ISO/IEC 27001 ISMS(정보보호 관리체계)의 구조와 PDCA 사이클 적용을 이해할 수 있다.
- 한국의 ISMS-P(정보보호 및 개인정보보호 관리체계)와 ISO 27001의 차이점을 비교할 수 있다.
- CIS Controls 18개의 구성과 우선순위(IG1·IG2·IG3)를 이해할 수 있다.
- MITRE ATT&CK 프레임워크의 전술(Tactic)·기법(Technique)·절차(Procedure) 개념을 설명할 수 있다.
- 정처기 빈출 패턴인 "NIST CSF 5단계 순서", "ISO 27001 인증 vs 준수", "ISMS-P 인증 의무 대상" 함정을 식별할 수 있다.

## 2. 개념 이해

### 2.1 정의

**보안 프레임워크(Security Framework)**는 조직이 정보 보안 위험을 관리하고, 보안 프로그램을 구축·운영·개선하기 위한 **구조화된 지침, 표준, 모범 사례의 집합**이다.

보안 프레임워크는 단일 기술 솔루션이 아니라 **경영·관리·기술적 접근을 통합**하는 체계다. 각 프레임워크는 목적·범위·의무성에 따라 구분된다.

**보안 프레임워크의 필요성**

- **공통 언어 제공**: 경영진·IT·감사·규제기관 간 소통 표준화
- **갭 분석 도구**: 현재 보안 수준과 목표 수준 차이 파악
- **규제 준수 지원**: 법적·계약적 요구사항 충족 입증
- **위험 관리 체계화**: 조직 전반의 보안 위험을 일관되게 관리

### 2.2 주요 보안 프레임워크 분류

| 프레임워크 | 제정 기관 | 의무성 | 주요 용도 |
|-----------|---------|-------|---------|
| NIST CSF | 미국 NIST | 권고 (미국 연방기관 권고) | 사이버보안 위험 관리 |
| ISO/IEC 27001 | ISO/IEC | 인증 가능 (자발적) | ISMS 구축·인증 |
| ISMS-P | 한국 KISA | 법적 의무 (일부 대상) | 정보보호+개인정보보호 |
| CIS Controls | CIS | 권고 | 우선순위 기반 보안 통제 |
| MITRE ATT&CK | MITRE | 참조 | 위협 행위자 전술·기법 분류 |
| COBIT 5 | ISACA | 권고 | IT 거버넌스·통제 |
| ITIL Security | Axelos | 권고 | IT 서비스 관리 보안 |

### 2.3 프레임워크 선택 기준

| 상황 | 권장 프레임워크 |
|------|--------------|
| 미국 정부 계약·조달 | NIST CSF + NIST SP 800-53 |
| 국제 인증 획득 | ISO/IEC 27001 |
| 한국 법적 의무 이행 | ISMS-P |
| 실용적·우선순위 보안 | CIS Controls |
| 위협 인텔리전스 활용 | MITRE ATT&CK |
| IT 거버넌스 통합 | COBIT 5 |

## 3. 심화

### 3.1 NIST Cybersecurity Framework (CSF)

**NIST CSF(사이버보안 프레임워크)**는 2014년 미국 NIST가 대통령령(EO 13636)에 따라 발표한 자발적 사이버보안 프레임워크다. 2024년 NIST CSF 2.0으로 업데이트되었다.

**CSF 2.0의 6개 기능 (Functions) — CSF 2.0에서 Govern 추가**

```mermaid
flowchart LR
    subgraph CSF["NIST CSF 2.0"]
        direction TB
        GV["🏛 Govern\n거버넌스\n전략·정책·위험 관리 프로세스"]
        ID["🔍 Identify\n식별\n자산·위험 파악"]
        PR["🛡 Protect\n보호\n보안 통제 적용"]
        DE["👁 Detect\n탐지\n이상 징후 모니터링"]
        RS["⚡ Respond\n대응\n사고 대응 실행"]
        RC["🔄 Recover\n복구\n서비스 복원"]
    end
    
    GV --> ID
    ID --> PR
    PR --> DE
    DE --> RS
    RS --> RC
    RC -.->|교훈 피드백| ID
    
    style GV fill:#9fc5e8,color:#000
    style ID fill:#ffd966,color:#000
    style PR fill:#93c47d,color:#000
    style DE fill:#e69138,color:#000
    style RS fill:#cc0000,color:#fff
    style RC fill:#6aa84f,color:#fff
```

**CSF 1.1 5개 기능 (정처기 시험 핵심 — CSF 1.1 기준으로 출제 가능)**

| 기능 | 영문 | 목적 | 주요 활동 |
|------|------|------|---------|
| **식별** | Identify | 무엇을 보호해야 하나 | 자산 관리, 위험 평가, 거버넌스 |
| **보호** | Protect | 어떻게 보호하나 | 접근 통제, 교육 훈련, 데이터 보안 |
| **탐지** | Detect | 공격을 어떻게 알아채나 | 이상 탐지, 보안 모니터링, 로그 분석 |
| **대응** | Respond | 사고 발생 시 무엇을 하나 | 사고 대응 계획, 분석, 완화 |
| **복구** | Recover | 어떻게 정상화하나 | 복구 계획, 개선 활동, 커뮤니케이션 |

**CSF 3-tier 구성**

| 구성 요소 | 설명 |
|---------|------|
| Framework Core | 5개(또는 6개) 기능 + 카테고리 + 서브카테고리 |
| Implementation Tiers | 1~4 수준 (Partial → Risk Informed → Repeatable → Adaptive) |
| Profiles | 현재(Current) 상태와 목표(Target) 상태 정의 |

**구현 수준(Implementation Tiers)**

| Tier | 명칭 | 특징 |
|------|------|------|
| Tier 1 | Partial (부분적) | 비공식 위험 관리, 사후 대응 중심 |
| Tier 2 | Risk Informed (위험 인식) | 위험 관리 정책 존재, 조직 전체 미통합 |
| Tier 3 | Repeatable (반복 가능) | 공식 정책, 지속적 업데이트 |
| Tier 4 | Adaptive (적응적) | 위협 인텔리전스 통합, 자동화된 적응 |

### 3.2 ISO/IEC 27001 ISMS

**ISO/IEC 27001**은 정보보호 관리체계(ISMS: Information Security Management System)를 위한 국제 표준이다. 2022년 ISO/IEC 27001:2022로 최신 개정되었다.

**ISMS 구조 — PDCA 사이클**

```mermaid
flowchart LR
    P["Plan\n계획\n보안 정책·목표·프로세스\n수립"]
    D["Do\n실행\n보안 통제 구현·운영"]
    C["Check\n점검\n모니터링·측정·내부 감사"]
    A["Act\n개선\n부적합 시정·지속 개선"]
    
    P --> D --> C --> A --> P
    
    style P fill:#4472c4,color:#fff
    style D fill:#70ad47,color:#fff
    style C fill:#ffc000,color:#000
    style A fill:#ff0000,color:#fff
```

**ISO/IEC 27001:2022 구조**

- **4-10 필수 조항 (Mandatory Clauses)**: 조직 컨텍스트, 리더십, 기획, 지원, 운영, 성과 평가, 개선
- **부속서 A (Annex A)**: 93개 정보보호 통제 항목 (2022년 기준, 이전 114개에서 개편)

**부속서 A 4개 테마 (ISO 27001:2022)**

| 테마 | 통제 항목 수 | 주요 내용 |
|------|------------|---------|
| 조직적 통제 (Organizational) | 37개 | 정책, 위험 관리, 공급망 |
| 인적 통제 (People) | 8개 | 직원 보안, 교육 |
| 물리적 통제 (Physical) | 14개 | 출입 통제, 설비 보안 |
| 기술적 통제 (Technological) | 34개 | 접근 통제, 암호화, 네트워크 |

**ISO 27001 인증 프로세스**

1. **갭 분석**: 현재 보안 상태 vs ISO 27001 요구사항
2. **ISMS 수립**: 범위 정의, 정책 수립, 위험 평가·처리
3. **통제 구현**: 부속서 A 기반 보안 통제 적용
4. **내부 심사**: 자체 적합성 검토
5. **인증 심사**: 1단계(문서 검토) + 2단계(현장 심사)
6. **인증 취득 및 유지**: 연간 감시 심사, 3년마다 갱신 심사

### 3.3 ISMS-P (한국 정보보호 및 개인정보보호 관리체계)

**ISMS-P**는 한국 과학기술정보통신부와 개인정보보호위원회가 공동 고시한 **정보보호 + 개인정보보호 통합 관리체계** 인증 제도다.

**ISMS-P 인증 체계**

```mermaid
flowchart TB
    subgraph ISMS-P["ISMS-P 인증 체계 (한국)"]
        ISMS["ISMS\n정보보호 관리체계\n(정보보호 관리과정 5개 분야\n+ 정보보호 대책 13개 분야)"]
        PI["개인정보보호\n추가 요구사항\n(개인정보 처리 단계별 요구사항\n3개 분야)"]
        ISMSP["ISMS-P\n통합 인증\n(ISMS + 개인정보보호)"]
    end
    
    ISMS --> ISMSP
    PI --> ISMSP
```

**ISMS-P 인증 기준 구조 (102개 통제 항목)**

| 영역 | 분야 수 | 통제 항목 수 | 주요 내용 |
|------|--------|------------|---------|
| 관리체계 수립 및 운영 | 4개 | 16개 | 경영층 지원, ISMS 범위, 위험 관리 |
| 보호 대책 요구사항 | 13개 | 64개 | 정책, 인적 보안, 물리 보안, 접근 통제 등 |
| 개인정보 처리 단계별 요구사항 | 3개 | 22개 | 수집·이용, 제공·위탁, 파기 |

**ISMS-P 인증 의무 대상 (정보통신망법 제47조)**

| 유형 | 기준 |
|------|------|
| 정보통신서비스 제공자 | 매출액 100억원 이상 또는 일평균 이용자 100만명 이상 |
| ISP(인터넷서비스제공자) | 전부 |
| IDC(인터넷데이터센터) | 전부 |
| 집적정보통신시설 사업자 | 일정 규모 이상 |

### 3.4 CIS Controls

**CIS Controls(Center for Internet Security Controls)**는 사이버 공격의 80% 이상을 방어할 수 있는 **우선순위 기반 보안 통제** 집합이다. 현재 **CIS Controls v8 (18개 통제)**이 최신 버전이다.

**CIS Controls v8 — 18개 통제 항목**

| 그룹 | 번호 | 통제명 | 핵심 내용 |
|------|------|--------|---------|
| **기본 (IG1)** | 01 | 엔터프라이즈 자산 인벤토리·제어 | 하드웨어 자산 파악 |
| 기본 | 02 | SW 자산 인벤토리·제어 | 소프트웨어 자산 파악 |
| 기본 | 03 | 데이터 보호 | 데이터 분류·암호화 |
| 기본 | 04 | 엔터프라이즈 자산·SW의 보안 설정 | 하드닝·기본값 변경 |
| 기본 | 05 | 계정 관리 | 사용자 계정·자격증명 관리 |
| 기본 | 06 | 접근 통제 관리 | 최소 권한·RBAC |
| **기반 (IG2)** | 07 | 지속적 취약점 관리 | 취약점 스캔·패치 |
| 기반 | 08 | 감사 로그 관리 | 로그 수집·보존 |
| 기반 | 09 | 이메일·웹 브라우저 보호 | 피싱·웹 공격 방어 |
| 기반 | 10 | 악성코드 방어 | 백신·EDR |
| 기반 | 11 | 데이터 복구 | 백업·복구 계획 |
| 기반 | 12 | 네트워크 인프라 관리 | 방화벽·라우터 설정 |
| 기반 | 13 | 네트워크 모니터링·방어 | IDS/IPS·SIEM |
| **조직 (IG3)** | 14 | 보안 인식·기술 훈련 | 임직원 보안 교육 |
| 조직 | 15 | 서비스 제공자 관리 | 공급망·서드파티 보안 |
| 조직 | 16 | 애플리케이션 SW 보안 | SDLC 보안·SAST/DAST |
| 조직 | 17 | 사고 대응 관리 | IR 계획·훈련 |
| 조직 | 18 | 침투 테스트 | 모의 해킹·레드팀 |

**구현 그룹 (Implementation Groups)**

| 그룹 | 대상 조직 | 통제 수 |
|------|---------|---------|
| **IG1** (기본) | 소규모·보안 전담 없음 | 56개 세이프가드 |
| **IG2** (기반) | 중간 규모·IT 보안 보유 | IG1 + 추가 |
| **IG3** (조직) | 대규모·전문 보안팀 | 전체 세이프가드 |

### 3.5 MITRE ATT&CK

**MITRE ATT&CK(Adversarial Tactics, Techniques & Common Knowledge)**는 실제 공격자의 행동을 체계적으로 분류한 **위협 인텔리전스 프레임워크**다.

**ATT&CK 3계층 구조 (TTP)**

| 계층 | 설명 | 예시 |
|------|------|------|
| Tactic (전술) | 공격자의 전술적 목표 | "Initial Access(초기 침투)" |
| Technique (기법) | 목표 달성을 위한 구체적 방법 | "Spearphishing Attachment (T1566.001)" |
| Procedure (절차) | 특정 위협 행위자의 구체적 구현 | APT28이 Word 매크로 첨부 사용 |

**ATT&CK Enterprise 14개 전술 (Tactics)**

| 번호 | 전술 | 설명 |
|------|------|------|
| TA0001 | Initial Access | 네트워크 최초 진입 |
| TA0002 | Execution | 악성코드 실행 |
| TA0003 | Persistence | 지속적 접근 유지 |
| TA0004 | Privilege Escalation | 권한 상승 |
| TA0005 | Defense Evasion | 탐지 회피 |
| TA0006 | Credential Access | 자격증명 탈취 |
| TA0007 | Discovery | 환경 정보 수집 |
| TA0008 | Lateral Movement | 횡적 이동 |
| TA0009 | Collection | 데이터 수집 |
| TA0010 | Exfiltration | 데이터 유출 |
| TA0011 | Command & Control | C2 서버 통신 |
| TA0040 | Impact | 데이터 파괴·변조 |
| TA0042 | Resource Development | 공격 자원 확보 |
| TA0043 | Reconnaissance | 정찰 |

**ATT&CK 활용 방식**

- **위협 모델링**: 조직 대상 위협 행위자 TTP 파악
- **보안 갭 분석**: 방어하지 못하는 기법 식별
- **사고 대응**: 공격 패턴 분류·분석에 활용
- **보안 제품 평가**: MITRE ATT&CK 평가(Evaluations) 프로그램

### 3.6 COBIT 5 보안 관점

**COBIT 5(Control Objectives for Information and Related Technology)**는 ISACA가 제정한 IT 거버넌스 및 관리 프레임워크다. 보안은 COBIT 5의 DSS(Deliver, Service, Support) 도메인에서 주로 다룬다.

**COBIT 5 보안 관련 프로세스**

| 도메인 | 프로세스 | 보안 내용 |
|--------|---------|---------|
| APO (Align, Plan, Organise) | APO12 | 위험 관리 |
| APO | APO13 | 보안 관리 |
| DSS (Deliver, Service, Support) | DSS05 | 보안 서비스 관리 |
| DSS | DSS06 | 비즈니스 프로세스 통제 |

## 4. 실무 적용

### 4.1 NIST CSF 적용 절차

```mermaid
flowchart TB
    A["1단계: 우선순위·범위 설정\n비즈니스 목표 확인\n보안 활동 우선순위 결정"] 
    B["2단계: 현재(Current) 프로파일 작성\nCSF 기능별 현재 보안 수준 기술"]
    C["3단계: 위험 평가\n위협·취약점·영향 분석\n현재 보안 상태 위험 결정"]
    D["4단계: 목표(Target) 프로파일 작성\n비즈니스 목표·위험 허용 수준 반영\n달성 목표 보안 수준 기술"]
    E["5단계: 갭 분석·우선순위 결정\nCurrent vs Target 차이 분석\n조치 계획 수립"]
    F["6단계: 실행 계획 이행\n우선순위 통제 구현\n지속적 개선"]
    
    A --> B --> C --> D --> E --> F --> B
```

### 4.2 ISO 27001 위험 평가 및 처리 (Python 개념 구현)

```python
# ISO/IEC 27001 위험 평가 개념 구현
from dataclasses import dataclass
from typing import List
from enum import IntEnum

class RiskLevel(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

@dataclass
class InfoAsset:
    """정보 자산"""
    asset_id: str
    name: str
    value: int  # 1-5 (CIA 기반 가치)
    
@dataclass
class Threat:
    """위협"""
    threat_id: str
    name: str
    likelihood: int  # 발생 가능성 1-5
    
@dataclass 
class Vulnerability:
    """취약점"""
    vuln_id: str
    name: str
    severity: int  # 심각도 1-5

@dataclass
class Risk:
    """위험"""
    asset: InfoAsset
    threat: Threat
    vulnerability: Vulnerability
    
    @property
    def risk_score(self) -> int:
        """위험도 = 자산 가치 × 위협 가능성 × 취약점 심각도"""
        return self.asset.value * self.threat.likelihood * self.vulnerability.severity
    
    @property
    def risk_level(self) -> RiskLevel:
        score = self.risk_score
        if score >= 75:
            return RiskLevel.CRITICAL
        elif score >= 50:
            return RiskLevel.HIGH
        elif score >= 25:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW

class ISO27001RiskManager:
    """ISO/IEC 27001 기반 위험 관리 (개념 구현)"""
    
    TREATMENT_OPTIONS = {
        RiskLevel.CRITICAL: "위험 회피 또는 즉각 통제 구현",
        RiskLevel.HIGH: "위험 감소 (기술적 통제 + 관리적 통제)",
        RiskLevel.MEDIUM: "위험 감소 또는 전가 (보험·계약)",
        RiskLevel.LOW: "위험 수용 (잔여 위험으로 수용)"
    }
    
    def __init__(self):
        self.risks: List[Risk] = []
    
    def add_risk(self, risk: Risk):
        self.risks.append(risk)
    
    def generate_risk_treatment_plan(self) -> List[dict]:
        """위험 처리 계획 생성"""
        plan = []
        for risk in sorted(self.risks, key=lambda r: r.risk_score, reverse=True):
            plan.append({
                "자산": risk.asset.name,
                "위협": risk.threat.name,
                "취약점": risk.vulnerability.name,
                "위험 점수": risk.risk_score,
                "위험 수준": risk.risk_level.name,
                "처리 방안": self.TREATMENT_OPTIONS[risk.risk_level]
            })
        return plan

# 사용 예시
manager = ISO27001RiskManager()

asset = InfoAsset("A001", "고객 개인정보 DB", value=5)
threat = Threat("T001", "외부 해커 SQL Injection 공격", likelihood=4)
vuln = Vulnerability("V001", "입력값 검증 미흡", severity=5)

risk = Risk(asset, threat, vuln)
manager.add_risk(risk)
plan = manager.generate_risk_treatment_plan()
print(f"위험 수준: {plan[0]['위험 수준']}, 처리 방안: {plan[0]['처리 방안']}")
# 출력: 위험 수준: CRITICAL, 처리 방안: 위험 회피 또는 즉각 통제 구현
```

### 4.3 ISMS-P와 ISO 27001 비교

| 비교 항목 | ISMS-P | ISO/IEC 27001 |
|---------|--------|---------------|
| 제정 기관 | 한국 과기정통부·개인정보보호위원회 | ISO/IEC (국제) |
| 적용 범위 | 한국 국내 법적 의무·자발적 인증 | 전 세계 자발적 인증 |
| 개인정보 포함 여부 | O (ISMS-P는 개인정보 포함) | △ (ISO 27701 별도) |
| 통제 항목 수 | 102개 (16+64+22) | 93개 (Annex A, 2022) |
| 인증 유효 기간 | 3년 (연간 사후 심사) | 3년 (연간 감시 심사) |
| 의무 대상 | 법적 의무 대상 존재 | 전적으로 자발적 |
| 국제 인정 | 국내 한정 | 전 세계 통용 |

### 4.4 CIS Controls를 활용한 보안 성숙도 평가

```python
# CIS Controls 기반 보안 성숙도 평가 개념
from typing import Dict, Tuple

# CIS Controls v8 구현 그룹별 통제 (일부)
CIS_CONTROLS_IG1 = {
    1: "엔터프라이즈 자산 인벤토리·제어",
    2: "소프트웨어 자산 인벤토리·제어",
    3: "데이터 보호",
    4: "엔터프라이즈 자산·SW 보안 설정",
    5: "계정 관리",
    6: "접근 통제 관리",
}

class CISControlsAssessment:
    """CIS Controls 기반 보안 성숙도 평가"""
    
    MATURITY_LEVELS = {
        0: "미구현 (Not Implemented)",
        1: "부분 구현 (Partially Implemented)",
        2: "대부분 구현 (Largely Implemented)",
        3: "완전 구현 (Fully Implemented)",
    }
    
    def __init__(self):
        # 제어 ID → (구현 수준 0-3, 비고)
        self.control_scores: Dict[int, Tuple[int, str]] = {}
    
    def assess_control(self, control_id: int, level: int, note: str = ""):
        """통제 항목 평가"""
        if level not in range(4):
            raise ValueError("구현 수준은 0-3")
        self.control_scores[control_id] = (level, note)
    
    def calculate_ig1_score(self) -> float:
        """IG1 기본 통제 달성률 계산"""
        ig1_ids = list(CIS_CONTROLS_IG1.keys())
        assessed = [cid for cid in ig1_ids if cid in self.control_scores]
        if not assessed:
            return 0.0
        total_score = sum(self.control_scores[cid][0] for cid in assessed)
        max_score = len(assessed) * 3
        return (total_score / max_score) * 100
    
    def get_weak_controls(self) -> list:
        """미구현 또는 부분 구현 통제 목록"""
        weak = []
        for cid, (level, note) in self.control_scores.items():
            if level < 2:
                name = CIS_CONTROLS_IG1.get(cid, f"Control #{cid}")
                weak.append({"통제": name, "수준": self.MATURITY_LEVELS[level], "비고": note})
        return weak

# 평가 예시
assessment = CISControlsAssessment()
assessment.assess_control(1, 3, "자산 관리 시스템 구축 완료")
assessment.assess_control(2, 2, "SW 인벤토리 일부 누락")
assessment.assess_control(3, 1, "암호화 정책 수립 중")
assessment.assess_control(5, 3, "AD 기반 계정 관리 완료")
assessment.assess_control(6, 2, "RBAC 구현 중")

print(f"IG1 달성률: {assessment.calculate_ig1_score():.1f}%")
# 출력: IG1 달성률: 73.3%

weak = assessment.get_weak_controls()
for w in weak:
    print(f"  ⚠ {w['통제']}: {w['수준']}")
```

### 4.5 프레임워크 매핑 (Cross-mapping)

각 프레임워크는 서로 매핑이 가능하다. 실무에서는 복수 프레임워크를 동시에 활용한다.

| NIST CSF 기능 | ISO 27001 제어 영역 | CIS Controls |
|--------------|-------------------|--------------|
| Identify | 자산 관리, 위험 평가 | Control 1, 2, 3 |
| Protect | 접근 통제, 인적 보안, 암호화 | Control 4, 5, 6 |
| Detect | 사고 모니터링, 감사 로그 | Control 8, 10, 13 |
| Respond | 사고 관리, 연속성 | Control 17 |
| Recover | 연속성, 복구 계획 | Control 11 |

## 5. 오개념 정복

### 오개념 1: ISO 27001 인증 = 완벽한 보안 보장

❌ 잘못된 이해: ISO 27001 인증을 받으면 보안 사고가 발생하지 않는다.

✅ 정확한 구분: ISO 27001은 **보안 관리 프로세스의 체계성**을 인증하는 것이다. 기술적 완벽함이나 해킹 불가를 보장하지 않는다. "위험 관리 프로세스가 있다"는 의미이지, "위험이 없다"는 의미가 아니다.

🎯 출제 함정: "ISO 27001 인증을 받으면 모든 보안 위험이 제거된다" → 오답.

### 오개념 2: NIST CSF = NIST SP 800-53

❌ 잘못된 이해: NIST CSF와 NIST SP 800-53은 같은 문서다.

✅ 정확한 구분: NIST CSF(Cybersecurity Framework)는 **상위 수준의 위험 관리 프레임워크**로 5개 기능 중심. NIST SP 800-53은 **연방 정보 시스템의 상세 보안 통제** 카탈로그(수백 개 통제)다. CSF 이행을 위한 상세 통제로 SP 800-53을 참조할 수 있다.

🎯 출제 함정: "NIST CSF의 5개 기능"이 핵심 암기 포인트 (Identify/Protect/Detect/Respond/Recover).

### 오개념 3: ISMS와 ISMS-P는 같은 것이다

❌ 잘못된 이해: ISMS 인증과 ISMS-P 인증은 동일하다.

✅ 정확한 구분: **ISMS(정보보호 관리체계)**는 정보보호만 포함. **ISMS-P(정보보호 및 개인정보보호)**는 ISMS + 개인정보보호 요구사항을 통합한 확장 인증이다. ISMS-P 인증을 받으면 ISMS 인증도 충족한 것으로 인정된다.

🎯 출제 함정: "ISMS-P 인증 의무 대상"은 정보통신망법에 규정된 특정 사업자이며, 인증은 과기정통부(ISMS)와 개인정보보호위원회(개인정보) 공동 관할.

### 오개념 4: MITRE ATT&CK = 공격 도구

❌ 잘못된 이해: MITRE ATT&CK은 해킹 도구 모음이다.

✅ 정확한 구분: MITRE ATT&CK은 **실제 공격자 행동을 분류한 지식 베이스**이다. 공격 도구가 아니라 공격 전술·기법·절차를 체계화한 프레임워크다. 방어자가 위협 인텔리전스, 탐지 룰 개발, 보안 평가에 활용한다.

🎯 출제 함정: "TTP(Tactics·Techniques·Procedures)"가 ATT&CK의 핵심 개념.

### 오개념 5: CIS Controls는 체크리스트다

❌ 잘못된 이해: CIS Controls는 단순히 "체크해야 할 목록"이다.

✅ 정확한 구분: CIS Controls는 **우선순위 기반의 구현 그룹(IG1/IG2/IG3)**을 통해 조직 규모·성숙도에 맞게 단계적으로 적용하는 프레임워크다. IG1은 기본 사이버 위생(Cyber Hygiene), IG3는 고도화된 보안 운영까지 포함한다.

🎯 출제 함정: CIS Controls v8 기준 **18개** 통제 항목 (v7은 20개 — 버전 혼동 주의).

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 5-4-1-5 기반)

**NIST CSF(Cybersecurity Framework)**의 5개 핵심 기능을 논리적 순서로 나열한 것으로 **가장 옳은 것**은?

1. 탐지 → 보호 → 식별 → 대응 → 복구
2. 식별 → 보호 → 탐지 → 대응 → 복구
3. 보호 → 식별 → 탐지 → 복구 → 대응
4. 식별 → 탐지 → 보호 → 대응 → 복구
5. 복구 → 대응 → 탐지 → 보호 → 식별

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: NIST CSF의 5개 기능은 Identify(식별) → Protect(보호) → Detect(탐지) → Respond(대응) → Recover(복구) 순이다. 먼저 자산·위험을 파악(Identify)하고, 보호 통제를 적용(Protect)하며, 이상 징후를 탐지(Detect)하고, 사고 발생 시 대응(Respond)하고, 정상 복구(Recover)한다. 암기법: I-P-D-R-R.

</details>

### 문제 2 (변형, 공식 출제기준 5-4-1-5 기반)

**ISO/IEC 27001:2022**의 **부속서 A(Annex A)** 통제 항목을 분류하는 **4개 테마**로 올바른 것은?

1. 기술적, 관리적, 물리적, 운영적
2. 조직적, 인적, 물리적, 기술적
3. 예방적, 탐지적, 교정적, 복구적
4. 전략적, 전술적, 운영적, 기술적
5. 정책, 표준, 가이드라인, 절차

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: ISO/IEC 27001:2022 부속서 A는 조직적(Organizational, 37개), 인적(People, 8개), 물리적(Physical, 14개), 기술적(Technological, 34개) 4개 테마로 총 93개 통제를 분류한다. 이전 버전(2013)의 14개 도메인·114개 통제에서 4개 테마·93개로 개편되었다.

</details>

### 문제 3 (변형, 공식 출제기준 5-4-1-5 기반)

한국의 **ISMS-P 인증** 의무 대상 조건으로 **틀린 것**은?

1. 정보통신서비스 제공자로 매출액이 100억원 이상인 사업자
2. 인터넷서비스제공자(ISP)
3. 인터넷데이터센터(IDC) 사업자
4. 일평균 이용자 수 100만명 이상인 정보통신서비스 제공자
5. 모든 금융기관은 반드시 ISMS-P 인증을 받아야 한다

<details>
<summary>정답 및 해설</summary>

**정답**: 5

**해설**: ISMS-P 인증 의무 대상은 정보통신망법 제47조에 규정된다. 금융기관은 금융위원회 금융보안원의 별도 규제(전자금융감독규정 등)를 받으며, 모든 금융기관이 ISMS-P 의무 대상인 것은 아니다. 1~4번은 정보통신망법상 의무 대상에 포함된다.

</details>

### 문제 4 (변형, 공식 출제기준 5-4-1-5 기반)

**MITRE ATT&CK** 프레임워크에서 **TTP**의 설명으로 올바르게 짝지어진 것은?

1. T=Tools(도구), T=Tactics(전술), P=Procedures(절차)
2. T=Tactics(전술), T=Techniques(기법), P=Procedures(절차)
3. T=Threats(위협), T=Tactics(전술), P=Policies(정책)
4. T=Techniques(기법), T=Tools(도구), P=Platforms(플랫폼)
5. T=Targets(목표), T=Techniques(기법), P=Profiles(프로파일)

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: TTP는 Tactics(전술: 공격자의 전술적 목표), Techniques(기법: 목표 달성 구체적 방법), Procedures(절차: 특정 공격자의 실제 구현 방법)의 약자다. MITRE ATT&CK는 이 3계층으로 실제 공격자 행동을 분류한다.

</details>

### 문제 5 (변형, 공식 출제기준 5-4-1-5 기반)

**CIS Controls v8**에서 **IG1(구현 그룹 1)**에 해당하는 설명으로 옳은 것은?

1. 최고 수준의 보안 운영이 가능한 대기업을 위한 통제 집합
2. 정부·군사 기관에만 적용되는 필수 통제
3. 소규모 조직이나 보안 전담 인력이 없는 환경에서 우선 적용해야 할 기본 사이버 위생 통제
4. 모든 CIS Controls 18개를 모두 구현해야 달성 가능한 최고 수준
5. ISO 27001과 완전히 동일한 통제 집합

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: CIS Controls IG1은 소규모 조직·보안 전담 인력이 없는 환경에서 우선 적용해야 할 "기본 사이버 위생(Essential Cyber Hygiene)" 통제다. IG2는 중간 규모, IG3는 전문 보안팀 보유 대기업을 위한 완전한 통제 집합이다.

</details>

### 문제 6 (변형, 공식 출제기준 5-4-1-5 기반)

**ISO/IEC 27001 PDCA 사이클**에서 **"Do(실행)"** 단계에 해당하는 활동은?

1. 보안 정책 및 목표 수립
2. 위험 평가 방법론 정의
3. 보안 통제 구현·운영 및 관리 시스템 운영
4. 내부 감사 및 경영 검토 수행
5. 예방 조치 및 시정 조치 실행

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: ISMS PDCA에서 Do(실행)는 계획된 보안 통제를 실제로 구현·운영하는 단계다. 1·2번은 Plan(계획), 4번은 Check(점검), 5번은 Act(개선)에 해당한다.

</details>

### 문제 7 (변형, 공식 출제기준 5-4-1-5 기반)

**NIST CSF**의 **"Detect(탐지)"** 기능에 해당하는 활동으로 **가장 적합한 것**은?

1. 자산 인벤토리 구축 및 분류
2. 접근 통제 정책 수립 및 구현
3. 보안 모니터링 시스템 운영 및 이상 징후 탐지
4. 사고 대응 계획 수립 및 실행
5. 재해 복구 계획(DRP) 수립 및 훈련

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Detect(탐지)는 보안 이상 징후·사고를 적시에 발견하기 위한 활동이다. SIEM, IDS, 로그 분석, 이상 탐지가 포함된다. 1번은 Identify, 2번은 Protect, 4번은 Respond, 5번은 Recover 기능이다.

</details>

### 문제 8 (변형, 공식 출제기준 5-4-1-5 기반)

다음 중 **보안 프레임워크**의 특성을 비교한 것으로 **옳지 않은 것**은?

1. NIST CSF는 자발적 프레임워크로 미국 민간 분야에서 널리 채택된다.
2. ISO/IEC 27001은 국제 인증이 가능한 표준이다.
3. ISMS-P는 한국 법령에 따른 의무 인증 대상이 존재한다.
4. CIS Controls는 NIST CSF보다 더 높은 추상화 수준에서 위험을 다룬다.
5. MITRE ATT&CK은 공격자의 전술·기법·절차를 분류한 지식 베이스이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: CIS Controls는 구체적인 기술 통제 항목을 우선순위로 나열한 **실용적·구체적** 프레임워크다. NIST CSF가 더 높은 추상화 수준(5개 기능·위험 관리 전략)에서 접근하는 것이 맞다. CIS Controls가 더 구체적(낮은 추상화)이므로 4번이 틀렸다.

</details>

### 문제 9 (변형, 공식 출제기준 5-4-1-5 기반)

**MITRE ATT&CK 전술(Tactic)** 중 **"Lateral Movement(횡적 이동)"**에 대한 설명으로 옳은 것은?

1. 공격자가 최초로 네트워크에 침투하는 단계
2. 공격자가 권한을 상승시키는 단계
3. 공격자가 초기 침해 후 내부 다른 시스템으로 이동하는 단계
4. 공격자가 데이터를 외부로 유출하는 단계
5. 공격자가 탐지를 회피하는 단계

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Lateral Movement(TA0008)는 공격자가 초기 침해 호스트에서 내부 네트워크의 다른 시스템으로 이동하는 전술이다. Pass-the-Hash, Remote Service 악용 등이 주요 기법이다. 1번은 Initial Access, 2번은 Privilege Escalation, 4번은 Exfiltration, 5번은 Defense Evasion이다.

</details>

### 문제 10 (변형, 공식 출제기준 5-4-1-5 기반)

**NIST CSF Implementation Tiers** 중 **"Tier 3 (Repeatable)"**의 특징으로 옳은 것은?

1. 위험 관리가 비공식적이고 사후 대응 중심이다.
2. 위험 관리 정책은 있으나 조직 전체에 통합되지 않았다.
3. 공식적인 정책이 있고, 위협 변화에 따라 지속적으로 업데이트된다.
4. 위협 인텔리전스가 통합되고 자동화된 적응이 가능하다.
5. 외부 감사를 통해서만 위험을 식별한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: NIST CSF Tier 3(Repeatable)은 공식적인 위험 관리 정책이 수립되어 있고, 조직 전체에 공유·적용되며, 위협 변화에 따라 정기적으로 업데이트되는 수준이다. Tier 1(Partial)이 비공식·사후 대응, Tier 2(Risk Informed)가 정책은 있으나 미통합, Tier 4(Adaptive)가 자동화·위협 인텔리전스 통합 수준이다.

</details>

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| 보안 프레임워크 | 보안 위험 관리를 위한 구조화된 지침·표준·모범 사례 집합 |
| NIST CSF | NIST Cybersecurity Framework, 5개 기능 기반 사이버보안 위험 관리 프레임워크 |
| Identify (식별) | CSF 1단계, 자산·위험 파악 |
| Protect (보호) | CSF 2단계, 보안 통제 적용 |
| Detect (탐지) | CSF 3단계, 이상 징후 모니터링 |
| Respond (대응) | CSF 4단계, 사고 대응 실행 |
| Recover (복구) | CSF 5단계, 서비스 복원 |
| CSF Implementation Tiers | NIST CSF 구현 수준 1~4 단계 |
| ISO/IEC 27001 | ISMS 국제 표준, 인증 가능 |
| ISMS | Information Security Management System, 정보보호 관리체계 |
| PDCA | Plan-Do-Check-Act, ISO 27001 지속 개선 사이클 |
| Annex A | ISO 27001 부속서, 93개 보안 통제 (2022 기준) |
| ISMS-P | 한국 정보보호 및 개인정보보호 관리체계 통합 인증 |
| K-ISMS-P | ISMS-P의 약칭, 과기정통부·개인정보보호위원회 공동 고시 |
| ISMS-P 의무 대상 | 매출 100억 이상 또는 일평균 이용자 100만명 이상 정보통신서비스 제공자 등 |
| CIS Controls | Center for Internet Security Controls, 18개 우선순위 보안 통제 (v8) |
| IG1 / IG2 / IG3 | CIS Controls 구현 그룹 1/2/3, 소규모/중간/대규모 조직용 |
| MITRE ATT&CK | Adversarial Tactics, Techniques & Common Knowledge 위협 분류 프레임워크 |
| TTP | Tactics·Techniques·Procedures, MITRE ATT&CK의 3계층 분류 |
| Tactic (전술) | ATT&CK 최상위 계층, 공격자의 전술적 목표 (예: Initial Access) |
| Technique (기법) | ATT&CK 중간 계층, 전술 달성 구체적 방법 |
| Procedure (절차) | ATT&CK 하위 계층, 특정 위협 행위자의 구체적 구현 |
| Initial Access | ATT&CK 전술, 공격자의 최초 네트워크 진입 |
| Lateral Movement | ATT&CK 전술, 내부 다른 시스템으로 이동 |
| Privilege Escalation | ATT&CK 전술, 권한 상승 |
| Exfiltration | ATT&CK 전술, 데이터 유출 |
| COBIT 5 | IT 거버넌스·관리 프레임워크, ISACA 제정 |
| 갭 분석 | 현재 보안 상태와 목표 상태의 차이 분석 |
| 위험 처리 | 위험 회피·감소·전가·수용 4가지 방안 |
| 위험 수용 | 잔여 위험이 허용 가능 수준이면 비용 대비 감수 결정 |
| 위험 전가 | 보험·계약으로 위험의 경제적 결과를 타 주체에 이전 |
| Framework Core | NIST CSF 구성요소, 5개 기능·카테고리·서브카테고리 |
| Framework Profile | NIST CSF 현재(Current)·목표(Target) 상태 정의 |
| 사이버 위생 | Cyber Hygiene, 기본적인 보안 관리 관행 |
| 위협 인텔리전스 | 위협 행위자·수법에 관한 수집·분석된 정보 |
| APO13 | COBIT 5의 보안 관리 프로세스 |
| DSS05 | COBIT 5의 보안 서비스 관리 프로세스 |
| ISO 27701 | 개인정보 관리(PMS) 표준, ISO 27001 확장 |

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — NIST CSF 5단계 순서 암기 문제, ISO 27001 PDCA 단계 적용 문제 자주 출현 (추정)
- **2025년**: 고빈도 — ISMS-P 인증 의무 대상, MITRE ATT&CK TTP 개념 문제 증가 추세 (추정)
- **2026년 (적용 회차)**: 최고빈도 예상 — 프레임워크 간 비교(CSF vs ISO vs ISMS-P), CIS Controls v8 통제 수(18개), ATT&CK 전술 분류 문제가 복합 출제될 가능성 높음 (추정)

### 7.2 출제 형식 변화

- 과거: "ISO 27001이란 무엇인가" 단순 정의형
- 현재: "A 상황에서 어느 프레임워크를 적용해야 하는가" 시나리오형
- 최신 경향: 복수 프레임워크를 비교하는 표 형식 문제 증가 (추정)
- CSF 기능 5개의 순서를 보기에서 고르는 문제가 반복 출현 (추정)

### 7.3 향후 예상

- NIST CSF 2.0 (Govern 기능 추가) 반영 문제 등장 가능성
- 국가 사이버안보 전략(2024 발표) 연계 ISMS-P 관련 문제
- 공급망 보안(Supply Chain Security) 프레임워크 통제 출제 가능성 (추정)
- 생성형 AI 관련 보안 표준(ISO/IEC 42001 등) 신규 출제 준비 필요

### 7.4 학습 우선순위

- **★★★ 최우선**: NIST CSF 5개 기능 순서(I-P-D-R-R), ISMS-P 의무 대상, ISO 27001 PDCA (시험 직전 반드시 암기)
- **★★ 권장**: CIS Controls 18개 통제 그룹·IG 구분, MITRE ATT&CK TTP 개념, ISMS vs ISMS-P 차이
- **★ 보조**: COBIT 5 도메인, NIST CSF Tier 정의, ISO 27001:2022 Annex A 4개 테마

## 연습문제

### 연습 1

NIST CSF 기능 중 "SIEM 시스템 운영, 이상 징후 알림 설정"이 해당하는 기능은?

1. Identify
2. Protect
3. Detect
4. Respond
5. Recover

<details>
<summary>정답</summary>

**정답**: 3 — Detect(탐지) 기능은 보안 이상 징후를 모니터링하고 탐지하는 활동을 포함한다.

</details>

### 연습 2

ISO 27001 PDCA에서 "내부 감사, 경영 검토, 모니터링·측정"이 해당하는 단계는?

1. Plan
2. Do
3. Check
4. Act
5. Improve

<details>
<summary>정답</summary>

**정답**: 3 — Check(점검) 단계에서 내부 감사, 경영 검토, 성과 모니터링을 수행한다.

</details>

### 연습 3

ISMS-P와 ISO 27001의 차이점으로 가장 옳은 것은?

1. ISMS-P는 기술 통제만 포함하고, ISO 27001은 관리 통제를 포함한다.
2. ISMS-P는 개인정보보호 요구사항을 포함하며, 법적 의무 대상이 존재한다.
3. ISO 27001은 한국에서만 적용 가능한 국내 표준이다.
4. ISMS-P 인증은 외국 기업도 의무적으로 받아야 한다.
5. ISO 27001은 무료이고, ISMS-P는 유료다.

<details>
<summary>정답</summary>

**정답**: 2 — ISMS-P는 ISO 27001 대비 개인정보보호 요구사항(22개 통제)이 추가되어 있으며, 정보통신망법에 따른 의무 인증 대상이 존재한다.

</details>

### 연습 4

CIS Controls v8 기준 총 통제 항목 개수는?

1. 14개
2. 18개
3. 20개
4. 93개
5. 114개

<details>
<summary>정답</summary>

**정답**: 2 — CIS Controls v8 기준 18개 통제 (v7은 20개). 버전 혼동 주의.

</details>

### 연습 5

MITRE ATT&CK "Initial Access" 전술의 설명으로 옳은 것은?

1. 공격자가 인증 자격증명을 탈취하는 단계
2. 공격자가 네트워크에 최초로 진입하는 단계
3. 공격자가 권한을 상승시키는 단계
4. 공격자가 탐지를 회피하는 단계
5. 공격자가 데이터를 외부로 유출하는 단계

<details>
<summary>정답</summary>

**정답**: 2 — Initial Access(TA0001)는 공격자가 대상 네트워크에 최초로 진입하는 단계다. 피싱, 취약점 악용, 공급망 침해 등이 포함된다.

</details>

### 연습 6

NIST CSF의 구성 3요소를 모두 올바르게 나열한 것은?

1. Framework Core, Implementation Tiers, Profiles
2. Framework Policy, Framework Control, Framework Audit
3. Identify, Protect, Detect
4. Plan, Do, Check, Act
5. Governance, Risk, Compliance

<details>
<summary>정답</summary>

**정답**: 1 — NIST CSF는 Framework Core(기능·카테고리·서브카테고리), Implementation Tiers(구현 수준 1-4), Profiles(현재·목표 프로파일) 3요소로 구성된다.

</details>

### 연습 7

ISO/IEC 27001:2022에서 총 통제 항목 수(Annex A 기준)는?

1. 114개
2. 93개
3. 102개
4. 18개
5. 20개

<details>
<summary>정답</summary>

**정답**: 2 — ISO 27001:2022 Annex A는 93개 통제 (이전 2013 버전은 114개). ISMS-P는 102개.

</details>

---

## 보충 학습: 보안 프레임워크 심화 주제

### NIST CSF 2.0 변경사항 (2024)

NIST는 2024년 2월 CSF 2.0을 공식 발표했다. CSF 1.1 대비 주요 변경사항:

| 변경사항 | CSF 1.1 | CSF 2.0 |
|---------|---------|---------|
| 기능 수 | 5개 | 6개 (Govern 추가) |
| 적용 대상 | 주로 CIKR (주요 인프라) | 모든 규모·유형의 조직 |
| 공급망 강조 | 제한적 | Govern에 공급망 명시 |
| 구현 예시 | 제한적 | Quick-Start Guide 추가 |
| 프로파일 | 자유 형식 | 공통 프로파일 템플릿 제공 |

**CSF 2.0 새 기능: Govern(거버넌스)**

Govern(GV)는 조직의 사이버보안 리스크 관리를 위한 **전략·정책·역할·책임·감독**을 다룬다. 이전 Identify 기능에 분산되어 있던 거버넌스 요소를 독립 기능으로 격상시켰다.

Govern의 6개 카테고리:
- GV.OC: 조직 컨텍스트
- GV.RM: 리스크 관리 전략
- GV.RR: 역할·책임·권한
- GV.PO: 정책
- GV.OV: 감독
- GV.SC: 사이버보안 공급망 리스크 관리

### ISO/IEC 27001 위험 처리 4가지 옵션

ISO 27001의 위험 평가 후 처리 방안은 4가지다. 이는 정처기 시험에서 자주 출제된다.

| 처리 옵션 | 영문 | 설명 | 예시 |
|---------|------|------|------|
| **위험 감소** | Treat/Reduce | 보안 통제로 위험 수준 낮춤 | 패치 적용, 방화벽 설치 |
| **위험 수용** | Accept/Tolerate | 잔여 위험이 허용 수준 이하 | 낮은 CVSS 취약점 수용 |
| **위험 전가** | Transfer/Share | 보험·계약으로 경제적 결과 이전 | 사이버보험, 아웃소싱 계약 |
| **위험 회피** | Avoid/Terminate | 위험 발생 활동 중단 | 위험한 서비스 폐기 |

### CIS Controls v8 세이프가드(Safeguard) 구조

CIS Controls의 각 통제(Control)는 세이프가드(Safeguard)라는 세부 행동으로 구성된다.

**Control 1 (엔터프라이즈 자산 인벤토리·제어) 세이프가드 예시**

| 세이프가드 ID | 설명 | IG |
|------------|------|-----|
| 1.1 | 엔터프라이즈 자산 인벤토리 수립·관리 | 1 |
| 1.2 | 무단 자산 주소 지정 | 1 |
| 1.3 | DHCP 로깅으로 자산 인벤토리 업데이트 | 2 |
| 1.4 | 네트워크 포트 스캐너 활용 | 2 |
| 1.5 | 포괄적 자산 관리 도구 활용 | 3 |

### MITRE ATT&CK 활용: 탐지 규칙 개발

보안 팀은 MITRE ATT&CK를 이용해 탐지 규칙을 개발하고 커버리지를 평가한다.

**탐지 규칙 예시 — T1110.001 Password Brute Force**

```yaml
# SIEM 탐지 규칙 (SIGMA 형식 — ATT&CK T1110.001 기반)
title: SSH 브루트포스 탐지
id: ssh-brute-force-001
status: stable
description: SSH 로그인 실패 5회 이상 (5분 내)
references:
  - https://attack.mitre.org/techniques/T1110/001/
tags:
  - attack.credential_access
  - attack.t1110.001
logsource:
  product: linux
  service: auth
detection:
  keywords:
    - 'Failed password'
  condition: keywords | count(keywords) by SourceIp > 5
  timeframe: 5m
falsepositives:
  - 배포 자동화 스크립트
level: high
```

**ATT&CK 매핑 기반 탐지 커버리지 분석**

| ATT&CK 전술 | 기술 수 (Enterprise) | 탐지 가능 비율 (예시) |
|-----------|-------------------|-------------------|
| Initial Access | 9 | 67% |
| Execution | 14 | 71% |
| Persistence | 19 | 58% |
| Privilege Escalation | 13 | 62% |
| Defense Evasion | 42 | 45% |
| Credential Access | 17 | 53% |
| Lateral Movement | 9 | 78% |

### 보안 프레임워크 통합 구현 전략

대규모 조직에서는 복수의 보안 프레임워크를 동시에 적용한다. 효과적인 통합 방법:

**1. 공통 통제 식별 (Control Mapping)**

여러 프레임워크에서 중복되는 통제를 식별해 한번 구현으로 복수 요구사항을 충족시킨다.

| 통제 영역 | NIST CSF | ISO 27001 | CIS Controls | ISMS-P |
|---------|---------|---------|-------------|--------|
| 접근 통제 | PR.AC | A.9 | Control 5, 6 | 4.1 |
| 로그 관리 | DE.AE, DE.CM | A.12.4 | Control 8 | 4.7 |
| 사고 대응 | RS | A.16 | Control 17 | 5.5 |
| 취약점 관리 | ID.RA, PR.IP | A.12.6 | Control 7 | 4.9 |

**2. GRC(Governance, Risk, Compliance) 도구 활용**

| GRC 도구 | 특징 |
|---------|------|
| ServiceNow GRC | 엔터프라이즈 GRC 플랫폼, ITSM 통합 |
| RSA Archer | 복수 프레임워크 매핑, 자동화 |
| MetricStream | 위험 관리, 규제 준수 통합 |
| OpenPages (IBM) | AI 기반 위험 예측 |
| FAIR | 위험 정량화 모델 (Factor Analysis of Information Risk) |

### 보안 프레임워크 구현 사례 분석

**한국 금융기관 ISMS-P 구현 사례 (일반화)**

1단계: 현황 분석 (갭 분석)
- 현재 보안 수준 vs ISMS-P 102개 통제 항목 비교
- 미충족 항목: 약 35개 (평균적 초기 상태)

2단계: 보안 정책·절차 수립
- 정보보호 기본 정책(Master Policy) 수립
- 102개 통제별 세부 절차서 작성

3단계: 기술적 통제 구현
- 접근 통제 시스템 (IAM, PAM)
- 개인정보 암호화 시스템
- SIEM 도입

4단계: 심사 준비
- 내부 심사 (1차 검토)
- 외부 인증 심사기관 선정 (KISA 지정 심사기관)

5단계: 인증 획득
- 1단계 심사: 문서 검토
- 2단계 심사: 현장 심사
- 인증서 발급 (3년 유효)

### ITIL 보안 관리 (ITIL 4 기반)

**ITIL(IT Infrastructure Library)**은 IT 서비스 관리 프레임워크로, 보안은 여러 실천(Practice)에 걸쳐 다뤄진다.

**ITIL 4 보안 관련 주요 실천**

| 실천명 | 핵심 내용 |
|-------|---------|
| Information Security Management | 정보 기밀성·무결성·가용성 보호 정책 |
| Risk Management | IT 서비스 관련 위험 식별·평가·처리 |
| Incident Management | 보안 사고 포함 IT 사고 대응 |
| Problem Management | 반복 보안 사고의 근본 원인 해결 |
| Change Enablement | 변경 시 보안 위험 평가 포함 |
| Service Configuration Management | 구성 항목(CI) 취약점 추적 |

### 국제 사이버보안 거버넌스 비교

| 국가/기관 | 주요 프레임워크 | 특징 |
|---------|-------------|------|
| 미국 | NIST CSF, SP 800-53 | 자발적, 광범위 채택 |
| 한국 | ISMS-P | 법적 의무, 통합(보호+개인정보) |
| 유럽 | GDPR, NIS2 Directive | 법적 의무, 개인정보 중심 |
| 영국 | Cyber Essentials | 기본 사이버위생 인증 |
| ISO (국제) | ISO 27001, 27701 | 자발적 인증, 전 세계 통용 |
| 일본 | CPSF (Cybersecurity Policy for Critical Infrastructure) | 주요 인프라 중점 |

### 보안 프레임워크 심화: NIST SP 800-53

**NIST SP 800-53**은 연방 정보 시스템을 위한 상세 보안 통제 카탈로그다. CSF의 "How to implement"에 대한 구체적 지침을 제공한다.

**SP 800-53 Rev.5 통제 패밀리 (20개)**

| 약어 | 패밀리명 | 주요 통제 |
|------|--------|---------|
| AC | 접근 통제 | 계정 관리, 최소 권한, 원격 접근 |
| AU | 감사 및 책임 | 감사 로그, 감사 레코드 검토 |
| CA | 평가, 인가, 모니터링 | 보안 평가, 침투 테스트 |
| CM | 구성 관리 | 기준선 설정, 변경 통제 |
| CP | 비상 계획 | BCP, DRP, 백업 |
| IA | 식별 및 인증 | 사용자 식별, 인증기관 |
| IR | 사고 대응 | 사고 처리, 모니터링 |
| MA | 유지보수 | 원격 유지보수, 유지보수 도구 |
| MP | 미디어 보호 | 미디어 접근, 보안 삭제 |
| PE | 물리적·환경적 보호 | 물리 접근, 재해 복구 |
| PL | 계획 | 보안 계획, 개인정보 영향 평가 |
| PM | 프로그램 관리 | 보안 프로그램 계획, 위험 관리 |
| PS | 인사 보안 | 직원 선별, 종료 절차 |
| PT | PII 처리 및 투명성 | 개인정보 처리 |
| RA | 위험 평가 | 위험 평가, 취약점 스캔 |
| SA | 시스템·서비스 획득 | 공급망 위험, SDLC 보안 |
| SC | 시스템·통신 보호 | 경계 보호, 암호화 |
| SI | 시스템·정보 무결성 | 악성코드 방어, 패치 관리 |
| SR | 공급망 위험 관리 | 공급망 보안, SBoM |

### ISMS-P 심화: 세부 통제 항목

**ISMS-P 102개 통제 중 핵심 항목 (정처기 출제 가능)**

**관리체계 수립 및 운영 (16개 통제)**

| 번호 | 통제 항목 | 핵심 내용 |
|------|---------|---------|
| 1.1.1 | 경영진의 정보보호 의지 | CISO 지정, 경영층 승인 |
| 1.1.2 | 최고책임자의 역할 | 정보보호 최고책임자 역할 정의 |
| 1.2.1 | 정보보호 범위 설정 | ISMS 적용 범위 문서화 |
| 1.2.2 | 이해관계자 요구사항 | 법령·계약·이해관계자 요구 수집 |
| 1.3.1 | 위험 관리 방법론 | 위험 평가 방법론 선택 |
| 1.3.2 | 위험 평가 | 연 1회 이상 위험 평가 실시 |

**보호 대책 요구사항 주요 통제**

| 분야 | 대표 통제 |
|------|---------|
| 인적 보안 | 보안 교육·훈련, 퇴직자 계정 즉시 삭제 |
| 물리 보안 | 출입 통제 시스템, 보호구역 지정 |
| 네트워크 보안 | 망 분리, DMZ 구성, 원격 접속 제한 |
| 접근 통제 | 계정 정책, 특권 계정 관리, 로그인 실패 잠금 |
| 암호화 | 개인정보 암호화, 전송 중 암호화(TLS) |
| 시스템 보안 | OS 패치, 불필요 서비스 제거, 취약점 점검 |
| 보안 사고 | 침해 사고 대응 절차, 증거 보전 |

### 보안 프레임워크 구현 시 자주 묻는 질문 (FAQ)

**Q: ISO 27001과 ISMS-P를 동시에 인증받을 수 있는가?**
A: 가능하다. 그러나 ISMS-P는 국내 법령 기반이며 ISM 심사기관이 달라 별도 심사가 필요하다. 많은 기업이 ISO 27001은 글로벌 비즈니스를 위해, ISMS-P는 국내 법적 의무 충족을 위해 이중 인증을 유지한다.

**Q: NIST CSF 구현 Tier 4가 되려면 무엇이 필요한가?**
A: Tier 4(Adaptive)는 위협 인텔리전스가 실시간으로 보안 정책에 통합되고, 자동화된 적응형 대응이 가능한 수준이다. SOAR + Threat Intel Platform + ML 기반 SIEM이 필요하며, 대부분의 대기업도 Tier 3 수준에 있다.

**Q: CIS Controls를 ISO 27001 대신 사용할 수 있는가?**
A: 목적이 다르다. CIS Controls는 실용적 보안 통제 구현 가이드, ISO 27001은 관리 프로세스 인증 표준이다. CIS Controls로 구현 우선순위를 정하고, ISO 27001로 관리 체계를 인증받는 방식으로 병행 사용이 효과적이다.

### 보안 거버넌스와 정보보호 조직

**정보보호 위원회(Information Security Committee) 구성**

ISO 27001과 ISMS-P 모두 경영진의 정보보호 거버넌스를 요구한다.

| 역할 | 담당자 | 책임 |
|------|-------|------|
| 정보보호 최고책임자(CISO) | C-Level 임원 | 보안 전략·예산·리스크 보고 |
| 정보보호 관리자 | 팀장급 | 보안 정책 수립·운영 |
| 시스템 관리자 | 기술 담당자 | 기술적 통제 구현 |
| 내부 감사인 | 독립적 감사 | 보안 준수 감사 |
| 개인정보 보호책임자(CPO) | C-Level 임원 (ISMS-P) | 개인정보 처리 감독 |

**정보보호 예산 배분 모범 사례**

IT 예산 대비 정보보호 투자 권고 수준:
- 금융업: IT 예산의 10% 이상
- 의료업: IT 예산의 6% 이상
- 일반기업: IT 예산의 5-8%
- 정부기관: IT 예산의 3% 이상 (정보보호산업법 권고)

**예산 배분 비율 (일반적 기준)**
- 인력·교육: 30%
- 기술 솔루션: 40%
- 프로세스·컨설팅: 20%
- 감사·인증: 10%

### 보안 프레임워크 메트릭과 KPI

**ISO 27004 기반 보안 성과 측정**

| 측정 항목 | KPI | 목표 수준 |
|---------|-----|---------|
| 보안 인식 교육 이수율 | 연간 교육 이수 직원 % | > 95% |
| 취약점 패치 준수율 | Critical 취약점 SLA 준수 % | > 98% |
| 보안 사고 평균 대응 시간 | MTTR (Mean Time to Respond) | < 4시간 (Critical) |
| 침투 테스트 취약점 감소율 | 연간 발견 취약점 감소 % | > 20% YoY |
| 피싱 훈련 성공률 | 훈련 이메일 클릭 직원 % | < 5% |
| 감사 발견 사항 조치율 | 감사 지적사항 90일 내 조치 % | > 90% |

**NIST CSF 성숙도 측정 방법**

각 카테고리를 0~4점으로 평가:
- 0: 미실행
- 1: 부분 실행
- 2: 위험 인식 (문서화됨)
- 3: 반복 가능 (프로세스화)
- 4: 적응형 (지속적 개선)

레이더 차트로 기능별(ID·PR·DE·RS·RC) 성숙도 시각화.

### 보안 프레임워크 핵심 암기 정리 (정처기 시험용)

**NIST CSF 5+1 기능 순서 암기법**

```
암기: "I Protect Detected Rats Recovering"
I = Identify (식별)
P = Protect (보호)
D = Detect (탐지)
R = Respond (대응)
R = Recover (복구)
(+Govern — CSF 2.0 추가)
```

**ISO 27001 PDCA 핵심**

```
Plan (계획): 정책·목표·위험 평가·처리 계획 수립
Do (실행): 보안 통제 구현·운영
Check (점검): 내부 심사·경영 검토·모니터링
Act (개선): 부적합 조치·지속적 개선
```

**ISMS-P 통제 항목 수 암기**

```
ISO 27001:2022 — 93개 (4개 테마: 조직·인적·물리·기술)
ISO 27001:2013 — 114개 (14개 도메인)
ISMS-P — 102개 (관리16 + 보호64 + 개인정보22)
CIS Controls v8 — 18개 통제 (v7은 20개)
```

**MITRE ATT&CK TTP 암기**

```
T = Tactics (전술): 공격자의 목표 (예: Initial Access)
T = Techniques (기법): 목표 달성 방법 (예: Spearphishing)
P = Procedures (절차): 특정 공격자의 구체적 구현
```

**NIST CSF Implementation Tiers 4단계**

```
Tier 1 (Partial): 비공식, 사후 대응
Tier 2 (Risk Informed): 정책 있으나 미통합
Tier 3 (Repeatable): 공식 정책, 지속 업데이트
Tier 4 (Adaptive): 위협 인텔 통합, 자동 적응
```

### 보안 프레임워크 관련 중요 개념 보충

**ISO 27001 위험 수용 기준**

조직은 잔여 위험의 수용 기준(Risk Acceptance Criteria)을 문서화해야 한다.

- **잔여 위험(Residual Risk)**: 통제 적용 후 남은 위험
- **위험 소유자(Risk Owner)**: 잔여 위험을 명시적으로 수용하는 책임자
- **위험 수용서**: 경영진이 서명하는 잔여 위험 수용 공식 문서

**ISMS-P 인증 심사 절차**

```
1. 인증 신청 → KISA 또는 인정 심사기관에 신청
2. 1단계 심사 (문서 심사): 정책·지침·절차서 검토 (약 1주)
3. 2단계 심사 (현장 심사): 실제 구현 확인, 인터뷰 (약 3-5일)
4. 결함 통보: 부적합 사항 피심사 기관에 통보
5. 결함 보완: 피심사 기관이 60일 내 조치 완료
6. 인증서 발급: 3년 유효, 연간 사후 심사
```

**MITRE ATT&CK Navigator**

ATT&CK Navigator는 ATT&CK 매트릭스를 시각화하는 오픈소스 도구다. 조직의 방어 커버리지를 색상으로 표시하고 탐지 갭을 파악한다.

- 색상 코딩: 초록(탐지 가능) / 노랑(부분 탐지) / 빨강(탐지 불가)
- 레이어: 복수 레이어로 공격자 그룹별·조직 방어 커버리지 비교
- 활용: SOC 탐지 규칙 커버리지 평가, 보안 도구 선정

**COBIT 5 vs ISO 27001 차이**

| 비교 | COBIT 5 | ISO 27001 |
|------|---------|---------|
| 범위 | IT 거버넌스·관리 전반 | 정보보안 특화 |
| 인증 | 없음 (구현 가이드) | 인증 가능 |
| 보안 비중 | 일부 (APO12·13, DSS05·06) | 전체 |
| 관리 기관 | ISACA | ISO/IEC |
| 적용 | IT 거버넌스 체계 구축 | 정보보안 관리체계 인증 |

**K-ISMS-P 연혁**

```
2002년: 정보보호 관리체계(ISMS) 인증 제도 시작
2013년: 정보보호 관리체계 + 개인정보보호 관리체계(PIMS) 병행
2016년: ISMS와 PIMS 통합 → ISMS-P 시범 운영
2019년: ISMS-P 정식 출범 (개인정보보호법 개정)
현재: 과기정통부·개인정보보호위원회 공동 고시
```

---

## 보안 프레임워크 심화 학습

### NIST SP 800-53 Rev. 5 (보안 통제 카탈로그)

**개요**
- 미국 연방 정보 시스템 보안 통제 카탈로그
- 20개 통제 군(Control Families), 1,000개 이상 개별 통제
- CSF와 달리 매우 상세한 기술 명세 제공

| 통제 군(약어) | 내용 |
|------------|------|
| AC (Access Control) | 접근 제어 |
| AU (Audit and Accountability) | 감사 및 책임 추적 |
| CM (Configuration Management) | 형상 관리 |
| IA (Identification and Authentication) | 식별 및 인증 |
| IR (Incident Response) | 사고 대응 |
| RA (Risk Assessment) | 위험 평가 |
| SC (System and Communications Protection) | 시스템·통신 보호 |
| SI (System and Information Integrity) | 시스템·정보 무결성 |

**영향도 기준 — FIPS 199**

```
Low: 제한적 영향 (공개 웹사이트)
Moderate: 심각한 영향 (내부 업무 시스템)
High: 심각하거나 파국적 영향 (군사·금융 핵심 인프라)
```

### OWASP SAMM (Software Assurance Maturity Model)

**5개 비즈니스 기능 × 3개 보안 실무**

| 비즈니스 기능 | 보안 실무 |
|------------|---------|
| Governance | Strategy&Metrics, Policy&Compliance, Education&Guidance |
| Design | Threat Assessment, Security Requirements, Security Architecture |
| Implementation | Secure Build, Secure Deployment, Defect Management |
| Verification | Architecture Assessment, Requirements Testing, Security Testing |
| Operations | Incident Management, Environment Management, Operational Management |

**성숙도 수준: 0(없음) → 1(초기) → 2(구조적) → 3(최적화)**

### PCI-DSS v4.0 (Payment Card Industry Data Security Standard)

**12개 요구사항**

```
네트워크 보안:
  1. 네트워크 보안 통제 설치 유지
  2. 안전한 시스템·소프트웨어 설정 적용

계정 데이터 보호:
  3. 저장된 계정 데이터 보호
  4. 오픈 네트워크 전송 시 암호화

취약점 관리:
  5. 악성 소프트웨어 방어
  6. 안전한 시스템·소프트웨어 개발 유지

접근 통제:
  7. 비즈니스 필요성 기반 접근 제한
  8. 사용자 식별·인증
  9. 카드소지자 데이터 물리적 접근 제한

모니터링·테스트:
  10. 시스템·카드소지자 데이터 모든 접근 로그
  11. 보안 시스템·프로세스 정기 테스트

정보보안 정책:
  12. 정보보안 정책 유지
```

### ISO/IEC 27701 — 개인정보 확장 표준

- ISO 27001에 개인정보 보호 관리 요구사항 추가
- GDPR 등 개인정보 법규 준수 지원
- PIMS(Privacy Information Management System) 구축 가이드

**ISO 27001 vs ISO 27701 관계**

```
ISO 27001 (ISMS) ← 기반
     ↓ 확장
ISO 27701 (PIMS) — 개인정보 컨트롤러·프로세서 요구사항 추가
```

### 보안 프레임워크 선택 가이드

| 상황 | 권장 프레임워크 |
|------|--------------|
| 국내 법적 의무 (연 매출 1,500억↑ 등) | ISMS-P |
| 글로벌 보안 인증 획득 | ISO 27001 |
| 사이버 위협 탐지·대응 강화 | NIST CSF + MITRE ATT&CK |
| 클라우드 환경 보안 | CIS Controls v8 (IG2~3) |
| 소프트웨어 개발 보안 | OWASP SAMM |
| 금융/결제 시스템 | PCI-DSS |
| IT 거버넌스 전반 | COBIT 5/2019 |

### 프레임워크 간 매핑 관계

```
NIST CSF Function → ISO 27001 Clause/Annex A → CIS Controls
─────────────────────────────────────────────────────────────
Identify          → Clause 4,6,8 / A.5,8    → CG 1,2,3,7
Protect           → A.5,6,7,8,9,10,11,12    → CG 1-16
Detect            → A.8.16, 8.23             → CG 7,13,17
Respond           → Clause 10 / A.5.26       → CG 17,18
Recover           → Clause 10 / A.5.29,30    → CG 11,17
```

### 보안 프레임워크 핵심 암기 표

| 프레임워크 | 핵심 구조 | 기억 방법 |
|---------|---------|---------|
| NIST CSF 1.1 | **식보탐대복** (5 기능) | Identify·Protect·Detect·Respond·Recover |
| NIST CSF 2.0 | **거식보탐대복** (6 기능) | +Govern 추가 |
| ISO 27001:2022 | PDCA + Annex A 93개 통제 | Plan(4~8절) Do(8절) Check(9절) Act(10절) |
| ISMS-P | **16+64+22 = 102개 통제** | 관리체계(16)+보호대책(64)+개인정보(22) |
| CIS Controls v8 | 18개 통제, IG1/2/3 | IG1=기본(기업 전체), IG2=중간, IG3=고급 |
| MITRE ATT&CK | TTP 14개 전술 | Enterprise 매트릭스 기준 |
| COBIT 5 | EDM·APO·BAI·DSS·MEA | 5개 도메인 37개 프로세스 |

### 출제 빈출 구분 문제

**Q: ISMS-P의 102개 통제 항목 분류는?**
A: 관리체계 수립·운영 16개 + 보호대책 요구사항 64개 + 개인정보 처리단계별 요구사항 22개

**Q: NIST CSF 2.0에서 새로 추가된 기능은?**
A: Govern(거버넌스) — 조직 전략·위험 허용 수준·역할·책임 정의

**Q: CIS Controls IG1의 의미는?**
A: Implementation Group 1 — 모든 기업이 반드시 구현해야 할 기본 보안 위생(Cyber Hygiene) 항목

**Q: ISO 27001 Annex A 4개 테마는?**
A: 조직적(Organizational) 37개, 인적(People) 8개, 물리적(Physical) 14개, 기술적(Technological) 34개

### 프레임워크별 인증 획득 프로세스

**ISO 27001 인증 획득 절차**

```
1단계: 범위 정의 — ISMS 적용 범위 문서화
2단계: 위험 평가 — 자산 식별·위협·취약점 평가
3단계: 위험 처리 계획 — 통제 선택·SoA 작성
4단계: 내부 심사 — 자체 점검
5단계: 경영 검토 — 최고경영진 승인
6단계: 인증 심사 — 인증기관(CB) 1·2단계 심사
7단계: 인증 획득 — 3년 유효, 매년 사후심사
```

**ISMS-P 인증 의무 대상 (정보통신망법 제47조)**

```
다음 요건 중 하나 해당 시 의무:
- 정보통신서비스 연 매출액 1,500억원 이상
- 정보통신서비스 일일 평균 이용자 수 100만명 이상
- 집적정보통신시설 사업자(IDC)
- 상급종합병원, 재학생 1만명 이상 대학
```
