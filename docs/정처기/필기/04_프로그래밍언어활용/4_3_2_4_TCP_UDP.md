---
title: "TCP/UDP"
subject: "정처기"
track: "필기"
대영역번호: 4
대영역: "프로그래밍언어활용"
중영역번호: 3
중영역: "응용 SW 기초 기술활용"
세부번호: 2
세부명: "네트워크 기초 활용"
세세번호: 4
세세명: "TCP/UDP"
slug: "4_3_2_4_TCP_UDP"
prev: "4_3_2_3_IP"
next: "4_3_3_1_웹서버"
related_jeongcheosangi:
  - "1_2_4_TCP_UDP"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- TCP(연결지향, 신뢰성)와 UDP(비연결, 비신뢰성)의 핵심 차이를 비교·설명할 수 있다.
- TCP 3-way handshake(SYN→SYN-ACK→ACK) 과정과 4-way 연결 해제 과정을 단계별로 기술할 수 있다.
- TCP 흐름 제어(슬라이딩 윈도우)와 혼잡 제어(Slow Start, Congestion Avoidance, Fast Retransmit, Fast Recovery)를 설명할 수 있다.
- UDP 헤더 8바이트 구조와 UDP 적합 응용(멀티미디어, DNS, SNMP)을 열거할 수 있다.
- HTTP/2(멀티플렉싱)와 HTTP/3(QUIC over UDP)의 특징을 구분할 수 있다.
- 정처기 빈출 패턴인 TCP/UDP 특성 비교 함정을 식별할 수 있다.

## 2. 개념 이해

> (정처산기 [1_2_4_TCP_UDP](/jeongcheosangi/pilgi/1_2_4_TCP_UDP) 기반 + 정처기 출제 보강)

### 2.1 정의

**전송 계층 프로토콜(Transport Layer Protocol)**은 OSI 7계층의 4계층(L4)에 위치하며, 호스트에서 실행되는 응용 프로세스 간 논리적 통신 채널을 제공한다. 대표 프로토콜은 **TCP**와 **UDP**이다.

- **TCP(Transmission Control Protocol, 전송 제어 프로토콜)**: 연결지향형(Connection-Oriented), 신뢰성(Reliable) 프로토콜. RFC 793(1981). 3-way handshake로 연결 설정, 바이트 스트림 서비스 제공.
- **UDP(User Datagram Protocol, 사용자 데이터그램 프로토콜)**: 비연결형(Connectionless), 비신뢰성(Unreliable) 프로토콜. RFC 768(1980). 헤더 8바이트, 최소 오버헤드.

두 프로토콜은 **포트 번호(Port Number, 16비트)**를 사용하여 프로세스-투-프로세스 통신을 구현한다. (IP 주소, 포트 번호)의 쌍을 **소켓(Socket)**이라 한다.

### 2.2 TCP vs UDP 비교

| 항목 | TCP | UDP |
|------|-----|-----|
| 연결 방식 | 연결지향(Connection-Oriented) | 비연결(Connectionless) |
| 신뢰성 | 보장 (순서, 손실, 중복 제어) | 미보장 |
| 흐름 제어 | 있음 (슬라이딩 윈도우) | 없음 |
| 혼잡 제어 | 있음 (Slow Start 등) | 없음 |
| 헤더 크기 | 20~60바이트 (가변) | **8바이트** (고정) |
| PDU 명칭 | 세그먼트(Segment) | 데이터그램(Datagram) |
| 속도 | 상대적으로 느림 | **빠름** |
| 대표 응용 | HTTP, HTTPS, FTP, SMTP, SSH | DNS, DHCP, SNMP, 스트리밍, VoIP |

### 2.3 포트 번호 체계

포트 번호는 **16비트(0~65535)**. IANA가 세 구간으로 관리:

| 구분 | 범위 | 용도 |
|------|------|------|
| Well-known Port | 0~1023 | 시스템 예약 (HTTP:80, HTTPS:443, SSH:22...) |
| Registered Port | 1024~49151 | IANA 등록 응용 (MySQL:3306, PostgreSQL:5432...) |
| Dynamic/Ephemeral Port | 49152~65535 | 클라이언트 임시 할당 |

## 3. 심화

### 3.1 TCP 3-way Handshake (연결 설정)

TCP는 데이터 전송 전 3개의 세그먼트 교환으로 연결을 설정한다.

```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    Note over C: CLOSED
    Note over S: LISTEN
    C->>S: 1. SYN (seq=x)
    Note over C: SYN_SENT
    S-->>C: 2. SYN+ACK (seq=y, ack=x+1)
    Note over S: SYN_RCVD
    C->>S: 3. ACK (seq=x+1, ack=y+1)
    Note over C,S: ESTABLISHED
    C->>S: 데이터 전송 시작
```

| 단계 | 방향 | 내용 |
|------|------|------|
| 1단계 | 클라이언트 → 서버 | **SYN** 전송. 클라이언트 ISN(Initial Sequence Number) = x |
| 2단계 | 서버 → 클라이언트 | **SYN+ACK** 전송. 서버 ISN=y, ack=x+1 (클라이언트 다음 기대 번호) |
| 3단계 | 클라이언트 → 서버 | **ACK** 전송. ack=y+1 (서버 다음 기대 번호). 연결 ESTABLISHED |

3-way handshake를 통해 양측이 서로의 **ISN, 수신 윈도 크기, 최대 세그먼트 크기(MSS)**를 합의한다.

### 3.2 TCP 4-way Termination (연결 해제)

TCP는 전이중(Full Duplex) 통신이므로 각 방향의 종료를 독립적으로 처리한다.

```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    Note over C,S: ESTABLISHED
    C->>S: 1. FIN (seq=u)
    Note over C: FIN_WAIT_1
    S-->>C: 2. ACK (ack=u+1)
    Note over S: CLOSE_WAIT
    Note over C: FIN_WAIT_2
    S->>C: 3. FIN (seq=v)
    Note over S: LAST_ACK
    C-->>S: 4. ACK (ack=v+1)
    Note over C: TIME_WAIT (2MSL)
    Note over S: CLOSED
    Note over C: CLOSED (2MSL 후)
```

- **TIME_WAIT**: 클라이언트가 마지막 ACK 후 2MSL(Maximum Segment Lifetime×2)동안 대기. 마지막 ACK 유실 대비 및 이전 연결의 지연 세그먼트가 새 연결에 섞이는 현상 방지.

### 3.3 TCP 신뢰성 보장 메커니즘

TCP는 다음 메커니즘으로 신뢰성을 보장한다.

| 메커니즘 | 설명 |
|----------|------|
| **순서 번호(Sequence Number)** | 세그먼트에 번호 부여, 수신측이 순서 재조립 |
| **확인 응답(ACK)** | 수신측이 다음 기대 바이트 번호를 ACK로 전송 |
| **재전송(Retransmission)** | 타임아웃(Timeout) 또는 중복 ACK 3개 수신 시 재전송 |
| **흐름 제어(Flow Control)** | 수신 버퍼 크기 기반 슬라이딩 윈도우로 송신 속도 조절 |
| **혼잡 제어(Congestion Control)** | 네트워크 과부하 방지, 송신 속도 동적 조절 |

### 3.4 흐름 제어 — 슬라이딩 윈도우(Sliding Window)

수신측 버퍼 크기를 초과하는 데이터 전송을 방지한다. 수신측은 TCP 헤더의 **윈도우 크기(Window Size)** 필드로 현재 수신 가능한 버퍼 크기를 송신측에 알린다.

```mermaid
flowchart LR
    subgraph Sender["송신측"]
        direction LR
        W1["윈도우 슬롯 1"] --> W2["윈도우 슬롯 2"] --> W3["윈도우 슬롯 3"]
    end
    Sender -->|ACK 수신 시 윈도우 슬라이딩| Sender
    Sender -->|세그먼트 전송| Receiver["수신측\n버퍼"]
    Receiver -->|윈도우 크기 광고(ACK)| Sender
```

- 윈도우 크기 = 0이면 수신 버퍼 포화 → 송신 중지(제로 윈도우)
- 수신 버퍼 여유 생기면 윈도우 크기 증가 알림 → 송신 재개

### 3.5 혼잡 제어 — 4단계 알고리즘

TCP 혼잡 제어는 네트워크 자체의 혼잡을 방지하기 위해 **혼잡 윈도우(cwnd, Congestion Window)** 크기를 동적으로 조절한다.

```mermaid
flowchart TD
    SS["Slow Start\n초기 cwnd=1 MSS\n매 RTT마다 2배 증가(지수)"]
    CA["Congestion Avoidance\ncwnd ≥ ssthresh 도달 시\nRTT마다 1 MSS씩 선형 증가"]
    FR["Fast Retransmit\n3개 중복 ACK 수신 시\n즉시 재전송 (타임아웃 불필요)"]
    FRec["Fast Recovery\nssthresh = cwnd/2\ncwnd = ssthresh + 3\nCA 상태로 전환"]
    Timeout["타임아웃\nssthresh = cwnd/2\ncwnd = 1 MSS\nSlow Start로 재시작"]

    SS -->|cwnd ≥ ssthresh| CA
    CA -->|3 중복 ACK| FR
    FR --> FRec
    FRec --> CA
    CA -->|타임아웃| Timeout
    Timeout --> SS
    SS -->|타임아웃| Timeout
```

