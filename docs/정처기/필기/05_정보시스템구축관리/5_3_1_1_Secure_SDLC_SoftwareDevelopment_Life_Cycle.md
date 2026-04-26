---
title: "Secure SDLC(SoftwareDevelopment Life Cycle)"
subject: "정처기"
track: "필기"
대영역번호: 5
대영역: "정보시스템구축관리"
중영역번호: 3
중영역: "소프트웨어 개발 보안 구축"
세부번호: 1
세부명: "SW개발 보안 설계"
세세번호: 1
세세명: "Secure SDLC(SoftwareDevelopment Life Cycle)"
slug: "5_3_1_1_Secure_SDLC_SoftwareDevelopment_Life_Cycle"
prev: "5_2_4_3_데이터베이스_표준화"
next: "5_3_1_2_입력데이터_검증_및_표현"
related_jeongcheosangi:
  - "2_1_1_설계_모델링_개념"
  - "2_4_1_보안_취약성_개념"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- Secure SDLC의 개념과 전통 SDLC와의 차이를 설명할 수 있다.
- Microsoft SDL, OWASP SAMM, BSIMM, Cigital Touchpoints, BSA SAFECode 등 주요 Secure SDLC 프레임워크를 구분할 수 있다.
- SDLC 각 단계(요구사항·설계·구현·테스트·배포·운영·폐기)별 핵심 보안 활동을 열거할 수 있다.
- Threat Modeling(STRIDE), Risk Analysis, SAST/DAST/IAST, Pen Test 개념과 적용 단계를 식별할 수 있다.
- 정처기 빈출 패턴인 "단계별 보안 활동 매칭", "STRIDE 위협 분류", "SAST vs DAST 차이" 함정을 식별할 수 있다.

## 2. 개념 이해

### 2.1 정의

**Secure SDLC(보안 소프트웨어 개발 수명주기)**는 전통적인 SDLC(Software Development Life Cycle)의 모든 단계에 **보안 활동을 내재화**한 개발 방법론이다.

핵심 철학은 **"보안 왼쪽 이동(Shift Left Security)"** — 보안 결함을 운영 단계가 아닌 **개발 초기**에 발견·수정해 비용을 최소화하는 것이다. NIST 연구에 따르면 설계 단계 결함 수정 비용은 운영 단계의 **1/100 수준**이다.

**전통 SDLC vs Secure SDLC**

| 구분 | 전통 SDLC | Secure SDLC |
|------|-----------|-------------|
| 보안 적용 시점 | 배포 후 패치 | 요구사항 단계부터 |
| 보안 책임 | 보안 팀(별도) | 개발 팀 + 보안 팀 |
| 취약점 발견 시점 | 운영 단계 | 개발 단계 |
| 비용 효율 | 낮음(사후 조치) | 높음(사전 예방) |
| 접근 방식 | 보안 추가(add-on) | 보안 내재화(built-in) |

### 2.2 주요 Secure SDLC 프레임워크

**① Microsoft SDL (Security Development Lifecycle)**

Microsoft가 2004년 Windows Vista 개발에 최초 적용한 Secure SDLC 프레임워크다. 훈련(Training) → 요구사항 → 설계 → 구현 → 검증 → 배포 → 응답(Response)의 7단계로 구성된다.

**② OWASP SAMM (Software Assurance Maturity Model)**

OWASP이 관리하는 오픈소스 보안 성숙도 모델이다. 거버넌스·설계·구현·검증·운영 5개 비즈니스 기능에 걸쳐 보안 활동의 성숙도를 1~3수준으로 평가한다.

**③ BSIMM (Building Security In Maturity Model)**

실제 기업들의 보안 프로그램을 관찰·측정해 만든 **서술적(descriptive)** 모델이다. 거버넌스·인텔리전스·SSDL 터치포인트·배포 4개 도메인, 12개 실천사항, 119개 활동으로 구성된다. OWASP SAMM이 **규범적(prescriptive)**인 반면 BSIMM은 **서술적**이라는 점이 차이점이다.

**④ Cigital Touchpoints (Seven Touchpoints)**

Gary McGraw가 제안한 7개 실천 포인트: 코드 리뷰 → 아키텍처 위험 분석 → 침투 테스트 → 위험 기반 보안 테스트 → 오용 사례 → 보안 요구사항 → 보안 운영. 소프트웨어 보안 구축(Building Security In, BSI) 접근법의 핵심이다.

**⑤ BSA SAFECode (Software Assurance Forum for Excellence in Code)**

BSA(소프트웨어 연합)가 주도하는 산업 협력체로, 소프트웨어 보증 실무 가이드를 발행한다. 개발자 교육·훈련, 코딩 표준, 설계·아키텍처 리뷰, 보안 테스트를 핵심 실천사항으로 권장한다.

**프레임워크 비교 정리**

| 프레임워크 | 발행 기관 | 특징 |
|-----------|---------|------|
| Microsoft SDL | Microsoft | 기업 내부 Secure SDLC 최초 체계화 |
| OWASP SAMM | OWASP | 오픈소스, 성숙도 1~3 수준, 규범적 |
| BSIMM | Synopsys | 산업 관찰 기반, 서술적, 벤치마킹 |
| Cigital Touchpoints | Gary McGraw | 7 실천 포인트, BSI 접근법 |
| BSA SAFECode | BSA | 산업 협력, 소프트웨어 보증 |
| KISA 가이드 | KISA | 한국 공공기관 적용 기준 |

### 2.3 역사적 맥락

- **1998년**: Gary McGraw·John Viega "Building Secure Software" — 소프트웨어 보안의 학문적 기반
- **2002년**: Microsoft Bill Gates "Trustworthy Computing" 이니셔티브 — 보안 코딩 의무화
- **2004년**: Microsoft SDL 공개 발표
- **2005년**: 행정안전부 SW 개발보안 가이드 초판
- **2008년**: BSIMM 최초 발표 (9개 기업 대상 관찰)
- **2009년**: KISA SW 개발보안 점검 기준 수립
- **2012년**: OWASP SAMM 1.0 공개
- **2019년**: OWASP SAMM 2.0 공개
- **2024년**: KISA 소프트웨어 개발보안 가이드 2024 최신판 — 47개 보안 약점 정의

## 3. 심화

### 3.1 Secure SDLC 단계별 보안 활동

```mermaid
flowchart LR
    A["요구사항 분석\n보안 요구사항 도출\n위협 모델링 계획\n법령·규정 확인\nMisuse Case 작성"] --> B["설계\nThreat Modeling(STRIDE)\n보안 아키텍처 설계\n공격 표면 최소화\n보안 패턴 적용"]
    B --> C["구현\n보안 코딩 표준 적용\nSAST 정적 분석\n서드파티 의존성 검토\nCode Review"]
    C --> D["테스트\nDAST 동적 분석\nIAST 하이브리드\n침투 테스트\n취약점 스캔"]
    D --> E["배포·운영\n보안 설정 검증\n런타임 모니터링\n패치 관리\n사고 대응"]
    E --> F["폐기\n데이터 안전 삭제\n인증서 폐기\n접근 권한 회수"]
```

**단계별 핵심 보안 활동 상세**

| 단계 | 핵심 보안 활동 | 산출물 |
|------|-------------|--------|
| 요구사항 분석 | 보안 요구사항 도출, Misuse Case, 법령 검토 | 보안 요구사항 명세서 |
| 설계 | Threat Modeling, 보안 아키텍처, 공격 표면 분석 | 위협 모델 문서, 보안 설계서 |
| 구현 | 보안 코딩 표준, SAST, Code Review | SAST 결과 보고서 |
| 테스트 | DAST, IAST, Pen Test, 취약점 스캔 | 테스트 결과 보고서 |
| 배포·운영 | 보안 설정 강화, 모니터링, 패치 | 보안 운영 절차서 |
| 폐기 | 데이터 안전 삭제, 접근 권한 회수 | 폐기 확인서 |

### 3.2 Threat Modeling — STRIDE

**Threat Modeling(위협 모델링)**은 **설계 단계**에서 시스템의 잠재적 위협을 체계적으로 식별·분류·우선순위화하는 활동이다.

**STRIDE 위협 분류 모델** (Microsoft 개발)

| 위협 | 영문 | 침해 보안 속성 | 예시 |
|------|------|-------------|------|
| **S**poofing | 스푸핑(신원 위조) | 인증(Authentication) | 타인의 계정을 사칭해 로그인 |
| **T**ampering | 변조 | 무결성(Integrity) | 데이터베이스 레코드 무단 수정 |
| **R**epudiation | 부인 | 부인방지(Non-repudiation) | 트랜잭션 수행 후 "안 했다" 주장 |
| **I**nformation Disclosure | 정보 노출 | 기밀성(Confidentiality) | 암호화되지 않은 민감 정보 전송 |
| **D**enial of Service | 서비스 거부 | 가용성(Availability) | DDoS 공격으로 서비스 중단 |
| **E**levation of Privilege | 권한 상승 | 인가(Authorization) | 일반 사용자가 관리자 권한 획득 |

**위협 모델링 프로세스 (4단계)**

1. **다이어그램 작성**: DFD(데이터 흐름도), 시스템 경계 정의
2. **위협 식별**: STRIDE로 각 구성 요소별 위협 열거
3. **위협 완화**: 각 위협에 대응하는 보안 통제 설계
4. **검증**: 위협이 올바르게 완화됐는지 확인

### 3.3 보안 테스트 기법 — SAST / DAST / IAST

**① SAST (Static Application Security Testing — 정적 분석)**

