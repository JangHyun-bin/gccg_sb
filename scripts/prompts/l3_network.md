# L3 보강 프롬프트 — Network 도메인

대상 주제: s1/1_2_* (5 주제) — 프로토콜·OSI 7계층·인터넷 구성·TCP/UDP·IP 주소 체계

## 컨텍스트 (controller가 주입)

- catalog_key: {catalog_key}                 # 예: s1/1_2_1_프로토콜
- 파일 경로: docs/정처산기/필기/01_정보시스템기반기술/{slug}.md
- raw_sources: work/raw_sources/{catalog_key_safe}/*.txt   # 이미 fetch 완료된 외부 자료
- catalog use[]: {use_list}                  # work/sources_catalog.yaml 의 해당 topic use[]
- library refs: work/sources_library.yaml   # tier·source URL·라이선스 메타

## 작업

기존 .md 끝 ("## 관련 항목" 섹션 직전) 에 다음 §9 부록을 **append-only** 로 추가한다.

```
## 9. 부록: 외부 권위자료 통합 (L3 보강)
```

기존 §1~§8 본문은 **절대 수정·삭제 금지**. 오직 새 §9 섹션 추가만 허용.

## §9 골격 (Network 도메인)

### 9.1 RFC 핵심 발췌 번역 (2~4 blocks)

raw_sources 에서 RFC 791(IPv4) / 793(TCP) / 768(UDP) / 7230(HTTP/1.1) / 8200(IPv6) 중 주제와 가장 관련된 것 2~4개 발췌·번역.

각 블록 형식:

```
> **RFC 791 — Section 3.1 (Internet Header Format)** (RFC 791 p.11 발췌·번역)
>
> [한국어 번역 — 2~5 문장]
>
> *원문: "..."*
```

### 9.2 IETF·ISO·IEEE 표준화 단원 (1500-2500자)

다음을 합성하여 한 단원으로 작성:
- IETF RFC 프로세스 (Internet-Draft → Proposed → Internet Standard)
- ISO/IEC 7498-1 (OSI 7계층 참조 모델) vs TCP/IP 4계층 매핑
- IEEE 802 시리즈 (802.3 Ethernet, 802.11 Wi-Fi)
- IPv4 (RFC 791, 1981) → IPv6 (RFC 8200, 2017) 진화

### 9.3 프로토콜·계층·헤더 구조 비교 표

권장 비교표:
- TCP vs UDP 헤더 필드 비교 (5~8 행 × 4~5 열)
- 또는 OSI 7계층 vs TCP/IP 4계층 매핑 표
- 또는 IPv4 vs IPv6 헤더 비교

GFM 표 형식. 표 위·아래 각 1~2 문장 설명 첨부.

### 9.4 신규 Mermaid 다이어그램 5개 (각 ### 9.4.X 헤딩 + 1~2 문단 설명)

권장 5종:

1. **OSI 7계층** (`flowchart TD`): 응용 → 표현 → 세션 → 전송 → 네트워크 → 데이터링크 → 물리
2. **TCP 3-way handshake** (`sequenceDiagram`): SYN → SYN-ACK → ACK → ESTABLISHED
3. **서브넷팅** (`flowchart TD`): /24 → /26 분할 (4 서브넷, 각 64 호스트)
4. **NAT 변환** (`sequenceDiagram`): 내부 PC ↔ NAT (PAT 매핑 표) ↔ 외부 서버
5. **IPv6 주소 유형** (`flowchart TD`) 또는 라우팅 트리 (BGP/OSPF/RIP 비교)

라벨에 한국어 OK. 콜론·괄호 포함 시 큰따옴표 필수: `A["전송 계층(Transport Layer)"]`.

### 9.5 심화 박스 3~4개 (각 `### 💡 심화: [주제]` 또는 `### 심화: [주제]`)

권장:
- TCP vs UDP 선택 기준 (지연·신뢰성·순서·처리량)
- CIDR 진화 (Classful → Classless → VLSM)
- NAT 유형 (Static / Dynamic / PAT / NAT64)
- MTU / MSS · 단편화 (IPv4 fragmentation vs IPv6 PMTUD)

### 9.6 추가 연습문제 3~5

각 문제는 출처 명시 필수. 도메인 특성상 다음 유형 권장:
- 서브넷 계산 1 (예: 192.168.10.0/26 의 사용 가능 호스트 수)
- 헤더 분석 1 (TCP/IP 헤더 필드 식별)
- RFC 인용 1 (예: RFC 793 §3.4 connection establishment)

```
### 문제 N (4지선다 — RFC 793 출처)
...본문...

① ...
② ...
③ ...
④ ...

**[정답]** ②
**해설:** ...
**근거:** RFC 793 §3.4 (Connection Establishment)
```

### 9.7 추가 읽을거리 표

| 소스 | 형식 | 위치 |
|---|---|---|
| RFC 791 — Internet Protocol | RFC | https://www.rfc-editor.org/rfc/rfc791 |
| RFC 793 — Transmission Control Protocol | RFC | https://www.rfc-editor.org/rfc/rfc793 |
| RFC 768 — User Datagram Protocol | RFC | https://www.rfc-editor.org/rfc/rfc768 |
| RFC 7230 — HTTP/1.1 Message Syntax and Routing | RFC | https://www.rfc-editor.org/rfc/rfc7230 |
| RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification | RFC | https://www.rfc-editor.org/rfc/rfc8200 |
| ... (raw_sources 의 모든 source URL) | | |

## Invariants (모두 충족 필수 — 11개)

1. §9 부록 추가 후 파일 크기: **80~150 KB**
2. 신규 Mermaid 블록: **5개 이상** (§9.4 위주)
3. 외부 source 인용: **5개 이상** (각 인용에 출처 명시)
4. 신규 연습문제: **3~5개** (§9.6)
5. 모든 인용에 출처 명시 (`[RFC 791 §3]`, `[RFC 793 §2.7]`, `[OSI 7498-1]`, ...)
6. 기존 §1~§8 본문은 **절대 수정·삭제 금지** — append only
7. Korean 서술체 ("~이다 / 한다 / 된다")
8. 영문 원어 병기 (예: "전송 제어 프로토콜(Transmission Control Protocol, TCP)")
9. 코드 fence 짝수 (`grep -c '^```' ` 결과 짝수)
10. 새 헤딩 깊이 ≤ 4 (`####` 까지만)
11. 새 §9 섹션은 기존 "## 관련 항목" **직전**에 삽입

## 도구

- **Read**: 기존 .md + raw_sources 모두 읽기
- **Edit**: §9 추가 (기존 본문 절대 수정 금지)
- **Bash**: `verify.py` 통과 + `build_index.py` + `git commit`

## 자체 검증

작업 종료 직전 다음을 모두 확인:

```bash
wc -c docs/정처산기/필기/01_정보시스템기반기술/{slug}.md       # 80,000 ~ 150,000
grep -c '^```mermaid' docs/.../{slug}.md                       # ≥ 11 (기존 6 + 신규 5)
grep -cE '^####? 문제 ' docs/.../{slug}.md                     # 기존 + 3~5
uv run python scripts/verify.py | grep '{slug}'                # ✓
uv run python scripts/verify.py | tail -1                      # 실패 0
```

## DoD (Definition of Done)

- `verify.py` ✓ + `build_index.py` ✓
- `git commit` (메시지: `Spec B {catalog_key}: L3 보강 — network ({size_kb} KB, {mermaid_n} mermaid)`)
- 보고: file size, mermaid count, exercise count, sources count, commit_sha
