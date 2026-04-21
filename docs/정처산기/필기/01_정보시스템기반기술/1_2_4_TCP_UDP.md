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

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 §9 부록은 정처산기 필기의 TCP/UDP 학습 내용을 인터넷 표준 원전(RFC)과 실무 권위자료(man 페이지·TTA 용어사전·GfG 튜토리얼)로 심화·검증하는 보강 섹션이다. §1~§8이 시험 대비 요약이라면 §9는 **"이 내용이 어디서 왔는지"를 원문 인용으로 추적**하고, **자주 간과되는 경계 사례**(반쪽 열린 연결, Nagle-Delayed ACK 데드락, QUIC 등장 배경)를 정리한다.

### 9.1 RFC 공식 발췌·번역

#### 9.1.1 RFC 793 §1.1 — TCP의 설계 동기

> **RFC 793 — Section 1.1 (Motivation)** (RFC 793 p.1 발췌·번역)
>
> TCP는 여러 네트워크에 걸친 응용 프로그램을 지원하기 위해 **계층화된 프로토콜 구조에 들어맞도록 설계된 연결지향(Connection-Oriented)·종단 간(End-to-End) 신뢰성(Reliable) 프로토콜**이다. TCP는 하위 계층의 프로토콜에 대해 **신뢰성을 거의 전제하지 않는다** — 단순하고 잠재적으로 비신뢰성인 데이터그램 서비스만 얻을 수 있다고 가정한다. 원칙적으로 TCP는 직접 결선부터 패킷 교환망·회선 교환망까지 폭넓은 통신 시스템 위에서 동작할 수 있어야 한다.
>
> *원문: "TCP is a connection-oriented, end-to-end reliable protocol designed to fit into a layered hierarchy of protocols which support multi-network applications. … Very few assumptions are made as to the reliability of the communication protocols below the TCP layer. TCP assumes it can obtain a simple, potentially unreliable datagram service from the lower level protocols."*

이 문장은 TCP가 왜 "신뢰성 계층"이 되어야 했는지를 설명한다. **IP의 불안정성을 TCP가 보완한다**는 계층 책임 분리 원칙은 RFC 793 §2.6 (Reliable Communication) 에서 "일련의 순서 번호(sequence number)와 확인 응답(acknowledgment)을 통해 신뢰성을 보장한다" 로 구체화된다 [RFC 793 §1.1, §2.6].

#### 9.1.2 RFC 793 §2.7 — 연결 설정의 본질 (소켓과 3-way handshake)

> **RFC 793 — Section 2.7 (Connection Establishment and Clearing)** (RFC 793 pp.10-11 발췌·번역)
>
> 하나의 TCP가 처리하는 여러 데이터 스트림을 구분하기 위해 TCP는 **포트 식별자(Port Identifier)** 를 제공한다. 포트 식별자는 각 TCP가 독립적으로 선택하므로 전체적으로 유일하지 않을 수 있다. 그래서 전역적으로 유일한 주소를 만들기 위해 **인터넷 주소(IP)** 와 **포트 번호**를 연결(concatenate)하여 **소켓(socket)** 을 구성한다. 하나의 연결은 양 끝 소켓 쌍(pair of sockets)으로 완전히 식별되며, 로컬 소켓은 서로 다른 원격 소켓과 여러 연결에 참여할 수 있다. 연결은 양방향(full duplex)이다.
>
> 연결을 설정하는 절차는 **동기화(SYN) 제어 플래그**와 **3개의 메시지 교환**을 이용한다. 이 교환을 **3-way handshake** 라 부른다 [3]. 양쪽에서 순서 번호(sequence number)가 동기화되면 연결은 "established" 상태가 된다. 연결의 해제 역시 세그먼트 교환을 필요로 하며, 이 경우에는 **FIN 제어 플래그**가 사용된다.
>
> *원문: "The procedures to establish connections utilize the synchronize (SYN) control flag and involves an exchange of three messages. This exchange has been termed a three-way hand shake."*

정처산기에서 단골 출제되는 "소켓 = (IP, Port)" 정의와 "3-way handshake" 라는 용어는 모두 이 문단에서 발원했다. **"fully specified by the pair of sockets at the ends"** — 즉 TCP 연결은 4튜플(local IP, local Port, remote IP, remote Port)로 완전히 식별된다는 것이 원전의 표현이다 [RFC 793 §2.7].

#### 9.1.3 RFC 793 §2.10 — 강건성 원칙 (Robustness Principle)

> **RFC 793 — Section 2.10 (Robustness Principle)** (RFC 793 p.13 발췌·번역)
>
> TCP 구현은 **강건성(Robustness)의 일반 원칙**을 따른다. 자신이 보내는 것에는 보수적으로, 다른 쪽에서 받는 것에는 관대하라(be conservative in what you do, be liberal in what you accept from others).
>
> *원문: "TCP implementations will follow a general principle of robustness: be conservative in what you do, be liberal in what you accept from others."*