- **정의**: 소스코드·바이트코드·바이너리를 실행하지 않고 분석
- **적용 단계**: 구현 단계 (코드 작성 중)
- **장점**: 코드 작성 즉시 피드백, 소스코드 전체 커버리지
- **단점**: 거짓 양성(False Positive) 많음, 런타임 취약점 탐지 불가
- **대표 도구**: SonarQube, Checkmarx, Fortify, FindBugs

**② DAST (Dynamic Application Security Testing — 동적 분석)**

- **정의**: 실행 중인 애플리케이션을 **외부에서** 공격자 관점으로 테스트
- **적용 단계**: 테스트 단계 (실행 가능한 빌드 필요)
- **장점**: 실제 실행 환경 취약점 탐지, 런타임 취약점 발견
- **단점**: 소스코드 접근 불가, 커버리지 제한
- **대표 도구**: OWASP ZAP, Burp Suite, Nikto, Nessus

**③ IAST (Interactive Application Security Testing — 대화형 분석)**

- **정의**: 에이전트를 애플리케이션 내부에 삽입해 실행 중 **내부에서** 모니터링
- **적용 단계**: 테스트 단계 (QA 환경)
- **장점**: SAST + DAST 장점 결합, 정확도 높음
- **단점**: 에이전트 삽입으로 성능 오버헤드, 언어별 에이전트 필요
- **대표 도구**: Contrast Security, Seeker, HCL AppScan

**SAST vs DAST vs IAST 비교**

| 구분 | SAST | DAST | IAST |
|------|------|------|------|
| 분석 시점 | 코드 빌드 전 | 실행 후 | 실행 중 |
| 소스코드 필요 | 필요 | 불필요 | 불필요 |
| 적용 단계 | 구현 | 테스트 | 테스트/QA |
| False Positive | 높음 | 낮음 | 낮음 |
| 커버리지 | 높음 | 제한적 | 중간 |
| 성능 영향 | 없음 | 없음 | 있음 |

**④ 침투 테스트 (Penetration Testing)**

- 전문 보안 전문가가 실제 공격자처럼 시스템을 공격해 취약점 발견
- DAST보다 심층적이며 Zero-day 취약점·논리적 오류 발견 가능
- **블랙박스(Black-box)**: 내부 구조 모르는 상태에서 공격
- **화이트박스(White-box)**: 소스코드·아키텍처 공개 상태에서 공격
- **그레이박스(Gray-box)**: 일부 정보 제공 상태에서 공격

### 3.4 DevSecOps — CI/CD 보안 통합

**DevSecOps**는 DevOps 파이프라인에 보안을 통합한 문화·방법론이다. "보안 왼쪽 이동"의 실천 형태로, CI/CD 파이프라인 각 단계에 자동화된 보안 검사를 삽입한다.

**DevSecOps 파이프라인 보안 통합**

```mermaid
flowchart LR
    A[코드 작성\nIDE 플러그인\n실시간 SAST] --> B[코드 커밋\nPre-commit Hook\nSAST 자동 실행]
    B --> C[Pull Request\nCode Review\n보안 리뷰 포함]
    C --> D[CI 빌드\nSAST + SCA\n의존성 취약점 스캔]
    D --> E[테스트 환경 배포\nDAST 자동 실행\nIAST 에이전트]
    E --> F[스테이징\nPen Test 자동화\nSecurity Gate 통과 확인]
    F --> G[운영 배포\n런타임 모니터링\nSIEM 연동]
```

**CI/CD 보안 자동화 도구**

| 단계 | 도구 | 역할 |
|------|------|------|
| 코드 작성 | SonarLint, Semgrep IDE | 실시간 취약점 피드백 |
| 커밋/PR | Semgrep, Checkmarx | SAST 자동 실행 |
| 의존성 | OWASP Dependency Check, Snyk | SCA (오픈소스 취약점) |
| 컨테이너 | Trivy, Clair, Snyk Container | 이미지 취약점 스캔 |
| 배포 후 | OWASP ZAP, Burp Enterprise | DAST 자동화 |
| 운영 | SIEM (Splunk, ELK), RASP | 런타임 보안 모니터링 |

**RASP (Runtime Application Self-Protection)**

- 애플리케이션 내부에 보안 코드를 내장하여 **런타임에 실시간으로 공격을 탐지·차단**
- IAST와 유사하지만 방어 목적 (IAST는 테스트 목적)
- SQL Injection, XSS 등 런타임 공격을 애플리케이션 레벨에서 차단

**Software Supply Chain Security (소프트웨어 공급망 보안)**

| 위협 | 설명 | 대응 방법 |
|------|------|---------|
| 악성 오픈소스 패키지 | Typosquatting, 악성 패키지 등록 | SCA + 패키지 서명 검증 |
| 의존성 혼동 공격 | 내부 패키지와 같은 이름 공개 등록 | 사설 레지스트리 우선 설정 |
| 빌드 도구 오염 | 빌드 시스템 악성코드 삽입 | SLSA(Supply-chain Levels for Software Artifacts) |
| 소스코드 변조 | 배포 전 소스코드 무단 변경 | 코드 서명, Git 서명(GPG) |

### 3.5 보안 요구사항 도출 방법론

**Misuse Case (악용 사례) 작성**

Misuse Case는 정상 사용 사례(Use Case)의 반대로, **악의적인 행위자가 시스템을 어떻게 악용할 수 있는지**를 표현한다.

```
[Use Case] 사용자가 계정에 로그인한다.

[Misuse Case] 공격자가 무차별 대입으로 계정에 무단 접근한다.
  → 완화: 로그인 시도 횟수 제한 (계정 잠금)
  → 완화: CAPTCHA 적용
  → 완화: 비정상 IP 차단
  → 완화: MFA 적용

[Misuse Case] 공격자가 SQL Injection으로 DB를 조작한다.
  → 완화: Prepared Statement
  → 완화: WAF 적용
```

**보안 요구사항 분류 (기능적 vs 비기능적)**

| 유형 | 예시 | 검증 방법 |
|------|------|---------|
| 기능적 보안 요구사항 | "비밀번호는 bcrypt로 저장해야 한다" | 코드 리뷰, SAST |
| 비기능적 보안 요구사항 | "로그인 응답 시간 2초 이내" | 성능 테스트 |
| 규정 준수 요구사항 | "개인정보보호법 준수" | 컴플라이언스 감사 |

### 3.4 Risk Analysis (위험 분석)

보안 위험 = **위협 발생 가능성 × 취약점 심각도 × 자산 가치**

**DREAD 위험 점수 모델** (Microsoft)

| 항목 | 설명 | 점수 |
|------|------|------|
| Damage | 피해 규모 | 1~10 |
| Reproducibility | 재현 가능성 | 1~10 |
| Exploitability | 공격 용이성 | 1~10 |
| Affected users | 영향 사용자 수 | 1~10 |
| Discoverability | 발견 용이성 | 1~10 |

DREAD 점수 = (D + R + E + A + D) / 5 → 0~10점 위험 등급

**CVSS (Common Vulnerability Scoring System)** — NVD/FIRST 표준
- Base Score: 취약점 내재적 특성 (공격 벡터, 공격 복잡도 등)
- Temporal Score: 시간에 따라 변하는 요소 (패치 존재 여부)
- Environmental Score: 특정 환경에서의 영향도

## 4. 실무 적용

### 4.1 KISA 기반 Secure SDLC 절차

KISA 소프트웨어 개발보안 가이드 2024는 공공기관 정보화 사업에 적용할 **단계별 산출물과 점검 항목**을 제시한다.

```mermaid
sequenceDiagram
    participant PM as 프로젝트관리자
    participant Dev as 개발자
    participant SecEng as 보안담당자
    participant QA as 테스터

    PM->>SecEng: 요구사항 단계: 보안 요구사항 검토 요청
    SecEng->>PM: 보안 요구사항 명세서 작성
    PM->>Dev: 설계 단계: 위협 모델링 수행
    Dev->>SecEng: DFD 기반 STRIDE 위협 도출
    SecEng->>Dev: 보안 설계 가이드 제공
    Dev->>Dev: 구현 단계: KISA 보안 코딩 가이드 적용
    Dev->>SecEng: SAST 결과 공유
    SecEng->>QA: 테스트 단계: DAST / Pen Test 요청
    QA->>PM: 취약점 보고서 제출
    PM->>Dev: 취약점 조치 후 재확인
```

### 4.2 Microsoft SDL 실무 적용 예시

**SDL 핵심 보안 활동 13개 (SDL 요구사항)**

1. **Training** (훈련): 개발자 보안 교육 이수 의무화
2. **Project Inception** (프로젝트 착수): 보안 고문 지정, 버그 바운티 계획
3. **Security Requirements** (보안 요구사항): 법규 준수 요구사항 정의
4. **Quality Gates / Bug Bars** (품질 게이트): 수용 가능한 최소 보안 수준 설정
5. **Security and Privacy Risk Assessment** (위험 평가): 개인정보 처리 유형 분류
6. **Design Requirements** (설계 요구사항): 최소 권한 원칙, 기본 보안 설정
7. **Attack Surface Analysis / Reduction** (공격 표면): 불필요한 기능 제거
8. **Threat Modeling** (위협 모델링): STRIDE 기반 위협 식별
9. **Secure Coding** (보안 코딩): 승인된 도구 목록, 비안전 함수 금지
10. **Deprecated Functions Check** (위험 함수 점검): `strcpy` → `strcpy_s` 대체
11. **Static Analysis** (정적 분석): SAST 도구 자동 실행
12. **Dynamic Analysis** (동적 분석): DAST, 퍼징(Fuzzing)
13. **Incident Response Plan** (사고 대응 계획): 취약점 공개 프로세스