| 단계 | 조건 | cwnd 변화 |
|------|------|-----------|
| **Slow Start** | 연결 시작, 타임아웃 후 | 1 MSS → RTT마다 2배(지수 증가) |
| **Congestion Avoidance** | cwnd ≥ ssthresh | RTT마다 1 MSS 증가(선형) |
| **Fast Retransmit** | 3 중복 ACK 수신 | 즉시 재전송 |
| **Fast Recovery** | Fast Retransmit 후 | ssthresh=cwnd/2, cwnd=ssthresh+3, CA 전환 |
| 타임아웃 | 타임아웃 | ssthresh=cwnd/2, cwnd=1, Slow Start |

> "Slow Start"는 이름과 달리 실제로는 **지수 증가**로 빠르게 cwnd를 늘린다. "천천히 시작한다"는 뜻이지만 증가 속도는 빠름.

### 3.6 TCP 헤더 구조 (20~60바이트)

| 필드 | 크기(비트) | 설명 |
|------|----------|------|
| 출발지 포트(Source Port) | 16 | 송신 프로세스 포트 |
| 목적지 포트(Destination Port) | 16 | 수신 프로세스 포트 |
| 순서 번호(Sequence Number) | 32 | 데이터 첫 바이트 번호 |
| 확인 번호(Acknowledgment Number) | 32 | 다음 기대 바이트 번호 |
| 데이터 오프셋 | 4 | 헤더 길이(4바이트 단위) |
| 제어 비트(Flags) | 6 | SYN, ACK, FIN, RST, PSH, URG |
| 윈도우 크기(Window Size) | 16 | 흐름 제어용 수신 버퍼 크기 |
| 체크섬(Checksum) | 16 | 오류 검출 |
| 긴급 포인터 | 16 | URG 비트 설정 시 긴급 데이터 포인터 |
| 옵션(Options) | 0~40바이트 | MSS, 타임스탬프 등 (가변) |

### 3.7 UDP 헤더 구조 (8바이트 고정)

| 필드 | 크기(바이트) | 설명 |
|------|------------|------|
| 출발지 포트(Source Port) | 2 | 송신 프로세스 포트 |
| 목적지 포트(Destination Port) | 2 | 수신 프로세스 포트 |
| 길이(Length) | 2 | UDP 헤더+데이터 전체 길이 |
| 체크섬(Checksum) | 2 | 오류 검출(선택적) |

UDP 헤더는 단 **8바이트**로, TCP의 최소 20바이트보다 훨씬 가볍다. 재전송, 순서 보장, 흐름 제어 모두 없으므로 **낮은 지연(Low Latency)**이 필요한 응용에 적합하다.

### 3.8 HTTP 버전별 TCP/UDP 활용

| HTTP 버전 | 전송 프로토콜 | 핵심 특징 |
|-----------|-------------|-----------|
| HTTP/1.1 | TCP | Persistent 연결, Head-of-Line Blocking 문제 |
| HTTP/2 | TCP | **멀티플렉싱(Multiplexing)**, 헤더 압축(HPACK), 서버 푸시 |
| **HTTP/3** | **UDP(QUIC)** | QUIC 기반, 0-RTT 연결, Head-of-Line Blocking 해결 |

**QUIC(Quick UDP Internet Connections)**: Google이 개발한 UDP 기반 전송 프로토콜. TCP의 핸드셰이크 지연을 줄이고 Head-of-Line Blocking 문제를 해결하면서 신뢰성을 UDP 위에서 자체 구현. HTTP/3의 기반 프로토콜.

## 4. 실무 적용

### 4.1 TCP 소켓 프로그래밍 (Python)

```python
import socket

# TCP 서버
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # SOCK_STREAM = TCP
server_socket.bind(('0.0.0.0', 8080))
server_socket.listen(5)  # 백로그(대기 연결) 최대 5

print("TCP 서버 대기 중...")
conn, addr = server_socket.accept()  # 3-way handshake 완료 후 반환
print(f"클라이언트 연결: {addr}")

data = conn.recv(1024)                # 데이터 수신
conn.sendall(b"Hello, TCP!")         # 데이터 전송
conn.close()
server_socket.close()
```

```python
import socket

# UDP 소켓
udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # SOCK_DGRAM = UDP
udp_socket.bind(('0.0.0.0', 9090))

print("UDP 수신 대기 중...")
data, addr = udp_socket.recvfrom(1024)  # 연결 없이 바로 수신
print(f"수신: {data} from {addr}")
udp_socket.sendto(b"Hello, UDP!", addr)
udp_socket.close()
```

### 4.2 주요 프로토콜 포트 번호 (TCP/UDP 구분)

| 포트 | 프로토콜 | TCP/UDP | 설명 |
|------|----------|---------|------|
| 20 | FTP(데이터) | TCP | 파일 전송 데이터 채널 |
| 21 | FTP(제어) | TCP | 파일 전송 명령 채널 |
| 22 | SSH | TCP | 암호화 원격 접속 |
| 23 | Telnet | TCP | 원격 접속(평문) |
| 25 | SMTP | TCP | 이메일 전송 |
| **53** | **DNS** | **UDP(기본)/TCP(영역전송)** | 도메인 이름 해석 |
| **67/68** | **DHCP** | **UDP** | IP 자동 할당 |
| 80 | HTTP | TCP | 웹 |
| **110** | **POP3** | **TCP** | 이메일 수신 |
| 143 | IMAP | TCP | 이메일 수신(서버 보관) |
| **161** | **SNMP** | **UDP** | 네트워크 장비 관리 |
| 443 | HTTPS | TCP | 암호화 웹 |

> DNS는 일반 조회는 UDP(53), 512바이트 초과 응답이나 영역 전송(Zone Transfer)은 TCP(53) 사용.

### 4.3 TCP vs UDP 적합 응용 비교

| 응용 분야 | 프로토콜 | 이유 |
|-----------|----------|------|
| 웹(HTTP/HTTPS) | TCP | 데이터 무결성·순서 보장 필수 |
| 파일 전송(FTP) | TCP | 한 바이트도 손실 불허 |
| 이메일(SMTP/POP3) | TCP | 신뢰성 필수 |
| DNS 조회 | UDP | 단발성 소형 패킷, 빠른 응답 우선 |
| 스트리밍(YouTube, Netflix) | UDP(기반) | 일부 손실 허용, 지연 최소화 우선 |
| VoIP(음성 통화) | UDP | 실시간성 중요, 재전송 의미 없음 |
| 온라인 게임 | UDP | 낮은 지연 우선 |
| SNMP (네트워크 관리) | UDP | 관리 트래픽, 빠른 응답 우선 |
| TFTP (간단 파일 전송) | UDP | 단순 프로토콜, UDP 위 자체 신뢰성 |

### 4.4 실무 도구와 명령어

```bash
# TCP 연결 상태 확인 (ESTABLISHED, TIME_WAIT 등)
netstat -an | grep TCP
ss -tn  # Linux 최신 명령

# 특정 포트 리스닝 확인
netstat -tlnp | grep :80
ss -tlnp | grep :80

# TCP 덤프 (Wireshark 없이 패킷 캡처)
tcpdump -i eth0 port 80

# 포트 연결 테스트
telnet 192.168.1.1 80
nc -zv 192.168.1.1 80   # netcat
```

## 5. 오개념 정복

### 오개념 1: Slow Start가 "느린" 것이라는 오해

❌ 잘못된 이해: Slow Start는 cwnd를 서서히 증가시키는 느린 방법이다.
✅ 정확한 구분: Slow Start는 cwnd를 **지수적(exponential)**으로 증가시킨다. "Slow"는 cwnd를 1 MSS에서 **천천히 시작**한다는 뜻이지, 증가 속도가 느리다는 의미가 아니다. 실제로는 매 RTT마다 2배씩 빠르게 증가한다.
🎯 출제 함정: "Slow Start는 선형 증가" → ❌ 지수 증가. Congestion Avoidance가 선형 증가.

### 오개념 2: TCP 3-way handshake 단계 수

❌ 잘못된 이해: TCP 연결 설정은 2단계(SYN, SYN+ACK)로 완료된다.
✅ 정확한 구분: TCP 연결 설정은 **3단계(SYN→SYN+ACK→ACK)**이다. 연결 해제는 **4단계(FIN→ACK→FIN→ACK)**이다. 연결과 해제 단계 수를 혼동하지 않도록 주의.
🎯 출제 함정: 연결=3-way, 해제=4-way. "TCP 연결 해제는 3단계" → ❌

### 오개념 3: UDP 헤더 크기

❌ 잘못된 이해: UDP 헤더는 TCP보다 작지만 정확한 크기는 모른다.
✅ 정확한 구분: UDP 헤더는 **정확히 8바이트(고정)**이다. 출발지 포트(2), 목적지 포트(2), 길이(2), 체크섬(2) 4개 필드로 구성.
🎯 출제 함정: "UDP 헤더 크기는?" → **8바이트** 반드시 암기.

### 오개념 4: DNS가 항상 UDP만 사용

❌ 잘못된 이해: DNS는 항상 UDP만 사용한다.
✅ 정확한 구분: DNS는 **기본적으로 UDP(포트 53)**를 사용하지만, 응답이 512바이트를 초과하거나 영역 전송(Zone Transfer)을 할 때는 **TCP(포트 53)**를 사용한다.
🎯 출제 함정: "DNS가 사용하는 전송 계층 프로토콜은?" → 주로 UDP, 단 조건에 따라 TCP도 사용.

### 오개념 5: Fast Retransmit의 트리거 조건

❌ 잘못된 이해: TCP Fast Retransmit는 타임아웃이 발생했을 때 빠르게 재전송한다.
✅ 정확한 구분: Fast Retransmit는 **타임아웃을 기다리지 않고** 3개의 **중복 ACK(Duplicate ACK)** 수신 시 즉시 재전송한다. 타임아웃 후 재전송은 일반 재전송 메커니즘이다.
🎯 출제 함정: "Fast Retransmit 조건은?" → **3 중복 ACK** (타임아웃 ✗).

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 4-3-2-4 기반)