이 문장은 인터넷 전반의 설계 철학으로 확장되어 **포스텔의 법칙(Postel's Law)** 이라 불린다. TCP 구현은 규격에 명시된 필드를 엄격히 맞춰 전송하지만, 규격 범위 안에서 약간 변형된 입력도 합리적으로 해석해야 한다. 이 원칙은 수십 년간 인터넷 상호운용성을 떠받쳐 왔으나, 2020년대 이후에는 **보안 취약점을 키운다**는 반론도 제기된다 (RFC 9413 "Maintaining Robust Protocols" 참조) [RFC 793 §2.10]. 실제로 HTTP Request Smuggling · 초기 SSL 파싱 취약점·TCP 옵션 헤더 재조립 공격 등이 "관대한 입력 해석" 이 악용된 사례다. 최근 표준(TLS 1.3, HTTP/2·HTTP/3) 은 오히려 **"규격에 어긋나면 즉시 연결을 끊는다(fail fast)"** 방향으로 선회했다.

#### 9.1.4 RFC 768 — UDP 전문 요약 번역

> **RFC 768 — User Datagram Protocol (Postel, 1980)** (전문 발췌·번역)
>
> 사용자 데이터그램 프로토콜(UDP)은 상호 연결된 컴퓨터 네트워크 환경에서 **데이터그램 모드**의 패킷 교환 통신을 가능하게 하기 위해 정의된다. 이 프로토콜은 하위에 **인터넷 프로토콜(IP)** 이 사용된다고 가정한다. UDP는 응용 프로그램이 **최소한의 프로토콜 메커니즘**으로 다른 프로그램에 메시지를 보낼 수 있는 절차를 제공한다. 프로토콜은 **트랜잭션 지향(transaction oriented)** 이며, **전달(delivery)과 중복 방지(duplicate protection)는 보장되지 않는다**. 순서가 보장된 신뢰성 있는 스트림 전달이 필요한 응용은 TCP를 사용해야 한다.
>
> UDP 헤더는 4개 필드로 구성된다: **출발지 포트(Source Port)**, **목적지 포트(Destination Port)**, **길이(Length, 옥텟 단위; 최소 8)**, **체크섬(Checksum, IP 의사 헤더 포함 16비트 1의 보수 합)**. UDP의 주요 용도는 Internet Name Server(DNS의 전신)와 Trivial File Transfer(TFTP)이다. IP 프로토콜 번호는 **17**(8진 21)이다.
>
> *원문: "This protocol provides a procedure for application programs to send messages to other programs with a minimum of protocol mechanism. The protocol is transaction oriented, and delivery and duplicate protection are not guaranteed."*

RFC 768은 **총 3페이지**에 불과한 인터넷 표준으로, 같은 해(1980년) 작성된 RFC 791 (IPv4, ~45페이지)·RFC 793 (TCP, ~85페이지) 과 비교하면 극단적인 단순성을 보여 준다. "프로토콜 번호 17" 과 "헤더 8바이트(4필드 × 2바이트)" 는 필기에 종종 숫자로 출제된다 [RFC 768].

#### 9.1.5 RFC 793 §3.1 — TCP 헤더 필드 공식 정의

> **RFC 793 — Section 3.1 (Header Format)** (RFC 793 pp.15-18 요약·번역)
>
> - **Source Port (16 bits)**: 출발지 포트 번호.
> - **Destination Port (16 bits)**: 목적지 포트 번호.
> - **Sequence Number (32 bits)**: 이 세그먼트 첫 데이터 옥텟의 순서 번호(단, SYN이 설정된 경우에는 **초기 순서 번호(ISN)** 이며 첫 데이터 옥텟은 ISN+1).
> - **Acknowledgment Number (32 bits)**: ACK 제어 비트가 설정된 경우, 송신자가 **다음에 수신할 것으로 기대하는 순서 번호**. 연결이 수립되면 항상 전송된다.
> - **Data Offset (4 bits)**: TCP 헤더의 32비트 워드 개수.
> - **Reserved (6 bits)**: 향후 사용을 위해 0으로 설정.
> - **Control Bits (6 bits)**: URG·ACK·PSH·RST·SYN·FIN.
> - **Window (16 bits)**: ACK 필드에 명시된 순서 번호부터 시작해서 **수신 가능한 옥텟 수**.
> - **Checksum (16 bits)**: 헤더와 본문의 16비트 1의 보수 합. **96비트 의사 헤더**(출발지 IP·목적지 IP·프로토콜·TCP 길이)도 체크섬에 포함된다.
> - **Urgent Pointer (16 bits)**: URG=1일 때 긴급 데이터의 끝을 가리키는 양수 오프셋.
> - **Options (variable)**: MSS(Kind=2), NOP(Kind=1), End-of-Option(Kind=0) 등.
>
> *원문: "The sequence number of the first data octet in this segment (except when SYN is present). If SYN is present the sequence number is the initial sequence number (ISN) and the first data octet is ISN+1."*

이 정의에서 주목할 부분은 **"SYN은 순서 번호 공간을 차지한다"** 는 점이다. 즉 SYN 세그먼트 자체가 1바이트로 취급되어 ACK 필드는 `ISN+1` 을 반환한다. FIN 역시 1바이트를 소비한다. 이 규칙 덕분에 3-way handshake · 4-way close 에서 실제 데이터 바이트가 0이어도 순서 번호가 정확히 진행된다 [RFC 793 §3.1].

#### 9.1.6 RFC 7230 §6.3 — HTTP 지속 연결이 TCP에 요구하는 것

> **RFC 7230 — Section 6.3 (Persistence)** (RFC 7230 pp.52-53 발췌·번역)
>
> HTTP/1.1은 기본적으로 **지속 연결(persistent connections)** 을 사용하여 단일 연결 위에서 여러 요청·응답을 전송할 수 있도록 한다. `close` 연결 옵션은 현재 요청·응답 이후 연결이 지속되지 않음을 알리는 데 사용된다. HTTP 구현체는 지속 연결을 지원해야 한다(SHOULD). 지속 연결을 유지하려면 연결 위의 모든 메시지가 **자체 정의된 길이(self-defined message length)** 를 가져야 한다 — 연결 종료에 의해 길이가 결정되지 않아야 한다.
>
> *원문: "HTTP/1.1 defaults to the use of 'persistent connections', allowing multiple requests and responses to be carried over a single connection. The 'close' connection option is used to signal that a connection will not persist after the current request/response. HTTP implementations SHOULD support persistent connections."*

이 문단은 HTTP 가 TCP 연결을 **"긴 시간 유지·다중 요청 처리"** 라는 방향으로 설계했음을 공식화한다. 이를 위해 HTTP/1.1 은 `Content-Length` 또는 `Transfer-Encoding: chunked` 로 **메시지 길이를 자체적으로 표현**해야 한다. 과거 HTTP/0.9·HTTP/1.0 에서는 "연결 종료 = 메시지 끝" 이었지만, 지속 연결에서는 연결이 안 끊기기 때문에 길이 표시가 메시지 단위마다 명시적이어야 한다. 이 요구가 없으면 요청·응답의 경계가 모호해지고 **HTTP Request Smuggling** 같은 보안 취약점이 생긴다 [RFC 7230 §6.3, §3.3].

### 9.2 IETF·ISO·IEEE 표준화 맥락

TCP/UDP를 단순히 문서 하나로 이해하기는 어렵다. 실제로는 **인터넷 표준(IETF)**, **OSI 참조 모델(ISO)**, **링크 계층 표준(IEEE 802)** 이 서로 계층을 나눠 담당하고 있으며, 40여 년에 걸쳐 여러 번 개정되었다. 정처산기 필기 범위에서 자주 보조 자료로 참조하는 세 표준화 기구의 역할을 정리한다.

**IETF(Internet Engineering Task Force)** 는 인터넷 표준을 만드는 자발적 기술 협의체다. 표준은 **Internet-Draft → Proposed Standard → Internet Standard(STD)** 의 3단계를 거치며, 각 단계는 RFC(Request for Comments) 번호로 발행된다. TCP는 1980년 RFC 761로 시작해 1981년 RFC 793으로 확정되었고, 이후 40년간 여러 RFC(1122, 2018, 5681, 7323 등)에서 동작이 정교화되었다. 2022년에는 RFC 9293(Wesley Eddy, "Transmission Control Protocol (TCP)") 으로 **전체 TCP 규격이 통합·개정**되었고, RFC 793은 공식적으로 폐지(obsoleted)되었다 [RFC 9293]. UDP는 1980년 RFC 768 이후 본문 변경이 거의 없으며, 파생 표준으로 **UDP Lite (RFC 3828, 부분 체크섬 허용)** 와 **QUIC (RFC 9000, UDP 위의 신뢰성 계층)** 이 있다 [RFC 3828, RFC 9000].

**ISO/IEC 7498-1** 은 1984년에 제정된 **OSI 7계층 참조 모델(Open Systems Interconnection Reference Model)** 로, 통신 시스템을 추상화한 7계층 구조(응용·표현·세션·전송·네트워크·데이터링크·물리)를 정의한다. 이 모델 자체는 "계층 개념"을 설명하는 교육적·학술적 참조 틀이고, 실제로 동작하는 인터넷은 **TCP/IP 4계층**(RFC 1122 Host Requirements) 으로 구성된다 [ISO/IEC 7498-1:1994]. TCP와 UDP는 양쪽 모두 **전송 계층(Transport Layer — OSI L4, TCP/IP L3)** 에 해당하며, TTA 정보통신용어사전도 **"OSI 기본 참조 모델을 기준으로 제4계층(전송 계층)에 해당되는 프로토콜"** 로 TCP를 정의한다 [TTA — TCP 058539-1].

**IEEE 802** 는 링크 계층·물리 계층의 표준 묶음이다. TCP/UDP는 직접적으로는 L4 프로토콜이지만, **MTU(Maximum Transmission Unit)** 와 **MSS(Maximum Segment Size)** 협상 시 IEEE 802.3 Ethernet(MTU 1500) · IEEE 802.11 Wi-Fi (MTU 2304, 실효 ~1500) 의 링크 계층 규격을 참조한다. 특히 이더넷 1500바이트 MTU에서 MSS = 1500 − IP(20) − TCP(20) = **1460바이트**라는 숫자는 필기에서 자주 계산 문제로 출제된다 [IEEE 802.3-2022]. **점보 프레임(Jumbo Frame, MTU 9000)** 을 지원하는 데이터센터 네트워크에서는 MSS가 8960까지 커질 수 있다.

프로토콜의 **진화 축**도 알아둬야 한다. IPv4(RFC 791, 1981) → IPv6(RFC 8200, 2017) 로 주소 공간이 32비트에서 128비트로 확장되면서 TCP·UDP 헤더 자체는 대부분 유지되었지만, **체크섬에 사용하는 의사 헤더(pseudo header) 구조가 바뀌었다** (IPv6 의사 헤더는 40바이트). 또한 IPv6에서는 UDP 체크섬이 **필수**(IPv4에서는 선택) 이 되고, 라우터가 **프래그먼테이션을 수행하지 않으며**(송신 측이 PMTUD를 통해 경로 MTU를 미리 파악해야 함) 같은 변화가 있다 [RFC 8200 §4.5, §8.1]. HTTP도 HTTP/1.1 (RFC 7230) → HTTP/2 (RFC 7540) → HTTP/3 (RFC 9114, QUIC 위에서 동작) 로 전송 계층 의존성이 TCP → UDP+QUIC 로 옮겨가는 중이다.

**OSI 7계층 vs TCP/IP 4계층 매핑** 을 실제 프로토콜과 함께 표로 정리하면 다음과 같다. 두 모델은 일대일 대응이 아니고, OSI 의 5·6·7 계층 기능이 TCP/IP 에서는 "응용" 한 층에 뭉쳐 있다는 점이 핵심이다.

| OSI (ISO/IEC 7498-1) | TCP/IP (RFC 1122) | 주요 프로토콜 | 대표 PDU |
|---|---|---|---|
| L7 응용 (Application) | L4 응용 (Application) | HTTP, FTP, DNS, SMTP, SSH, SNMP | 메시지(Message) |
| L6 표현 (Presentation) | (응용 계층에 포함) | TLS/SSL, ASN.1, MIME | — |
| L5 세션 (Session) | (응용 계층에 포함) | NetBIOS, RPC, SIP | — |
| L4 전송 (Transport) | L3 전송 (Transport) | **TCP, UDP**, SCTP, QUIC | 세그먼트(TCP) / 데이터그램(UDP) |
| L3 네트워크 (Network) | L2 인터넷 (Internet) | IP, ICMP, IGMP, ARP | 패킷(Packet) |
| L2 데이터링크 (Data Link) | L1 네트워크 접근 (Link) | Ethernet, PPP, HDLC, Wi-Fi MAC | 프레임(Frame) |
| L1 물리 (Physical) | L1 네트워크 접근 (Link) | 10BASE-T, 1000BASE-SX, 802.11 PHY | 비트(Bit) |

GfG(GeeksforGeeks) 튜토리얼은 이 매핑을 **"TCP/IP has only 4 layers, compared to 7 in OSI, making it easier to implement and understand in real systems"** 라고 정리한다 — OSI 는 개념 학습용, TCP/IP 는 구현 중심이라는 구분이 실질적이다 [RFC 1122, ISO/IEC 7498-1, GfG TCP/IP Model]. 시험 문항에서 "TCP는 OSI 몇 계층에 해당하는가?" 라고 물으면 **OSI L4 = 전송 계층**이 정답이며, TCP/IP 기준으로는 L3 (전송) 에 해당한다는 점을 구별해 외운다.

### 9.3 TCP vs UDP 헤더 필드 대조표

§4.1의 성격 비교표에 이어, 실제 **바이트 단위 헤더 구조**를 공식 RFC 정의와 맞춰 정리한다. 필드 존재 여부 대조는 헤더 식별 문제에서 가장 자주 나온다.

| 필드 | 크기 | TCP | UDP | 역할 |
|---|---|---|---|---|
| Source Port | 16 bit | 있음 | 있음 | 송신 응용 프로세스 식별 |
| Destination Port | 16 bit | 있음 | 있음 | 수신 응용 프로세스 식별 |
| Sequence Number | 32 bit | 있음 | 없음 | 각 바이트의 순서 번호 (SYN·FIN도 1바이트 소비) |
| Acknowledgment Number | 32 bit | 있음 (ACK=1일 때) | 없음 | 누적 확인 응답 — "다음 기대하는 바이트" |
| Data Offset / Header Length | 4 bit | 있음 | 없음 (UDP는 헤더 고정 8바이트) | 32비트 워드 단위 TCP 헤더 길이 |
| Length (UDP) | 16 bit | 없음 | 있음 | UDP 헤더+데이터의 전체 바이트 길이 (최소 8) |
| Reserved | 6 bit | 있음 (RFC 793; RFC 9293에서 일부 CWR·ECE 용 재할당) | 없음 | 예약 필드 |
| Control Flags (URG/ACK/PSH/RST/SYN/FIN) | 6 bit | 있음 | 없음 | 연결 설정·해제·긴급 데이터 표시 |
| Window Size | 16 bit | 있음 | 없음 | 수신 가능 바이트 수(흐름 제어) |
| Checksum | 16 bit | 있음 (필수) | 있음 (IPv4 선택, IPv6 필수) | 헤더+데이터+의사 헤더의 1의 보수 합 |
| Urgent Pointer | 16 bit | 있음 (URG=1일 때 유효) | 없음 | 긴급 데이터 끝 오프셋 |
| Options | 가변 (0~40 byte) | 있음 | 없음 | MSS·Window Scale·SACK·Timestamp |
| Padding | 가변 | 있음 | 없음 | 헤더 길이를 32비트 배수로 정렬 |

**TCP 헤더 기본 크기 = 20바이트, 최대 60바이트**(옵션 최대 40). **UDP 헤더 = 8바이트 고정**. 두 프로토콜 모두 체크섬은 16비트 1의 보수 합이며, **"12바이트 IP 의사 헤더(pseudo header)"** 를 포함해 계산한다 — "TCP는 의사 헤더가 있고 UDP는 없다" 같은 선택지는 **오답**이다 [RFC 793 §3.1, RFC 768].

필드 존재 여부를 외우는 가장 쉬운 암기법은 **"UDP 네 필드(출발 포트·목적 포트·길이·체크섬)"** 만 먼저 기억하고, 나머지 필드는 모두 TCP 전용이라 답하는 것이다. UDP 헤더에만 있는 특이 필드는 **Length** 하나뿐이다.

**바이트 단위 헤더 배치 대조**도 필기 시험에서 종종 묻는다. TCP 헤더 기본 20바이트는 다음과 같이 0번 바이트부터 배치된다:

```
오프셋(B)  필드                         크기(bit)
0-1        Source Port                  16
2-3        Destination Port             16
4-7        Sequence Number              32
8-11       Acknowledgment Number        32
12         Data Offset(4) + Reserved(4)  8
13         Reserved(2) + Flags(6)        8   (URG·ACK·PSH·RST·SYN·FIN)
14-15      Window                       16
16-17      Checksum                     16
18-19      Urgent Pointer               16
20+        Options (가변, 최대 40)       ≤320
```

UDP 헤더 8바이트는 단순하다:

```
오프셋(B)  필드                         크기(bit)
0-1        Source Port                  16
2-3        Destination Port             16
4-5        Length                       16
6-7        Checksum                     16
8+         Data                         가변
```

이 두 구조를 포트·길이가 동일한 앞 2바이트 위치로 비교하면, **"출발지/목적지 포트는 L4 프로토콜이 무엇이든 헤더 맨 앞 4바이트에 온다"** 는 TCP/IP 스위트의 약속이 드러난다 — 덕분에 방화벽·라우터가 TCP·UDP 를 구분하지 않고 포트 기반 필터링을 동일 코드로 처리할 수 있다 [RFC 793 §3.1, RFC 768].

### 9.4 신규 Mermaid 다이어그램

§3.1·3.2·3.3·3.4·3.5에 이미 6개 Mermaid가 있고 §4.3·4.4에 헤더 classDiagram이 있어 §9에서는 서로 겹치지 않는 **심화 시퀀스·상태·흐름** 다이어그램 5개를 추가한다.

#### 9.4.1 RFC 793 Figure 7 — 3-way Handshake 정규 시퀀스 (순서 번호 추적)

RFC 793 Figure 7 원문에 나오는 `<SEQ=100>`, `<SEQ=300><ACK=101>`, `<SEQ=101><ACK=301>` 값을 그대로 옮겨, 순서 번호가 어떻게 +1씩 전진하는지를 보여 준다. §3.2의 다이어그램이 "상태 이름 중심"이었다면 이 도식은 "순서 번호 값 추적" 에 중점을 둔다.

```mermaid
sequenceDiagram
    participant A as "TCP A (클라이언트)"
    participant B as "TCP B (서버)"
    Note over A,B: "RFC 793 Figure 7 — Basic 3-Way Handshake"
    Note over A: "CLOSED"
    Note over B: "LISTEN"
    A->>B: "SEQ=100, CTL=SYN"
    Note over A: "SYN-SENT"
    Note over B: "SYN-RECEIVED"
    B-->>A: "SEQ=300, ACK=101, CTL=SYN,ACK"
    Note over A: "ESTABLISHED"
    A->>B: "SEQ=101, ACK=301, CTL=ACK"
    Note over B: "ESTABLISHED"
    A->>B: "SEQ=101, ACK=301, CTL=ACK, DATA"
    Note over A,B: "SYN/FIN은 1바이트를 소비 — ACK는 SEQ+1"
```

SYN 세그먼트 자체가 순서 번호 공간에서 1바이트를 차지하기 때문에, 데이터가 없는 SYN의 응답 ACK도 `x+1` 이 된다. 이 "SYN occupies one sequence number" 규칙은 RFC 793 §3.1 (Header Format — Sequence Number) 에서 명시된다 [RFC 793 §3.3, §3.4 Fig 7].

#### 9.4.2 RFC 793 Figure 13 — Normal Close Sequence (정상 종료의 4단계)

RFC 793 §3.5 Figure 13은 능동 종료자(TCP A)가 보낸 FIN에 대해 수동 종료자(TCP B)가 먼저 ACK로 응답하고, 자신의 송신 큐를 비운 뒤 비로소 FIN을 보내는 **비대칭 종료** 과정을 보여 준다. 이 때문에 "3-way close" 가 아닌 **"4-way close"** 가 되며, TIME_WAIT 가 능동 종료자 측에만 등장한다.

```mermaid
sequenceDiagram
    participant A as "TCP A (능동 종료)"
    participant B as "TCP B (수동 종료)"
    Note over A,B: "RFC 793 Figure 13 — Normal Close Sequence"
    Note over A: "ESTABLISHED"
    Note over B: "ESTABLISHED"
    A->>B: "SEQ=100, ACK=300, CTL=FIN,ACK"
    Note over A: "FIN-WAIT-1"
    Note over B: "CLOSE-WAIT"
    B-->>A: "SEQ=300, ACK=101, CTL=ACK"
    Note over A: "FIN-WAIT-2"
    Note over B: "응용이 close() 호출 대기"
    B->>A: "SEQ=300, ACK=101, CTL=FIN,ACK"
    Note over B: "LAST-ACK"
    A-->>B: "SEQ=101, ACK=301, CTL=ACK"
    Note over A: "TIME-WAIT (2MSL 대기)"
    Note over B: "CLOSED"
    Note over A: "2MSL 경과 후 CLOSED"
```

`TIME-WAIT` 상태의 `2MSL` 대기(BSD 기본값 2분, Linux 기본 60초) 는 **두 가지 역할**을 한다 — (1) 마지막 ACK가 유실되면 상대가 FIN을 재전송하므로 이를 받아 재-ACK 할 수 있어야 하고, (2) 이전 연결의 지연된 세그먼트가 동일한 4튜플로 재설정된 새 연결에 섞이는 것을 방지한다 [RFC 793 §3.5 Fig 13].

#### 9.4.3 RFC 793 Figure 9 — 오래된 중복 SYN 복구 (Reset 사용법)

"3-way handshake 가 왜 꼭 3단계여야 하는가?" 라는 시험 질문의 공식 답변이 이 그림에 있다. 과거 연결의 **중복 SYN(duplicate SYN)** 이 뒤늦게 도착했을 때, 응답을 받은 능동 측이 ACK 번호가 자신의 ISN과 일치하지 않음을 발견하고 `RST` 로 연결을 끊어 서버를 LISTEN 으로 되돌린다.

```mermaid
sequenceDiagram
    participant A as "TCP A"
    participant B as "TCP B"
    Note over A,B: "RFC 793 Figure 9 — Recovery from Old Duplicate SYN"
    Note over A: "CLOSED"
    Note over B: "LISTEN"
    A->>B: "SEQ=100, CTL=SYN"
    Note over A: "SYN-SENT"
    Note right of B: "(지연) 과거 중복 SYN=90 도착"
    Note over B: "SYN-RECEIVED (오판)"
    B-->>A: "SEQ=300, ACK=91, CTL=SYN,ACK"
    Note over A: "ACK=91 ≠ 101 — 불일치 감지"
    A->>B: "SEQ=91, CTL=RST"
    Note over B: "LISTEN (복구)"
    Note right of A: "원래 SEQ=100 도착"
    B-->>A: "SEQ=400, ACK=101, CTL=SYN,ACK"
    A->>B: "SEQ=101, ACK=401, CTL=ACK"
    Note over A: "ESTABLISHED"
    Note over B: "ESTABLISHED"
```

핵심은 **"SEQ 필드를 ACK=91에 맞춰 RST를 보내야 상대가 받아 준다"** 는 점이다. 공격자가 무분별하게 RST를 보내는 **RST injection** 을 막기 위해 수신 측은 RST의 SEQ 값이 자신의 윈도에 들어맞는지 검증한다 (RFC 5961) [RFC 793 §3.4 Fig 9, RFC 5961].

#### 9.4.4 혼잡 제어 상태 전이 다이어그램 (RFC 5681 기반)

§3.5의 flowchart가 "상태 간 전이"를 추상적으로 보였다면, 이 상태 다이어그램은 **Slow Start ↔ Congestion Avoidance ↔ Fast Recovery** 세 모드 간의 전이를 RFC 5681 "TCP Congestion Control"(2009) 기준으로 정리한다. TCP Reno의 핵심 뼈대다.

```mermaid
stateDiagram-v2
    [*] --> SlowStart
    SlowStart : "Slow Start\ncwnd 지수 증가\ncwnd *= 2 per RTT"
    CongestionAvoidance : "Congestion Avoidance\ncwnd 선형 증가\ncwnd += 1 MSS per RTT"
    FastRecovery : "Fast Recovery\ncwnd = ssthresh (half)\n중복 ACK 누적 전송"
    SlowStart --> CongestionAvoidance : "cwnd >= ssthresh"
    SlowStart --> SlowStart : "타임아웃\nssthresh = cwnd/2\ncwnd = 1"
    CongestionAvoidance --> FastRecovery : "3 Duplicate ACK"
    CongestionAvoidance --> SlowStart : "타임아웃\nssthresh = cwnd/2\ncwnd = 1"
    FastRecovery --> CongestionAvoidance : "새 ACK 수신\ncwnd = ssthresh"
    FastRecovery --> SlowStart : "타임아웃\nssthresh = cwnd/2\ncwnd = 1"
```

**타임아웃(RTO 만료)** 이 감지되면 언제나 `cwnd`를 1 MSS로 되돌려 Slow Start 로 회귀한다 — "RTO는 심각한 네트워크 상황" 을 의미하기 때문이다. 반면 **3 중복 ACK** 는 "적어도 후속 세그먼트는 도착했다" 라는 증거이므로 Fast Recovery 를 거쳐 Congestion Avoidance 로 복귀한다. 이 비대칭이 Reno 이후 **NewReno·CUBIC·BBR** 알고리즘의 차이를 만들었다 [RFC 5681 §3.1, §3.2].

#### 9.4.5 QUIC/HTTP/3 — 2024년대 TCP vs UDP 응용 지형

HTTP/3 이후의 현대 웹 스택에서 TCP와 UDP 의 역할이 어떻게 나뉘는지를 한 장에 정리한다. "UDP 는 DNS·DHCP·SNMP 용" 이라는 교과서적 설명은 **여전히 맞지만 불완전**하다 — QUIC 덕분에 UDP가 신뢰성 있는 대용량 스트림까지 담당한다.

```mermaid
flowchart TD
    App["응용 계층 프로토콜"] --> HTTP2["HTTP/2 (RFC 7540)"]
    App --> HTTP3["HTTP/3 (RFC 9114)"]
    App --> DNS["DNS / DHCP / SNMP / NTP / VoIP"]
    App --> FTP["FTP / SSH / SMTP / IMAP"]
    HTTP2 --> TLS["TLS 1.3 (RFC 8446)"]
    TLS --> TCP["TCP (RFC 9293, 1981·2022)"]
    HTTP3 --> QUIC["QUIC (RFC 9000, 2021)"]
    QUIC --> UDP["UDP (RFC 768, 1980)"]
    DNS --> UDP
    FTP --> TCP
    TCP --> IP["IP (IPv4 RFC 791 / IPv6 RFC 8200)"]
    UDP --> IP
    IP --> Link["링크 계층\n(IEEE 802.3 Ethernet / 802.11 Wi-Fi)"]
```

QUIC은 UDP 위에 **연결 관리·재전송·혼잡 제어·다중화·TLS 1.3 통합**을 구현해 TCP+TLS 대비 0-RTT·1-RTT 연결을 달성한다. 반대로 말하면 **"UDP = 비신뢰성" 이라는 정의는 L4 레벨의 서술일 뿐**이며, UDP 위에 신뢰성 계층을 쌓는 것은 금지되지 않는다 [RFC 9000 §1, RFC 9114 §1]. 2025년 기준 전 세계 HTTPS 트래픽의 약 30%(Google·Facebook·Cloudflare 주요 에지) 가 이미 QUIC/HTTP/3 로 전환되었고, iOS·Android 최신 버전은 기본적으로 HTTP/3 를 먼저 시도한다. 시험 범위에서는 **"HTTP/3 = QUIC = UDP 위에서 동작"** 이라는 연결 고리만 기억해도 충분하다.

### 9.5 심화 박스

#### 9.5.1 심화: "half-open" 연결과 RST 메커니즘

한쪽이 크래시·전원 차단으로 연결 정보를 잃었는데 반대쪽은 여전히 ESTABLISHED 로 남아 있는 상태를 **반쪽 열린 연결(half-open connection)** 이라 한다. RFC 793 Figure 10은 이를 "TCP A crash → B는 여전히 ESTABLISHED → A가 새 SYN 전송 → B가 ACK로 응답하지만 A는 자신이 보낸 적 없는 순서번호의 ACK이므로 RST 로 거부" 라는 절차로 해소한다. 실무에서는 서버-클라이언트 네트워크 단절 후 **TCP keepalive (RFC 1122 §4.2.3.6)** 로 2시간마다 0-byte 세그먼트를 보내 상대 생존을 확인하고, 응답 없으면 연결을 해제한다. `SO_KEEPALIVE` 소켓 옵션으로 활성화하며, Linux 에서는 `/proc/sys/net/ipv4/tcp_keepalive_time` (기본 7200초)·`tcp_keepalive_intvl` (75초)·`tcp_keepalive_probes` (9회) 로 조정한다. "TCP 는 연결 유지 기능이 내장되어 있지 않다" 같은 선택지는 keepalive 때문에 엄밀히는 **틀린** 서술이지만, 기본적으로 **옵션**이므로 출제 의도에 따라 달라진다 [RFC 793 §3.4 Fig 10, RFC 1122 §4.2.3.6].

#### 9.5.2 심화: Nagle 알고리즘과 Delayed ACK의 데드락

§5.8에서 짧게 다룬 Nagle-Delayed ACK 상호작용을 구체적으로 살펴본다. Nagle(RFC 896, 1984)은 **"작은 데이터를 버퍼에 모아 한 번에 전송"**하려 **미확인 데이터(unacknowledged)가 있으면 작은 조각의 즉시 송신을 금지**한다. Delayed ACK(RFC 1122 §4.2.3.2)는 **"ACK를 모아 한 번에 응답"**하려 **최대 200ms 대기** 한다. 두 기법은 대역폭 효율에는 좋지만, **"요청-응답-요청" 패턴의 RPC** 에서 극단적인 지연을 만든다 — 송신 측은 Nagle 때문에 작은 payload 전송을 미루고, 수신 측은 Delayed ACK 때문에 ACK를 미루며, 양쪽이 상대의 움직임을 기다리는 **"Nagle deadlock"** 이 발생한다. 실측에서 200ms 주기의 응답 지연 스파이크가 보인다면 90% 이상이 이 조합 때문이다. 해결은 (1) 송신 측 `TCP_NODELAY` (Nagle 비활성화) 설정, (2) 수신 측 `TCP_QUICKACK` (Linux; 즉시 ACK) 설정, (3) 응용이 충분히 큰 단위로 `write()` 한 번에 보내는 것이다. 실시간 게임·전자거래·RPC 프레임워크(gRPC 포함)는 기본적으로 `TCP_NODELAY` 를 켜 둔다 [RFC 896, RFC 1122 §4.2.3.2].

#### 9.5.3 심화: UDP는 정말 "체크섬만 하고 버린다"인가 (옵션 비활성화와 UDP Lite)

RFC 768은 "An all zero transmitted checksum value means that the transmitter generated no checksum" 이라 명시한다 — 즉 IPv4 의 UDP 는 **체크섬을 0으로 보내 아예 검사하지 않도록 할 수 있다**. 초기 NFS · DNS 구현에서 성능 이유로 활용되기도 했으나, IPv6에서는 RFC 8200 §8.1 에 의해 **UDP 체크섬이 필수**가 되었다 (단, 터널링 시 RFC 6935·6936 예외). 한편 음성·영상 응용은 "헤더만 검증되면 본문 비트 오류는 허용 가능" 한 경우가 많은데, 이를 위해 **UDP Lite (RFC 3828)** 가 만들어졌다. UDP Lite 는 Length 필드를 **Checksum Coverage** 필드로 재해석해서 헤더 8바이트만 체크섬하거나, 처음 N바이트까지만 체크섬할 수 있다. H.264·VoIP 코덱처럼 비트 오류에 강한 응용에서 쓴다. 정처산기 범위에서는 UDP Lite 가 나올 가능성은 낮지만, "UDP 체크섬은 항상 계산된다" 가 무조건 참이 아니라는 점은 알아둘 만하다 [RFC 768, RFC 3828, RFC 8200 §8.1].

#### 9.5.4 심화: 유닉스 파이프 — 전송 계층과 IPC의 경계

`man 7 pipe` 는 "A pipe has a read end and a write end. … The communication channel provided by a pipe is a byte stream: there is no concept of message boundaries." 라고 정의한다. 바로 이 **"바이트 스트림, 메시지 경계 없음"** 이라는 특성이 TCP 와 동일하다. 파이프는 같은 호스트 내부 프로세스 간의 통신(IPC, Inter-Process Communication) 에 사용되고 TCP 는 호스트 간 통신에 사용된다는 점만 다를 뿐, **"앞쪽에서 쓴 바이트가 뒤쪽에서 동일한 순서로 읽힌다"** 는 **바이트 스트림 추상화** 는 동일하다. UDP 는 이에 비해 "메시지(데이터그램) 경계 보존" 이 핵심이어서 **UNIX 도메인 소켓의 `SOCK_SEQPACKET`** 또는 **`mkfifo` + `read()/write()` + 크기 명시** 조합과 더 유사하다. 이 대비는 소켓 API 시험 문제에서 `SOCK_STREAM` vs `SOCK_DGRAM` 이 각각 TCP·UDP 에 대응하는 이유를 뒷받침한다 [man 7 pipe, man 7 socket].

#### 9.5.5 심화: HTTP Keep-Alive와 TCP 연결 수명 — RFC 7230 §6.3 해설

단일 웹 페이지 로드는 수십~수백 개 리소스(HTML·CSS·JS·이미지·폰트) 를 내려받아야 하는데, 리소스마다 새 TCP 연결을 3-way handshake + TLS 핸드셰이크로 여닫으면 RTT 왕복이 쌓여 체감 지연이 치명적으로 늘어난다. RFC 7230 §6.3 ("Persistence") 은 이 문제를 해결하기 위해 **"HTTP/1.1 defaults to the use of persistent connections, allowing multiple requests and responses to be carried over a single connection"** 이라고 명시한다 — HTTP/1.1 부터는 **연결 재사용이 기본값**이며, 종료하려면 명시적으로 `Connection: close` 헤더를 보내야 한다. HTTP/1.0 에서는 반대로 연결 종료가 기본값이었고 `Connection: keep-alive` 로 연장을 요청했다 [RFC 7230 §6.3]. RFC 7230 §6.3.2 는 여기에 더해 **Pipelining** — 서버 응답을 기다리지 않고 여러 요청을 한 연결로 연이어 보내는 최적화 — 을 정의하지만, 실무에서는 **"요청 순서가 응답 순서와 달라질 경우 HOL(Head-of-Line) Blocking"** 문제 때문에 대부분 HTTP/1.1 구현이 파이프라이닝을 끈 채 **여러 연결(보통 6개)** 을 병렬 사용하는 방식을 택했다. 이 한계가 HTTP/2(RFC 7540) 의 **바이너리 프레이밍 + 단일 TCP 위 다중 스트림** 설계의 직접적 동기가 되었다. HTTP/3(RFC 9114) 는 여기서 한 발 더 나아가 **QUIC(UDP) 위에서 스트림별 독립 신뢰성**을 구현해 TCP HOL Blocking 자체를 제거했다. 즉 "TCP는 신뢰성·UDP는 비신뢰성" 이라는 교과서적 대비는 2025년 기준 HTTP 스택에서는 오히려 뒤집혀 **"HTTP/3 쓰려면 UDP 필수"** 가 현실이다 [RFC 7230 §6.3, RFC 9000 §1, RFC 9114 §1].

#### 9.5.6 심화: SACK·Window Scaling·Timestamp — RFC 793 옵션 3종 세트

RFC 793 §3.1 Options 필드는 1981년 기준으로 End-of-Option(Kind=0)·No-Operation(Kind=1)·Maximum Segment Size(Kind=2) 세 가지만 정의했지만, 이후 40년간 여러 옵션이 추가되어 현대 TCP 성능을 좌우한다. 필기에서는 이름 정도만 물어보지만 실무 맥락에서 세 가지는 알아둘 만하다.

**Window Scaling (RFC 7323, 옛 RFC 1323)** 은 Window 필드가 16비트라 64 KB 이상을 표현하지 못하는 한계를 해소한다. 핸드셰이크 시 양측이 `WScale` 옵션(Kind=3, Length=3) 으로 **"내 윈도는 실제로는 2^S 배로 해석해 주세요"** 라는 스케일 팩터 S (0~14) 를 교환한다. 이를 통해 최대 `65535 × 2^14 ≈ 1 GB` 수신 윈도를 광고할 수 있다. 대역폭이 10 Gbps, RTT 100ms 급인 현대 장거리 링크에서 **BDP(Bandwidth-Delay Product)** 를 채우려면 필수다 [RFC 7323 §2].

**SACK (Selective ACK, RFC 2018)** 은 Kind=5 옵션으로, 누적 ACK 의 한계를 보완한다. RFC 793 기본 ACK 는 "다음 기대 바이트" 만 알려 주므로, 중간에 하나의 세그먼트가 유실되면 **그 뒤에 정상 도착한 세그먼트 전체를 재전송**해야 할 수 있다(Go-Back-N). SACK 은 수신 측이 "정상 수신한 구간의 블록들"을 명시적으로 알려 주어, 송신 측이 **손실된 세그먼트만 선택적으로 재전송**할 수 있게 한다(Selective Repeat). Linux·Windows·macOS 모두 2000년대 중반 이후 기본 활성화. SACK 협상은 3-way handshake SYN 에 `SACK Permitted` (Kind=4) 옵션을 실어 시작한다 [RFC 2018].

**Timestamp (RFC 7323 §3)** 는 Kind=8 옵션으로, 세그먼트 송신·수신 시각을 교환해 **RTT 측정 정확도를 높이고** **PAWS(Protection Against Wrapped Sequence numbers)** 를 제공한다. 10 Gbps 링크에서는 32비트 순서 번호 공간이 몇 초 안에 순환(wrap around) 할 수 있는데, Timestamp 가 없으면 순환한 오래된 세그먼트가 새 세그먼트로 오인될 수 있다. Timestamp 는 양측에 엄격히 단조 증가하는 "TSval / TSecr" 쌍을 보내 이 혼동을 차단한다. 다만 개인정보 보호 관점에서 부팅 시간이 드러날 수 있어 Linux 는 4.10 이후 `net.ipv4.tcp_timestamps = 2` 로 무작위화된 값을 사용한다 [RFC 7323 §4, §5].

세 옵션 모두 SYN·SYN+ACK 단계에서 협상되므로, 한쪽이라도 지원하지 않으면 비활성화된다. 패킷 캡처로 `tcp.options.wscale == 10` 같은 값을 확인하면 "이 연결은 최대 64 MB 윈도를 광고한다" 는 뜻이다.

#### 9.5.7 심화: ISN 선택과 보안 — 왜 "예측 가능한 순서 번호" 는 위험한가

RFC 793 §3.3 은 ISN(Initial Sequence Number) 을 **"32비트 클럭"** 에 기반해 선택한다고 기술한다 — 4μs 마다 1씩 증가하는 글로벌 카운터에서 시작값을 가져온다는 의미다. 이 단순 규칙은 1980년대에는 문제없었지만, 1985년 Robert Morris 가 "A Weakness in the 4.2BSD Unix TCP/IP Software" 라는 유명한 메모에서 **"ISN이 예측 가능하면 공격자가 정당한 클라이언트를 가장해 SYN-ACK 없이도 ACK 만으로 연결을 위조할 수 있다"** 는 **TCP Sequence Prediction Attack** 을 지적했다. 이후 Kevin Mitnick-Tsutomu Shimomura 사건(1994) 에서 실제로 이 공격이 사용되었다. 대응으로 RFC 1948(Bellovin, 1996) 은 **"랜덤한 값 + 암호학적 해시"** 로 ISN을 생성하는 방식을 제안했고, 현대 RFC 6528 (2012) 는 이를 정식화했다 — ISN = M + F(localip, localport, remoteip, remoteport, secret), 여기서 M은 단조 증가 타이머, F는 암호 해시(MD5·SHA 계열), secret 은 부팅 시 선택된 비공개 키다. Linux 커널도 2001년 이후 이 방식으로 ISN 을 생성한다. 실무에서는 거의 드러나지 않는 세부 규격이지만, **"TCP는 본질적으로 평문 프로토콜이며 무결성·인증은 TLS(L5/L6) 로 제공된다"** 는 계층 책임 분리를 이해하는 데 중요한 사례다 [RFC 793 §3.3, RFC 1948, RFC 6528].

### 9.6 추가 연습문제

#### 문제 6 (4지선다 — RFC 793 §3.1 헤더 출처)

RFC 793에 정의된 TCP 헤더의 Sequence Number(32비트) 필드에 대한 설명으로 옳지 않은 것은?

① SYN 플래그가 설정되지 않은 일반 세그먼트에서는 이 세그먼트 첫 데이터 옥텟의 순서 번호를 의미한다.  
② SYN 플래그가 설정된 세그먼트에서는 Initial Sequence Number(ISN)를 담으며, 첫 데이터 옥텟은 ISN+1이다.  
③ FIN 플래그는 순서 번호 공간을 차지하지 않으므로, FIN 세그먼트에 대한 ACK의 Ack Number 는 FIN의 SEQ 값과 같다.  
④ Acknowledgment Number 는 "수신 측이 다음에 받기를 기대하는 순서 번호" 를 의미하며, 그 이전의 모든 바이트는 수신 완료로 간주된다.

**[정답]** ③  
**해설:** FIN은 SYN과 마찬가지로 **순서 번호 공간에서 1바이트를 소비**한다. 따라서 FIN의 SEQ 가 `v` 였다면 응답 ACK의 Ack Number 는 `v+1` 이다. 이 규칙 덕분에 데이터가 없는 FIN·SYN 세그먼트도 순서 번호 추적에 정확히 반영된다. ①·②·④ 는 RFC 793 §3.1 (Header Format — Sequence Number / Acknowledgment Number) 의 정의를 그대로 반영한다.  
**근거:** RFC 793 §3.1 — "If SYN is present the sequence number is the initial sequence number (ISN) and the first data octet is ISN+1"; §3.5 Figure 13 (4-way close에서 FIN 이후 ACK가 `v+1`)

#### 문제 7 (4지선다 — RFC 768 출처)

RFC 768 "User Datagram Protocol"의 정의에 근거할 때, UDP 헤더와 관련된 설명 중 옳은 것은?

① UDP Length 필드의 최소값은 0이다 (데이터가 없는 경우).  
② UDP Checksum 필드는 IP 헤더 전체와 UDP 헤더·데이터 모두를 합쳐 계산한다.  
③ IPv4 환경에서 Checksum 필드를 0으로 전송하면 수신 측은 체크섬 검증을 생략한다.  
④ UDP 헤더에는 Sequence Number 가 있어 수신 측이 데이터그램을 재정렬할 수 있다.

**[정답]** ③  
**해설:** RFC 768은 "An all zero transmitted checksum value means that the transmitter generated no checksum" 라 명시한다. IPv4 환경에서 송신자가 체크섬 계산을 생략하고 0을 기록해 보내면 수신 측은 체크섬 검증을 하지 않는다. ① Length 최소값은 **8** 이다 — 헤더 자체가 8바이트이기 때문. ② 체크섬 계산에는 IP 전체 헤더가 아니라 **12바이트 의사 헤더**(출발지 IP·목적지 IP·zero·protocol·UDP length)만 포함된다. ④ UDP 에는 Sequence Number 필드 자체가 없으며, 재정렬은 응용 계층이 직접 수행한다.  
**근거:** RFC 768 Fields — "Length ... minimum value of the length is eight"; "An all zero transmitted checksum value means that the transmitter generated no checksum"; RFC 8200 §8.1 (IPv6 에서는 체크섬 필수)

#### 문제 8 (약술형 — RFC 793 §3.5 + RFC 5681 융합)

**문항:** TCP 연결이 `TIME-WAIT` 상태로 들어가는 조건을 RFC 793 §3.5 기준으로 설명하고, `TIME-WAIT` 상태가 `2MSL` 동안 유지되어야 하는 이유 **두 가지**를 서술하시오. 덧붙여, 고부하 웹 서버에서 `TIME-WAIT` 소켓이 폭증할 때 실무적으로 고려할 수 있는 완화 전략 **두 가지**를 함께 쓰시오.

**[정답]**

- **TIME-WAIT 진입 조건 (RFC 793 §3.5 Figure 13)**: **능동 종료자(Active Closer)** 인 TCP A가 먼저 FIN을 보낸 뒤, 상대가 ACK·FIN 을 차례로 보내 오면 A가 마지막 ACK를 보내면서 `FIN-WAIT-2 → TIME-WAIT` 로 전이한다. 수동 종료자(Passive Closer)인 B는 `LAST-ACK → CLOSED` 로 직접 이동하므로 TIME-WAIT을 거치지 않는다.
- **2MSL 유지의 이유**
  1. **마지막 ACK 유실 대비** — A가 보낸 마지막 ACK가 네트워크에서 유실되면 B가 FIN 을 재전송한다. A가 TIME-WAIT 으로 남아 있어야 이 재전송 FIN 을 받아 다시 ACK 로 응답할 수 있다. 이미 CLOSED 로 전이했다면 RST 만 보낼 수 있어 B가 비정상 종료 상태로 남는다.
  2. **이전 연결의 지연된 세그먼트 배제** — 동일한 4튜플(local IP · local port · remote IP · remote port)로 연결이 재수립되는 경우, 과거 연결에서 지연되어 떠돌던 세그먼트가 새 연결에 섞이면 안 된다. MSL(Maximum Segment Lifetime, 실용 상 BSD 120초·Linux 60초) 의 두 배 동안 기다리면 네트워크에서 지연 중인 세그먼트가 모두 소멸해 안전하다.
- **실무 완화 전략**
  1. **`SO_REUSEADDR` / `SO_REUSEPORT`** 소켓 옵션으로 TIME-WAIT 중인 4튜플이라도 서버가 새 리스닝 소켓으로 재사용할 수 있게 한다. (Linux 3.9 이후 `SO_REUSEPORT` 는 커널 로드밸런싱까지 지원.)
  2. **클라이언트 측 연결 재사용** — HTTP Keep-Alive(RFC 7230 §6.3 — persistent connections) 이나 HTTP/2 다중화로 매 요청마다 새 TCP 연결을 여닫지 않도록 한다. 커넥션 풀(connection pool) 도 같은 목적이다. 또한 리버스 프록시(HAProxy · Nginx) 를 앞단에 두고 업스트림 연결을 오래 유지하면 TIME-WAIT 부담이 백엔드가 아닌 프록시에 집중된다.

**근거:** RFC 793 §3.5 (Closing a Connection; Figure 13 "Normal Close Sequence"); RFC 1122 §4.2.2.13 (TIME-WAIT 2MSL); RFC 7230 §6.3 (HTTP/1.1 Persistent Connections); `man 7 socket` (SO_REUSEADDR / SO_REUSEPORT)

#### 문제 9 (4지선다 — RFC 9293·RFC 5681 융합 — 최신 규격)

다음 중 RFC 9293 "Transmission Control Protocol (TCP)" (2022) 와 RFC 5681 "TCP Congestion Control" 에 대한 설명으로 옳지 않은 것은?

① RFC 9293은 1981년 RFC 793의 공식 개정판으로, RFC 793·RFC 1122 §4.2·RFC 6093·RFC 6528·RFC 6691 등의 변경사항을 통합·재정리했다.  
② RFC 5681은 Slow Start, Congestion Avoidance, Fast Retransmit, Fast Recovery 의 네 가지 알고리즘을 "TCP 혼잡 제어의 기본" 으로 정의한다.  
③ RFC 9293 개정 이후에도 3-way handshake 의 세그먼트 교환 횟수는 3회로 유지되며, SYN·FIN 이 순서 번호 공간에서 1바이트를 소비한다는 규칙도 동일하게 유지된다.  
④ QUIC(RFC 9000) 은 TCP의 대체이므로 RFC 9293이 발효되면서 정식으로 폐기(obsoleted) 되었다.

**[정답]** ④  
**해설:** QUIC은 UDP 위에서 **별도의 신뢰성 전송 계층을 제공**하는 프로토콜로, TCP를 폐기하지 않는다 — 두 프로토콜은 공존한다. HTTP/3(RFC 9114) 가 QUIC 위에서 동작하지만, 기존 HTTP/1.1·HTTP/2 는 여전히 TCP 를 사용한다. RFC 9293 자체도 폐기 대상에 QUIC 이나 UDP 를 언급하지 않는다. ① RFC 9293 Status of Memo 에 명시된 폐기 목록이 정확하다. ② RFC 5681 §3 ("The Congestion Control Algorithm") 에서 네 가지 알고리즘을 기본 요소로 지정한다. ③ RFC 9293은 RFC 793의 3-way handshake 절차를 그대로 유지한다.  
**근거:** RFC 9293 Status of Memo (Obsoletes: 793, 879, 2873, 6093, 6429, 6528, 6691; Updates: 1011, 1122, 5961); RFC 5681 §3 "The Congestion Control Algorithm"; RFC 9000 §1 "QUIC is a UDP-based, stream-multiplexing, encrypted transport protocol"

#### 문제 10 (4지선다 — RFC 7230 §6.3 출처, HTTP·TCP 융합)

다음은 HTTP/1.1 지속 연결(persistent connection) 과 TCP의 관계에 대한 설명이다. 옳지 않은 것은?

① RFC 7230 §6.3 에 따르면 HTTP/1.1 은 기본적으로 지속 연결을 사용하며, 연결을 종료하려면 `Connection: close` 헤더가 필요하다.  
② 단일 TCP 연결을 재사용하면 3-way handshake 와 TLS 핸드셰이크의 RTT 비용을 절감할 수 있다.  
③ HTTP/1.1 지속 연결 위에서 동작하려면 각 메시지가 `Content-Length` 또는 `Transfer-Encoding: chunked` 등으로 **자체 정의된 길이**를 표현해야 한다.  
④ HTTP/2 는 HTTP/1.1 의 지속 연결·파이프라이닝 한계를 극복하기 위해 UDP 위의 QUIC 프로토콜을 채택했다.

**[정답]** ④  
**해설:** HTTP/2(RFC 7540, 2015) 는 여전히 **TCP 위에서 동작**하며, **단일 TCP 연결 내에서 바이너리 프레이밍과 다중 스트림**을 사용해 HTTP/1.1 의 HOL Blocking · 파이프라이닝 문제를 부분적으로 해소했다. UDP+QUIC 위에서 동작하는 것은 **HTTP/3 (RFC 9114, 2022)** 이다. HTTP/2 자체는 TCP 를 유지했고, TCP HOL Blocking 은 여전히 남아 있었기 때문에 HTTP/3 로의 전환이 이어졌다. ①·②·③ 은 RFC 7230 §6.3 의 지속 연결 정의를 그대로 반영한다.  
**근거:** RFC 7230 §6.3 "Persistence"; RFC 7540 §1 "HTTP/2 enables a more efficient use of network resources"; RFC 9114 §1 "HTTP/3"

### 9.7 추가 읽을거리

| 소스 | 형식 | 위치 |
|---|---|---|
| RFC 793 — Transmission Control Protocol (Postel, 1981) | RFC | https://www.rfc-editor.org/rfc/rfc793 |
| RFC 768 — User Datagram Protocol (Postel, 1980) | RFC | https://www.rfc-editor.org/rfc/rfc768 |
| RFC 7230 — HTTP/1.1 Message Syntax and Routing (Fielding & Reschke, 2014) | RFC | https://www.rfc-editor.org/rfc/rfc7230 |
| RFC 9293 — Transmission Control Protocol (TCP) (Eddy, 2022) | RFC | https://www.rfc-editor.org/rfc/rfc9293 |
| RFC 5681 — TCP Congestion Control (Allman·Paxson·Blanton, 2009) | RFC | https://www.rfc-editor.org/rfc/rfc5681 |
| RFC 896 — Congestion Control in IP/TCP Internetworks (Nagle, 1984) | RFC | https://www.rfc-editor.org/rfc/rfc896 |
| RFC 1122 — Requirements for Internet Hosts — Communication Layers | RFC | https://www.rfc-editor.org/rfc/rfc1122 |
| RFC 3828 — The Lightweight User Datagram Protocol (UDP-Lite) | RFC | https://www.rfc-editor.org/rfc/rfc3828 |
| RFC 5961 — Improving TCP's Robustness to Blind In-Window Attacks | RFC | https://www.rfc-editor.org/rfc/rfc5961 |
| RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification | RFC | https://www.rfc-editor.org/rfc/rfc8200 |
| RFC 9000 — QUIC: A UDP-Based Multiplexed and Secure Transport | RFC | https://www.rfc-editor.org/rfc/rfc9000 |
| RFC 9114 — HTTP/3 | RFC | https://www.rfc-editor.org/rfc/rfc9114 |
| ISO/IEC 7498-1:1994 — OSI Basic Reference Model | ISO 표준 | https://www.iso.org/standard/20269.html |
| IEEE 802.3-2022 — Ethernet | IEEE 표준 | https://standards.ieee.org/ieee/802.3/ |
| TTA 정보통신용어사전 — TCP (Transmission Control Protocol) | TTA 용어사전 | https://terms.tta.or.kr/dictionary/dictionaryView.do?word_seq=058539-1 |
| GeeksforGeeks — TCP/IP Model | 튜토리얼 | https://www.geeksforgeeks.org/tcp-ip-model/ |
| Linux man page — pipe(7) | man | https://man7.org/linux/man-pages/man7/pipe.7.html |
| Linux man page — socket(7) | man | https://man7.org/linux/man-pages/man7/socket.7.html |

## 관련 항목

- [이전: 인터넷 구성](1_2_3_인터넷_구성.md)
- [다음: IP 주소 체계](1_2_5_IP_주소_체계.md)
- **같은 중영역 항목**
  - [프로토콜](1_2_1_프로토콜.md)
  - [OSI-7 계층](1_2_2_OSI-7_계층.md)
  - [인터넷 구성](1_2_3_인터넷_구성.md)
  - [IP 주소 체계](1_2_5_IP_주소_체계.md)