### 4.3 Secure Code Review 체크리스트

```java
// 보안 코드 리뷰 예시 — 입력 검증 확인
public class UserService {
    
    // ❌ 나쁜 예: 입력값 그대로 SQL 쿼리에 삽입
    public User getUserBad(String userId) throws SQLException {
        String query = "SELECT * FROM users WHERE id = '" + userId + "'";
        // userId = "'; DROP TABLE users; --" → SQL Injection 가능
        return jdbcTemplate.queryForObject(query, new UserRowMapper());
    }
    
    // ✅ 좋은 예: Prepared Statement 사용
    public User getUserGood(String userId) throws SQLException {
        String query = "SELECT * FROM users WHERE id = ?";
        return jdbcTemplate.queryForObject(query, new UserRowMapper(), userId);
    }
    
    // ✅ 좋은 예: 입력 길이 검증
    public boolean isValidUserId(String userId) {
        if (userId == null || userId.isEmpty()) return false;
        if (userId.length() > 50) return false;  // 길이 제한
        return userId.matches("^[a-zA-Z0-9_]+$");  // Whitelist 패턴
    }
}
```

### 4.4 위협 모델링 산출물 예시

**온라인 뱅킹 시스템 STRIDE 위협 분석 (설계 단계)**

| 구성 요소 | 위협 유형(STRIDE) | 위협 설명 | 완화 방안 |
|-----------|------------|---------|---------|
| 로그인 API | S(Spoofing) | 타인 계정 사칭 로그인 | MFA, Account Lockout |
| 이체 기능 | T(Tampering) | 이체 금액·계좌 번호 변조 | HTTPS, 서버 측 검증 |
| 거래 내역 API | R(Repudiation) | 이체 수행 후 부인 | 감사 로그, 전자 서명 |
| 계좌 조회 | I(Info Disclosure) | 타인 계좌 정보 노출 | 접근 제어, 암호화 |
| 인증 서버 | D(DoS) | 로그인 요청 폭주 | Rate Limiting, CAPTCHA |
| 관리자 기능 | E(Elevation) | 일반 사용자 권한 상승 | RBAC, 권한 검증 |

### 4.5 도구 비교 (SAST 도구)

| 도구 | 지원 언어 | 장점 | 단점 |
|------|---------|------|------|
| SonarQube | 30+ | 오픈소스, CI/CD 통합 용이 | 고급 취약점 탐지 한계 |
| Checkmarx | 25+ | 정확도 높음, 업계 표준 | 고가(상용) |
| Fortify SCA | 25+ | HP/Micro Focus 상용, 정밀도 높음 | 매우 고가 |
| Semgrep | 30+ | 경량, 오픈소스, 커스텀 규칙 | 복잡한 취약점 탐지 한계 |
| FindBugs/SpotBugs | Java | 오픈소스, 가볍고 빠름 | Java 전용 |

## 4.6 Secure Code Review 가이드라인

**보안 코드 리뷰 체크포인트**

```
입력 검증 (Input Validation)
□ 모든 외부 입력에 서버 측 검증 적용
□ Whitelist 방식의 입력 검증
□ SQL, 명령어, HTML 출력 이스케이핑
□ 파일 업로드 확장자·MIME 검증

인증 및 세션 (Authentication & Session)
□ 강력한 비밀번호 정책 구현
□ 세션 ID 충분한 랜덤성
□ 로그인 후 세션 ID 재생성
□ 세션 쿠키 HttpOnly + Secure + SameSite

접근 제어 (Access Control)
□ 모든 민감 기능에 서버 측 권한 검증
□ IDOR 방지 (소유자 확인)
□ 최소 권한 원칙 적용

암호화 (Cryptography)
□ 민감 데이터 AES-256 이상 암호화
□ 비밀번호 bcrypt/Argon2 저장
□ 하드코딩된 키/비밀번호 없음
□ HTTPS 사용

에러 처리 (Error Handling)
□ Stack Trace 외부 노출 없음
□ Generic Error Message 사용
□ 보안 이벤트 로깅
□ Fail-Safe 설계

로깅 (Logging)
□ 인증·인가 이벤트 로깅
□ 민감정보 마스킹
□ 로그 변조 방지
```

**OWASP Code Review Guide 핵심 포인트**

1. **Dangerous Functions**: 취약한 함수 사용 여부 (strcpy, eval, exec, Runtime.exec)
2. **Deprecated APIs**: 더 이상 안전하지 않은 API 사용 (MD5, SHA1, DES)
3. **Hard-coded Secrets**: 소스코드 내 비밀번호, API 키 하드코딩
4. **Missing Authorization Checks**: 권한 검증 누락
5. **Insecure Deserialization**: 역직렬화 취약점 (Java ObjectInputStream 등)

## 5. 오개념 정복

### 오개념 1: SAST는 실행 중에 분석한다

❌ 잘못된 이해: SAST는 애플리케이션을 실행하면서 트래픽을 분석한다.
✅ 정확한 구분: SAST는 **소스코드·바이트코드·바이너리를 실행하지 않고(정적으로)** 분석한다. 실행 중 분석은 DAST(동적 분석)의 특징이다.
🎯 출제 함정: "정적 분석(SAST)의 특징"을 고르는 문제에서 "실행 중 분석", "블랙박스 테스트" 같은 오답 선지가 자주 등장한다.

### 오개념 2: STRIDE의 D는 Data(데이터)를 의미한다

❌ 잘못된 이해: STRIDE에서 D는 "Data Theft(데이터 도용)"을 의미한다.
✅ 정확한 구분: STRIDE의 D는 **Denial of Service(서비스 거부)**이며, 가용성(Availability) 침해에 해당한다.
🎯 출제 함정: STRIDE 각 글자의 의미를 매칭하는 문제가 자주 출제된다. S=Spoofing(인증), T=Tampering(무결성), R=Repudiation(부인방지), I=Information Disclosure(기밀성), D=DoS(가용성), E=Elevation of Privilege(인가)를 반드시 암기하라.

### 오개념 3: Threat Modeling은 구현 단계에서 수행한다

❌ 잘못된 이해: 코드를 작성할 때 위협 모델링을 수행한다.
✅ 정확한 구분: Threat Modeling은 **설계 단계**에서 수행한다. 아키텍처와 컴포넌트가 확정된 후 DFD를 그리고 STRIDE로 위협을 식별한다.
🎯 출제 함정: "설계 단계의 보안 활동"을 고르는 문제에서 정답은 Threat Modeling이다. SAST는 구현 단계, DAST·Pen Test는 테스트 단계다.

### 오개념 4: BSIMM과 OWASP SAMM은 동일한 방식의 모델이다

❌ 잘못된 이해: 두 모델 모두 기업이 따라야 할 규범을 제시한다.
✅ 정확한 구분: OWASP SAMM은 **규범적(prescriptive)** 모델 — "이렇게 해야 한다"고 기준을 제시한다. BSIMM은 **서술적(descriptive)** 모델 — 실제 기업들이 "어떻게 하고 있는지"를 관찰·기록한다.
🎯 출제 함정: "BSIMM의 특징"으로 '규범적'이 오답 선지에 등장한다.

### 오개념 5: Secure SDLC는 보안 팀만의 책임이다

❌ 잘못된 이해: Secure SDLC는 보안 전문가만 담당하며 개발자는 코딩에 집중한다.
✅ 정확한 구분: Secure SDLC는 **개발 팀 전체(개발자, 설계자, 테스터, PM)**가 보안 활동에 참여하는 것을 전제한다. "보안은 모두의 책임(Security is everyone's responsibility)"이 핵심 원칙이다.
🎯 출제 함정: "Secure SDLC의 목적"으로 '보안 팀 역할 강화'가 오답, '개발 전 과정에 보안 내재화'가 정답이다.

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 5-3-1-1 기반)

다음 중 Secure SDLC에 대한 설명으로 옳지 않은 것은?

1. SDLC의 각 단계에 보안 활동을 내재화한 개발 방법론이다.
2. 보안 결함을 배포 전 개발 단계에서 발견하여 수정 비용을 줄이는 것을 목표로 한다.
3. SAST(정적 분석)는 애플리케이션을 실행하면서 트래픽을 분석하는 기법이다.
4. Microsoft SDL은 Secure SDLC 프레임워크의 대표적인 예다.
5. 보안 왼쪽 이동(Shift Left Security)은 보안을 개발 초기 단계로 앞당기는 접근법이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: SAST(Static Application Security Testing, 정적 분석)는 소스코드·바이트코드·바이너리를 **실행하지 않고** 분석하는 기법이다. 애플리케이션을 실행하면서 트래픽을 분석하는 것은 DAST(동적 분석)의 특징이다. 나머지 선지는 모두 Secure SDLC의 올바른 설명이다.

</details>

### 문제 2 (변형, 공식 출제기준 5-3-1-1 기반)

STRIDE 위협 모델에서 각 위협 유형과 침해하는 보안 속성의 연결이 옳지 않은 것은?

1. Spoofing — 인증(Authentication)
2. Tampering — 무결성(Integrity)
3. Repudiation — 기밀성(Confidentiality)
4. Information Disclosure — 기밀성(Confidentiality)
5. Elevation of Privilege — 인가(Authorization)

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Repudiation(부인)은 **부인방지(Non-repudiation)**를 침해하는 위협이다. 기밀성(Confidentiality)을 침해하는 위협은 Information Disclosure(정보 노출)이다. STRIDE 위협-보안속성 매핑: S=인증, T=무결성, R=부인방지, I=기밀성, D=가용성, E=인가.