다음 중 TCP(Transmission Control Protocol)의 특징으로 **옳은** 것을 모두 고른 것은?

```
가. 연결지향형(Connection-Oriented) 프로토콜이다.
나. 헤더 크기가 8바이트로 고정되어 있다.
다. 흐름 제어를 위해 슬라이딩 윈도우 방식을 사용한다.
라. 연결 설정 시 3-way handshake를 수행한다.
마. 데이터 전달의 순서를 보장한다.
```

1. 가, 나, 다
2. 가, 다, 라, 마
3. 나, 다, 라
4. 가, 나, 다, 라, 마
5. 다, 라, 마

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: 
- 가(연결지향): TCP ✓
- 나(헤더 8바이트): **❌ UDP**의 특징. TCP 헤더는 20~60바이트.
- 다(슬라이딩 윈도우): TCP ✓
- 라(3-way handshake): TCP ✓
- 마(순서 보장): TCP ✓

</details>

### 문제 2 (변형, 공식 출제기준 4-3-2-4 기반)

TCP 3-way handshake에서 두 번째 단계에서 서버가 전송하는 세그먼트의 플래그 조합으로 올바른 것은?

1. SYN만
2. ACK만
3. SYN + ACK
4. FIN + ACK
5. RST + SYN

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: TCP 3-way handshake 순서:
1. 클라이언트 → 서버: **SYN** (연결 요청)
2. 서버 → 클라이언트: **SYN + ACK** (연결 수락 + 서버 ISN 전송)
3. 클라이언트 → 서버: **ACK** (확인)

두 번째 단계에서 서버가 보내는 세그먼트는 **SYN+ACK**이다.

</details>

### 문제 3 (변형, 공식 출제기준 4-3-2-4 기반)

다음 중 UDP를 사용하는 응용 프로토콜로 올바른 것을 모두 고른 것은?

```
가. HTTP
나. DNS
다. SNMP
라. FTP
마. DHCP
```

1. 가, 나
2. 나, 다, 마
3. 나, 라
4. 가, 라, 마
5. 다, 라

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: 
- HTTP: TCP(80) ✗
- **DNS**: UDP(53) ✓ (기본, 대용량은 TCP)
- **SNMP**: UDP(161) ✓
- FTP: TCP(20/21) ✗
- **DHCP**: UDP(67/68) ✓

UDP 사용: DNS, SNMP, DHCP, TFTP, NTP, VoIP(RTP), 스트리밍

</details>

### 문제 4 (변형, 공식 출제기준 4-3-2-4 기반)

TCP 혼잡 제어에서 **3개의 중복 ACK(Duplicate ACK)**를 수신했을 때 동작하는 메커니즘으로 올바른 것은?

1. Slow Start 재시작
2. 혼잡 윈도우(cwnd)를 1 MSS로 초기화
3. Fast Retransmit 수행 후 Fast Recovery 진입
4. 연결을 종료하고 재연결
5. 타임아웃 대기 후 재전송

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: **3 중복 ACK** 수신 시:
1. **Fast Retransmit**: 타임아웃을 기다리지 않고 즉시 손실 세그먼트 재전송
2. **Fast Recovery**: ssthresh=cwnd/2, cwnd=ssthresh+3으로 설정 후 Congestion Avoidance 진입

타임아웃 발생 시에는 ssthresh=cwnd/2, cwnd=1 MSS, Slow Start로 재시작한다.

</details>

### 문제 5 (변형, 공식 출제기준 4-3-2-4 기반)

다음 중 TCP 흐름 제어(Flow Control)에 대한 설명으로 올바른 것은?

1. 네트워크 자체의 혼잡을 방지하는 메커니즘이다.
2. 수신측 버퍼 크기를 기반으로 송신 속도를 조절한다.
3. 혼잡 윈도우(cwnd)를 활용하여 패킷 손실을 감지한다.
4. 3 중복 ACK 수신 시 작동한다.
5. ssthresh 임계값으로 전송 속도를 제한한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: TCP 흐름 제어(Flow Control)는 **수신측 버퍼 오버플로를 방지**하기 위해 수신측이 처리할 수 있는 데이터 양만큼만 송신측이 보내도록 조절하는 메커니즘이다. 수신측이 TCP 헤더의 **윈도우 크기(Window Size)** 필드로 수신 가능한 버퍼 크기를 알린다. **슬라이딩 윈도우** 방식을 사용한다.
- 선택지 1,3,4,5: 혼잡 제어(Congestion Control)에 대한 설명.

</details>

### 문제 6 (변형, 공식 출제기준 4-3-2-4 기반)

TCP 연결 해제(4-way Termination)에서 **TIME_WAIT** 상태의 목적으로 올바른 것은?

1. 서버가 마지막 FIN을 전송하기 위해 대기
2. 클라이언트가 마지막 ACK 유실에 대비하고, 이전 연결의 지연 세그먼트가 새 연결에 섞이는 것을 방지
3. 서버가 남은 데이터를 전송하기 위해 대기
4. 새로운 연결 요청을 받기 위해 LISTEN 상태로 전환 대기
5. 네트워크 혼잡 상태에서 재전송 타이머 대기

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: **TIME_WAIT** 상태(클라이언트 기준):
- 마지막 ACK를 보낸 후 즉시 종료하지 않고 **2MSL**(Maximum Segment Lifetime×2)만큼 대기
- 목적 1: 마지막 ACK가 유실되어 서버가 FIN을 재전송할 경우 다시 ACK 응답 가능
- 목적 2: 이전 연결의 지연된 세그먼트가 새 연결에 혼입되는 현상 방지

</details>

### 문제 7 (변형, 공식 출제기준 4-3-2-4 기반)

HTTP/3에서 기반 프로토콜로 사용하는 것은?

1. TCP
2. UDP
3. SCTP
4. IP 직접
5. WebSocket

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: HTTP/3는 **QUIC(Quick UDP Internet Connections)** 프로토콜을 기반으로 하며, QUIC는 **UDP 위에서 동작**한다. TCP의 핸드셰이크 지연 문제, Head-of-Line Blocking 문제를 해결하면서 UDP의 낮은 지연성을 활용한다.
- HTTP/1.1, HTTP/2: TCP 기반
- HTTP/3: **UDP(QUIC)** 기반

</details>

### 문제 8 (변형, 공식 출제기준 4-3-2-4 기반)

TCP Slow Start 알고리즘에 대한 설명으로 **옳지 않은** 것은?

1. 연결 초기 cwnd(혼잡 윈도우)를 1 MSS로 시작한다.
2. cwnd가 ssthresh(임계값)에 도달하면 Congestion Avoidance로 전환된다.
3. cwnd는 RTT마다 1 MSS씩 선형으로 증가한다.
4. 타임아웃 발생 시 cwnd를 1 MSS로 초기화하고 Slow Start로 재진입한다.
5. 이름은 "느리게 시작"이지만 실제로는 지수적으로 증가한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Slow Start는 **지수적(2배씩) 증가**이다. RTT마다 1 MSS씩 **선형** 증가하는 것은 **Congestion Avoidance** 단계이다.
- Slow Start: cwnd ← cwnd × 2 (지수 증가)
- Congestion Avoidance: cwnd ← cwnd + 1 MSS (선형 증가)

</details>

### 문제 9 (변형, 공식 출제기준 4-3-2-4 기반)

다음 중 **포트 번호(Port Number)**에 대한 설명으로 옳은 것은?

1. 포트 번호는 8비트로 0~255 범위를 갖는다.
2. Well-known Port는 1024~49151 범위이다.
3. 포트 번호와 IP 주소의 조합을 소켓(Socket)이라 한다.
4. Registered Port는 0~1023 범위이다.
5. Dynamic Port는 1024~49151 범위를 클라이언트가 임시 사용한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: 포트 번호는 **16비트(0~65535)**이며, IP 주소와 포트 번호의 조합을 **소켓(Socket)**이라 한다.
- Well-known Port: **0~1023** (선택지 2 ❌)
- Registered Port: **1024~49151** (선택지 4 ❌)
- Dynamic Port: **49152~65535** (선택지 5 ❌)

</details>

### 문제 10 (변형, 공식 출제기준 4-3-2-4 기반)

HTTP/2의 주요 특징으로 **옳은** 것은?

1. UDP 기반 QUIC 프로토콜을 사용한다.
2. 단일 TCP 연결에서 멀티플렉싱(Multiplexing)을 지원하여 여러 요청을 동시에 처리한다.
3. HTTP/1.1과 동일한 텍스트 기반 헤더를 사용한다.
4. 서버 푸시(Server Push) 기능이 없다.
5. HTTP/3보다 Head-of-Line Blocking 문제에서 자유롭다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: HTTP/2의 핵심 특징:
- **멀티플렉싱(Multiplexing)**: 단일 TCP 연결에서 여러 스트림을 동시 처리 ✓
- HPACK으로 **헤더 압축** (텍스트 기반 ❌)
- **서버 푸시(Server Push)** 지원 (선택지 4 ❌)
- TCP 기반 (QUIC/UDP ❌ → HTTP/3의 특징)
- TCP 계층의 Head-of-Line Blocking은 HTTP/2에서도 여전히 존재 (선택지 5 ❌)

