# 정처기(정보처리기사) 필기 토픽 L3 합성 가이드

> Spec E (`docs/superpowers/specs/2026-04-25-정처기-필기-design.md`) 기준.
> 1 토픽 = 출제기준 1 세세항목. 풀 L3 깊이, 60-100 KB.

## 기본 원칙

- 정처기 필기 시험 (5과목 100문제 객관식 2시간30분) 대비 학습 자료 작성
- 정처산기 매칭 시 그 본문을 starting point 로 활용 (옵션 C′)
- 모든 기출은 **변형** ("공식 출제기준 X-Y-Z-W 기반 변형" 표기), 직접 인용 0건
- Mermaid 다이어그램 1-3개 권장 (단순 정의 토픽 면제)
- 모든 코드는 실행 가능한 형태 (SQL, Java, JavaScript, Python 등)

## 입력

| 변수 | 의미 |
|------|------|
| `topic_meta` | `work/jeongcheogi_topics.yaml` 의 entry — 4-level 번호, 항목명, slug, prev/next, related_jeongcheosangi |
| `related_sangi_content` | `related_jeongcheosangi` 의 첫 slug → `docs/정처산기/필기/*/{slug}.md` 본문 (있으면) |
| `cross_link_overlap` | `'full'` / `'partial'` / `'none'` (work/jeongcheogi_cross_link_map.yaml 참조) |
| `sources` | `work/sources_library.yaml` 의 관련 자료 (45개 중 applicable) |
| `chuljei` | `ref/정처기_출제기준.md` 의 해당 부분 |

## 출력

### 파일 위치

`docs/정처기/필기/{과목번호}_{과목명}/{slug}.md`

예: `docs/정처기/필기/01_소프트웨어설계/1_1_1_1_플랫폼_기능_분석.md`

### Frontmatter (필수, 모든 필드 채움)

```yaml
---
title: "{세세명}"
subject: "정처기"
track: "필기"
대영역번호: {N}
대영역: "{과목명, 예: 소프트웨어설계}"
중영역번호: {N}
중영역: "{주요항목명, 예: 요구사항 확인}"
세부번호: {N}
세부명: "{세부항목명, 예: 현행 시스템 분석}"
세세번호: {N}
세세명: "{세세항목명, 예: 플랫폼 기능 분석}"
slug: "{slug}"
prev: "{prev_slug or null}"
next: "{next_slug or null}"
related_jeongcheosangi: ["{sangi_slug}", ...]
related: []
last_updated: "2026-04-25"
---
```

⚠️ **주의**:
- `대영역` / `중영역` 은 **명 suffix 없음** (schema 일치)
- `세부명` / `세세명` 은 **명 suffix 있음** (schema 일치)
- `prev`, `next` 가 null 일 때는 yaml `null` (문자열 "null" 아님)

### 본문 (7섹션 표준)

#### 1. 학습 목표

3-5 개 "~할 수 있다" 형태. 정처기 객관식 정답 식별 관점.

```markdown
## 1. 학습 목표

- ~의 개념을 설명할 수 있다.
- ~과 ~을 구분할 수 있다.
- ~의 작동 원리를 그림으로 표현할 수 있다.
- ~ 출제 패턴 (~ 형식 함정) 을 식별할 수 있다.
```

#### 2. 개념 이해

기본 정의·분류·역사적 맥락. 정처산기 starting point 사용 시 표기.

(L0-L1 깊이, 5-10 KB)

```markdown
## 2. 개념 이해

> (정처산기 [{sangi_slug}](/jeongcheosangi/pilgi/{sangi_slug}) 기반 + 정처기 출제 보강)

### 2.1 정의

...

### 2.2 분류

...

### 2.3 역사 / 표준
...
```

(starting point 없으면 위 quote 블록 생략)

#### 3. 심화

작동 원리·내부 구조·표준·수식.

(L2 깊이, 10-20 KB)

````markdown
## 3. 심화

### 3.1 작동 원리

```mermaid
flowchart LR
  A --> B
  B --> C
```

### 3.2 내부 구조

...
````

#### 4. 실무 적용

실제 사용 예시·코드·다이어그램·도구·trade-off. Mermaid 1-3개 권장.

(L3 깊이, 15-25 KB)

````markdown
## 4. 실무 적용

### 4.1 실제 사용 예시

...

### 4.2 코드 예시

```java
// 또는 SQL, Python, JavaScript ...
```

### 4.3 도구 비교 / Trade-off

| 도구 | 장점 | 단점 |
|------|------|------|
| ... | ... | ... |
````

#### 5. 오개념 정복

자주 헷갈리는 개념 비교 (3-5개). 정처기 객관식 함정 패턴.

```markdown
## 5. 오개념 정복

### 오개념 1: ~ vs ~ 헷갈림

❌ 잘못된 이해: ...
✅ 정확한 구분: ...
🎯 출제 함정: 객관식에서 ~로 자주 출제됨.

### 오개념 2: ...
```