</details>

### 문제 3 (변형, 공식 출제기준 5-3-1-1 기반)

다음 중 Secure SDLC의 **설계 단계**에서 수행하는 보안 활동으로 가장 옳은 것은?

1. SAST(정적 분석) 도구를 이용한 소스코드 취약점 스캔
2. DAST(동적 분석)를 통한 실행 중 웹 취약점 탐지
3. STRIDE 기반 Threat Modeling(위협 모델링) 수행
4. 침투 테스트(Penetration Testing) 실시
5. 개발자 보안 교육 이수

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Threat Modeling(위협 모델링)은 **설계 단계**에서 수행하는 핵심 보안 활동이다. SAST는 구현 단계, DAST·침투 테스트는 테스트 단계에서 수행한다. 보안 교육은 프로젝트 착수 전 또는 전체 기간에 걸쳐 수행한다. (공식 출제기준: 단계별 보안 활동 매칭 문제)

</details>

### 문제 4 (변형, 공식 출제기준 5-3-1-1 기반)

다음 중 OWASP SAMM과 BSIMM의 차이에 대한 설명으로 옳은 것은?

1. OWASP SAMM은 서술적 모델이고, BSIMM은 규범적 모델이다.
2. BSIMM은 실제 기업의 보안 프로그램을 관찰해 만든 서술적 모델이다.
3. OWASP SAMM은 Microsoft가 개발한 상용 모델이다.
4. BSIMM은 성숙도를 1~3 수준으로 평가하는 규범적 모델이다.
5. 두 모델 모두 코드 품질 개선을 주요 목적으로 한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: BSIMM(Building Security In Maturity Model)은 실제 기업들의 보안 프로그램을 **관찰·기록**한 **서술적(descriptive)** 모델로, 벤치마킹 용도로 사용한다. OWASP SAMM은 오픈소스로 OWASP이 관리하는 **규범적(prescriptive)** 모델이며 성숙도 1~3 수준을 제시한다. Microsoft SDL은 Microsoft가 개발한 별도 프레임워크다.

</details>

### 문제 5 (변형, 공식 출제기준 5-3-1-1 기반)

다음 중 SAST, DAST, IAST를 비교한 내용으로 옳지 않은 것은?

1. SAST는 소스코드를 실행하지 않고 분석한다.
2. DAST는 실행 중인 애플리케이션을 외부에서 공격자 관점으로 테스트한다.
3. IAST는 에이전트를 애플리케이션 내부에 삽입해 실행 중 내부에서 모니터링한다.
4. SAST는 소스코드에 접근할 수 없는 환경에서도 적용 가능하다.
5. IAST는 SAST와 DAST의 장점을 결합한 하이브리드 방식이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: SAST(정적 분석)는 **소스코드·바이트코드·바이너리를 필요**로 한다. 소스코드에 접근할 수 없는 환경(블랙박스 환경)에서는 DAST를 적용한다. SAST의 장점은 코드 작성 단계에서 즉각 피드백 제공과 높은 코드 커버리지이며, 소스코드 접근이 필수 조건이다.

</details>

### 문제 6 (변형, 공식 출제기준 5-3-1-1 기반)

KISA 소프트웨어 개발보안 가이드 2024에서 정의하는 7대 보안 약점 카테고리에 해당하지 않는 것은?

1. 입력 데이터 검증 및 표현
2. 보안 기능
3. 코드 오류
4. 네트워크 침해
5. API 오용

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: KISA 소프트웨어 개발보안 가이드 2024의 7대 보안 약점 카테고리는 ①입력 데이터 검증 및 표현, ②보안 기능, ③시간 및 상태, ④에러 처리, ⑤코드 오류, ⑥캡슐화, ⑦API 오용이다. "네트워크 침해"는 해당 카테고리에 포함되지 않는다.

</details>

### 문제 7 (변형, 공식 출제기준 5-3-1-1 기반)

다음 Cigital Touchpoints(Seven Touchpoints)에 대한 설명으로 옳지 않은 것은?

1. Gary McGraw가 제안한 7개 소프트웨어 보안 실천 포인트다.
2. BSI(Building Security In) 접근법의 핵심 구성 요소다.
3. 코드 리뷰, 아키텍처 위험 분석, 침투 테스트 등이 포함된다.
4. 기업들의 보안 프로그램을 관찰·측정해 만든 서술적 모델이다.
5. 보안 요구사항 도출과 보안 운영도 포함된다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: "기업들의 보안 프로그램을 관찰·측정해 만든 서술적 모델"은 BSIMM의 설명이다. Cigital Touchpoints는 Gary McGraw가 제안한 7개 소프트웨어 보안 실천 포인트(코드 리뷰, 아키텍처 위험 분석, 침투 테스트, 위험 기반 보안 테스트, 오용 사례, 보안 요구사항, 보안 운영)로 구성되며, BSI(Building Security In) 접근법의 핵심이다.

</details>

### 문제 8 (변형, 공식 출제기준 5-3-1-1 기반)

보안 취약점의 위험도를 평가하는 CVSS(Common Vulnerability Scoring System)에 대한 설명으로 옳은 것은?

1. KISA가 단독으로 관리하는 한국 전용 취약점 평가 체계다.
2. Base Score만 있으며 Temporal, Environmental 점수는 없다.
3. 취약점의 내재적 특성, 시간적 요소, 환경적 요소를 종합해 0~10점으로 평가한다.
4. DREAD 모델을 발전시킨 것으로 Microsoft가 개발했다.
5. 점수가 높을수록 취약점이 낮은 위험도를 갖는다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: CVSS(Common Vulnerability Scoring System)는 NVD(National Vulnerability Database)와 FIRST(Forum of Incident Response and Security Teams)가 관리하는 국제 표준 취약점 점수 체계로, Base Score(내재적 특성), Temporal Score(시간적 요소), Environmental Score(환경적 요소) 세 가지 메트릭을 종합해 0~10점으로 평가한다. 점수가 높을수록 위험도가 높다.

</details>

### 문제 9 (변형, 공식 출제기준 5-3-1-1 기반)

다음 중 Secure SDLC의 "보안 왼쪽 이동(Shift Left Security)" 개념에 대한 설명으로 가장 옳은 것은?

1. 보안 담당자를 개발 팀의 왼편에 배치하는 물리적 배치 방안이다.
2. 개발 주기에서 보안 활동을 최대한 오른쪽(배포·운영) 단계로 이동시킨다.
3. 보안 결함을 개발 초기 단계에서 발견·수정하여 비용 효율을 높이는 접근 방식이다.
4. DAST를 SAST보다 먼저 수행하는 테스트 순서 변경 방법론이다.
5. 보안 팀이 개발 팀보다 먼저 코드를 작성하는 방법론이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: "보안 왼쪽 이동(Shift Left Security)"은 소프트웨어 개발 주기(왼쪽=초기 단계, 오른쪽=배포·운영 단계) 상에서 보안 활동을 **왼쪽(초기 단계)**으로 앞당기는 접근법이다. NIST 연구에 따르면 운영 단계보다 설계 단계에서 결함 수정 비용이 100배 저렴하다. 이는 물리적 배치나 특정 도구 순서와 무관한 방법론적 원칙이다.

</details>

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| Secure SDLC | SDLC 각 단계에 보안 활동을 내재화한 개발 방법론 |
| 보안 왼쪽 이동 (Shift Left Security) | 보안 결함을 개발 초기에 발견·수정해 비용 절감 |
| Microsoft SDL | Microsoft가 2004년 개발한 Secure SDLC 프레임워크, 7단계 |
| OWASP SAMM | OWASP의 오픈소스 보안 성숙도 모델, 규범적, 성숙도 1~3 |
| BSIMM | 실제 기업 관찰 기반 서술적 보안 성숙도 모델, 벤치마킹 용 |
| Cigital Touchpoints | Gary McGraw의 7개 소프트웨어 보안 실천 포인트 |
| BSA SAFECode | 소프트웨어 보증 산업 협력체, 보안 개발 실무 가이드 |
| Threat Modeling | 설계 단계에서 잠재적 위협을 식별·분류·우선순위화하는 활동 |
| STRIDE | Microsoft의 위협 분류 모델 (Spoofing·Tampering·Repudiation·Info Disclosure·DoS·Elevation) |
| Spoofing | 신원 위조, 인증(Authentication) 침해 |
| Tampering | 데이터 변조, 무결성(Integrity) 침해 |
| Repudiation | 행위 부인, 부인방지(Non-repudiation) 침해 |
| Information Disclosure | 정보 노출, 기밀성(Confidentiality) 침해 |
| Denial of Service | 서비스 거부, 가용성(Availability) 침해 |
| Elevation of Privilege | 권한 상승, 인가(Authorization) 침해 |
| SAST | 정적 분석, 소스코드 실행 없이 분석, 구현 단계 적용 |
| DAST | 동적 분석, 실행 중 외부에서 공격자 관점 테스트, 테스트 단계 |
| IAST | 대화형 분석, 에이전트 삽입 내부 모니터링, SAST+DAST 장점 결합 |
| 침투 테스트 (Pen Test) | 실제 공격자처럼 시스템 공격해 취약점 발견, 테스트 단계 |
| Black-box Testing | 내부 구조 모르는 상태에서 테스트 |
| White-box Testing | 소스코드·아키텍처 공개 상태에서 테스트 |
| Gray-box Testing | 일부 정보 제공 상태에서 테스트 |
| CVSS | 취약점 위험도 0~10점 평가 체계, NVD/FIRST 관리 |
| DREAD | Microsoft 위험 점수 모델 (Damage·Reproducibility·Exploitability·Affected users·Discoverability) |
| DFD | 데이터 흐름도, 위협 모델링 시스템 다이어그램 작성에 활용 |
| 보안 요구사항 | 요구사항 단계에서 도출되는 기능적·비기능적 보안 요구 |
| 공격 표면 (Attack Surface) | 공격자가 접근 가능한 시스템의 모든 진입점 |
| 최소 권한 원칙 (Least Privilege) | 작업 수행에 필요한 최소한의 권한만 부여 |
| SonarQube | 오픈소스 SAST 도구, CI/CD 통합 |
| OWASP ZAP | 오픈소스 DAST 도구, 웹 취약점 스캔 |
| Burp Suite | 대표적인 DAST/Pen Test 도구 |
| KISA 개발보안 가이드 | 한국인터넷진흥원, 47개 보안 약점, 7대 카테고리 |
| 7대 보안 약점 카테고리 | 입력검증·보안기능·시간및상태·에러처리·코드오류·캡슐화·API오용 |
| Misuse Case | 공격자 관점에서 시스템 오용 시나리오, 요구사항 단계 작성 |
| 보안 코딩 표준 | 개발자가 준수해야 할 안전한 코딩 규칙 |
| 퍼징 (Fuzzing) | 임의·비정상 입력으로 프로그램 취약점 탐지 |
| 취약점 스캔 | 자동화 도구로 알려진 취약점 탐지 |
| SCA (Software Composition Analysis) | 오픈소스 컴포넌트 취약점 분석 |
| 보안 아키텍처 | 시스템 전체의 보안 통제 구조 설계 |
| ISO/IEC 27001 | 정보보호 관리체계(ISMS) 국제 표준 |
| ISMS-P | 정보보호 및 개인정보보호 통합 관리체계 인증 |
| False Positive | 실제 취약점이 아닌데 취약점으로 탐지하는 오탐 |
| False Negative | 실제 취약점인데 탐지하지 못하는 미탐 |