</details>

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| TCP | 연결지향, 신뢰성, 흐름·혼잡 제어, 순서 보장 |
| UDP | 비연결, 비신뢰성, 헤더 8바이트, 빠름 |
| 3-way Handshake | TCP 연결 설정: SYN→SYN+ACK→ACK |
| 4-way Termination | TCP 연결 해제: FIN→ACK→FIN→ACK |
| SYN | 연결 동기화 요청 플래그 |
| ACK | 확인 응답 플래그 |
| FIN | 연결 종료 요청 플래그 |
| ISN (Initial Sequence Number) | TCP 연결 시 초기 순서 번호 |
| TIME_WAIT | TCP 연결 해제 후 2MSL 대기 상태 |
| 순서 번호 (Sequence Number) | 세그먼트 데이터 시작 바이트 번호 |
| 확인 번호 (Acknowledgment Number) | 다음 기대 바이트 번호 |
| 흐름 제어 (Flow Control) | 수신 버퍼 기반 송신 속도 조절 |
| 슬라이딩 윈도우 | 흐름 제어 방식, 윈도우 크기만큼 연속 전송 |
| 윈도우 크기 (Window Size) | TCP 헤더의 수신 버퍼 크기 광고 필드 |
| 혼잡 제어 (Congestion Control) | 네트워크 혼잡 방지, cwnd 동적 조절 |
| cwnd (Congestion Window) | 혼잡 제어 윈도우 크기 |
| ssthresh | 슬로 스타트 임계값, CA 전환 기준 |
| Slow Start | 초기 cwnd=1 MSS, RTT마다 2배 지수 증가 |
| Congestion Avoidance | cwnd≥ssthresh, RTT마다 1 MSS 선형 증가 |
| Fast Retransmit | 3 중복 ACK 수신 시 즉시 재전송 |
| Fast Recovery | Fast Retransmit 후 ssthresh=cwnd/2, CA 전환 |
| 중복 ACK (Duplicate ACK) | 동일 번호 반복 수신, 패킷 손실 신호 |
| TCP 헤더 | 20~60바이트 가변 (기본 20바이트) |
| UDP 헤더 | **8바이트 고정** (출발지포트2+목적지포트2+길이2+체크섬2) |
| 포트 번호 | 16비트(0~65535), 프로세스 식별자 |
| Well-known Port | 0~1023, 시스템 예약 포트 |
| Registered Port | 1024~49151, IANA 등록 포트 |
| Dynamic Port | 49152~65535, 클라이언트 임시 포트 |
| 소켓 (Socket) | (IP 주소 + 포트 번호) 쌍, 종단점 식별 |
| 멀티플렉싱 | 여러 프로세스의 데이터를 하나의 채널로 합침 |
| HTTP/1.1 | TCP, Persistent 연결, Head-of-Line Blocking |
| HTTP/2 | TCP, **멀티플렉싱**, HPACK 헤더 압축, 서버 푸시 |
| HTTP/3 | **UDP(QUIC)**, 0-RTT, Head-of-Line Blocking 해결 |
| QUIC | UDP 기반 전송 프로토콜, HTTP/3 기반 |
| DNS (53) | UDP 기본, 영역전송·대용량은 TCP |
| DHCP (67/68) | UDP, IP 자동 할당 |
| SNMP (161) | UDP, 네트워크 장비 관리 |
| MSS (Maximum Segment Size) | TCP가 한 번에 전송 가능한 최대 세그먼트 크기 |
| RTT (Round Trip Time) | 패킷 송신 후 ACK 수신까지 왕복 시간 |
| MSL (Maximum Segment Lifetime) | 세그먼트 네트워크 내 최대 생존 시간 |
| 2MSL | TIME_WAIT 대기 시간 = 2 × MSL |

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — TCP vs UDP 비교, 3-way handshake 순서, TCP 흐름 제어 vs 혼잡 제어 구분이 매 회차 출제 추정.
- **2025년**: 고빈도 — HTTP/2, HTTP/3(QUIC) 특징 비교 문제 증가 추정. UDP 포트 사용 프로토콜(DNS, DHCP, SNMP) 외우기 패턴 유지.
- **2026년 (적용 회차)**: 고빈도 — 기본 비교 암기 + Slow Start/Congestion Avoidance 구분, 혼잡 제어 4단계 알고리즘 출제 예상.

### 7.2 출제 형식 변화

- 초기: TCP vs UDP 단순 비교 ("TCP 특징으로 옳은 것은?")
- 최근: 상세 동작 원리 ("3-way handshake 두 번째 단계 플래그는?", "Slow Start vs Congestion Avoidance 차이는?")
- HTTP 버전별 기반 프로토콜(HTTP/3 = QUIC = UDP) 문제 증가 추세 추정
- 포트 번호-프로토콜-TCP/UDP 삼중 매핑 문제 증가 추세 추정

### 7.3 향후 예상

- QUIC/HTTP/3 관련 출제 비중 증가 예상 (신기술 영역)
- WebRTC, WebSocket 등 웹 실시간 통신 기술과 TCP/UDP 관계 문제 가능성
- 클라우드 환경에서의 로드 밸런서(L4/L7)와 TCP/UDP 연결 관리 문제 가능성

### 7.4 학습 우선순위

- **★★★ 최우선**: TCP vs UDP 특성 비교표 암기 (연결/신뢰성/헤더/속도)
- **★★★ 최우선**: 3-way handshake 3단계 (SYN→SYN+ACK→ACK)
- **★★★ 최우선**: UDP 헤더 = **8바이트** 고정
- **★★ 권장**: Slow Start(지수)와 Congestion Avoidance(선형) 구분
- **★★ 권장**: DNS=UDP(53), DHCP=UDP(67/68), SNMP=UDP(161)
- **★★ 권장**: HTTP/2(멀티플렉싱, TCP), HTTP/3(QUIC, UDP)
- **★ 보조**: 4-way Termination, TIME_WAIT 2MSL, Fast Retransmit/Recovery

## 연습문제

### 연습 1

TCP와 UDP의 차이점을 아래 항목에 대해 비교하시오.

연결 방식 / 신뢰성 / 헤더 크기 / 대표 응용

<details>
<summary>정답</summary>

| 항목 | TCP | UDP |
|------|-----|-----|
| 연결 방식 | 연결지향(3-way handshake) | 비연결(바로 전송) |
| 신뢰성 | 보장(순서·재전송·흐름제어) | 미보장 |
| 헤더 크기 | 20~60바이트(가변) | 8바이트(고정) |
| 대표 응용 | HTTP/HTTPS, FTP, SMTP, SSH | DNS, DHCP, SNMP, 스트리밍, VoIP |

</details>

### 연습 2

TCP 3-way handshake 과정을 3단계로 설명하시오.

<details>
<summary>정답</summary>

1. **SYN**: 클라이언트 → 서버. 연결 요청, 클라이언트 ISN(x) 전송
2. **SYN+ACK**: 서버 → 클라이언트. 연결 수락, 서버 ISN(y) + 클라이언트 다음 기대 번호(x+1) 전송
3. **ACK**: 클라이언트 → 서버. 서버 ISN 확인(y+1 기대), 연결 ESTABLISHED

</details>

### 연습 3

다음 빈칸을 채우시오.

TCP 혼잡 제어에서 (   )는 연결 초기 cwnd를 1 MSS에서 시작하여 RTT마다 2배씩 **지수** 증가시키고, (   )는 cwnd가 ssthresh에 도달한 후 RTT마다 1 MSS씩 **선형** 증가시킨다.

<details>
<summary>정답</summary>

- 첫 번째 빈칸: **Slow Start**
- 두 번째 빈칸: **Congestion Avoidance**

</details>

### 연습 4

UDP 헤더의 4개 필드와 각 크기를 쓰시오.

<details>
<summary>정답</summary>

1. 출발지 포트(Source Port): 2바이트
2. 목적지 포트(Destination Port): 2바이트
3. 길이(Length): 2바이트
4. 체크섬(Checksum): 2바이트

총 합계: **8바이트 고정**

</details>

### 연습 5

다음 프로토콜이 TCP와 UDP 중 어느 것을 사용하는지 쓰시오.

`HTTP / DNS / FTP / SNMP / SMTP / DHCP / SSH / TFTP`

<details>
<summary>정답</summary>

| 프로토콜 | TCP/UDP |
|----------|---------|
| HTTP(80) | TCP |
| DNS(53) | **UDP**(기본), TCP(영역전송) |
| FTP(20/21) | TCP |
| SNMP(161) | **UDP** |
| SMTP(25) | TCP |
| DHCP(67/68) | **UDP** |
| SSH(22) | TCP |
| TFTP(69) | **UDP** |

</details>

### 연습 6

TCP에서 Fast Retransmit이 발생하는 조건과 동작을 설명하시오.

<details>
<summary>정답</summary>

**조건**: 수신측에서 **동일한 ACK가 3회 연속 중복 수신(3 Duplicate ACK)** 될 때

**동작**: 타임아웃을 기다리지 않고 **즉시 손실된 세그먼트를 재전송**한다. 이후 Fast Recovery 단계로 진입하여 ssthresh=cwnd/2, cwnd=ssthresh+3으로 조정하고 Congestion Avoidance 상태로 전환한다.

vs. 일반 재전송: 타임아웃(RTO) 만료 후 재전송 → ssthresh=cwnd/2, cwnd=1, Slow Start 재시작

</details>

### 연습 7

HTTP/2와 HTTP/3의 기반 프로토콜 차이와 HTTP/3가 UDP를 선택한 이유를 설명하시오.

<details>
<summary>정답</summary>

- **HTTP/2**: **TCP** 기반. 멀티플렉싱, HPACK 헤더 압축, 서버 푸시 지원. 그러나 TCP 계층의 패킷 손실 시 Head-of-Line Blocking 문제 여전히 존재.