#### 6. 기출·변형 문제

8-12 개 객관식 5지선다 + 정답 + 해설. 모든 문제 출처 표기.

```markdown
## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 1-1-1-1 기반)

다음 중 ~로 옳은 것은?

1. ...
2. ...
3. ...
4. ...
5. ...

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: ...

</details>

### 문제 2 (변형, 공식 출제기준 1-1-1-1 기반)
...
```

#### 7. 출제 트렌드 분석 (Spec E 신규 섹션)

```markdown
## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 / 중빈도 / 저빈도 / 신규 — (정성적 추정)
- **2025년**: ...
- **2026년 (적용 회차)**: ...

### 7.2 출제 형식 변화

- 단순 정의형 → 시나리오 기반 응용형 추세 (예시)
- ~ 키워드는 ~ 회차부터 등장

### 7.3 향후 예상

- 신기술 영역 (블록체인·AI 등) 비중 증가 예상
- ~ 표준 (예: ISO 27001) 인용 가능성

### 7.4 학습 우선순위

- **★★★ 최우선**: ... (시험 직전 반드시 암기)
- **★★ 권장**: ...
- **★ 보조**: ...
```

⚠️ §7 의 빈도/변화/예상은 **정성적 추정** 이므로 본문에 "(추정)" 명시. 단정적 표현 금지.

### 키워드 체크리스트 (섹션 6 직후 또는 7 직전 위치)

30-80 개 키워드. 시험 직전 암기용.

```markdown
## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| 플랫폼 기능 분석 | 시스템 운영체제·미들웨어 등 인프라 능력 평가 |
| ... | ... |
```

### 연습문제 (섹션 7 후)

5-10개 + `<details>` 정답 감춤. 객관식 또는 단답형.

```markdown
## 연습문제

### 연습 1

...

<details>
<summary>정답</summary>

...

</details>
```

## 품질 invariants (자가 검증)

- [ ] 토픽 크기 60-100 KB (5과목 보안 영역만 110 KB까지 OK)
- [ ] 7섹션 모두 존재 (`## 1.` ~ `## 7.`)
- [ ] frontmatter 모든 필수 필드 (위 schema)
- [ ] Mermaid 블록 ≥1 (단순 정의 토픽 면제)
- [ ] 직접 기출 인용 0 (특정 회차·연도 인용 금지)
- [ ] 모든 객관식 문제에 "(변형, 공식 출제기준 X-Y-Z-W 기반)" 표기
- [ ] 키워드 체크리스트 30-80개
- [ ] 연습문제 5-10개 + 정답 `<details>` 감춤
- [ ] 정처산기 starting point 사용 시 본문에 quote 블록 표기

## 자료 참조 우선순위

1. `chuljei` (`ref/정처기_출제기준.md`) 의 해당 토픽 부분 — **필수**
2. `related_sangi_content` (있으면 starting point) — 정처산기 70 토픽
3. `sources` (`work/sources_library.yaml`) — 45개 자료
   - 5과목 보안: KISA Secure Coding, OWASP Top 10, ISO/IEC 27001
   - 5과목 신기술: NIA 빅데이터 가이드
   - 2과목 품질: ISO/IEC 25010
   - 4과목 네트워크: TTA IPv6
   - 3과목 DB: KOSA 데이터 표준
4. **Web search** (필요시, 출제 트렌드·신기술 최신 정보)

## 정처기-only 가이드

- 객관식 5지선다 형식 우선 (실기와 다름)
- "~로 옳은 것은?", "~가 아닌 것은?", "~를 모두 고른 것은?" 형식 적극 활용
- 5과목 보안 영역: KISA Secure Coding + OWASP Top 10 우선 인용
- 신기술 영역 (블록체인, AI, 빅데이터): 출제 트렌드 §7 강화
- 5과목 토픽은 110 KB 까지 허용 (다른 과목은 100 KB 상한)

## 정처산기 누락 발견 시

작성 중 starting point 정처산기 토픽에 빠진 내용 발견하면 (예: C 의 `long long` 8바이트, 포인터, 메모리 정렬 등):

→ `work/jeongcheosangi_v3_backlog.md` 파일에 다음 형식으로 append:

```markdown
- [ ] **{sangi_slug}**: 누락된 내용 — {짧은 설명}. 정처기 토픽 {slug} 에서 발견.
```

backlog patch 는 Spec E 완료 후 사용자 결정에 따라 처리.

## 커밋 규약 (작업 완료 시)

```bash
git add docs/정처기/필기/{과목폴더}/{slug}.md
git commit -m "Spec E s{batch}/{slug}: L3 보강 — development"
```

**`Co-Authored-By: Claude` 라인 절대 금지** (사용자 정책).