## 추가 심화: Secure SDLC 심층 분석

### A. 보안 아키텍처 설계 원칙

Secure SDLC의 설계 단계에서 적용하는 보안 아키텍처 원칙:

**① 공격 표면 최소화 (Attack Surface Reduction)**

공격 표면(Attack Surface)은 공격자가 시스템에 접근할 수 있는 모든 진입점의 총합이다. 불필요한 기능·API·포트·서비스를 제거하거나 비활성화하여 공격 표면을 줄인다.

```java
// 공격 표면 최소화 예시
// ❌ 불필요한 API 엔드포인트 노출
@RestController
public class UserController {
    @GetMapping("/debug/all-users")     // 개발용 디버그 API 운영에 남김
    public List<User> getAllUsersDebug() { return userRepo.findAll(); }
    
    @GetMapping("/internal/system-info") // 내부용 API 외부 노출
    public SystemInfo getSystemInfo() { ... }
}

// ✅ 불필요한 엔드포인트 제거 또는 환경별 제한
@RestController
@Profile("!prod")  // 운영 환경에서는 활성화 안 됨
public class DebugController { ... }
```

**② 심층 방어 (Defense in Depth)**

단일 보안 통제에 의존하지 않고 여러 보안 레이어를 겹쳐 하나가 실패해도 다음이 방어하도록 설계한다.

| 레이어 | 보안 통제 | 목적 |
|-------|---------|------|
| 네트워크 | 방화벽, WAF, IDS/IPS | 외부 공격 차단 |
| 애플리케이션 | 입력 검증, SAST/DAST | 취약점 방지 |
| 데이터 | 암호화, 접근 제어 | 데이터 보호 |
| 인증 | MFA, SSO | 신원 확인 |
| 모니터링 | 로깅, SIEM | 탐지·대응 |

**③ 기본 보안 설정 (Secure by Default)**

새 배포 시 가장 제한적인 보안 설정이 기본값이 되어야 한다.

```yaml
# Spring Boot 보안 기본 설정
spring:
  security:
    require-ssl: true           # HTTPS 기본 강제
  jpa:
    show-sql: false             # SQL 로그 기본 비활성
  datasource:
    url: jdbc:mysql://...?useSSL=true  # DB 연결 SSL 기본 활성
server:
  error:
    include-stacktrace: never   # Stack Trace 기본 비활성
    include-message: never      # 에러 메시지 기본 비활성
```

**④ 분리 원칙 (Separation of Concerns)**

- 권한 분리: 개발·테스트·운영 환경 분리
- 직무 분리: 개발자·운영자·보안 담당자 권한 분리
- 데이터 분리: 개인정보·일반 데이터 분리 저장

### B. 취약점 공개 정책 (VDP / Bug Bounty)

Microsoft SDL의 마지막 단계는 **취약점 대응(Response)**이다. CVD(Coordinated Vulnerability Disclosure) 정책을 사전에 수립해야 한다.

**CVD 프로세스**

```
1. 취약점 발견자 → 조직에 취약점 신고
2. 조직 → 접수 확인 (24시간 내)
3. 조직 → 취약점 검증 및 심각도 평가 (CVSS)
4. 조직 → 패치 개발 및 테스트
5. 조직 → 패치 배포 (보통 90일 내)
6. 조직·발견자 → 공개적 취약점 공개
```

**Bug Bounty (버그 바운티) 프로그램**

외부 보안 연구자에게 취약점 발견 보상을 지급하는 프로그램이다. HackerOne, Bugcrowd 플랫폼을 통해 운영한다. Google, Microsoft, Apple 등 대형 기업의 필수 보안 프로그램이다.

### C. 보안 테스트 자동화 심화

**퍼징(Fuzzing) 테스트**

퍼징은 프로그램에 임의의·비정상적인 입력을 다량 제공하여 예상치 못한 동작(크래시, 메모리 오류, 예외)을 탐지하는 기법이다.

| 퍼징 유형 | 설명 | 도구 |
|---------|------|------|
| Generation-based Fuzzing | 프로토콜 스펙에 기반해 유효한 변형 생성 | Peach Fuzzer |
| Mutation-based Fuzzing | 기존 유효 입력을 무작위 변형 | AFL, libFuzzer |
| Coverage-guided Fuzzing | 코드 커버리지 기반 입력 생성 최적화 | AFL++, OSS-Fuzz |

```java
// JUnit 기반 간단 퍼징 (Property-based Testing)
@Test
void fuzzSqlInjection() {
    // 임의 특수문자 조합으로 SQL Injection 탐지
    String[] sqlPayloads = {"' OR '1'='1", "'; DROP TABLE--", "1 UNION SELECT"};
    for (String payload : sqlPayloads) {
        assertDoesNotThrow(() -> {
            userService.findByUsername(payload);  // 예외 발생 없이 안전하게 처리
        });
    }
}
```

**보안 회귀 테스트 (Security Regression Testing)**

과거에 발견·수정된 취약점이 재발하지 않는지 확인하는 테스트다. 모든 수정된 취약점에 대해 테스트 케이스를 작성하고 CI에 포함시킨다.

### D. SLSA (Supply-chain Levels for Software Artifacts)

Google이 제안한 소프트웨어 공급망 보안 프레임워크. 빌드 무결성을 보장하기 위한 4단계(Level 0~3) 체계를 정의한다.

| SLSA 레벨 | 요구사항 | 보호 대상 위협 |
|---------|---------|------------|
| Level 0 | 요구사항 없음 | — |
| Level 1 | 빌드 프로세스 문서화, SBOM | 실수로 인한 변조 |
| Level 2 | 버전 관리 + 호스팅 빌드 서비스 | 공격자에 의한 소스 변조 |
| Level 3 | 변조 방지 빌드 환경 | 빌드 시스템 공격 |

**SBOM (Software Bill of Materials)**

소프트웨어가 사용하는 모든 컴포넌트(오픈소스 라이브러리)의 목록. SPDX, CycloneDX 형식이 표준.

```json
// CycloneDX SBOM 예시 (축약)
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.4",
  "components": [
    {
      "name": "spring-boot",
      "version": "3.2.1",
      "licenses": [{"license": {"id": "Apache-2.0"}}],
      "vulnerabilities": []
    },
    {
      "name": "log4j-core",
      "version": "2.14.0",
      "vulnerabilities": [{"id": "CVE-2021-44228", "severity": "critical"}]
    }
  ]
}
```

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — Secure SDLC 단계별 보안 활동, STRIDE 위협 분류, SAST/DAST 비교 (추정)
- **2025년**: 고빈도 — 프레임워크(SDL/SAMM/BSIMM) 구분, Threat Modeling 적용 단계 (추정)
- **2026년 (적용 회차)**: 고빈도 — KISA 7대 카테고리, 보안 테스트 기법 비교, 실무 시나리오 문제 증가 예상 (추정)

### 7.2 출제 형식 변화

- 단순 개념 정의형 → 단계별 활동 매칭형·시나리오 응용형으로 변화 (추정)
- STRIDE 위협 유형 → 보안 속성 매핑 문제 꾸준히 등장
- SAST vs DAST 비교 문제는 매년 유사 패턴으로 출제 (추정)
- 프레임워크(OWASP SAMM vs BSIMM) 구분 문제 증가 추세 (추정)

### 7.3 향후 예상

- DevSecOps, CI/CD 파이프라인 보안 통합 관련 문제 등장 가능 (추정)
- Supply Chain Attack, SCA(소프트웨어 구성 분석) 관련 출제 가능성 증가
- KISA 2024 가이드 최신 내용(47개 약점) 기반 문제 증가 예상 (추정)