- **HTTP/3**: **UDP(QUIC)** 기반. QUIC이 UDP 위에서 신뢰성·혼잡 제어·암호화를 자체 구현하여:
  1. TCP 3-way handshake 없이 **0-RTT** 연결 가능(재연결 시)
  2. 스트림 단위 독립 처리로 Head-of-Line Blocking **완전 해결**
  3. TLS 1.3 내장으로 암호화 핸드셰이크 시간 단축

</details>

---

## 부록 A. TCP/UDP 심화 참고자료

### A.1 TCP 헤더 구조 상세

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Data |           |U|A|P|R|S|F|                               |
| Offset| Reserved  |R|C|S|S|Y|I|            Window            |
|       |           |G|K|H|T|N|N|                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |         Urgent Pointer        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options                    |    Padding    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                             data                              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| 필드 | 크기 | 설명 |
|------|------|------|
| Source Port | 16비트 | 출발지 포트 (0~65535) |
| Destination Port | 16비트 | 목적지 포트 |
| Sequence Number | 32비트 | 송신 데이터의 첫 바이트 번호 (SYN에서 ISN) |
| Acknowledgment Number | 32비트 | 수신 확인 번호 (다음에 받을 바이트 번호) |
| Data Offset | 4비트 | 헤더 길이 (32비트 단위, 최소 5=20바이트) |
| 제어 비트 | 6비트 | URG, ACK, PSH, RST, SYN, FIN |
| Window | 16비트 | 수신 버퍼 크기 (흐름 제어) |
| Checksum | 16비트 | 헤더+데이터 오류 검출 |
| Urgent Pointer | 16비트 | URG=1일 때 긴급 데이터 위치 |

**제어 비트(Control Bits) 상세**:
- **URG**: 긴급 데이터 포함 (텔넷 인터럽트 등)
- **ACK**: Acknowledgment Number 유효
- **PSH**: 수신 버퍼 즉시 응용 계층에 전달 요청
- **RST**: 연결 강제 종료 또는 잘못된 세그먼트 거부
- **SYN**: 연결 요청, 초기 순서 번호 동기화
- **FIN**: 데이터 송신 종료

### A.2 TCP 상태 전이도(State Diagram)

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> LISTEN : passive open (서버)
    CLOSED --> SYN_SENT : active open / SYN 전송 (클라이언트)
    LISTEN --> SYN_RCVD : SYN 수신 / SYN+ACK 전송
    SYN_SENT --> ESTABLISHED : SYN+ACK 수신 / ACK 전송
    SYN_RCVD --> ESTABLISHED : ACK 수신
    ESTABLISHED --> FIN_WAIT_1 : close / FIN 전송
    ESTABLISHED --> CLOSE_WAIT : FIN 수신 / ACK 전송
    FIN_WAIT_1 --> FIN_WAIT_2 : ACK 수신
    FIN_WAIT_1 --> CLOSING : FIN 수신 / ACK 전송
    FIN_WAIT_2 --> TIME_WAIT : FIN 수신 / ACK 전송
    CLOSE_WAIT --> LAST_ACK : close / FIN 전송
    CLOSING --> TIME_WAIT : ACK 수신
    LAST_ACK --> CLOSED : ACK 수신
    TIME_WAIT --> CLOSED : 2MSL 타이머 만료
```

**TIME_WAIT 상태**:
- 지속 시간: 2MSL (2 × Maximum Segment Lifetime, 일반적으로 2×120=240초)
- 목적 1: 마지막 ACK가 분실되었을 때 재전송 FIN 처리
- 목적 2: 이전 연결의 지연 패킷이 새 연결에 영향 주지 않도록 격리
- 서버 재시작 후 같은 포트로 즉시 재바인딩 시 "Address already in use" 오류 원인
- SO_REUSEADDR 소켓 옵션으로 우회 가능

### A.3 TCP 혼잡 제어 알고리즘 변형

**TCP Reno (표준)**:
- 3 Dup ACK → Fast Retransmit + Fast Recovery
- cwnd = ssthresh + 3, 이후 각 추가 Dup ACK마다 cwnd += 1
- New ACK 수신 시 Fast Recovery 종료, cwnd = ssthresh, CA 진입

**TCP CUBIC (Linux 기본, RFC 8312)**:
- 윈도우 크기가 손실 이벤트 후 3차 함수(cubic function)를 따라 증가
- 고속 고지연(High-BDP) 네트워크에서 Reno보다 성능 우수
- 공평성(Friendliness) 개선

**TCP BBR (Bottleneck Bandwidth and RTT, Google)**:
- 라우터 큐를 채우는 대신 네트워크의 실제 병목 대역폭과 RTT를 측정
- 전통적 손실 기반 제어보다 높은 처리량, 낮은 지연
- YouTube, Google CDN에서 사용

**QUIC 혼잡 제어**:
- TCP CUBIC 또는 BBR 알고리즘 선택 가능
- 연결 마이그레이션(IP 변경 시 재연결 불필요) 지원

### A.4 소켓(Socket) 프로그래밍 기초

**소켓이란**:
- 응용 프로그램과 전송 계층 간의 인터페이스
- (IP 주소, 포트 번호, 프로토콜)의 3-튜플로 식별
- TCP 연결: (출발지 IP:포트, 목적지 IP:포트)의 4-튜플로 유니크하게 식별

**TCP 서버-클라이언트 소켓 흐름**:
```
[서버]                          [클라이언트]
socket()                        socket()
bind(IP, 포트)
listen()
                                connect(서버IP, 포트) → 3-way handshake
accept() → new_socket
                                send/recv()
