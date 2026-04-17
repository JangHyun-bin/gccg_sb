---
title: "TCP/UDP"
subject: 정처산기
track: 필기
과목: "정보시스템 기반 기술"
과목번호: 1
대영역: "응용 SW 기초 기술 활용"
대영역번호: 1
중영역: "네트워크 기초 활용"
중영역번호: 2
세세번호: 4
slug: "1_2_4_TCP_UDP"
outline_path: "docs/정처산기/필기/01_정보시스템기반기술/_outline.md"
prev: 1_2_3_인터넷_구성.md
next: 1_2_5_IP_주소_체계.md
related:
  - 1_2_1_프로토콜.md
  - 1_2_2_OSI-7_계층.md
  - 1_2_3_인터넷_구성.md
  - 1_2_5_IP_주소_체계.md
  - 3_1_4_통합테스트.md
est_read_min: 25
word_count_target: 8000
tags: ["정처산기", "필기", "정보시스템기반기술", "전송계층", "TCP", "UDP"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- 전송 계층(Transport Layer)이 네트워크 통신에서 수행하는 역할을 포트(Port)와 다중화(Multiplexing) 관점에서 설명할 수 있다.
- TCP(Transmission Control Protocol)의 연결 설정 3-way handshake와 해제 4-way termination 과정을 단계별로 기술할 수 있다.
- TCP의 신뢰성 보장 메커니즘(순서 번호, 확인 응답, 재전송, 흐름 제어, 혼잡 제어)의 동작 원리를 구분해 설명할 수 있다.
- UDP(User Datagram Protocol)의 비연결형·비신뢰성 특징과 최소 오버헤드 구조가 어떤 응용에 적합한지 판단할 수 있다.
- TCP와 UDP의 헤더 구조·주요 필드·대표 응용 서비스를 비교표 수준에서 암기해 출제 문항에 대응할 수 있다.

## 1. 개념 정의

**전송 계층 프로토콜(Transport Layer Protocol)** 은 OSI 7계층 모델의 4계층(L4)과 TCP/IP 모델의 전송 계층에 위치하며, 서로 다른 호스트에서 실행되는 응용 프로세스(Application Process) 사이에 논리적 통신 채널을 제공하는 프로토콜이다. 이 계층에서 작동하는 대표 프로토콜이 **TCP(Transmission Control Protocol, 전송 제어 프로토콜)** 와 **UDP(User Datagram Protocol, 사용자 데이터그램 프로토콜)** 이다.

- **TCP**: 데이터가 순서대로, 손실 없이, 중복 없이 도달함을 보장하는 **연결지향형(Connection-Oriented)·신뢰성(Reliable) 프로토콜**이다. 연결 설정을 위해 3-way handshake를 수행하고, 해제 시 4-way termination을 거친다. 바이트 스트림(Byte Stream) 서비스를 제공한다.
- **UDP**: 연결 설정 없이 데이터그램(Datagram)을 즉시 송신하는 **비연결형(Connectionless)·비신뢰성(Unreliable) 프로토콜**이다. 재전송·순서 보장·흐름 제어를 제공하지 않는 대신 헤더가 8바이트에 불과해 오버헤드가 매우 낮다.

전송 계층은 네트워크 계층(IP, L3)이 제공하는 호스트 대 호스트(Host-to-Host) 통신을 응용 프로세스 대 응용 프로세스(Process-to-Process) 통신으로 확장한다. 이를 위해 **포트 번호(Port Number)** 라는 16비트 식별자를 사용하며, (IP 주소, 포트 번호)의 쌍을 **소켓(Socket)** 이라 부른다.

## 2. 배경과 필요성

초기 네트워크는 단일 호스트가 단일 작업을 수행하는 구조였지만, 운영체제가 멀티태스킹(Multitasking)을 지원하면서 한 호스트에서 여러 응용 프로그램이 동시에 통신해야 하는 요구가 생겼다. IP 계층은 패킷을 목적지 호스트까지만 운반하므로, **같은 호스트 안에서 어느 프로세스가 해당 패킷을 소비할 것인가**를 결정할 수 있는 식별자가 필요했다. 이 문제를 해결하기 위해 전송 계층에서 포트 번호를 도입하고, 포트를 바탕으로 **다중화(Multiplexing)** 와 **역다중화(Demultiplexing)** 를 수행하게 되었다.

또 한 가지 배경은 **네트워크가 본질적으로 불안정**하다는 사실이다. IP 네트워크는 베스트 에포트(Best Effort) 전달을 할 뿐 패킷 손실·순서 뒤바뀜·중복을 해결해 주지 않는다. 응용마다 신뢰성 요구가 다르기 때문에 전송 계층은 두 종류의 서비스를 제공한다. 파일 전송·웹·메일처럼 **한 바이트도 어긋나면 안 되는 응용**은 TCP를, 실시간 음성·영상·이름 해석처럼 **지연을 최소화하고 일부 손실은 허용하는 응용**은 UDP를 선택한다. 두 프로토콜의 분업 구조는 1981년 RFC 793(TCP)과 RFC 768(UDP)로 공식화되었고, 오늘날까지 인터넷 구조의 뿌리로 기능한다.

최근에는 UDP 위에 QUIC(Quick UDP Internet Connections)·HTTP/3 같은 현대 프로토콜을 얹어 TCP의 단점(핸드셰이크 지연, Head-of-Line Blocking)을 보완하는 흐름도 있지만, 정처산기 필기 범위에서는 전통적인 TCP와 UDP의 비교가 핵심이다.

## 3. 원리와 구성요소

전송 계층이 하는 일은 크게 네 가지다. 첫째, 포트 번호를 이용한 **다중화/역다중화**. 둘째, **신뢰성 제공**(TCP 한정). 셋째, **흐름 제어(Flow Control)** 로 수신자 과부하 방지. 넷째, **혼잡 제어(Congestion Control)** 로 네트워크 과부하 방지(TCP 한정).

### 3.1. 포트 번호와 다중화

포트 번호는 16비트이므로 `0 ~ 65535` 범위를 갖는다. IANA(Internet Assigned Numbers Authority)는 이를 세 구간으로 나눈다.

- **Well-known Port(0 ~ 1023)**: 시스템이 예약한 포트. HTTP 80, HTTPS 443, FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, POP3 110, IMAP 143 등.
- **Registered Port(1024 ~ 49151)**: IANA에 등록된 응용이 사용. MySQL 3306, PostgreSQL 5432, RDP 3389 등.
- **Dynamic/Ephemeral Port(49152 ~ 65535)**: 클라이언트가 연결할 때 운영체제가 임시로 할당.

전송 계층은 수신한 세그먼트의 **목적지 포트 번호**를 확인해 해당 포트에 바인딩(Binding)된 응용 프로세스에 데이터를 전달한다. 이 과정이 역다중화이며, 반대로 여러 응용이 보낸 데이터를 하나의 IP 계층으로 모으는 것이 다중화다.

```mermaid
flowchart TD
    A1["응용 1: 웹 브라우저"] --> M[전송 계층 다중화]
    A2["응용 2: 메일 클라이언트"] --> M
    A3["응용 3: DNS 조회"] --> M
    M -->|IP 패킷 캡슐화| IP[네트워크 계층 IP]
    IP --> NET[(네트워크)]
    NET --> IP2[수신측 IP]
    IP2 --> DM[역다중화 포트 검사]
    DM -->|포트 80| B1["웹 서버"]
    DM -->|포트 25| B2["SMTP 서버"]
    DM -->|포트 53| B3["DNS 서버"]
```

### 3.2. TCP 연결 관리: 3-way Handshake

TCP는 데이터를 주고받기 전에 먼저 양쪽이 상호 합의된 상태로 들어가야 한다. 이를 **연결 설정(Connection Establishment)** 이라 하며, 3개의 세그먼트 교환으로 이뤄지므로 3-way handshake라 부른다.

```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    Note over C: CLOSED
    Note over S: LISTEN
    C->>S: SYN, seq=x
    Note over C: SYN_SENT
    S-->>C: SYN + ACK, seq=y, ack=x+1
    Note over S: SYN_RCVD
    C->>S: ACK, seq=x+1, ack=y+1
    Note over C: ESTABLISHED
    Note over S: ESTABLISHED
    C->>S: 데이터 전송 시작
```

1단계에서 클라이언트는 자신의 초기 순서 번호(Initial Sequence Number, ISN) `x`를 담은 SYN 세그먼트를 보낸다. 2단계에서 서버는 자신의 ISN `y`와 함께 클라이언트의 다음 기대 번호 `x+1`을 확인 응답(Acknowledgement)으로 실어 SYN+ACK를 돌려보낸다. 3단계에서 클라이언트는 서버의 순서 번호에 대한 확인 응답 `y+1`을 보내면서 연결이 `ESTABLISHED` 상태로 전환된다. 이 과정을 통해 양측은 서로의 존재·ISN·수신 윈도 크기를 합의한다.

### 3.3. TCP 연결 해제: 4-way Termination

TCP 연결은 **전이중(Full Duplex)** 이므로 양방향 스트림이 독립적이다. 한쪽이 더 보낼 데이터가 없어도 반대 방향은 아직 전송 중일 수 있기에, 각 방향을 **개별적으로 닫아야** 한다. 이 때문에 해제는 FIN-ACK 쌍 두 번, 총 4개의 세그먼트로 구성된다.

```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    Note over C,S: ESTABLISHED
    C->>S: FIN, seq=u
    Note over C: FIN_WAIT_1
    S-->>C: ACK, ack=u+1
    Note over S: CLOSE_WAIT
    Note over C: FIN_WAIT_2
    S->>C: FIN, seq=v
    Note over S: LAST_ACK
    C-->>S: ACK, ack=v+1
    Note over C: TIME_WAIT
    Note over S: CLOSED
    Note over C: 2MSL 경과 후 CLOSED
```

클라이언트가 먼저 FIN을 보내면 서버는 먼저 ACK로 답해 "당신 방향 닫힘을 확인했다"고 알린 뒤, 자신의 송신 큐를 비우고 나서야 FIN을 보낸다. 클라이언트가 마지막 ACK를 보낸 뒤에도 바로 종료하지 않고 `2MSL`(Maximum Segment Lifetime, 최대 세그먼트 수명의 2배) 동안 `TIME_WAIT` 상태로 남아 마지막 ACK 유실에 대비한다. 이 유예 시간은 이전 연결의 지연된 세그먼트가 새 연결에 섞이는 현상을 막는 역할도 한다.

### 3.4. TCP 상태 전이 요약

> 3.2·3.3의 시퀀스 다이어그램이 "메시지 교환 순서"를 보여 준다면, 아래 상태 다이어그램은 각 엔드포인트가 **그 메시지에 반응해 거치는 상태 집합**을 나타낸다. 즉, SYN/ACK/FIN의 교환(시퀀스) ↔ CLOSED→LISTEN→SYN_RCVD… 등의 상태 이동(state)이 1:1로 대응한다.

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> LISTEN : 서버 대기
    CLOSED --> SYN_SENT : 클라이언트 SYN 송신
    LISTEN --> SYN_RCVD : SYN 수신 후 SYN+ACK 송신
    SYN_SENT --> ESTABLISHED : SYN+ACK 수신 후 ACK
    SYN_RCVD --> ESTABLISHED : ACK 수신
    ESTABLISHED --> FIN_WAIT_1 : 능동 close
    ESTABLISHED --> CLOSE_WAIT : 수동 close
    FIN_WAIT_1 --> FIN_WAIT_2 : ACK 수신
    FIN_WAIT_2 --> TIME_WAIT : FIN 수신
    CLOSE_WAIT --> LAST_ACK : FIN 송신
    LAST_ACK --> CLOSED : ACK 수신
    TIME_WAIT --> CLOSED : 2MSL 대기
```

### 3.5. 흐름 제어와 혼잡 제어

**흐름 제어(Flow Control)** 는 송신자가 수신자의 처리 능력을 초과하지 않도록 속도를 조절한다. TCP는 **슬라이딩 윈도(Sliding Window)** 기법을 쓴다. 수신자가 헤더의 Window 필드로 "내가 더 받을 수 있는 바이트 수"(수신 윈도 `rwnd`)를 통지하면, 송신자는 `rwnd`보다 많은 데이터를 한꺼번에 보내지 않는다.

**혼잡 제어(Congestion Control)** 는 네트워크 중간 경로의 혼잡을 회피한다. 송신자는 혼잡 윈도(`cwnd`)를 유지하며 다음 단계로 조정한다.

- **슬로 스타트(Slow Start)**: `cwnd`를 1 MSS(Maximum Segment Size)에서 시작해 ACK 하나당 1씩 증가 → 사실상 RTT(Round Trip Time)당 두 배씩 지수 증가.
- **혼잡 회피(Congestion Avoidance)**: `cwnd`가 임계치(ssthresh)에 도달하면 RTT당 1 MSS씩 선형 증가.
- **빠른 재전송(Fast Retransmit)**: 중복 ACK(Duplicate ACK) 3회 수신 시 타임아웃 전에 즉시 재전송.
- **빠른 회복(Fast Recovery)**: 빠른 재전송 후 `cwnd`를 절반으로 줄이되 슬로 스타트로 되돌리지 않고 혼잡 회피 단계로 복귀.

```mermaid
flowchart TD
    Start([전송 시작]) --> SS["Slow Start<br/>cwnd 지수 증가"]
    SS -->|cwnd >= ssthresh| CA["Congestion Avoidance<br/>cwnd 선형 증가"]
    SS -->|타임아웃| TO1["ssthresh = cwnd/2<br/>cwnd = 1"]
    TO1 --> SS
    CA -->|타임아웃| TO2["ssthresh = cwnd/2<br/>cwnd = 1"]
    TO2 --> SS
    CA -->|3 Duplicate ACK| FR["Fast Retransmit<br/>즉시 재전송"]
    FR --> FRec["Fast Recovery<br/>cwnd = ssthresh"]
    FRec --> CA
```

실제 송신 가능한 윈도 크기는 흐름 제어와 혼잡 제어의 교집합인 `min(rwnd, cwnd)` 로 결정된다.

### 3.6. UDP의 단순 구조

UDP는 연결 관리·재전송·순서·흐름/혼잡 제어를 모두 생략한다. 데이터그램 하나를 만들면 즉시 IP로 넘기고, 수신측은 들어온 순서대로 응용에 전달한다. 손실된 데이터그램은 그대로 버려지며, 필요하다면 응용 계층에서 직접 복구해야 한다. 이 단순함 덕분에 헤더가 작고 지연이 짧다.

## 4. 분류·종류·비교

### 4.1. TCP vs UDP 핵심 비교

| 구분 | TCP | UDP |
| --- | --- | --- |
| 연결 방식 | 연결지향(Connection-Oriented) | 비연결형(Connectionless) |
| 신뢰성 | 신뢰성 보장(재전송·순서) | 비신뢰성(손실 허용) |
| 전송 단위 | 바이트 스트림(Byte Stream) | 데이터그램(Datagram) |
| 헤더 크기 | 20 ~ 60 바이트(옵션 포함) | 8 바이트(고정) |
| 흐름 제어 | 있음(슬라이딩 윈도) | 없음 |
| 혼잡 제어 | 있음(Slow Start 등) | 없음 |
| 순서 보장 | 있음(Seq/Ack) | 없음 |
| 오류 제어 | 체크섬 + 재전송 | 체크섬만(선택) |
| 전송 지연 | 상대적으로 큼 | 매우 작음 |
| 브로드캐스트/멀티캐스트 | 미지원(1:1만) | 지원 |
| 전송 속도 | 중 | 높음 |
| 대표 응용 | HTTP/HTTPS, FTP, SMTP, SSH, Telnet, POP3/IMAP | DNS, DHCP, SNMP, TFTP, NTP, VoIP, 온라인 게임, 스트리밍 |

### 4.2. 대표 응용 계층 프로토콜과 포트

| 프로토콜 | 전송 계층 | 포트 | 용도 |
| --- | --- | --- | --- |
| FTP(Control) | TCP | 20/21 | 파일 전송(제어/데이터) |
| SSH | TCP | 22 | 원격 셸 암호화 |
| Telnet | TCP | 23 | 원격 셸(평문) |
| SMTP | TCP | 25 | 메일 송신 |
| DNS | UDP/TCP | 53 | 도메인 이름 해석 |
| DHCP | UDP | 67/68 | IP 자동 할당 |
| TFTP | UDP | 69 | 경량 파일 전송 |
| HTTP | TCP | 80 | 웹 서비스 |
| POP3 | TCP | 110 | 메일 수신 |
| NTP | UDP | 123 | 시간 동기화 |
| IMAP | TCP | 143 | 메일 수신 |
| SNMP | UDP | 161/162 | 네트워크 관리 |
| HTTPS | TCP | 443 | 웹 서비스(암호화) |

DNS는 짧은 질의는 UDP 53, 영역 전송(Zone Transfer)이나 응답이 512바이트를 넘는 경우에는 TCP 53을 사용한다는 점을 구분해 기억한다.

### 4.3. TCP 헤더 구조

TCP 헤더는 기본 20바이트이며 옵션이 있으면 최대 60바이트까지 늘어난다.

```mermaid
classDiagram
    class TCPHeader {
        +출발지 포트(16)
        +목적지 포트(16)
        +순서 번호 Seq(32)
        +확인 응답 번호 Ack(32)
        +데이터 오프셋(4)
        +예약 Reserved(6)
        +제어 플래그(6) URG,ACK,PSH,RST,SYN,FIN
        +윈도 크기 Window(16)
        +체크섬 Checksum(16)
        +긴급 포인터 Urgent(16)
        +옵션 Options(가변)
        +데이터 Payload
    }
```

주요 필드의 역할은 다음과 같다.

- **Source Port / Destination Port**: 송수신 응용을 식별하는 16비트 포트 번호.
- **Sequence Number(32)**: 세그먼트의 첫 바이트에 부여되는 일련번호. 순서 보장과 재정렬의 근거.
- **Acknowledgement Number(32)**: 수신측이 **다음에 받기를 기대하는 바이트**의 순서 번호. 이 번호 이전 바이트는 모두 정상 수신됐음을 의미한다(누적 확인, Cumulative ACK).
- **Data Offset(4)**: 헤더 길이(32비트 워드 단위). 옵션 존재 시 20을 넘는다.
- **제어 플래그 6종**
  - **URG**: 긴급 데이터 존재. Urgent Pointer와 함께 해석.
  - **ACK**: Acknowledgement Number 필드가 유효함.
  - **PSH**: 수신측 응용에 즉시 밀어 올리라는 지시.
  - **RST**: 연결 강제 재설정. 비정상 종료 시 송신.
  - **SYN**: 연결 설정 요청, 순서 번호 동기화.
  - **FIN**: 송신 측 연결 종료 선언.
- **Window Size(16)**: 수신 윈도(`rwnd`). 흐름 제어의 기초.
- **Checksum(16)**: 헤더와 데이터의 무결성 검증값.
- **Urgent Pointer(16)**: URG=1일 때 긴급 데이터 끝을 가리킴.
- **Options**: MSS 협상, Window Scaling, SACK(Selective ACK), Timestamp 등.

### 4.4. UDP 헤더 구조

UDP 헤더는 단 네 개 필드, 총 8바이트다.

```mermaid
classDiagram
    class UDPHeader {
        +출발지 포트(16)
        +목적지 포트(16)
        +길이 Length(16)
        +체크섬 Checksum(16)
        +데이터 Payload
    }
```

- **Length**: 헤더와 데이터를 합친 전체 길이(바이트).
- **Checksum**: 헤더와 데이터의 오류 검출. IPv4에서는 선택, IPv6에서는 필수.

필드 개수가 적은 만큼 해석·생성 비용이 낮고, 라우터를 빠르게 통과한다.

## 5. 상세 설명

### 5.1. TCP의 신뢰성 보장 메커니즘

TCP가 "신뢰성"을 담보하는 방법은 크게 네 축으로 이뤄진다.

첫째, **순서 번호와 확인 응답**이다. 송신측은 각 바이트에 순서 번호를 매기고, 수신측은 누적 확인 응답으로 어디까지 받았는지를 알려준다. 확인되지 않은 세그먼트는 타임아웃이 지나면 재전송한다.

둘째, **타임아웃 계산과 재전송**이다. TCP는 왕복 시간(RTT)을 지속 측정해 재전송 타임아웃(RTO, Retransmission Timeout)을 적응적으로 계산한다. 일반적으로 자코브슨 알고리즘(Jacobson's Algorithm)에 따라 `SRTT`(Smoothed RTT)와 `RTTVAR`(RTT Variance)을 가중 평균으로 갱신한다.

$$RTO = SRTT + 4 \cdot RTTVAR$$

셋째, **중복 제거와 순서 재정렬**이다. 동일 세그먼트가 두 번 와도 순서 번호로 중복을 식별해 버리고, 뒤늦게 도착한 세그먼트는 버퍼에 저장했다가 순서대로 응용에 전달한다.

넷째, **오류 검출**이다. 체크섬으로 비트 오류를 감지하고, 손상된 세그먼트는 폐기해 재전송을 유도한다.

### 5.2. TCP 소켓 프로그래밍 요약

UNIX 계열에서 TCP 서버·클라이언트를 구현하는 시스템 호출 흐름은 다음과 같다.

```c
// TCP 서버 기본 골격 (C 의사 코드)
int sfd = socket(AF_INET, SOCK_STREAM, 0);  // 1) 소켓 생성
bind(sfd, (struct sockaddr*)&addr, sizeof(addr));  // 2) 포트 바인딩
listen(sfd, backlog);                        // 3) 연결 대기 큐 설정
for (;;) {
    int cfd = accept(sfd, NULL, NULL);       // 4) 3-way handshake 완료 시점
    recv(cfd, buf, sizeof(buf), 0);          // 5) 바이트 스트림 수신
    send(cfd, reply, len, 0);                // 6) 응답 송신
    close(cfd);                              // 7) 4-way termination 개시
}
```

`socket`이 프로토콜 패밀리와 서비스 타입(`SOCK_STREAM` = TCP, `SOCK_DGRAM` = UDP)을 결정한다. TCP 서버는 `listen/accept` 루프로 연결을 받아들이며, 각 연결마다 별도의 소켓 기술자를 얻는다.

UDP는 연결 개념이 없으므로 훨씬 단순하다.

```c
// UDP 서버 기본 골격 (C 의사 코드)
int sfd = socket(AF_INET, SOCK_DGRAM, 0);
bind(sfd, (struct sockaddr*)&addr, sizeof(addr));
for (;;) {
    recvfrom(sfd, buf, sizeof(buf), 0,
             (struct sockaddr*)&peer, &plen); // 송신측 주소도 함께 수신
    sendto(sfd, reply, len, 0,
           (struct sockaddr*)&peer, plen);    // 송신측으로 회신
}
```

`listen/accept`가 없고, 매 데이터그램마다 송신자 주소를 인자로 받는 `recvfrom/sendto`를 사용한다는 것이 포인트다.

### 5.3. 커맨드로 보는 TCP/UDP

리눅스·macOS에서 전송 계층 상태를 확인할 때 자주 쓰는 명령이다.

```bash
# 현재 열린 TCP/UDP 소켓과 상태를 보기
ss -tun        # t: TCP, u: UDP, n: 숫자 포트 표기
ss -tnl        # 리스닝 중인 TCP 포트만

# 구형 명령
netstat -an | grep LISTEN

# 특정 포트가 열렸는지 진단
nc -vz example.com 443   # TCP
nc -uvz example.com 53   # UDP

# 패킷 캡처로 TCP 플래그 관찰
tcpdump -nn -i en0 'tcp port 80'
```

`ss -tnl`로 나열되는 소켓의 상태 열에서 `LISTEN`, `ESTABLISHED`, `TIME_WAIT` 같은 값을 볼 수 있다면 3.4절의 상태 머신을 복습하는 데 도움이 된다.

### 5.4. MSS·MTU·세그먼트 분할

TCP는 **MSS(Maximum Segment Size)** 만큼씩 데이터를 쪼개 세그먼트를 만든다. MSS는 연결 설정 시 양측이 옵션으로 통지하며, 일반적으로 링크 계층의 **MTU(Maximum Transmission Unit)** 에서 IP 헤더(20)와 TCP 헤더(20)를 뺀 값이다. 이더넷 MTU 1500바이트의 일반적 MSS는 1460바이트다. UDP는 세그먼트 분할을 하지 않으므로 너무 큰 데이터그램은 IP 계층에서 조각화(Fragmentation)되거나 폐기된다. 그래서 UDP 응용은 보통 응용 계층에서 메시지 크기를 스스로 제한한다.

### 5.5. 왜 UDP를 쓰는가

UDP가 "불안정한데도" 널리 쓰이는 이유는 세 가지다.

1. **지연 최소화**: 3-way handshake·재전송 대기가 없어 첫 패킷이 즉시 전달된다. VoIP·온라인 게임·실시간 스트리밍처럼 지연이 패킷 손실보다 치명적인 응용에 적합하다.
2. **오버헤드 최소화**: 헤더가 8바이트에 불과해 짧은 질의(DNS, SNMP)·상태 알림에 유리하다.
3. **브로드캐스트/멀티캐스트**: TCP는 두 호스트 간 1:1 연결만 지원하지만, UDP는 1:N·N:N 전송이 가능하다. DHCP 탐색, mDNS, IGMP 기반 멀티캐스트 스트리밍 등은 본질적으로 UDP여야 한다.

이러한 특성 때문에 UDP는 "통신 실패를 감수하더라도 시간과 단순함을 얻고 싶은 상황"에 사용된다.

### 5.6. TCP와 UDP의 성능 비교 직관

동일 경로에서 같은 페이로드를 보낼 때, TCP는 재전송·확인 응답 대기 때문에 초기 왕복이 필연적이다. 반면 UDP는 세그먼트를 쏘자마자 넘어간다. 하지만 네트워크가 손실이 많거나 수신자가 느릴 때는 TCP의 제어가 결과적으로 안정적인 처리율을 제공한다. 즉 **평균 처리율은 TCP가 높을 수 있고, 지연은 UDP가 항상 낮다**고 이해하면 된다.

### 5.7. 혼잡 제어 — AIMD 원칙

TCP 혼잡 제어의 핵심 원리는 **AIMD(Additive Increase, Multiplicative Decrease)** — 혼잡 없음 감지 시 혼잡 윈도우(cwnd)를 **선형 증가**(매 RTT마다 +1 MSS), 혼잡(손실) 감지 시 **곱셈적 감소**(cwnd를 절반 또는 그 이하로). 이 비대칭 조정이 수렴 안정성과 공정성을 동시에 확보한다.

- **Slow Start**: 초기 cwnd = 1 MSS 에서 시작, ACK 수신마다 2배씩 지수 증가 (ssthresh 까지)
- **Congestion Avoidance**: ssthresh 이후 RTT 당 +1 MSS 선형 증가 (AI 구간)
- **Fast Retransmit / Fast Recovery**: 3 중복 ACK 감지 시 재전송 + ssthresh = cwnd/2, cwnd = ssthresh (MD 구간)

### 5.8. 성능 최적화 알고리즘

| 알고리즘 | 대상 | 원리 |
|---|---|---|
| **Nagle 알고리즘** | 송신 측 작은 패킷 | 미확인 데이터가 있으면 작은 데이터를 버퍼에 모아 한 번에 전송. `TCP_NODELAY` 로 해제 (실시간 게임·Telnet). |
| **Silly Window Syndrome 방지** | 수신 측 작은 윈도우 | 수신 버퍼가 작을 때 윈도우 광고를 지연시켜 작은 세그먼트 누적 방지. Clark's solution: 버퍼의 절반 또는 MSS 이상 확보 시에만 윈도우 알림. |
| **Delayed ACK** | 수신 측 ACK 빈도 | 모든 세그먼트마다 ACK 보내지 않고 **최대 200ms 또는 매 2 세그먼트마다** 통합 ACK. 단, Nagle과 겹치면 **ACK-send 지연** 발생(200ms 지연 문제). |

**주의**: Nagle + Delayed ACK 조합은 서로 대기하면서 지연 스파이크를 유발한다 (대표 예: RPC 응답 지연).

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

정처산기 필기에서 TCP/UDP는 단골 출제 영역이다. 자주 등장하는 유형은 다음과 같다.

- **특성 구분 문항**: "다음 중 연결지향형 프로토콜은?" / "UDP의 특징이 아닌 것은?" 형식. 4.1절의 비교표를 외우면 대응 가능하다.
- **포트 번호 매칭**: HTTP 80, HTTPS 443, FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, POP3 110, IMAP 143 같은 well-known 포트가 자주 나온다.
- **Handshake 단계 순서**: "TCP 연결 설정 단계의 순서로 옳은 것은?"에서 SYN → SYN+ACK → ACK 순을 묻는다. 해제는 FIN → ACK → FIN → ACK.
- **헤더 필드**: "TCP 헤더에 포함되지 않는 것은?"에서 UDP에만 있는 Length 필드를 보기로 넣어 오답을 유도한다. 반대로 UDP 헤더에 포함되지 않는 필드로 Window, Seq, Ack 등이 출제된다.
- **흐름/혼잡 제어**: 슬로 스타트·혼잡 회피·빠른 재전송·슬라이딩 윈도 용어 정의를 묻는다.
- **상태 용어**: `LISTEN`, `ESTABLISHED`, `TIME_WAIT`, `CLOSE_WAIT` 등의 의미를 묻는 단답형이 종종 출제된다.

시험에서 "TCP는 신뢰성·UDP는 비신뢰성"이라는 대원칙을 먼저 고정하고, 선택지에서 이 원칙과 모순되는 기술을 찾는 방식으로 접근하면 정답률이 높아진다.

### 6.2. 실무 활용

실무에서는 둘의 차이가 아키텍처 선택에 직결된다. HTTP 기반 API 서버·데이터베이스 드라이버·메일 서버는 TCP를 쓴다. DNS 조회, DHCP 할당, 네트워크 모니터링(SNMP), NTP 시간 동기화는 UDP다. 실시간 영상 회의·VoIP는 RTP(Real-time Transport Protocol)가 UDP 위에서 동작하고, QUIC·HTTP/3는 UDP 위에서 TCP와 유사한 신뢰성을 제공한다. 장애 분석 시 `TIME_WAIT` 소켓이 폭증하거나 `RST` 패킷이 빈번히 관측된다면 TCP 연결 수명·재전송 문제를 의심해 볼 수 있다. 방화벽 설정 시에도 TCP 80/443만 열면 웹이 동작한다고 생각하기 쉽지만, DNS(UDP 53)가 막히면 이름 해석부터 실패한다는 점을 잊지 말아야 한다.

## 7. 자주 틀리는 점 · 암기 포인트

- **TCP는 연결지향·UDP는 비연결형**: 가장 기본이지만 보기를 뒤섞어 함정으로 나온다. "UDP는 연결을 설정한 뒤 데이터를 보낸다"는 선택지는 무조건 오답이다.
- **Seq·Ack·Window는 TCP에만 있음**: UDP 헤더는 포트, Length, Checksum 셋뿐이라는 사실을 놓치지 말 것.
- **3-way vs 4-way**: 설정은 3단계(SYN/SYN+ACK/ACK), 해제는 4단계(FIN/ACK/FIN/ACK). 해제가 한 단계 많은 이유는 전이중이기 때문.
- **TIME_WAIT ≠ CLOSE_WAIT**: `TIME_WAIT`는 **능동 종료**한 측이 2MSL 대기, `CLOSE_WAIT`는 **수동 종료**한 측이 응용의 close 호출을 기다리는 상태다. 이름이 헷갈리기 쉬우니 구분해 외운다.
- **Slow Start는 지수 증가**: "초반에는 느리다"라는 말과 정반대로, cwnd는 RTT당 두 배씩 증가한다. 이름에 속지 말 것.
- **DNS 포트**: 기본은 UDP 53이지만, 응답이 크거나 Zone Transfer는 TCP 53. "DNS는 UDP만 사용한다"는 보기는 오답이다.
- **포트 범위 두문자**: 0~1023 Well-known, 1024~49151 Registered, 49152~65535 Dynamic. `1024`, `49152` 두 경계값을 기억하면 충분하다.
- **체크섬은 양쪽 모두 제공**: TCP·UDP 모두 체크섬 필드를 가진다. "UDP는 오류 검출 기능이 전혀 없다"는 서술은 틀린 것이다. 엄밀히는 검출만 하고 복구는 하지 않는다.
- **브로드캐스트는 UDP만**: TCP로는 브로드캐스트·멀티캐스트 불가. DHCP가 UDP인 본질적 이유다.

## 8. 연습 문제

### 문제 1 (4지선다)

전송 계층 프로토콜인 TCP와 UDP에 대한 설명으로 옳지 않은 것은?

① TCP는 데이터 송수신 전에 3-way handshake로 연결을 설정한다.  
② UDP는 헤더가 8바이트로 고정되어 있어 오버헤드가 작다.  
③ TCP는 슬라이딩 윈도 방식을 이용해 흐름 제어를 수행한다.  
④ UDP는 순서 번호와 확인 응답을 이용해 데이터의 순서와 신뢰성을 보장한다.  

**[정답]** ④  
**해설:** UDP는 순서 번호·확인 응답·재전송 기능을 제공하지 않는 비신뢰성 프로토콜이다. 순서와 신뢰성 보장은 TCP의 특성이다. ①~③은 TCP·UDP 각각의 특성을 올바르게 서술하고 있다.

### 문제 2 (4지선다)

다음 중 일반적으로 UDP 기반으로 동작하는 서비스들로만 구성된 것은?

① HTTP, FTP, SMTP  
② SSH, Telnet, POP3  
③ DNS, DHCP, SNMP  
④ HTTPS, IMAP, SSH  

**[정답]** ③  
**해설:** DNS(기본 UDP 53), DHCP(UDP 67/68), SNMP(UDP 161/162)는 대표적인 UDP 기반 서비스다. HTTP(80), FTP(20/21), SMTP(25), SSH(22), Telnet(23), POP3(110), HTTPS(443), IMAP(143)은 모두 TCP 기반이다. DNS는 응답이 크거나 Zone Transfer 시 TCP 53도 사용하지만, 기본값은 UDP다.

### 문제 3 (4지선다)

TCP 연결 설정(3-way handshake) 과정에서 교환되는 세그먼트의 플래그 순서로 옳은 것은?

① SYN → ACK → SYN  
② SYN → SYN+ACK → ACK  
③ FIN → ACK → FIN  
④ SYN → ACK → FIN  

**[정답]** ②  
**해설:** TCP 연결 설정은 3단계다. 클라이언트가 SYN을 보내고, 서버는 SYN과 ACK를 함께 실은 SYN+ACK로 응답하며, 마지막으로 클라이언트가 ACK를 돌려보내면 `ESTABLISHED` 상태가 된다. ③은 연결 해제(4-way termination)의 일부다.

### 문제 4 (4지선다)

TCP 헤더에만 포함되고 UDP 헤더에는 존재하지 않는 필드로 짝지어진 것은?

① Source Port, Destination Port  
② Length, Checksum  
③ Sequence Number, Window Size  
④ Checksum, Length  

**[정답]** ③  
**해설:** UDP 헤더는 Source Port(16) · Destination Port(16) · Length(16) · Checksum(16) 네 필드로 이루어진 8바이트 고정 구조다. Sequence Number(32)와 Window Size(16)는 TCP가 신뢰성·흐름 제어를 위해 사용하는 필드로, UDP에는 존재하지 않는다. ①은 양쪽 모두 존재하며 ②·④는 UDP 헤더에 있는 필드다.

### 문제 5 (약술형)

**문항:** TCP의 혼잡 제어에서 Slow Start와 Congestion Avoidance의 차이를 `cwnd` 증가 방식, 전환 조건 관점에서 설명하고, Fast Retransmit이 발동되는 조건을 함께 서술하시오.

**[정답]**
- **Slow Start**: 연결 시작 또는 타임아웃 직후에 `cwnd`를 1 MSS로 초기화하고, ACK 하나를 받을 때마다 1 MSS씩 증가시킨다. 결과적으로 `cwnd`는 매 RTT마다 약 두 배로 지수 증가한다.
- **전환 조건**: `cwnd`가 임계치(`ssthresh`)에 도달하면 Slow Start에서 Congestion Avoidance로 전환된다.
- **Congestion Avoidance**: 이후에는 RTT 당 1 MSS씩 선형 증가시켜 네트워크에 과부하를 주지 않으면서 천천히 대역폭을 탐색한다.
- **Fast Retransmit**: 송신측이 동일한 확인 응답(Duplicate ACK)을 연속으로 3번 수신하면, 타임아웃을 기다리지 않고 해당 세그먼트를 즉시 재전송한다. 이후 `ssthresh`를 현재 `cwnd`의 절반으로 줄이고 `cwnd`를 `ssthresh`로 설정한 뒤, Slow Start로 되돌아가지 않고 Congestion Avoidance 단계로 복귀(Fast Recovery)한다.

이 네 가지 동작이 결합되어 TCP는 네트워크 상태를 추정하며 전송률을 자가 조정한다.

## 관련 항목

- [이전: 인터넷 구성](1_2_3_인터넷_구성.md)
- [다음: IP 주소 체계](1_2_5_IP_주소_체계.md)
- **같은 중영역 항목**
  - [프로토콜](1_2_1_프로토콜.md)
  - [OSI-7 계층](1_2_2_OSI-7_계층.md)
  - [인터넷 구성](1_2_3_인터넷_구성.md)
  - [IP 주소 체계](1_2_5_IP_주소_체계.md)