### 7.4 학습 우선순위

- **★★★ 최우선**: STRIDE 6가지 위협-보안속성 매핑 암기, 단계별 보안 활동(SAST=구현, DAST=테스트, Threat Modeling=설계), KISA 7대 카테고리 (시험 직전 반드시 암기)
- **★★ 권장**: Microsoft SDL 13개 활동, OWASP SAMM vs BSIMM 차이(규범적 vs 서술적), CVSS 구성 요소
- **★ 보조**: Cigital Touchpoints 7개 실천 포인트, DREAD 위험 점수 모델, BSA SAFECode 개요

## 부록: 정처기 보안 영역 필수 암기표

### Secure SDLC 단계별 보안 활동 요약표

| SDLC 단계 | 핵심 보안 활동 | 주요 도구/방법 | 산출물 |
|---------|------------|------------|------|
| 요구사항 | 보안 요구사항 도출 | Misuse Case, 법령 검토 | 보안 요구사항 명세서 |
| 설계 | 위협 모델링 (STRIDE) | DFD, DREAD 점수 | 위협 모델 문서 |
| 구현 | 보안 코딩 | SAST, Code Review | SAST 리포트 |
| 테스트 | 보안 테스트 | DAST, Pen Test, IAST | 취약점 리포트 |
| 배포 | 보안 설정 강화 | 설정 검토, 하드닝 | 배포 체크리스트 |
| 운영 | 런타임 모니터링 | SIEM, RASP | 보안 이벤트 로그 |
| 폐기 | 데이터 안전 삭제 | 와이핑, 권한 회수 | 폐기 확인서 |

### STRIDE-보안속성-위협-완화 매핑 완전 정리

| 위협 | 침해 속성 | HTTP 예시 | 완화 방안 |
|------|---------|---------|---------|
| Spoofing (스푸핑) | 인증(Authentication) | 타인 쿠키 도용 | 강력 인증, MFA |
| Tampering (변조) | 무결성(Integrity) | 요청 파라미터 변조 | 서버 측 검증, 서명 |
| Repudiation (부인) | 부인방지(Non-repudiation) | 거래 수행 후 부인 | 감사 로그, 전자 서명 |
| Information Disclosure (정보 노출) | 기밀성(Confidentiality) | TLS 없이 평문 전송 | HTTPS, 암호화 |
| Denial of Service (서비스 거부) | 가용성(Availability) | DDoS 공격 | Rate Limiting, WAF |
| Elevation of Privilege (권한 상승) | 인가(Authorization) | URL 파라미터로 관리자 접근 | RBAC, 권한 검증 |

### 보안 테스트 기법 3종 비교 완전 정리

| 항목 | SAST | DAST | IAST |
|------|------|------|------|
| 한국어 명칭 | 정적 분석 | 동적 분석 | 대화형 분석 |
| 분석 시점 | 빌드 전 (코드 분석) | 런타임 (실행 중) | 런타임 (내부) |
| 소스코드 필요 | O (필수) | X (불필요) | X (불필요) |
| 에이전트 필요 | X | X | O (내부 삽입) |
| 적용 SDLC 단계 | 구현 | 테스트 | 테스트/QA |
| False Positive | 높음 | 낮음~중간 | 낮음 |
| 성능 영향 | 없음 | 없음 (외부) | 있음 |
| 커버리지 | 전체 코드 | 탐색 경로만 | 중간 |
| 대표 도구 | SonarQube, Checkmarx | OWASP ZAP, Burp | Contrast, Seeker |
| 공격자 관점 | X | O (블랙박스) | △ |

### Secure SDLC 프레임워크 비교 완전 정리

| 프레임워크 | 발행 기관 | 방식 | 성숙도 레벨 | 특징 |
|-----------|---------|------|----------|------|
| Microsoft SDL | Microsoft | 규범적 | 단계 기반 | 최초 체계화, 훈련~응답 7단계 |
| OWASP SAMM 2.0 | OWASP | 규범적 | 1~3 수준 | 오픈소스, 5개 비즈니스 기능 |
| BSIMM 14 | Synopsys | 서술적 | 관찰 기반 | 벤치마킹, 4도메인 12실천 119활동 |
| Cigital Touchpoints | Gary McGraw | 실천 포인트 | 없음 | BSI, 7가지 실천 포인트 |
| BSA SAFECode | BSA | 권고사항 | 없음 | 산업 협력, 실무 가이드 |
| KISA 가이드 | KISA | 규범적 | 없음 | 공공기관 의무, 47개 약점 |

## 추가 보충 학습: 정처기 보안 영역 핵심 정리

### E. 공개 취약점 데이터베이스와 보안 정보

**CVE (Common Vulnerabilities and Exposures)**

CVE는 공개적으로 알려진 보안 취약점에 고유 식별자를 부여하는 국제 표준 체계다.

```
CVE-2021-44228  (Apache Log4j RCE — Log4Shell)
형식: CVE-연도-순번

CVE-2023-44487  (HTTP/2 Rapid Reset Attack — DDoS)
CVE-2024-3094   (XZ Utils 백도어 — Supply Chain Attack)
CVE-2021-26855  (Microsoft Exchange ProxyLogon)
```

**NVD (National Vulnerability Database)**

미국 NIST가 운영하는 CVE 취약점 상세 정보 데이터베이스. CVSS 점수, 영향 범위, 해결 방법을 제공한다.

**KVD (Korea Vulnerability Database)**

KISA(한국인터넷진흥원)가 운영하는 국내 취약점 공개 채널.

### F. 정보보호 법령 체계

**국내 주요 보안 관련 법령**

| 법령 | 관할 부처 | 주요 내용 |
|------|---------|---------|
| 개인정보보호법 | 개인정보보호위원회 | 개인정보 수집·이용·파기 규정 |
| 정보통신망법 | 과학기술정보통신부 | 정보보호 의무, 침해 신고 |
| 전자서명법 | 과기정통부 | 전자 서명 법적 효력 |
| 전자금융거래법 | 금융위원회 | 금융거래 보안 요건 |
| 클라우드컴퓨팅법 | 과기정통부 | 클라우드 보안 기준 |
| 국가사이버안보법 | 국가정보원 | 국가 사이버보안 체계 |

**ISMS-P (정보보호 및 개인정보보호 관리체계) 인증**

KISA·과기정통부가 운영하는 한국 정보보호 관리체계 인증. 크게 3개 영역, 16개 분야, 80개 기준으로 구성된다:

- 관리체계 수립 및 운영 (16개 기준)
- 보호 대책 요구사항 (64개 기준)
- 개인정보 처리 단계별 요구사항

**ISMS-P 의무 인증 대상**

1. 연간 매출 또는 세입이 1,500억원 이상 정보통신서비스 제공자
2. 정보통신서비스 부문 전년도 매출 100억원 이상 또는 일일 평균 이용자 100만명 이상
3. 상급 종합병원, 대학교 등 개인정보보호 규정 대상 기관

### G. 보안 메트릭 및 KPI

**Secure SDLC 보안 측정 지표**

| 지표 | 측정 방법 | 목표 |
|------|---------|------|
| 취약점 탐지-수정 평균 시간 (MTTR) | SAST 발견 → 수정 완료 시간 | 7일 이내 |
| SAST 탐지 취약점 수 | 주간 SAST 실행 결과 | 주당 감소 추세 |
| Critical 취약점 미해결 수 | CVSS 9.0+ 미수정 | 0개 유지 |
| 보안 교육 이수율 | 개발자 전체 대비 이수 비율 | 100% 연간 |
| 침투 테스트 발견 취약점 수 | 연간 Pen Test 결과 | 연도별 감소 |
| 보안 결함 재발률 | 수정 후 동일 취약점 재발 | 0% 목표 |

**OWASP SAMM 측정 예시**

```
거버넌스 도메인 - 전략 및 메트릭 - 성숙도 2 목표:
□ 조직의 보안 상태를 추적·보고하는 KPI 정의
□ 임원 대상 보안 보고서 정기 제출
□ 보안 활동 ROI 측정 체계 수립
```

### H. 보안 설계 패턴

**주요 보안 설계 패턴**

| 패턴 | 설명 | 적용 예시 |
|------|------|---------|
| Privilege Separation | 권한 분리 | 웹 서버와 DB 별도 계정 실행 |
| Sandboxing | 격리 실행 환경 | 컨테이너, 가상머신 |
| Complete Mediation | 모든 접근 검증 | ACL 전수 검사 |
| Open Design | 알고리즘 공개, 키 비밀 | Kerckhoffs 원칙 |
| Least Privilege | 최소 권한 | DB 사용자별 최소 권한 |
| Defense in Depth | 다층 방어 | 방화벽+WAF+앱 검증 |
| Fail-Safe Defaults | 기본 거부 | 화이트리스트 정책 |
| Psychological Acceptability | 보안 인터페이스 편리성 | 2FA UX 개선 |

**Kerckhoffs 원칙 (케르크호프스 원칙)**

"암호 시스템의 보안은 알고리즘이 아닌 키의 비밀에 의존해야 한다." — 알고리즘은 공개해도 되지만 키는 비밀이어야 한다. AES가 공개 알고리즘임에도 안전한 이유다.

### I. 보안 아키텍처 검토 도구와 방법론

**아키텍처 위험 분석 (Architecture Risk Analysis)**

Gary McGraw의 Touchpoints 중 하나. 설계 단계 아키텍처 문서를 검토하여 잠재적 위험을 식별한다.

**검토 항목**