recv/send()
close()                         close() → 4-way handshake
```

**포트 번호 범위**:
- **잘 알려진 포트(Well-Known Ports)**: 0~1023 — IANA 할당 (HTTP=80, SSH=22, FTP=21)
- **등록 포트(Registered Ports)**: 1024~49151 — IANA 등록 가능 (MySQL=3306, PostgreSQL=5432)
- **동적/사설 포트(Dynamic/Private Ports)**: 49152~65535 — 클라이언트 임시(Ephemeral) 포트

### A.5 UDP 활용 프로토콜 심화

**DNS(Domain Name System)**:
- 포트: UDP 53 (일반 쿼리), TCP 53 (영역 전송 또는 512바이트 초과 응답)
- 레코드 유형: A(IPv4), AAAA(IPv6), CNAME(별칭), MX(메일), NS(이름 서버), TXT(검증), PTR(역방향), SOA(권한 시작)
- 재귀 쿼리(Recursive) vs 반복 쿼리(Iterative)

**DHCP**:
- 포트: 클라이언트 UDP 68, 서버 UDP 67
- 브로드캐스트 기반 (255.255.255.255:67)

**SNMP(Simple Network Management Protocol)**:
- 포트: 에이전트 UDP 161, 트랩 UDP 162
- OID(Object Identifier)로 네트워크 장치 관리
- SNMPv3: 인증 + 암호화 추가

**TFTP(Trivial FTP)**:
- 포트: UDP 69
- 단순한 파일 전송, 인증 없음
- 네트워크 장치 IOS 이미지 부팅에 사용

**RTP(Real-time Transport Protocol)**:
- UDP 기반 실시간 미디어(오디오/영상) 전송
- 타임스탬프, 순서 번호, SSRC 포함
- RTCP(RTP Control Protocol)로 품질 모니터링

**QUIC(Quick UDP Internet Connections)**:
- UDP 위에서 동작하는 전송 프로토콜 (RFC 9000)
- HTTP/3의 기반 프로토콜
- TLS 1.3 통합, 0-RTT 재연결, 스트림 다중화

### A.6 TCP 성능 최적화 옵션

**TCP 옵션(Options) 필드**:

| 옵션 | 번호 | 설명 |
|------|------|------|
| MSS (Max Segment Size) | 2 | 세그먼트 최대 데이터 크기 (이더넷: 1460바이트) |
| Window Scale | 3 | 윈도우 크기 확장 (최대 1GB) |
| SACK (Selective ACK) | 5 | 수신된 비연속 세그먼트 개별 확인 |
| Timestamps | 8 | RTT 측정 및 PAWS(Protect Against Wrapped Sequence) |
| No-Operation | 1 | 패딩용 |

**Nagle 알고리즘**:
- 작은 패킷 누적 후 전송 (네트워크 혼잡 방지)
- 이전 패킷 ACK 도착 전까지 소량 데이터 버퍼링
- 비활성화: TCP_NODELAY 소켓 옵션 (실시간 게임, 텔넷 등)

**TCP Fast Open (TFO)**:
- SYN 패킷에 데이터 포함 (0-RTT 데이터 전송)
- 서버가 쿠키를 클라이언트에 발급, 이후 연결에서 SYN에 쿠키+데이터 포함

### A.7 전송 계층 프로토콜 비교 심화

**TCP vs UDP vs QUIC 상세**:

| 항목 | TCP | UDP | QUIC(over UDP) |
|------|-----|-----|----------------|
| 연결 설정 | 3-way handshake (1 RTT) | 없음 | 0-RTT~1-RTT |
| 신뢰성 | 재전송, ACK | 없음 | 재전송, ACK |
| 순서 보장 | 연결 단위 순서 보장 | 없음 | 스트림 단위 순서 보장 |
| 혼잡 제어 | 있음 (CUBIC/BBR) | 없음 | 있음 (CUBIC/BBR 선택) |
| 헤더 크기 | 20~60바이트 | 8바이트 | 가변 |
| 멀티플렉싱 | 없음 (HOL Blocking) | N/A | 스트림 단위 멀티플렉싱 |
| 암호화 | 선택적 (TLS) | 선택적 (DTLS) | 내장 (TLS 1.3) |
| 연결 마이그레이션 | 없음 (IP변경 시 재연결) | N/A | Connection ID 기반 지원 |
| 사용 사례 | HTTP/1.1, HTTP/2, FTP, SSH | DNS, DHCP, RTP, 게임 | HTTP/3 |

**SCTP(Stream Control Transmission Protocol)**:
- RFC 4960, 전화망 신호 전송(SS7/M3UA)용
- 멀티스트리밍(하나의 연결에 여러 독립 스트림)
- 멀티호밍(여러 IP 인터페이스로 동시 바인딩, 장애 내성)
- 4-way handshake(INIT, INIT-ACK, COOKIE-ECHO, COOKIE-ACK)로 SYN flood 방어

### A.8 네트워크 계층 4 보안

**SYN Flood 공격**:
- 대량의 SYN 패킷을 전송하고 ACK를 보내지 않음
- 서버의 반개방(Half-open) 연결 큐(Backlog) 소진
- 방어: SYN Cookie (순서 번호에 정보 인코딩, 상태 저장 불필요)

**TCP 세션 하이재킹**:
- 공격자가 순서 번호를 예측하여 기존 TCP 세션에 끼어들기
- 방어: 무작위 ISN(Initial Sequence Number), 암호화(TLS)

**포트 스캐닝 기법**:
- **TCP Connect 스캔**: 완전한 3-way handshake 후 즉시 RST
- **SYN 스캔(Stealth)**: SYN → SYN-ACK 수신 후 RST (half-open)
- **FIN 스캔**: FIN 전송, 닫힌 포트=RST, 열린 포트=응답 없음
- **UDP 스캔**: 닫힌 포트=ICMP Port Unreachable, 열린 포트=응답 없음 (느림)

**방화벽 우회 기법**:
- ACK 스캔: Stateless 방화벽 우회
- 단편화(Fragmentation): 패킷 필터 우회 시도
- 방어: Stateful Inspection 방화벽 사용

### A.9 실전 포트 번호 완전 정리

| 포트 | 프로토콜 | TCP/UDP |
|------|---------|---------|
| 20 | FTP-DATA | TCP |
| 21 | FTP-CONTROL | TCP |
| 22 | SSH/SFTP | TCP |
| 23 | Telnet | TCP |
| 25 | SMTP | TCP |
| 53 | DNS | UDP(주)/TCP(영역전송) |
| 67 | DHCP 서버 | UDP |
| 68 | DHCP 클라이언트 | UDP |
| 69 | TFTP | UDP |
| 80 | HTTP | TCP |
| 110 | POP3 | TCP |
| 123 | NTP | UDP |
| 143 | IMAP | TCP |
| 161 | SNMP | UDP |
| 162 | SNMP Trap | UDP |
| 179 | BGP | TCP |
| 389 | LDAP | TCP |
| 443 | HTTPS | TCP |
| 445 | SMB/CIFS | TCP |
| 465 | SMTPS | TCP |
| 514 | Syslog | UDP |
| 587 | SMTP (Submission) | TCP |
| 636 | LDAPS | TCP |
| 993 | IMAPS | TCP |
| 995 | POP3S | TCP |
| 1433 | Microsoft SQL Server | TCP |
| 1521 | Oracle DB | TCP |
| 3306 | MySQL/MariaDB | TCP |
| 3389 | RDP (원격 데스크톱) | TCP |
| 5432 | PostgreSQL | TCP |
| 5672 | AMQP (RabbitMQ) | TCP |
| 6379 | Redis | TCP |
| 8080 | HTTP 대체 | TCP |
| 8443 | HTTPS 대체 | TCP |
| 9092 | Apache Kafka | TCP |
| 27017 | MongoDB | TCP |

### A.10 TCP/IP 흐름 제어 vs 혼잡 제어 구분

**흐름 제어(Flow Control)**:
- 목적: **수신자** 처리 속도에 맞게 송신자 속도 조절
- 메커니즘: 수신 윈도우(rwnd) — TCP 헤더 Window 필드
- 수신 버퍼가 가득 찰 경우 rwnd=0 전송 → 송신 일시 중단
- 제로 윈도우 프로브(Zero Window Probe): rwnd=0 수신 후 주기적으로 1바이트 전송하여 윈도우 업데이트 확인

**혼잡 제어(Congestion Control)**:
- 목적: **네트워크** 혼잡에 맞게 송신자 속도 조절
- 메커니즘: 혼잡 윈도우(cwnd) — 송신자가 내부적으로 관리
- 실제 전송 가능 크기 = min(rwnd, cwnd)

**슬라이딩 윈도우 크기 계산**:
- 미확인(Unacknowledged) 데이터 = min(rwnd, cwnd)
- RTT = 100ms, 대역폭 = 10Mbps → 최적 윈도우 = BDP = 10Mbps × 0.1s = 1,000,000비트 = 125KB
- TCP Window Scale 옵션 없으면 최대 64KB(65535바이트), Window Scale 사용 시 최대 1GB

### A.11 애플리케이션 계층 프로토콜과 TCP/UDP

**이메일 프로토콜**:

| 프로토콜 | 포트 | TCP/UDP | 역할 |
|---------|------|---------|------|
| SMTP | 25 | TCP | 메일 전송 (서버→서버, 클라이언트→서버) |
| SMTP Submission | 587 | TCP | 클라이언트→서버 (인증 필요) |
| POP3 | 110 | TCP | 메일 수신 (서버에서 다운로드 후 삭제) |
| POP3S | 995 | TCP | POP3 + SSL/TLS |
| IMAP | 143 | TCP | 메일 수신 (서버에 유지, 폴더 관리) |
| IMAPS | 993 | TCP | IMAP + SSL/TLS |

POP3 vs IMAP 차이:
- POP3: 메일을 클라이언트로 다운로드 후 서버에서 삭제 (기본), 단일 장치에 적합
- IMAP: 서버에 메일 보존, 여러 장치에서 동기화 가능, 폴더 구조 지원

**파일 전송 프로토콜**:

| 프로토콜 | 포트 | 설명 |
|---------|------|------|
| FTP | 20(데이터), 21(제어) | 평문, Active/Passive 모드 |
| SFTP | 22 | SSH 위에서 동작하는 파일 전송 |
| FTPS | 990/21 | FTP + SSL/TLS |
| TFTP | UDP 69 | 단순 파일 전송, 인증 없음 |
| SCP | 22 | SSH 위에서 동작하는 파일 복사 |

FTP Active 모드:
```
클라이언트 → 서버:21 (제어 연결)
서버:20 → 클라이언트:임시포트 (데이터 연결, 서버에서 시작)
→ NAT/방화벽 통과 어려움
```

FTP Passive 모드:
```
클라이언트 → 서버:21 (제어 연결)
클라이언트 → 서버:임시포트 (데이터 연결, 클라이언트에서 시작)
→ NAT/방화벽 통과 용이, 현재 표준
```

### A.12 HTTP 프로토콜 상세

**HTTP 메서드(Method)**:

| 메서드 | 멱등성 | 안전성 | 설명 |
|--------|-------|-------|------|
| GET | 있음 | 있음 | 리소스 조회 |
| HEAD | 있음 | 있음 | GET과 동일하나 본문 없음 |
| POST | 없음 | 없음 | 리소스 생성/처리 |
| PUT | 있음 | 없음 | 리소스 전체 교체 |
| PATCH | 없음 | 없음 | 리소스 부분 수정 |
| DELETE | 있음 | 없음 | 리소스 삭제 |
| OPTIONS | 있음 | 있음 | 지원 메서드 조회 |
| CONNECT | 없음 | 없음 | 터널 연결 (HTTPS 프록시) |

- **멱등성(Idempotent)**: 같은 요청을 여러 번 보내도 결과가 동일
- **안전성(Safe)**: 서버 상태를 변경하지 않음

**HTTP 상태 코드**:

| 범위 | 의미 | 주요 코드 |
|------|------|---------|
| 1xx | 정보 응답 | 100 Continue, 101 Switching Protocols |
| 2xx | 성공 | 200 OK, 201 Created, 204 No Content |
| 3xx | 리다이렉션 | 301 Moved Permanently, 302 Found, 304 Not Modified |
| 4xx | 클라이언트 오류 | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| 5xx | 서버 오류 | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable |

**HTTP 버전 비교**:

| 특징 | HTTP/1.0 | HTTP/1.1 | HTTP/2 | HTTP/3 |
|------|---------|---------|--------|--------|
| 기반 프로토콜 | TCP | TCP | TCP | UDP(QUIC) |
| 지속 연결 | 없음 | 있음(keep-alive) | 있음 | 있음 |
| 멀티플렉싱 | 없음 | 파이프라이닝(제한적) | 완전 지원 | 완전 지원 |
| 헤더 압축 | 없음 | 없음 | HPACK | QPACK |
| 서버 푸시 | 없음 | 없음 | 있음 | 있음(제한적) |
| HOL Blocking | 있음 | 있음 | TCP 수준 있음 | 없음 |
| 암호화 | 선택적 | 선택적 | 사실상 필수 | 내장(TLS 1.3) |

### A.13 TCP 재전송 타이머

**RTO(Retransmission Timeout)**:
- 타이머 기반 재전송
- RTT를 지속적으로 측정하여 RTO 동적 조정
- Jacobson 알고리즘: RTO = SRTT + 4 × RTTVAR
  - SRTT: 평활화된 RTT
  - RTTVAR: RTT 분산
- RTO 최솟값: 1초 (RFC 6298)
- RTO 백오프(Backoff): 재전송할 때마다 RTO를 2배로 증가 (Exponential Backoff)

**Karn 알고리즘**:
- 재전송된 세그먼트의 ACK로는 RTT 계산하지 않음
- 이유: 원본 전송에 대한 ACK인지 재전송에 대한 ACK인지 구분 불가

**SACK(Selective Acknowledgment)**:
- 수신측이 비연속적으로 수신된 데이터 범위를 알림
- 송신측이 손실된 세그먼트만 재전송 (연속적 재전송 불필요)
- TCP 옵션으로 협상 (SACK-permitted)

### A.14 UDP 기반 응용 프로그램 설계

UDP를 사용하는 이유:
- 지연 시간 최소화가 중요한 경우 (실시간 음성/영상)
- 손실이 일부 허용되는 경우 (비디오 스트리밍)
- 브로드캐스트/멀티캐스트가 필요한 경우 (DHCP, 라우팅 프로토콜)
- 단순 요청-응답 패턴 (DNS, SNMP)
- 애플리케이션 수준에서 신뢰성 구현이 더 효율적인 경우 (QUIC)

**UDP 기반 신뢰성 구현 패턴**:
- 타임아웃 + 재전송 (DNS, TFTP)
- 시퀀스 번호 + 선택적 재전송 (RTP + RTCP)
- 앞향 오류 수정(FEC, Forward Error Correction) (미디어 스트리밍)
- 체크섬만 (DHCP — 손실 시 재시도 허용)

### A.15 네트워크 도구와 TCP/UDP 활용

**Wireshark 필터**:
```
# TCP 3-way handshake 확인
tcp.flags.syn == 1

# HTTP 요청
http.request

# 특정 포트
tcp.port == 443

# 재전송 패킷
tcp.analysis.retransmission

# SYN Flood 탐지
tcp.flags.syn == 1 and tcp.flags.ack == 0
```

**netcat (nc) 사용법**:
```bash
# TCP 포트 리스닝 (서버)
nc -l -p 9000

# TCP 연결 (클라이언트)
nc 192.168.1.1 9000

# UDP 모드
nc -u -l -p 9000         # UDP 서버
nc -u 192.168.1.1 9000   # UDP 클라이언트

# 포트 스캔
nc -z -v 192.168.1.1 20-80
```

**hping3 (TCP/IP 패킷 생성 도구)**:
```bash
hping3 -S -p 80 target     # SYN 패킷 (TCP 연결 테스트)
hping3 --udp -p 53 target  # UDP 패킷
hping3 --icmp target       # ICMP 패킷
hping3 --flood -S target   # SYN Flood (테스트 환경에서만)
```

### A.16 전송 계층 보안 심화

**TLS(Transport Layer Security) 1.3 주요 변경사항**:
- 핸드셰이크를 1-RTT로 단축 (TLS 1.2는 2-RTT)
- 0-RTT 재연결 지원 (세션 재개)
- 안전하지 않은 알고리즘 제거 (RC4, MD5, SHA-1, DES, 3DES)
- 완전 순방향 비밀성(PFS, Perfect Forward Secrecy) 필수화 — DHE/ECDHE만 허용
- 지원 암호 스위트 대폭 축소: AES-GCM, ChaCha20-Poly1305만 허용

**mTLS(Mutual TLS)**:
- 클라이언트와 서버 모두 인증서로 상호 인증
- 제로 트러스트(Zero Trust) 아키텍처에서 서비스 간 통신에 사용
- 마이크로서비스, API 게이트웨이에서 활용

**DTLS(Datagram TLS)**:
- UDP 위에서 동작하는 TLS
- VPN(WireGuard 전 DTLS 기반 VPN), WebRTC, QUIC(이전 버전)에 사용
- DTLS 1.3 = TLS 1.3과 동등한 보안

### A.17 실전 TCP 연결 디버깅

**TCP 상태 확인**:
```bash
# 모든 TCP 연결 상태 확인
ss -tn state established
ss -tn state time-wait | wc -l   # TIME_WAIT 수
ss -tn state close-wait | wc -l  # CLOSE_WAIT 수

# TIME_WAIT 과다 대응 (Linux)
sysctl net.ipv4.tcp_time_wait_reuse=1
sysctl net.ipv4.tcp_fin_timeout=30

# 연결 추적 테이블 (NAT 환경)
cat /proc/net/nf_conntrack | wc -l
```

**CLOSE_WAIT 과다 문제**:
- 원인: 서버가 FIN을 받았으나 close()를 호출하지 않음
- 증상: 서버 측 소켓 리소스 고갈
- 해결: 응용 프로그램에서 연결 종료 로직 확인, 커넥션 풀 관리

**TIME_WAIT 과다 문제**:
- 원인: 고부하 서버에서 빠른 연결 생성/종료 반복
- 증상: 포트 고갈 (49152~65535 소진)
- 해결: SO_REUSEADDR, TCP 빠른 재사용, 연결 유지(keep-alive) 활용

### A.18 TCP Keep-Alive

**TCP Keep-Alive 메커니즘**:
- 연결이 유효한지 주기적으로 확인하는 빈 ACK 패킷
- 긴 유휴 연결에서 방화벽/NAT의 상태 테이블 만료 방지
- 죽은(Dead) 연결 조기 탐지

**Linux 커널 파라미터**:
```bash
# 마지막 데이터 교환 후 Keep-Alive 시작까지 대기 시간 (기본 7200초 = 2시간)
sysctl net.ipv4.tcp_keepalive_time=60

# Keep-Alive 탐지 간격 (기본 75초)
sysctl net.ipv4.tcp_keepalive_intvl=10

# 응답 없을 때 몇 번 시도 후 연결 종료 (기본 9번)
sysctl net.ipv4.tcp_keepalive_probes=3
```

**소켓 레벨 Keep-Alive 설정 (Python 예시)**:
```python
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 60)
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 10)
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 3)
```

### A.19 UDP 멀티캐스트 프로그래밍

**UDP 브로드캐스트 vs 멀티캐스트**:

| 항목 | 브로드캐스트 | 멀티캐스트 |
|------|----------|----------|
| 범위 | 서브넷 전체 | 등록된 그룹 멤버만 |
| 주소 | 255.255.255.255 | 224.0.0.0/4 |
| 라우터 통과 | 불가 | 가능 (PIM 설정 시) |
| 수신자 선택성 | 없음 | 있음 (IGMP 그룹 가입) |
| 네트워크 부하 | 높음 | 상대적으로 낮음 |
| 사용 예 | DHCP, ARP | IPTV, 주식 시세, 게임 |

### A.20 전송 계층 시험 출제 핵심 정리

**TCP 3-way handshake 반드시 암기**:
```
클라이언트 → 서버: SYN (seq=x)
서버 → 클라이언트: SYN+ACK (seq=y, ack=x+1)
클라이언트 → 서버: ACK (ack=y+1)
```

**TCP 4-way termination 반드시 암기**:
```
Active Close → Passive Close: FIN
Passive Close → Active Close: ACK
Passive Close → Active Close: FIN
Active Close → Passive Close: ACK
Active Close: TIME_WAIT 상태 진입 (2MSL)
```

**혼잡 제어 4단계 요약**:
1. **Slow Start**: cwnd=1 MSS에서 시작, ACK마다 1 MSS 증가 (지수적 증가)
2. **Congestion Avoidance**: ssthresh 도달 후 RTT마다 1 MSS 증가 (선형 증가)
3. **Fast Retransmit**: 3 Dup ACK → 즉시 재전송 (타임아웃 기다리지 않음)
4. **Fast Recovery**: ssthresh=cwnd/2, cwnd=ssthresh+3, CA로 복귀

**UDP 특성 4가지**:
1. 비연결성 (Connectionless)
2. 비신뢰성 (Unreliable) — 순서 보장, 재전송, ACK 없음
3. 최소 헤더 (8바이트)
4. 빠른 전송 (오버헤드 없음)

**UDP 헤더 4개 필드** (각 16비트):
1. Source Port
2. Destination Port
3. Length (헤더+데이터 총 길이)
4. Checksum (선택적, IPv4에서)

### A.21 전송 계층 관련 RFC 목록

| RFC | 내용 |
|-----|------|
| RFC 793 | TCP 표준 |
| RFC 768 | UDP 표준 |
| RFC 2581 | TCP Congestion Control |
| RFC 5681 | TCP Congestion Control (RFC 2581 업데이트) |
| RFC 6298 | RTO 계산 |
| RFC 7323 | TCP 확장 (Window Scale, Timestamps) |
| RFC 2018 | SACK (Selective Acknowledgment) |
| RFC 3390 | TCP 초기 윈도우 크기 증가 |
| RFC 5827 | Early Retransmit (2 Dup ACK) |
| RFC 6675 | SACK 기반 손실 복구 |
| RFC 9000 | QUIC 전송 프로토콜 |
| RFC 9001 | QUIC에서의 TLS |
| RFC 9002 | QUIC 손실 탐지 및 혼잡 제어 |
| RFC 4960 | SCTP |

### A.22 TCP/UDP 최종 암기 체크리스트

**포트 번호 필수 암기 (자주 출제)**:
- HTTP = 80, HTTPS = 443
- FTP 제어 = 21, FTP 데이터 = 20
- SSH = 22, Telnet = 23
- SMTP = 25, POP3 = 110, IMAP = 143
- DNS = 53 (UDP/TCP), DHCP = 67/68 (UDP)
- SNMP = 161 (UDP), TFTP = 69 (UDP)
- RDP = 3389, MySQL = 3306, PostgreSQL = 5432

**TCP vs UDP 핵심 비교**:
- TCP: 연결 지향, 신뢰성, 순서 보장, 흐름/혼잡 제어, 20바이트 헤더
- UDP: 비연결, 비신뢰성, 순서 미보장, 제어 없음, 8바이트 헤더

**3-way handshake vs 4-way termination**:
- 연결: SYN → SYN+ACK → ACK (3단계)
- 종료: FIN → ACK → FIN → ACK (4단계, TIME_WAIT)

**혼잡 제어 임계값(ssthresh)**:
- 초기 ssthresh: 보통 64KB (65535바이트)
- 혼잡 발생 시: ssthresh = cwnd / 2
- 타임아웃 시: ssthresh = cwnd / 2, cwnd = 1 (Slow Start 재시작)
- 3 Dup ACK 시: ssthresh = cwnd / 2, cwnd = ssthresh + 3 (Fast Recovery)

### A.23 네트워크 계층과 전송 계층의 협력

**IP + TCP 조합의 역할 분리**:
- IP(L3): 패킷 단위 라우팅, 최선 전달 (Best Effort)
- TCP(L4): 바이트 스트림 추상화, 신뢰성 제공

**MTU와 MSS 관계**:
- MTU(Maximum Transmission Unit): 링크 계층에서 전송 가능한 최대 프레임 크기
  - 이더넷 표준 MTU: 1500바이트
  - 점보 프레임(Jumbo Frame): 9000바이트 (기가비트 이더넷 선택적)
- MSS(Maximum Segment Size): TCP 세그먼트의 최대 데이터 크기
  - MSS = MTU - IP 헤더(20) - TCP 헤더(20) = 1500 - 40 = 1460바이트
  - SYN 패킷에서 TCP 옵션으로 협상

**세그먼트 → 패킷 → 프레임 캡슐화**:
```
[응용 데이터 1460바이트]
        ↓ TCP 헤더(20) 추가