1. **신뢰 경계 (Trust Boundaries)**: 서로 다른 신뢰 수준의 컴포넌트 간 경계 확인
2. **데이터 흐름 (Data Flows)**: 민감 데이터가 어디서 어디로 흐르는지 추적
3. **진입점 (Entry Points)**: 시스템의 모든 진입점(API, 파일 업로드, 외부 연동)
4. **자산 (Assets)**: 보호해야 할 핵심 자산 식별 (개인정보, 영업비밀 등)

**위협 식별 후 DREAD 점수화 예시**

```
위협: "공격자가 로그인 API로 무차별 대입 공격 시도"

D(Damage): 계정 탈취 → 8점
R(Reproducibility): 누구나 시도 가능 → 9점
E(Exploitability): 기존 도구(Hydra) 사용 → 8점
A(Affected users): 모든 사용자 대상 → 9점
D(Discoverability): 공개된 API 엔드포인트 → 10점

DREAD 평균: (8+9+8+9+10)/5 = 8.8 → 높음(High)
→ 우선 완화 필요: Rate Limiting, 계정 잠금, CAPTCHA
```

## 연습문제

### 연습 1

STRIDE 모델에서 "Repudiation(부인)"이 침해하는 보안 속성은?

① 인증(Authentication)  ② 무결성(Integrity)  ③ 부인방지(Non-repudiation)  ④ 기밀성(Confidentiality)  ⑤ 가용성(Availability)

<details>
<summary>정답</summary>

③ 부인방지(Non-repudiation)

Repudiation은 자신이 수행한 행위를 부인하는 위협으로, 부인방지(Non-repudiation)를 침해한다. 감사 로그와 전자 서명이 주요 대응 방안이다.

</details>

### 연습 2

Secure SDLC에서 DAST(동적 분석)가 주로 적용되는 단계는?

① 요구사항 분석  ② 설계  ③ 구현  ④ 테스트  ⑤ 폐기

<details>
<summary>정답</summary>

④ 테스트

DAST는 실행 중인 애플리케이션을 외부에서 테스트하므로 실행 가능한 빌드가 필요하다. 따라서 테스트 단계에 적용한다. SAST는 구현 단계, Threat Modeling은 설계 단계에 적용한다.

</details>

### 연습 3

BSIMM(Building Security In Maturity Model)의 특징으로 옳은 것을 고르시오.

① 보안 활동의 규범적 기준을 제시한다  
② OWASP이 관리하는 오픈소스 모델이다  
③ 실제 기업의 보안 프로그램을 관찰·기록한 서술적 모델이다  
④ Microsoft가 내부 개발 프로세스 개선을 위해 만들었다  
⑤ 성숙도를 1~5 수준으로 평가한다

<details>
<summary>정답</summary>

③ 실제 기업의 보안 프로그램을 관찰·기록한 서술적 모델이다

BSIMM은 Synopsys가 다수 기업의 소프트웨어 보안 활동을 관찰·분석해 만든 서술적(descriptive) 모델로, 벤치마킹에 활용된다. 규범적 모델은 OWASP SAMM이다.

</details>

### 연습 4

다음 중 KISA 소프트웨어 개발보안 가이드 2024의 7대 보안 약점 카테고리를 모두 포함하는 것은?

① 입력검증·보안기능·시간및상태·에러처리·코드오류·캡슐화·API오용  
② 입력검증·보안기능·시간및상태·에러처리·코드오류·캡슐화·네트워크침해  
③ SQL인젝션·XSS·CSRF·명령어삽입·Path Traversal·버퍼오버플로우·권한상승  
④ 인증·접근제어·기밀성·무결성·가용성·부인방지·책임추적성  
⑤ 입력검증·암호화·인증·세션관리·접근제어·에러처리·로깅

<details>
<summary>정답</summary>

① 입력검증·보안기능·시간및상태·에러처리·코드오류·캡슐화·API오용

KISA 2024 가이드 7대 카테고리는 반드시 암기해야 한다. 네트워크 침해, SQL 인젝션 등은 개별 취약점이지 카테고리가 아니다.

</details>

### 연습 5

다음 중 "보안 왼쪽 이동(Shift Left Security)"의 핵심 목적으로 옳은 것은?

① 보안 팀을 개발 조직 왼편에 배치한다  
② 보안 검토를 배포 후 운영 단계에 집중시킨다  
③ 보안 결함을 개발 초기 단계에서 발견·수정하여 비용을 절감한다  
④ DAST를 SAST보다 먼저 수행한다  
⑤ 코드 품질보다 기능 구현을 우선시한다

<details>
<summary>정답</summary>

③ 보안 결함을 개발 초기 단계에서 발견·수정하여 비용을 절감한다

Shift Left Security는 개발 주기 타임라인에서 보안 활동을 왼쪽(초기)으로 앞당기는 개념으로, 운영 단계보다 설계·구현 단계에서 결함을 찾으면 수정 비용이 훨씬 낮다는 원리에 기반한다.

</details>

### 연습 6

SAST, DAST, IAST의 특징 중 IAST만의 특징으로 옳은 것은?

① 소스코드를 실행하지 않고 분석한다  
② 외부에서 공격자 관점으로 테스트한다  
③ 에이전트를 애플리케이션 내부에 삽입해 실행 중 모니터링한다  
④ 구현 단계에서 주로 적용된다  
⑤ 소스코드 없이도 적용 가능하며 퍼징 기법을 활용한다

<details>
<summary>정답</summary>

③ 에이전트를 애플리케이션 내부에 삽입해 실행 중 모니터링한다

IAST(Interactive AST)는 에이전트를 애플리케이션 런타임에 삽입해 내부에서 요청-응답 흐름을 모니터링하는 방식이다. ①은 SAST, ②는 DAST의 특징이다.

</details>

### 연습 8

다음 중 DevSecOps의 CI/CD 파이프라인에서 DAST를 수행하는 적절한 시점은?

① 코드 작성 시 IDE에서 실시간  ② 코드 커밋 후 즉시  ③ 테스트 환경 배포 후 실행 환경에서  ④ 소스코드 컴파일 직후  ⑤ 운영 배포 이전 소스코드 분석

<details>
<summary>정답</summary>

③ 테스트 환경 배포 후 실행 환경에서

DAST(동적 분석)는 실행 중인 애플리케이션을 대상으로 테스트하므로 배포 후 실행 환경에서 수행한다. CI/CD에서는 테스트 또는 스테이징 환경 배포 후 자동으로 실행한다. IDE에서 실시간은 SAST(정적), 코드 커밋 후 즉시도 SAST, 소스코드 분석은 SAST의 영역이다.

</details>

### 연습 9

다음 중 SBOM(Software Bill of Materials)의 주요 목적으로 옳은 것은?

① 소프트웨어 비용 산정  ② 소프트웨어 구성 컴포넌트의 취약점 추적·관리  ③ 소프트웨어 기능 명세 문서화  ④ 소프트웨어 성능 측정  ⑤ 소프트웨어 라이선스 비용 절감

<details>
<summary>정답</summary>

② 소프트웨어 구성 컴포넌트의 취약점 추적·관리

SBOM은 소프트웨어가 사용하는 모든 컴포넌트(라이브러리, 의존성) 목록으로, Log4Shell(CVE-2021-44228) 같은 공급망 취약점 발생 시 영향받는 시스템을 신속하게 식별·조치하는 데 활용된다. SLSA 프레임워크와 함께 소프트웨어 공급망 보안의 핵심 요소다.

</details>

### 연습 10

Kerckhoffs 원칙에 대한 설명으로 옳은 것은?

① 암호 시스템의 안전성은 알고리즘을 비밀로 유지하는 데 있다  
② 암호 시스템의 안전성은 키의 비밀에 있으며 알고리즘은 공개해도 된다  
③ 암호화 키는 알고리즘과 함께 반드시 비밀로 유지해야 한다  
④ 모든 암호 알고리즘은 오픈소스로 공개해야 한다  
⑤ 알고리즘과 키 모두 공개해도 안전한 암호 시스템을 설계해야 한다

<details>
<summary>정답</summary>

② 암호 시스템의 안전성은 키의 비밀에 있으며 알고리즘은 공개해도 된다

Kerckhoffs 원칙: "암호 시스템의 보안은 알고리즘이 공개되어도 키가 비밀로 유지되는 한 안전해야 한다." AES 알고리즘이 완전 공개됨에도 불구하고 키를 모르면 복호화가 불가능한 것이 이 원칙의 실천 예다.

</details>

### 연습 7

다음 중 Threat Modeling 프로세스의 올바른 순서는?

① 위협 완화 → 다이어그램 작성 → 위협 식별 → 검증  
② 다이어그램 작성 → 위협 식별 → 위협 완화 → 검증  
③ 위협 식별 → 다이어그램 작성 → 검증 → 위협 완화  
④ 검증 → 위협 식별 → 다이어그램 작성 → 위협 완화  
⑤ 다이어그램 작성 → 위협 완화 → 위협 식별 → 검증

<details>
<summary>정답</summary>

② 다이어그램 작성 → 위협 식별 → 위협 완화 → 검증

Threat Modeling의 표준 4단계: ①DFD 등 다이어그램 작성(시스템 경계 정의) → ②STRIDE로 위협 식별 → ③위협별 완화 방안 설계 → ④완화의 적절성 검증. 시스템을 먼저 시각화한 후 위협을 찾는다.

</details>

---

## 부록 B. 심화 개념 정리

### B-1. OWASP SAMM 2.0 실무 적용 가이드

OWASP SAMM(Software Assurance Maturity Model)은 소프트웨어 보안 프로그램의 성숙도를 측정하고 개선하는 프레임워크다. SAMM 2.0은 5대 비즈니스 기능(Governance, Design, Implementation, Verification, Operations)과 15개 보안 실천(Security Practice)으로 구성된다.

| 비즈니스 기능 | 보안 실천 영역 | L1 성숙도 | L2 성숙도 | L3 성숙도 |
|---|---|---|---|---|
| Governance | 전략 및 지표 | 보안 책임자 지정 | KPI 측정 | 조직 전체 거버넌스 |
| Governance | 정책 및 컴플라이언스 | 기본 정책 수립 | 컴플라이언스 검토 | 자동화된 컴플라이언스 |
| Governance | 교육 및 지도 | 기초 보안 교육 | 역할별 심화 교육 | 멘토링·챔피언 제도 |
| Design | 위협 모델링 | 임시 위협 평가 | 표준 위협 모델링 | 자동화 Threat Model |
| Design | 보안 요구사항 | 보안 요구사항 식별 | 정형화된 요구사항 | 요구사항 자동 생성 |
| Implementation | 보안 빌드 | 기본 의존성 관리 | SBOM 생성 | 공급망 보안 자동화 |
| Implementation | 보안 배포 | 비밀 정보 관리 | 보안 파이프라인 | 완전 자동화 배포 |
| Verification | 아키텍처 검토 | 체크리스트 검토 | 전문가 보안 검토 | 지속적 아키텍처 감사 |
| Verification | 요구사항 기반 테스팅 | 기능 보안 테스트 | SAST/DAST 자동화 | 완전 자동화 테스팅 |
| Operations | 취약점 관리 | 패치 관리 | 취약점 추적 | 자동 치료 파이프라인 |

**SAMM 평가 방법론**: 각 실천 영역별로 L1→L2→L3 단계를 순차적으로 달성해야 하며, 상위 레벨 활동은 하위 레벨 활동을 모두 포함한다. 기업은 현재 성숙도를 평가하고 목표 성숙도를 설정하여 로드맵을 수립한다.

### B-2. BSIMM(Building Security In Maturity Model) 심화

BSIMM은 실제 기업들의 보안 활동을 관찰·측정하여 도출한 **기술적(Descriptive)** 모델이다. 처방적(Prescriptive) 모델인 SAMM과 대조된다.

**BSIMM 12 주요 통계(2021년)**:
- 조사 대상: 130개 이상 기업
- 9개 소프트웨어 보안 그룹(SSG)의 평균 규모: 개발자 2,850명당 보안 전문가 1명
- 가장 많이 수행하는 활동: 취약점 스캔(SFD), 소프트웨어 인벤토리 관리
- 최고 성숙도 기업 공통 활동: 공격 모델 구축, 악용 사례(Abuse Case) 정의

**BSIMM 12 도메인 구조**:

```
BSIMM 12 Framework
├── Governance (거버넌스)
│   ├── Strategy & Metrics (전략·지표) — 활동 SM1~SM9
│   ├── Compliance & Policy (컴플라이언스·정책) — 활동 CP1~CP5
│   └── Training (교육) — 활동 T1~T6
├── Intelligence (인텔리전스)
│   ├── Attack Models (공격 모델) — 활동 AM1~AM10
│   ├── Security Features & Design (보안 기능·설계) — 활동 SFD1~SFD5
│   └── Standards & Requirements (표준·요구사항) — 활동 SR1~SR8
├── SSDL Touchpoints (SSDL 터치포인트)
│   ├── Architecture Analysis (아키텍처 분석) — 활동 AA1~AA5
│   ├── Code Review (코드 리뷰) — 활동 CR1~CR8
│   └── Security Testing (보안 테스팅) — 활동 ST1~ST11
└── Deployment (배포)
    ├── Penetration Testing (침투 테스팅) — 활동 PT1~PT5
    ├── Software Environment (소프트웨어 환경) — 활동 SE1~SE9
    └── Configuration Management & Vulnerability Management (설정·취약점 관리) — 활동 CMVM1~CMVM8
```

### B-3. Microsoft SDL 13개 실천(SDL Practices) 상세

Microsoft Security Development Lifecycle의 13가지 필수 실천을 단계별로 정리한다.

| 단계 | SDL 실천 | 핵심 활동 | 산출물 |
|---|---|---|---|
| 교육 | 핵심 보안 교육 | 개발팀 보안 교육 연 1회 | 교육 이수 기록 |
| 요구사항 | 보안 요구사항 수립 | 보안 목표, 버그 기준 설정 | 보안 요구사항 문서 |
| 요구사항 | 품질 관문 수립 | 최소 보안 기준(Bug Bar) 정의 | Bug Bar 문서 |
| 설계 | 공격 표면 분석 | 진입점(Entry Point) 최소화 | 공격 표면 문서 |
| 설계 | 위협 모델링 | STRIDE 기반 위협 식별 | Threat Model 문서 |
| 구현 | 승인된 도구 사용 | 검증된 라이브러리, 컴파일러 플래그 | 도구 승인 목록 |
| 구현 | 금지 함수 교체 | strcpy→strcpy_s, gets→gets_s | 금지 함수 목록 |
| 구현 | 정적 코드 분석 | SAST 도구 자동화 | SAST 결과 보고서 |
| 검증 | 동적 테스팅 | Fuzzing, DAST 테스팅 | DAST 결과 보고서 |
| 검증 | 공격 표면 검토 | 최종 공격 표면 확인 | 공격 표면 검토서 |
| 검증 | 취약점 관리 | CVE 모니터링, 패치 계획 | 취약점 추적 목록 |
| 릴리스 | 보안 대응 계획 수립 | PSIRT(보안 대응팀) 구성 | 대응 계획서 |
| 릴리스 | 최종 보안 검토 | FSR(Final Security Review) | FSR 승인서 |

### B-4. CVSS 3.1 점수 계산 방법

CVSS(Common Vulnerability Scoring System) 3.1의 기본 점수(Base Score) 계산 요소:

**공격 벡터(Attack Vector)**:
- N(Network) = 0.85: 원격 네트워크에서 공격 가능
- A(Adjacent) = 0.62: 인접 네트워크(LAN, Bluetooth)
- L(Local) = 0.55: 로컬 접근 필요
- P(Physical) = 0.20: 물리적 접근 필요

**공격 복잡도(Attack Complexity)**:
- L(Low) = 0.77: 반복 가능한 공격, 특별 조건 없음
- H(High) = 0.44: 특수 조건이나 변수 필요

**권한 필요(Privileges Required)**:
- N(None) = 0.85: 권한 불필요
- L(Low) = 0.62: 기본 사용자 권한
- H(High) = 0.50: 관리자 권한

**사용자 상호작용(User Interaction)**:
- N(None) = 0.85: 상호작용 불필요
- R(Required) = 0.62: 피해자 행동 필요

**영향 범위(Scope)**:
- U(Unchanged): 취약한 컴포넌트만 영향
- C(Changed): 다른 컴포넌트까지 영향

**기밀성·무결성·가용성 영향**:
- N(None) = 0.00 / L(Low) = 0.22 / H(High) = 0.56

**CVSS 점수 해석**:

| 점수 범위 | 심각도 | 대응 우선순위 |
|---|---|---|
| 9.0 ~ 10.0 | 위험(Critical) | 즉시 패치(24시간 이내) |
| 7.0 ~ 8.9 | 높음(High) | 긴급 패치(7일 이내) |
| 4.0 ~ 6.9 | 보통(Medium) | 정기 패치(30일 이내) |
| 0.1 ~ 3.9 | 낮음(Low) | 위험 수용 또는 다음 릴리스 |
| 0.0 | 없음(None) | 해당 없음 |

### B-5. 보안 아키텍처 패턴 심화

**다층 방어(Defense in Depth) 구현 예시**:

```
인터넷
    │
    ▼
[WAF — Web Application Firewall]
    │  SQL Injection, XSS, CSRF 차단
    ▼
[네트워크 방화벽]
    │  포트·프로토콜 필터링
    ▼
[DMZ — 비무장지대]
    │
    ├─ [Web Server] — TLS 종료, 정적 파일 서비스
    │       │
    ▼       ▼
[Application Firewall / IDS·IPS]
    │  이상 트래픽 탐지
    ▼
[App Server — 내부 네트워크]
    │  인증·인가, 비즈니스 로직
    ▼
[DB 방화벽]
    │  쿼리 감사, 접근 제어
    ▼
[Database Server]
    │  암호화 저장, 감사 로그
    ▼
[Backup / HSM]
    암호화 키 분리 보관
```

**Zero Trust 구현 원칙 6가지**:
1. **명시적 검증(Verify Explicitly)**: 모든 요청에 ID, 위치, 장치 상태, 서비스/워크로드를 기반으로 검증
2. **최소 권한 접근(Least Privileged Access)**: JIT(Just-In-Time)/JEA(Just-Enough-Access) 기반 권한 부여
3. **침해 가정(Assume Breach)**: 이미 침해된 것으로 가정하고 피해 반경(Blast Radius) 최소화
4. **마이크로 세그멘테이션**: 네트워크를 소규모 구역으로 분리하여 내부 이동(Lateral Movement) 방지
5. **지속적 모니터링**: 실시간 행동 분석, 이상 탐지
6. **자동화된 대응**: SOAR(Security Orchestration, Automation and Response) 통합

**참고 표준**:
- NIST SP 800-207: Zero Trust Architecture
- Microsoft Zero Trust: Identity, Endpoints, Applications, Data, Infrastructure, Networks 6대 pillar
- Google BeyondCorp: 물리적 위치가 아닌 ID·디바이스 상태 기반 접근 제어