[TCP 세그먼트 1480바이트]
        ↓ IP 헤더(20) 추가
[IP 패킷 1500바이트]
        ↓ 이더넷 헤더(14) + FCS(4) 추가
[이더넷 프레임 1518바이트]
```

### A.24 전송 계층 성능 지표

**처리량(Throughput) vs 대역폭(Bandwidth)**:
- 대역폭: 링크의 이론적 최대 전송 속도 (예: 1 Gbps)
- 처리량: 실제 전달된 데이터 속도 (대역폭 ≤ 처리량)
- 처리량 저하 요인: 재전송, 혼잡, 헤더 오버헤드, RTT

**BDP(Bandwidth-Delay Product)**:
- BDP = 대역폭 × 지연(RTT)
- 파이프에 "채워질 수 있는" 최대 데이터 양
- 고대역폭-고지연 경로에서 최적 성능을 위해 윈도우 크기 ≥ BDP

예시: 1 Gbps 링크, RTT = 200ms
BDP = 1×10⁹ bps × 0.2s = 200×10⁶ bits = 25 MB
→ 25MB 이상의 윈도우 크기 필요 (Window Scale 옵션 필수)

**지연(Latency) 구성요소**:
- 전파 지연(Propagation Delay): 빛의 속도에 의한 물리적 지연 (거리/광속)
- 전송 지연(Transmission Delay): 데이터를 링크에 배출하는 시간 (패킷크기/대역폭)
- 처리 지연(Processing Delay): 라우터/스위치의 패킷 처리 시간
- 큐잉 지연(Queuing Delay): 버퍼에서 대기하는 시간 (혼잡 시 증가)

**지터(Jitter)**:
- 패킷 간 지연 변동
- 실시간 음성/영상에 영향 큼
- RTP/RTCP에서 지터 버퍼로 완화

### A.25 웹소켓(WebSocket)과 TCP

**WebSocket 개요**:
- HTTP 업그레이드를 통해 TCP 위에서 양방향 전이중 통신 구현
- RFC 6455, 포트 80(WS) 또는 443(WSS)
- HTTP 핸드셰이크 → 프로토콜 업그레이드 → WebSocket 연결 유지

**WebSocket 핸드셰이크**:
```
클라이언트 → 서버:
GET /chat HTTP/1.1
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13

서버 → 클라이언트:
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
```

**WebSocket vs HTTP 비교**:

| 항목 | HTTP | WebSocket |
|------|------|---------|
| 통신 방식 | 요청-응답 | 양방향 전이중 |
| 연결 | 요청마다 또는 keep-alive | 지속 연결 |
| 오버헤드 | 헤더 반복 | 초기 핸드셰이크 후 최소 헤더 |
| 사용 사례 | REST API, 웹 페이지 | 채팅, 실시간 게임, 주식 시세 |

**Server-Sent Events(SSE)**:
- 단방향(서버→클라이언트) 스트리밍
- 일반 HTTP 위에서 동작 (WebSocket 불필요)
- 알림, 뉴스 피드, 모니터링 대시보드에 적합

### A.26 VPN(Virtual Private Network)과 전송 계층

**VPN 유형**:

| 유형 | 프로토콜 | 계층 |
|------|---------|------|
| IPSec VPN | IPSec (ESP/AH) | L3 (네트워크) |
| SSL/TLS VPN | OpenVPN, SSTP | L4 (전송) ~ L7 |
| PPTP | Point-to-Point Tunneling | L2 (데이터링크) |
| L2TP/IPSec | L2TP + IPSec | L2 + L3 |
| WireGuard | UDP 기반, 현대적 | L3 (네트워크) |

**OpenVPN**:
- TCP 또는 UDP(기본 1194 포트) 위에서 TLS로 터널링
- UDP 모드: 빠른 전송 (실시간 트래픽 최적)
- TCP 모드: 방화벽 우회 (443 포트로 HTTPS처럼 보임)

**WireGuard**:
- UDP 기반 현대 VPN 프로토콜
- ChaCha20, Poly1305, Curve25519 등 최신 암호화 사용
- Linux 커널 내장 (5.6 이후)
- 코드 베이스: ~4000줄 (IPSec ~400,000줄 대비 매우 단순)

### A.27 TCP/UDP 시험 출제 예상 문제 유형

**유형 1: 3-way handshake 순서 배열**
- SYN → SYN+ACK → ACK 순서를 올바르게 나열하는 문제

**유형 2: TCP vs UDP 프로토콜 분류**
- DNS, DHCP, SNMP, TFTP → UDP
- HTTP, FTP, SSH, SMTP → TCP
- DNS 영역 전송 → TCP

**유형 3: 혼잡 제어 단계 식별**
- cwnd가 ssthresh에 도달 후 선형 증가 → Congestion Avoidance
- 3 Dup ACK 후 빠른 재전송 → Fast Retransmit
- 타임아웃 후 cwnd=1 → Slow Start 재시작

**유형 4: TIME_WAIT 목적 파악**
- 마지막 ACK 분실 대비 재전송 가능
- 이전 연결 지연 패킷 격리

**유형 5: UDP 헤더 크기**
- UDP 헤더 = 8바이트 (포트×2, 길이, 체크섬 각 2바이트)
- TCP 최소 헤더 = 20바이트

### A.28 전송 계층 최신 기술 동향

**QUIC 현황 (2024~2026)**:
- HTTP/3 = HTTP over QUIC, RFC 9114 (2022년 표준화)
- Google, Facebook, Cloudflare 등 대형 서비스 채택
- 모바일 네트워크(이동 중 IP 변경 시 재연결 불필요)에서 강점
- QUIC 연결 마이그레이션: Connection ID 기반, IP 변경 시 연결 유지

**TCP 성능 향상 기술**:
- **BBR v3(2023)**: 유튜브, Google CDN에서 사용 중인 혼잡 제어
- **MultiPath TCP(MPTCP)**: 여러 경로를 동시에 사용하여 처리량 향상 (iOS Wi-Fi+셀룰러)
- **TCP Fast Open**: HTTP/2와 함께 사용하여 연결 지연 단축

**QUIC vs TCP 선택 기준**:
- QUIC 적합: 많은 단기 연결, 모바일 환경, 패킷 손실이 있는 환경
- TCP 적합: 안정적인 유선 환경, 긴 지속 연결, 레거시 시스템 호환

**IoT와 전송 계층**:
- **MQTT**: TCP 기반, Pub/Sub 패턴, 저전력 IoT 기기용 (포트 1883/8883)
- **CoAP(Constrained Application Protocol)**: UDP 기반, HTTP와 유사하지만 경량 (포트 5683)
- **AMQP**: TCP 기반, 메시지 큐잉 (RabbitMQ, 포트 5672)

**5G와 전송 계층**:
- 5G Core Network에서 SBA(Service Based Architecture) 구현에 HTTP/2 사용
- 초저지연 요구사항 (1ms 목표) → UDP/QUIC 기반 프로토콜 선호
- 네트워크 슬라이싱: 서비스별 전송 계층 파라미터 분리

### A.29 정처기 필기 최종 요약 — 전송 계층

**TCP 연결 관리 핵심**:
- 연결: SYN(클라이언트) → SYN+ACK(서버) → ACK(클라이언트) = 3-way
- 종료: FIN→ACK→FIN→ACK = 4-way, 마지막 ACK 전송측이 TIME_WAIT(2MSL)
- 강제 종료: RST 세그먼트 (비정상 종료)

**혼잡 제어 요약**:
- cwnd < ssthresh: Slow Start (지수 증가)
- cwnd ≥ ssthresh: Congestion Avoidance (선형 증가)
- 3 Dup ACK: Fast Retransmit → Fast Recovery
- Timeout: cwnd = 1, ssthresh = 이전 cwnd / 2, Slow Start 재시작

**UDP 사용 프로토콜 암기 목록**:
DNS(53), DHCP(67/68), TFTP(69), SNMP(161/162), NTP(123), RIP(520), SYSLOG(514), RTP, QUIC(UDP)
