---
title: "서버장비 운영(Secure-OS,운영체제, NAS, DAS, SAN, 고가용성 등)"
subject: "정처기"
track: "필기"
대영역번호: 5
대영역: "정보시스템구축관리"
중영역번호: 2
중영역: "IT프로젝트 정보시스템 구축관리"
세부번호: 3
세부명: "HW 구축 관리"
세세번호: 2
세세명: "서버장비 운영(Secure-OS,운영체제, NAS, DAS, SAN, 고가용성 등)"
slug: "5_2_3_2_서버장비_운영_Secure-OS_운영체제_NAS_DAS_SAN_고가용성_등"
prev: "5_2_3_1_IT_신기술_및_서버장비_트렌드_정보"
next: "5_2_4_1_IT_신기술_및_데이터베이스기술_트렌드_정보"
related_jeongcheosangi:
  - "1_1_1_운영체제_개념"
  - "1_1_2_운영체제_종류_및_특징"
  - "1_1_3_운영체제_기본명령어"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- Secure-OS(TrustedBSD, SELinux, AppArmor, Tomoyo)의 개념과 MAC/DAC 접근 제어 방식의 차이를 설명할 수 있다.
- 스토리지 아키텍처인 DAS, NAS, SAN의 차이와 각각의 프로토콜(NFS/SMB, Fibre Channel/iSCSI)을 구분할 수 있다.
- 고가용성(HA) 구성 방식인 Active-Active, Active-Passive와 관련 기술(Heartbeat, VRRP, Pacemaker)을 설명할 수 있다.
- RAID 구성 방식(RAID 0/1/5/6/10)의 특징, 장단점, 최소 디스크 수를 비교할 수 있다.
- RTO(복구 목표 시간)와 RPO(복구 목표 지점)의 개념 차이를 설명하고 HA 설계에 적용할 수 있다.

## 2. 개념 이해

### 2.1 정의

**서버장비 운영**은 물리적/가상적 서버의 운영체제, 스토리지, 보안, 가용성을 관리하는 인프라 운영 영역이다. 주요 구성 요소로 보안 강화 운영체제(Secure-OS), 스토리지 아키텍처(DAS/NAS/SAN), 고가용성(HA) 구성, RAID, UPS, 무중단 운영이 포함된다.

**서버장비 운영 구성 요소**

| 영역 | 기술 요소 | 키워드 |
|------|---------|-------|
| 보안 OS | Secure-OS, MAC/DAC | SELinux, AppArmor, TrustedBSD |
| 스토리지 | DAS, NAS, SAN | NFS, SMB, Fibre Channel, iSCSI |
| 고가용성 | HA Cluster, Failover | Active-Active, Heartbeat, VRRP |
| 데이터 보호 | RAID, 백업 | RAID 0/1/5/10, UPS |
| 가용성 지표 | RTO, RPO | 복구 목표 시간, 복구 목표 지점 |

### 2.2 분류

**Secure-OS (보안 강화 운영체제)**

- **개념**: 일반 OS에 강제 접근 제어(MAC), 최소 권한(Least Privilege), 역할 기반 접근 제어(RBAC)를 추가한 보안 강화 OS
- **주요 구현체**:
  - **SELinux** (Security-Enhanced Linux): NSA 개발, Linux 커널 내장 MAC
  - **AppArmor**: Ubuntu/Debian 기반, 프로필 기반 MAC
  - **Tomoyo Linux**: 경로 기반 MAC, 일본 NTT Data 개발
  - **TrustedBSD**: BSD 계열 MAC 프레임워크 (FreeBSD MAC)

**접근 제어 방식 비교**

| 방식 | 설명 | 결정 주체 | 예시 |
|------|------|---------|------|
| DAC (임의 접근 제어) | 자원 소유자가 접근 권한 결정 | 파일 소유자 | Unix 파일 권한(chmod) |
| MAC (강제 접근 제어) | 시스템 정책이 접근 권한 강제 결정 | OS/시스템 정책 | SELinux, AppArmor |
| RBAC (역할 기반 접근 제어) | 역할(Role)에 권한 부여 | 역할 정의 | sudo 그룹, DB 권한 |

**스토리지 아키텍처**

- **DAS(Direct Attached Storage)**: 서버에 직접 연결된 스토리지 (SATA/SAS/NVMe)
- **NAS(Network Attached Storage)**: 네트워크를 통해 파일 공유 (NFS/SMB)
- **SAN(Storage Area Network)**: 전용 고속 네트워크로 블록 스토리지 제공 (Fibre Channel/iSCSI)

**고가용성(HA, High Availability)**

- **Active-Active**: 모든 노드가 동시에 서비스 처리 — 부하 분산 + 장애 극복
- **Active-Passive**: 액티브 노드 장애 시 패시브 노드가 인계 — 페일오버(Failover)

### 2.3 역사적 맥락

- **1970년대**: RAID 개념 등장, DAS 방식으로 스토리지 연결
- **1992년**: RAID 표준화 (RAID 0~5 분류)
- **1998년**: SELinux NSA 개발 시작
- **2000년대**: NAS 확산, SAN Fibre Channel 도입
- **2003년**: SELinux Red Hat/Fedora에 통합
- **2007년**: AppArmor Ubuntu에 기본 내장
- **2010년대**: 클라우드 HA, Auto-scaling, Multi-AZ 배포 표준화
- **2020년대**: 소프트웨어 정의 스토리지(SDS), NVMe-oF 등장

## 3. 심화

### 3.1 Secure-OS 작동 원리

**SELinux 작동 원리**

```mermaid
flowchart LR
    subgraph Process["프로세스"]
        App["애플리케이션"]
    end

    subgraph Kernel["Linux 커널"]
        Syscall["시스템 콜"]
        DAC["DAC 체크\n(Unix 권한)"]
        SELinux_Hook["SELinux LSM 훅"]
        AVC["AVC\n(Access Vector Cache)"]
        Policy["SELinux 정책"]
    end

    subgraph Resource["자원"]
        File["파일/소켓/IPC"]
    end

    App --> Syscall
    Syscall --> DAC
    DAC -->|DAC 허용| SELinux_Hook
    DAC -->|DAC 거부| Deny1["거부"]
    SELinux_Hook --> AVC
    AVC --> Policy
    Policy -->|정책 허용| File
    Policy -->|정책 거부| Deny2["거부 + 감사 로그"]

    style Deny1 fill:#FF4444,color:#fff
    style Deny2 fill:#FF4444,color:#fff
    style AVC fill:#FFD700,color:#000
```

**SELinux 주요 개념**

- **레이블(Label)**: 모든 자원(파일, 프로세스, 네트워크 포트)에 보안 레이블 부착
  - 형식: `user:role:type:level` (예: `system_u:object_r:httpd_exec_t:s0`)
- **정책(Policy)**: 어떤 레이블의 프로세스가 어떤 레이블의 자원에 접근할 수 있는지 정의
- **AVC(Access Vector Cache)**: 접근 결정 캐싱으로 성능 향상
- **도메인 전환(Domain Transition)**: 프로세스 실행 시 SELinux 도메인 변경

**SELinux 모드**

| 모드 | 설명 |
|------|------|
| Enforcing | 정책 위반 차단 + 로그 기록 (보안 활성화) |
| Permissive | 정책 위반 허용 + 로그만 기록 (테스트용) |
| Disabled | SELinux 완전 비활성화 |

### 3.2 스토리지 아키텍처 비교

**DAS, NAS, SAN 심화 비교**

```mermaid
flowchart LR
    subgraph DAS_G["DAS (Direct Attached)"]
        Server1["Server A"] -->|SATA/SAS/NVMe| Storage1["Disk Array"]
    end

    subgraph NAS_G["NAS (Network Attached)"]
        Server2["Server B"]
        Server3["Server C"]
        LAN["LAN\n(이더넷)"]
        NASBox["NAS 장치\n(NFS/SMB)"]
        Server2 --> LAN --> NASBox
        Server3 --> LAN
    end

    subgraph SAN_G["SAN (Storage Area Network)"]
        Server4["Server D"]
        Server5["Server E"]
        FC["Fibre Channel\n전용 스위치"]
        SANStorage["SAN 스토리지\n(블록 장치)"]
        Server4 --> FC --> SANStorage
        Server5 --> FC
    end

    style DAS_G fill:#E8F4F8
    style NAS_G fill:#F0FFF0
    style SAN_G fill:#FFF0F0
```

**스토리지 유형 상세 비교**

| 항목 | DAS | NAS | SAN |
|------|-----|-----|-----|
| 연결 방식 | 직접 연결 | 네트워크 (이더넷) | 전용 FC/iSCSI 네트워크 |
| 프로토콜 | SATA, SAS, NVMe | NFS(Unix), SMB/CIFS(Windows) | Fibre Channel, iSCSI |
| 데이터 단위 | 블록 | 파일 | 블록 |
| 공유 가능 | 불가 (전용) | 가능 (다중 서버) | 가능 (블록 레벨) |
| 성능 | 최고 | 중간 | 높음 |
| 비용 | 저 | 중 | 고 |
| 확장성 | 낮음 | 중간 | 높음 |
| 적용 사례 | 로컬 DB, 단독 서버 | 파일 공유, NFS 홈 디렉터리 | 대규모 DB, 가상화 스토리지 |

**NAS 프로토콜**
- **NFS(Network File System)**: Unix/Linux 파일 공유 표준, TCP/UDP 2049 포트
- **SMB/CIFS(Server Message Block)**: Windows 파일 공유 프로토콜

**SAN 프로토콜**
- **Fibre Channel(FC)**: 전용 광케이블 네트워크, 고성능·저지연 (최대 128Gbps)
- **iSCSI**: IP 네트워크(이더넷) 위에서 SCSI 명령 전송 — FC 대비 저비용

### 3.3 RAID (Redundant Array of Independent Disks)

**RAID** = 복수의 디스크를 논리적 단위로 묶어 **성능 향상** 또는 **데이터 보호**를 달성하는 기술

| RAID 레벨 | 구성 | 최소 디스크 | 성능 | 내결함성 | 특징 |
|---------|------|-----------|------|---------|------|
| RAID 0 | 스트라이핑 | 2 | 읽기/쓰기 최고 | 없음 (1개 실패 시 전체 손실) | 성능 최우선, 무결성 없음 |
| RAID 1 | 미러링 | 2 | 읽기 향상 | 1개 디스크 실패 허용 | 완전 복제, 용량 50% 손실 |
| RAID 5 | 스트라이핑 + 분산 패리티 | 3 | 읽기 향상 | 1개 디스크 실패 허용 | 용량 효율 높음 (N-1) |
| RAID 6 | 스트라이핑 + 이중 패리티 | 4 | 읽기 향상 | 2개 디스크 실패 허용 | RAID 5보다 강한 내결함성 |
| RAID 10 | 미러링 + 스트라이핑 | 4 | 읽기/쓰기 최고 | 각 미러 세트에서 1개 허용 | 성능 + 안정성, 고비용 |

**RAID 5 패리티 원리**

- 3개 디스크(D0, D1, D2)에서: P = D0 XOR D1 (패리티)
- 1개 디스크 장애 시 나머지 데이터와 패리티로 복구 가능
- **용량 효율** = (N-1)/N (4개 디스크: 3/4 = 75% 사용 가능)

### 3.4 고가용성(HA) 구성

**HA(High Availability)**는 시스템 장애 시에도 서비스가 지속 제공되도록 구성하는 아키텍처 전략이다.

**Active-Active vs Active-Passive**

| 항목 | Active-Active | Active-Passive |
|------|-------------|--------------|
| 구성 | 모든 노드 서비스 처리 | 1개 액티브, 나머지 대기 |
| 부하 분산 | 가능 | 불가 (패시브는 대기만) |
| 자원 효율 | 높음 | 낮음 (패시브 자원 낭비) |
| 장애 대응 | 자동 부하 재분배 | Failover 전환 (짧은 중단 가능) |
| 비용 | 높음 | 상대적 저렴 |
| 적용 사례 | L4 스위치 HA, DB 멀티마스터 | DB 마스터-슬레이브, DNS |

**HA 관련 기술**

- **Heartbeat**: 노드 간 생존 신호 송수신 — 장애 감지 메커니즘
- **VRRP(Virtual Router Redundancy Protocol)**: 가상 IP를 Master/Backup 라우터 간 자동 전환 — RFC 5798
- **Pacemaker**: Linux 고가용성 클러스터 리소스 관리자 (Heartbeat 대체)
- **Corosync**: 클러스터 메시징 계층 (Pacemaker와 함께 사용)

**Failover(장애 극복) 시나리오**

```
[정상 상태]                    [장애 발생 후 Failover]
Active Node ←→ Passive Node    Active(장애) → Passive가 Active로 승격
   │                                              │
   └── 서비스 처리                                └── 서비스 인계
```

### 3.5 RTO와 RPO

**RTO(Recovery Time Objective, 복구 목표 시간)**
- 장애 발생 후 **서비스가 재개되기까지 허용되는 최대 시간**
- RTO = 0: 완전 무중단 (Active-Active HA)
- RTO = 4시간: 장애 4시간 내 복구 목표

**RPO(Recovery Point Objective, 복구 목표 지점)**
- 데이터 손실을 허용하는 **최대 시간 범위**
- RPO = 0: 데이터 손실 없음 (실시간 복제)
- RPO = 1시간: 최대 1시간 분량의 데이터 손실 허용

**RTO vs RPO 비교**

| 항목 | RTO | RPO |
|------|-----|-----|
| 의미 | 서비스 다운타임 허용 최대 시간 | 허용 가능한 데이터 손실 범위 |
| 단위 | 시간/분/초 | 시간/분/초 (마지막 복구 지점) |
| 관련 전략 | HA, Failover, 무중단 운영 | 백업 주기, 복제 방식 |
| 목표 방향 | 짧을수록 좋음 | 짧을수록(0에 가까울수록) 좋음 |

**가용성 지표 (Nine 표기)**

| 가용성 | 연간 다운타임 | 설명 |
|-------|------------|------|
| 99% (2 Nines) | 87.6시간 | 일반 서비스 |
| 99.9% (3 Nines) | 8.76시간 | 중요 서비스 |
| 99.99% (4 Nines) | 52.6분 | 고가용성 서비스 |
| 99.999% (5 Nines) | 5.26분 | 미션 크리티컬 |

## 4. 실무 적용

### 4.1 SELinux 실무 관리

```bash
# SELinux 현재 상태 확인
getenforce
# 출력: Enforcing / Permissive / Disabled

# SELinux 모드 임시 변경 (재부팅 시 초기화)
setenforce 0  # Permissive 모드로 전환 (디버깅용)
setenforce 1  # Enforcing 모드로 복귀

# SELinux 영구 설정 변경
# /etc/selinux/config 파일에서 SELINUX=enforcing/permissive/disabled

# 파일 SELinux 레이블 확인
ls -Z /var/www/html/index.html
# 출력: -rw-r--r--. root root system_u:object_r:httpd_sys_content_t:s0 index.html

# 프로세스 SELinux 레이블 확인
ps -eZ | grep httpd

# SELinux 거부 로그 확인
audit2why < /var/log/audit/audit.log

# 파일 레이블 복구 (기본 레이블로 복원)
restorecon -Rv /var/www/html/

# SELinux 불리언 설정 (http가 네트워크에 연결 허용)
setsebool -P httpd_can_network_connect on
```

### 4.2 스토리지 구성 실무

```bash
# NFS 서버 설정 (서버 측)
# /etc/exports 파일에 공유 경로 설정
echo "/data 192.168.1.0/24(rw,sync,no_root_squash)" >> /etc/exports
exportfs -ra
systemctl enable --now nfs-server

# NFS 마운트 (클라이언트 측)
mount -t nfs 192.168.1.10:/data /mnt/nfs_share
# /etc/fstab에 영구 등록
echo "192.168.1.10:/data /mnt/nfs_share nfs defaults 0 0" >> /etc/fstab

# iSCSI Target 상태 확인 (initiator)
iscsiadm -m session -P 3

# RAID 구성 (software RAID)
# RAID 1 (미러링) 생성
mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc

# RAID 5 생성 (3개 디스크)
mdadm --create /dev/md1 --level=5 --raid-devices=3 /dev/sdd /dev/sde /dev/sdf

# RAID 상태 확인
cat /proc/mdstat
mdadm --detail /dev/md0
```

### 4.3 HA 구성 (Pacemaker + Corosync)

```bash
# Pacemaker 클러스터 구성 (2노드 Active-Passive)
# 1. corosync 설정 (/etc/corosync/corosync.conf)
# totem { interface { bindnetaddr: 192.168.1.0; mcastport: 5405; } }
# nodelist { node { ring0_addr: node1; } node { ring0_addr: node2; } }

# 2. 클러스터 시작
pcs cluster start --all

# 3. 가상 IP 리소스 추가 (VRRP 역할)
pcs resource create VirtualIP IPaddr2 ip=192.168.1.100 cidr_netmask=24

# 4. 웹 서비스 리소스 추가
pcs resource create WebService systemd:httpd op monitor interval=30s

# 5. 클러스터 상태 확인
pcs status
# 출력: Online: [ node1 node2 ]
#       Full list of resources:
#        VirtualIP  (ocf::heartbeat:IPaddr2): Started node1
#        WebService (systemd:httpd): Started node1
```

### 4.4 스토리지 기술 Trade-off 비교

| 기술 | 적합 환경 | 주요 프로토콜 | 비용 | 성능 |
|------|---------|------------|------|------|
| DAS (SATA/SAS) | 단일 서버, 로컬 DB | SATA, SAS, NVMe | 저 | 최고(NVMe) |
| NAS (파일 공유) | 파일 서버, 홈 디렉터리 | NFS, SMB/CIFS | 중 | 중 |
| SAN (FC) | 대규모 DB, 가상화 스토리지 | Fibre Channel | 고 | 높음 |
| SAN (iSCSI) | 중소기업, 블록 스토리지 | iSCSI/IP | 중 | 중~높음 |
| 클라우드 스토리지 | 클라우드 네이티브 | S3 API, NFS | 사용량 과금 | 변동 |

## 5. 오개념 정복

### 오개념 1: DAC vs MAC 혼동

❌ 잘못된 이해: SELinux는 임의 접근 제어(DAC)를 사용한다.
✅ 정확한 구분:
- **DAC(임의 접근 제어)**: 자원 소유자가 권한 결정 (Unix chmod, Windows ACL)
- **MAC(강제 접근 제어)**: 시스템 정책이 강제로 접근 결정 (SELinux, AppArmor)
- SELinux는 **MAC** 기반이다. Linux 파일 권한(chmod)은 DAC다. 두 가지가 **순서대로** 적용된다 (DAC 통과 후 MAC 체크).
🎯 출제 함정: "SELinux는 파일 소유자가 권한을 설정한다" → 오답. MAC에서는 시스템 정책이 권한을 결정한다.

### 오개념 2: NAS vs SAN 혼동

❌ 잘못된 이해: NAS와 SAN은 모두 네트워크를 통해 연결하므로 같은 기술이다.
✅ 정확한 구분:
- **NAS**: **파일** 수준 공유 (NFS, SMB) — 일반 이더넷 네트워크 사용
- **SAN**: **블록** 수준 스토리지 (Fibre Channel, iSCSI) — 전용 고속 스토리지 네트워크
- NAS는 파일을 공유하고, SAN은 블록 디바이스(디스크처럼 보이는 스토리지)를 제공한다.
🎯 출제 함정: "NAS는 블록 수준 접근을 제공한다" → 오답. NAS는 파일 수준이다.

### 오개념 3: RAID 5 vs RAID 6 내결함성

❌ 잘못된 이해: RAID 5는 RAID 6보다 내결함성이 높다.
✅ 정확한 구분:
- **RAID 5**: 단일 패리티 → **1개 디스크** 장애 허용
- **RAID 6**: 이중 패리티 → **2개 디스크** 장애 허용
- RAID 6는 최소 4개 디스크가 필요하지만 더 강한 내결함성을 제공한다.
🎯 출제 함정: 최소 디스크 수 — RAID 5는 3개, RAID 6는 4개, RAID 10은 4개.

### 오개념 4: RTO vs RPO 개념 혼동

❌ 잘못된 이해: RTO는 허용되는 데이터 손실 시간이다.
✅ 정확한 구분:
- **RTO(복구 목표 시간)**: 서비스 다운타임 — 장애 후 **서비스가 재개**되기까지 허용 시간
- **RPO(복구 목표 지점)**: 허용 데이터 손실 — 마지막 복구 가능 **데이터 시점**까지의 시간
- 예: RTO=2시간 → 장애 후 2시간 내 서비스 복구 / RPO=1시간 → 최대 1시간 전 데이터로 복구
🎯 출제 함정: "RPO가 낮다 = 서비스가 빠르게 복구된다" → 오답. RPO는 데이터 손실 범위다.

### 오개념 5: Active-Active vs Active-Passive

❌ 잘못된 이해: Active-Passive 구성에서 두 노드 모두 서비스를 처리한다.
✅ 정확한 구분:
- **Active-Active**: 모든 노드 서비스 처리 + 부하 분산 → 자원 효율 최고
- **Active-Passive**: 액티브 1개만 서비스, 패시브는 대기 → 페일오버 시 서비스 인계
- Active-Passive에서 패시브 노드는 서비스를 처리하지 않고 대기 상태를 유지한다.
🎯 출제 함정: "Active-Passive는 두 노드가 동시에 서비스한다" → 오답.

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **Secure-OS**에 대한 설명으로 올바른 것은?

1. Secure-OS는 소프트웨어 취약점을 자동으로 패치하는 운영체제다.
2. SELinux는 임의 접근 제어(DAC)를 구현하는 대표적인 Secure-OS 기술이다.
3. Secure-OS는 강제 접근 제어(MAC)를 통해 프로세스와 자원에 대한 접근을 시스템 정책으로 제어한다.
4. AppArmor는 Microsoft Windows 운영체제에 기본 내장된 Secure-OS 기술이다.
5. Tomoyo Linux는 미국 NSA가 개발한 SELinux의 변형 버전이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: Secure-OS는 강제 접근 제어(MAC, Mandatory Access Control)를 핵심 메커니즘으로 사용하여 시스템 정책에 따라 모든 자원 접근을 제어한다. ②는 오답(SELinux는 MAC), ④는 오답(AppArmor는 Ubuntu/Linux 기술), ⑤는 오답(Tomoyo는 일본 NTT Data 개발, SELinux는 NSA 개발).

</details>

### 문제 2 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **NAS(Network Attached Storage)**의 특징으로 올바른 것을 모두 고른 것은?

ㄱ. 일반 이더넷 네트워크를 통해 파일 수준의 공유를 제공한다.
ㄴ. NFS(Unix)와 SMB/CIFS(Windows) 프로토콜을 사용한다.
ㄷ. 복수의 서버가 동일한 NAS 장치에 동시 접근할 수 있다.
ㄹ. Fibre Channel 전용 네트워크를 통해 블록 수준 스토리지를 제공한다.
ㅁ. DAS보다 구축 비용이 낮고 단일 서버 전용으로 최적화되어 있다.

1. ㄱ, ㄴ, ㄷ
2. ㄱ, ㄴ, ㄹ
3. ㄴ, ㄷ, ㄹ
4. ㄷ, ㄹ, ㅁ
5. ㄱ, ㄷ, ㅁ

<details>
<summary>정답 및 해설</summary>

**정답**: 1

**해설**: NAS는 이더넷을 통한 파일 공유(ㄱ), NFS/SMB 프로토콜 사용(ㄴ), 다중 서버 동시 접근(ㄷ)이 특징이다. ㄹ은 SAN(Fibre Channel)의 특징이고, ㅁ은 오답(DAS가 단일 서버 전용).

</details>

### 문제 3 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **RAID 레벨별 최소 디스크 수**가 올바르지 않은 것은?

1. RAID 0: 최소 2개 디스크
2. RAID 1: 최소 2개 디스크
3. RAID 5: 최소 3개 디스크
4. RAID 6: 최소 3개 디스크
5. RAID 10: 최소 4개 디스크

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: RAID 6는 이중 패리티를 사용하므로 최소 **4개** 디스크가 필요하다 (데이터 디스크 2개 + 패리티 디스크 2개). ①②③⑤는 모두 올바른 설명이다.

</details>

### 문제 4 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **RTO(Recovery Time Objective)**와 **RPO(Recovery Point Objective)**에 대한 설명으로 올바른 것은?

1. RTO는 장애 발생 후 복구 가능한 데이터의 최신 시점을 의미한다.
2. RPO가 짧을수록 서비스 복구 시간이 빠름을 의미한다.
3. RTO는 장애 발생 후 서비스가 재개되기까지 허용되는 최대 시간이다.
4. RTO와 RPO는 동일한 개념으로, 모두 서비스 복구 시간을 나타낸다.
5. RPO=0은 서비스 무중단을 의미하며, 다운타임이 전혀 없음을 보장한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: RTO는 장애 후 서비스 재개까지의 허용 최대 시간(서비스 다운타임)이다. RPO는 허용 가능한 데이터 손실 범위(마지막 복구 지점까지의 시간)다. ①은 RPO 설명, ②는 오답(RPO는 데이터 손실, RTO가 서비스 복구), ⑤는 오답(RPO=0은 데이터 손실 없음, RTO=0이 무중단 서비스).

</details>

### 문제 5 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **Active-Active 고가용성 구성**의 특징으로 올바른 것은?

1. 하나의 서버만 서비스를 제공하고, 나머지는 대기 상태로 유지한다.
2. 패시브 서버는 액티브 서버 장애 시에만 서비스를 인계받는다.
3. 자원 효율이 낮고, 패시브 서버의 컴퓨팅 자원이 낭비된다.
4. 모든 노드가 동시에 서비스를 처리하며, 부하 분산이 가능하다.
5. Active-Active는 Active-Passive보다 구성이 단순하여 소규모 환경에 적합하다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: Active-Active는 모든 노드가 동시에 서비스 요청을 처리하여 부하 분산이 가능하고 자원 효율이 높다. ①②③은 Active-Passive 특징, ⑤는 오답(Active-Active가 더 복잡하고 고비용).

</details>

### 문제 6 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **SAN(Storage Area Network)**에 대한 설명으로 올바르지 않은 것은?

1. SAN은 전용 고속 네트워크를 통해 블록 수준 스토리지를 제공한다.
2. Fibre Channel과 iSCSI는 SAN에서 사용하는 대표적인 프로토콜이다.
3. iSCSI는 IP 네트워크(이더넷) 위에서 SCSI 명령을 전송하는 프로토콜이다.
4. SAN은 NAS보다 비용이 저렴하여 소규모 기업에서도 쉽게 도입할 수 있다.
5. SAN 스토리지는 서버에 블록 디바이스처럼 인식되어 운영체제가 파일시스템을 구성한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: SAN은 전용 Fibre Channel 스위치와 광케이블이 필요하므로 NAS보다 구축 비용이 **훨씬 높다**. 특히 Fibre Channel SAN은 대규모 엔터프라이즈 환경에서 주로 사용된다. (iSCSI SAN은 상대적으로 저렴하지만 FC SAN보다는 고비용)

</details>

### 문제 7 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **VRRP(Virtual Router Redundancy Protocol)**에 대한 설명으로 올바른 것은?

1. VRRP는 파일 시스템 공유를 위한 네트워크 파일 프로토콜이다.
2. VRRP는 Master와 Backup 라우터 간에 가상 IP 주소를 자동 전환하는 프로토콜이다.
3. VRRP는 데이터베이스 이중화를 위한 MySQL 복제 프로토콜이다.
4. VRRP는 Windows 서버에서만 지원하는 Microsoft 독점 프로토콜이다.
5. VRRP는 스토리지 네트워크(SAN)에서 사용하는 블록 전송 프로토콜이다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: VRRP(Virtual Router Redundancy Protocol, RFC 5798)는 네트워크 라우터의 고가용성을 위해 가상 IP 주소를 Master/Backup 라우터 그룹 간에 자동 전환하는 표준 프로토콜이다. Master 장애 시 Backup이 자동으로 가상 IP를 인계받는다.

</details>

### 문제 8 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **RAID 1(미러링)**의 특징으로 올바른 것은?

1. 데이터를 여러 디스크에 분산 저장하여 읽기/쓰기 성능을 극대화한다.
2. 패리티 정보를 사용하여 1개 디스크 장애 시 데이터를 복구한다.
3. 두 디스크에 동일한 데이터를 복제하여 1개 디스크 장애 시 서비스를 유지한다.
4. RAID 1은 3개 이상의 디스크가 필요하며, 사용 가능한 용량은 전체의 1/3이다.
5. RAID 1은 내결함성이 없어 데이터 손실 위험이 RAID 0보다 높다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: RAID 1(미러링)은 2개의 디스크에 완전히 동일한 데이터를 복제한다. 1개 디스크 장애 시 나머지 디스크로 서비스 지속이 가능하다. 단, 총 용량의 50%만 사용 가능하다. ①은 RAID 0 설명, ②는 RAID 5 설명이다.

</details>

### 문제 9 (변형, 공식 출제기준 5-2-3-2 기반)

다음 중 **SELinux의 Enforcing 모드**에 대한 설명으로 올바른 것은?

1. SELinux 정책 위반을 허용하되, 로그만 기록한다.
2. SELinux가 완전히 비활성화되어 모든 접근이 허용된다.
3. SELinux 정책 위반 시 접근을 차단하고 감사 로그에 기록한다.
4. 관리자가 SELinux 정책을 테스트할 때만 사용하는 임시 모드다.
5. Enforcing 모드에서는 DAC(임의 접근 제어)가 비활성화된다.

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: SELinux Enforcing 모드는 보안 정책을 강제 적용하여 정책 위반 접근을 차단하고 /var/log/audit/audit.log에 거부 이벤트를 기록한다. ①은 Permissive 모드 설명, ②는 Disabled 모드 설명이다. Enforcing 모드에서도 DAC는 여전히 동작한다(⑤ 오답).

</details>

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| Secure-OS | MAC 등 보안 기능 강화 운영체제 |
| SELinux | NSA 개발 Linux MAC 보안 모듈 |
| AppArmor | Ubuntu 기본 프로필 기반 MAC |
| Tomoyo Linux | 일본 NTT Data 개발 경로 기반 MAC |
| TrustedBSD | BSD 계열 MAC 프레임워크 |
| DAC | 임의 접근 제어, 소유자가 권한 결정 |
| MAC | 강제 접근 제어, 시스템 정책이 권한 강제 |
| RBAC | 역할 기반 접근 제어 |
| Enforcing | SELinux 정책 위반 차단+로그 모드 |
| Permissive | SELinux 허용+로그만 기록(테스트) 모드 |
| DAS | 직접 연결 스토리지 (SATA/SAS/NVMe) |
| NAS | 네트워크 파일 공유 스토리지 |
| SAN | 전용 네트워크 블록 스토리지 |
| NFS | Unix/Linux 네트워크 파일 시스템 프로토콜 |
| SMB/CIFS | Windows 네트워크 파일 공유 프로토콜 |
| Fibre Channel | SAN 전용 고속 광케이블 프로토콜 |
| iSCSI | IP 네트워크 위 SCSI 명령 전송 프로토콜 |
| RAID 0 | 스트라이핑, 성능 최고, 내결함성 없음 |
| RAID 1 | 미러링, 1개 장애 허용, 50% 용량 손실 |
| RAID 5 | 분산 패리티, 1개 장애 허용, 효율적 |
| RAID 6 | 이중 패리티, 2개 장애 허용 |
| RAID 10 | 미러링+스트라이핑, 성능+안정성 |
| 패리티(Parity) | XOR 연산 오류 복구용 검사 데이터 |
| HA | High Availability, 고가용성 |
| Active-Active | 모든 노드 서비스, 부하 분산 |
| Active-Passive | 액티브1개+패시브 대기, Failover 구성 |
| Failover | 장애 시 서비스를 다른 노드로 자동 전환 |
| Heartbeat | 노드 간 생존 신호 송수신 메커니즘 |
| VRRP | 가상 라우터 이중화 프로토콜 (RFC 5798) |
| Pacemaker | Linux HA 클러스터 리소스 관리자 |
| Corosync | 클러스터 메시징 계층 |
| RTO | Recovery Time Objective, 서비스 복구 허용 최대 시간 |
| RPO | Recovery Point Objective, 허용 데이터 손실 범위 |
| UPS | 무정전 전원 장치 |
| 가용성 9s | 99.9% = 3 Nines, 연간 8.76시간 다운타임 |
| Scale-out | 노드 추가 수평 확장 |
| 최소 권한(Least Privilege) | 작업 수행에 필요한 최소한의 권한만 부여 |
| AVC | SELinux Access Vector Cache |

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — DAS/NAS/SAN 비교, RAID 레벨별 특징, HA Active-Active/Passive 출제 (추정)
- **2025년**: 고빈도 — Secure-OS(SELinux/AppArmor), RTO/RPO, VRRP 정의 문제 출제 (추정)
- **2026년 (적용 회차)**: 신규 — SELinux 모드 구분, RAID 최소 디스크 수 계산, RTO vs RPO 구분 문제 예상 (추정)

### 7.2 출제 형식 변화

- 단순 정의형 → "특정 요구사항에 적합한 스토리지 유형 선택" 시나리오형으로 변화 (추정)
- RAID 레벨 최소 디스크 수와 내결함성 조합 비교 문제 단골 출제 (추정)
- RTO/RPO 개념 혼동 함정 문제 빈출 (추정)

### 7.3 향후 예상

- **Secure-OS**: Zero Trust 보안 패러다임 확산으로 SELinux/AppArmor 중요성 증가 예상
- **스토리지**: NVMe-oF, 소프트웨어 정의 스토리지(SDS) 관련 출제 가능성 증가 (추정)
- **HA**: 클라우드 Multi-AZ, Kubernetes 고가용성 연계 문제 예상

### 7.4 학습 우선순위

- **★★★ 최우선**: DAS/NAS/SAN 비교표, RAID 0/1/5/6/10 특징 및 최소 디스크 수, RTO vs RPO 정의
- **★★ 권장**: SELinux 모드(Enforcing/Permissive/Disabled), Active-Active vs Active-Passive, VRRP 개념
- **★ 보조**: Heartbeat/Pacemaker 역할, iSCSI vs Fibre Channel, Tomoyo/TrustedBSD 이름

## 연습문제

### 연습 1

**RAID 5**에서 디스크 4개를 사용할 때 실제 사용 가능한 용량은 전체 용량의 몇 %인가?

1. 50%
2. 66.7%
3. 75%
4. 80%
5. 100%

<details>
<summary>정답</summary>

**정답**: 3 (75%)

RAID 5의 용량 효율 = (N-1)/N. N=4이면 3/4 = 75%. 패리티 디스크 1개 분량이 오버헤드로 사용된다.

</details>

### 연습 2

다음 중 **NAS(Network Attached Storage)**의 주요 프로토콜로 올바른 것은?

1. Fibre Channel / iSCSI
2. NFS / SMB(CIFS)
3. SATA / SAS
4. HTTP / FTP
5. TCP / UDP

<details>
<summary>정답</summary>

**정답**: 2

NAS는 파일 수준 공유를 제공하며 Unix/Linux 환경에서는 NFS, Windows 환경에서는 SMB(CIFS)를 사용한다.

</details>

### 연습 3

**RTO=4시간, RPO=1시간**으로 정의된 서비스에 대한 설명으로 올바른 것은?

1. 장애 발생 후 1시간 내 서비스 복구, 최대 4시간 전 데이터 손실 허용
2. 장애 발생 후 4시간 내 서비스 복구, 최대 1시간 전 데이터 손실 허용
3. 4시간 이내에 백업을 수행하고, 1시간 내 서비스 복구
4. 1시간 이내에 서비스 복구하고, 4시간 내 데이터 손실 없음
5. 서비스 다운타임 1시간, 데이터 보관 기간 4시간

<details>
<summary>정답</summary>

**정답**: 2

RTO=4시간: 장애 발생 후 4시간 이내 서비스 복구 목표. RPO=1시간: 최대 1시간 전 데이터 시점으로 복구 허용 (1시간 치 데이터 손실 허용).

</details>

### 연습 4

**SELinux**의 3가지 동작 모드를 올바르게 설명한 것은?

1. Enforcing(허용+로그), Permissive(차단+로그), Disabled(비활성화)
2. Enforcing(차단+로그), Permissive(허용+로그), Disabled(비활성화)
3. Active(차단+로그), Passive(허용+로그), Off(비활성화)
4. Strict(차단), Standard(차단+로그), Off(비활성화)
5. On(차단+로그), Test(허용+로그), Off(비활성화)

<details>
<summary>정답</summary>

**정답**: 2

- Enforcing: 정책 위반 차단 + 감사 로그 기록 (보안 활성화)
- Permissive: 정책 위반 허용 + 로그만 기록 (테스트/디버깅)
- Disabled: SELinux 완전 비활성화

</details>

### 연습 5

다음 중 **고가용성(HA)** 구성에서 사용하는 기술이 아닌 것은?

1. Heartbeat (노드 생존 신호)
2. VRRP (가상 라우터 이중화)
3. Pacemaker (클러스터 리소스 관리)
4. iSCSI (블록 스토리지 프로토콜)
5. Corosync (클러스터 메시징 계층)

<details>
<summary>정답</summary>

**정답**: 4

iSCSI는 IP 네트워크 위의 SAN 스토리지 프로토콜로, 고가용성 클러스터링 기술이 아니다. Heartbeat, VRRP, Pacemaker, Corosync는 모두 HA 구성에서 사용하는 기술이다.

</details>

### 연습 6

다음 중 **RAID 0**의 특징으로 올바른 것은?

1. 1개 디스크 장애 시 데이터 복구가 가능하다.
2. 내결함성이 없어 1개 디스크 장애 시 전체 데이터가 손실된다.
3. 최소 4개 디스크가 필요하다.
4. 패리티 정보를 분산 저장하여 데이터를 보호한다.
5. 모든 디스크에 동일한 데이터를 복제한다.

<details>
<summary>정답</summary>

**정답**: 2

RAID 0은 스트라이핑(Striping)으로 데이터를 분산하여 성능을 극대화하지만, 내결함성(Fault Tolerance)이 전혀 없다. 디스크 1개라도 장애 시 전체 데이터가 손실된다. 최소 2개 디스크가 필요하다.

</details>

---

## 보충 학습: 서버 운영체제 및 보안 심화

### Linux 운영체제 보안 강화 (Hardening)

**OS Hardening 핵심 항목**

| 영역 | 조치 | 명령어/설정 |
|------|------|----------|
| 불필요 서비스 제거 | 미사용 데몬 비활성화 | `systemctl disable <service>` |
| SSH 보안 | 루트 로그인 비허용, 키 인증 | `/etc/ssh/sshd_config: PermitRootLogin no` |
| 방화벽 설정 | 필요 포트만 허용 | `firewalld`, `iptables`, `ufw` |
| 파일 권한 | SUID/SGID 파일 최소화 | `find / -perm /6000 -type f` |
| 패스워드 정책 | 복잡도, 만료 주기 | `/etc/login.defs`, `pam_pwquality` |
| 감사 로그 | auditd 설정 | `auditctl -w /etc/passwd -p wa` |
| 커널 파라미터 | sysctl 보안 설정 | `net.ipv4.ip_forward = 0` |

```bash
# SELinux 상태 확인 및 관리
getenforce                    # 현재 모드 확인
sestatus                      # 상세 상태
setenforce 1                  # Enforcing 모드로 변경

# AppArmor (Ubuntu/Debian) 관리
aa-status                     # 프로필 상태 확인
aa-enforce /etc/apparmor.d/usr.sbin.nginx  # 적용 모드
aa-complain /etc/apparmor.d/usr.sbin.nginx # 학습 모드

# 방화벽 설정 (firewalld)
firewall-cmd --zone=public --add-service=https --permanent
firewall-cmd --zone=public --add-port=8443/tcp --permanent
firewall-cmd --reload
firewall-cmd --list-all
```

### 스토리지 프로토콜 심화

**Fibre Channel (FC) 구성 요소**

| 구성 요소 | 설명 |
|---------|------|
| HBA (Host Bus Adapter) | 서버에 설치하는 FC 인터페이스 카드 |
| FC 스위치 | SAN 패브릭 구성 (Brocade, Cisco MDS) |
| 스토리지 어레이 | EMC, NetApp, HPE 3PAR |
| WWPN | World Wide Port Name — FC 포트의 고유 주소 (MAC 주소 유사) |
| Zoning | 서버-스토리지 간 접근 제어 구성 |

**iSCSI 구성 요소**

| 구성 요소 | 설명 |
|---------|------|
| Initiator | 서버 측 iSCSI 클라이언트 |
| Target | 스토리지 측 iSCSI 서버 |
| IQN | iSCSI Qualified Name — 고유 식별자 |
| LUN | Logical Unit Number — 논리 스토리지 단위 |
| Discovery | iSCSI Target 탐색 방법 (SendTargets, iSNS) |

```bash
# iSCSI Initiator 설정 (Linux)
# 1. iSCSI 서비스 시작
systemctl enable --now iscsid

# 2. Target 탐색
iscsiadm -m discovery -t sendtargets -p 192.168.10.100

# 3. 세션 로그인
iscsiadm -m node -T iqn.2024-01.com.example:storage01 -l

# 4. 연결된 블록 디바이스 확인
lsblk
# /dev/sdb 형태로 나타남 → 파티셔닝 및 마운트 가능
```

**NVMe-oF (NVMe over Fabrics)**

- NVMe 성능을 네트워크를 통해 제공하는 차세대 SAN 기술
- 기존 iSCSI 대비 지연 시간 대폭 감소
- 전송 계층: RoCE (RDMA over Converged Ethernet), Fibre Channel, TCP

### RAID 심화: 패리티 계산과 복구 원리

**RAID 5 XOR 패리티 계산**

```
4개 디스크 RAID 5 예시:
  D0: 10110101
  D1: 11001100
  D2: 01010011
  P  = D0 XOR D1 XOR D2
     = 10110101 XOR 11001100 XOR 01010011
     = 00101110 (패리티 블록)

D1 장애 시 복구:
  D1 = D0 XOR D2 XOR P
     = 10110101 XOR 01010011 XOR 00101110
     = 11001100 ✓ (원본 D1 복구)
```

**RAID 성능 비교**

| RAID | 읽기 성능 | 쓰기 성능 | 내결함성 | 유효 용량 |
|------|---------|---------|---------|---------|
| RAID 0 | N배 | N배 | 없음 | 100% |
| RAID 1 | 2배(읽기) | 1배 | 1개 | 50% |
| RAID 5 | N-1배 | 저하 | 1개 | (N-1)/N |
| RAID 6 | N-2배 | 더 저하 | 2개 | (N-2)/N |
| RAID 10 | N/2배 | N/2배 | 각 셋 1개 | 50% |

### HA 클러스터 구성 심화

**클러스터 쿼럼(Quorum)**

쿼럼은 클러스터 노드 과반수가 합의해야 의사결정이 이루어지는 메커니즘으로, **스플릿 브레인(Split Brain)** 방지가 핵심 목적이다.

**스플릿 브레인 문제**

- 네트워크 분단으로 두 노드가 서로를 장애로 인식하여 **둘 다 Active** 상태가 되는 문제
- 동일 데이터에 동시 쓰기 발생 → 데이터 손상
- 해결책: Quorum 디바이스(3번째 중재 노드), STONITH(Shoot The Other Node In The Head — 장애 노드 강제 종료)

**STONITH (Fencing)**

- 장애가 의심되는 노드를 강제로 리셋/전원 차단하는 메커니즘
- IPMI, iLO, iDRAC 등 원격 관리 인터페이스 활용
- Pacemaker에서 `fence-agents` 패키지로 구현

### 무중단 운영 (Zero-Downtime Operations)

**Rolling Update (롤링 업데이트)**

- 서비스 중단 없이 구버전 인스턴스를 순차적으로 새 버전으로 교체
- Kubernetes Deployment의 기본 업데이트 전략

**Blue-Green Deployment**

- 현재 운영 환경(Blue)과 완전히 동일한 새 환경(Green) 준비
- 검증 후 트래픽을 Green으로 전환 → Blue는 롤백 용도로 유지

```
[Blue-Green 배포 흐름]
1. Blue(구 버전) 운영 중
2. Green(신 버전) 완전 배포
3. 테스트·검증 완료
4. 로드밸런서 트래픽 → Green으로 전환 (1초 이내)
5. 이상 없으면 Blue 종료, 문제 시 Blue로 즉시 롤백
```

**Canary Deployment (카나리 배포)**

- 전체 트래픽의 일부(5~10%)만 신 버전으로 라우팅
- 오류율·성능 모니터링 후 점진적으로 확대
- 실제 사용자로 신 버전 검증

**배포 전략 비교**

| 전략 | 위험도 | 롤백 속도 | 인프라 비용 | 특징 |
|------|--------|---------|-----------|------|
| Rolling Update | 중간 | 중간 | 낮음 | 점진적 교체 |
| Blue-Green | 낮음 | 빠름 | 2배 | 즉각 전환 |
| Canary | 낮음 | 빠름 | 1배 | 부분 트래픽 |
| Recreate | 높음 | 없음 | 낮음 | 전체 중단 후 재시작 |

### UPS (Uninterruptible Power Supply) 및 전력 관리

**UPS 유형**

| 유형 | 설명 | 적용 |
|------|------|------|
| 오프라인(Standby) | 정전 시만 동작, 전환 5~25ms | 소형 서버 |
| 라인 인터랙티브 | 전압 조정 기능 포함 | 중소기업 서버실 |
| 온라인(Double Conversion) | 항상 배터리 경유, 전환 0ms | 데이터센터 |

**PDU (Power Distribution Unit)**

- 서버 랙에 설치하는 전력 분배 장치
- 스마트 PDU: 개별 콘센트별 전력 모니터링 및 원격 제어

**전력 이중화 구성**

```
[데이터센터 전력 이중화]
한전 전력 공급 ──→ ATS(자동전환스위치) ──→ 분전반 → PDU → 서버
발전기 예비전력 ──→                                         

서버의 이중 전원:
PSU1 → PDU-A → 분전반-A → UPS-A → 한전/발전기
PSU2 → PDU-B → 분전반-B → UPS-B → 한전/발전기
(Single Point of Failure 제거)
```

### 서버 모니터링 도구 및 알람 체계

**Prometheus + Grafana 스택**

- **Prometheus**: 메트릭 수집 및 저장 (Pull 방식)
- **Grafana**: 메트릭 시각화 대시보드
- **Alertmanager**: 알람 라우팅 (이메일, Slack, PagerDuty)

```yaml
# Prometheus 알람 규칙 예시
groups:
  - name: server_alerts
    rules:
    - alert: HighCPUUsage
      expr: 100 - (avg by(instance)(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 85
      for: 5m
      labels:
        severity: warning
      annotations:
        summary: "CPU 사용률 {{ $value }}% 초과"

    - alert: DiskSpaceLow
      expr: (node_filesystem_avail_bytes / node_filesystem_size_bytes) * 100 < 10
      for: 1m
      labels:
        severity: critical
      annotations:
        summary: "디스크 여유 공간 10% 미만"
```

**SNMP (Simple Network Management Protocol)**

- 네트워크 장비(라우터, 스위치, 서버)의 상태 정보를 수집하는 표준 프로토콜
- **SNMP Trap**: 장비에서 이벤트 발생 시 관리 서버로 자동 통보
- MIB(Management Information Base): 관리 대상 정보 구조 정의

### Linux 명령어: 서버 상태 진단

```bash
# CPU·메모리 실시간 모니터링
top           # 프로세스별 CPU/메모리
htop          # top의 개선판 (컬러, 마우스 지원)
vmstat 1      # 가상 메모리, CPU, IO 통계 (1초 간격)
mpstat -P ALL 1  # CPU 코어별 사용률

# 디스크 I/O 분석
iostat -x 1   # 디스크별 상세 I/O 통계
iotop         # 프로세스별 디스크 I/O

# 네트워크 분석
ss -tunap     # 소켓 상태 (netstat 대체)
iftop         # 네트워크 인터페이스별 실시간 트래픽
nload         # 네트워크 트래픽 실시간 그래프

# 파일시스템
df -h         # 디스크 사용량
du -sh /var/* | sort -rh  # 디렉터리별 크기 정렬

# 시스템 로그
journalctl -f          # 실시간 시스템 로그
journalctl -u nginx    # 특정 서비스 로그
dmesg | tail -50       # 커널 메시지
```

### 운영체제 종류 및 특징 비교

**서버용 운영체제 비교**

| OS | 라이선스 | 특징 | 주요 사용처 |
|----|---------|------|----------|
| RHEL (Red Hat Enterprise Linux) | 유료 | 기업 지원, 안정성 최고 | 대기업, 금융 |
| CentOS Stream | 무료 | RHEL upstream | 중소기업 서버 |
| Rocky Linux | 무료 | RHEL 호환 커뮤니티 | CentOS 대체 |
| Ubuntu Server | 무료/LTS | 패키지 풍부, AWS 최다 | 스타트업, 클라우드 |
| Debian | 무료 | 매우 안정, 보수적 | 웹 서버, DB 서버 |
| Windows Server | 유료 | Active Directory, .NET | Windows 앱 서버 |
| FreeBSD | 무료 | 네트워킹 강점 | 라우터, 방화벽 |

**LTS(Long Term Support)**: 서버 운영에는 안정적인 보안 패치가 제공되는 LTS 버전 선택 권장 (Ubuntu: 5년, RHEL: 10년).

### RAID 심화: 패리티 계산 원리

**RAID 5 XOR 패리티 계산 예시**

```
3개 디스크 RAID 5:
  D0 데이터: 1010
  D1 데이터: 1100
  패리티 P = D0 XOR D1 = 0110

D0 장애 시 복구:
  D0 = D1 XOR P = 1100 XOR 0110 = 1010 (원본 복구)
```

**RAID 성능 상세 비교**

| RAID | 읽기 성능 | 쓰기 성능 | 내결함성 | 유효 용량 |
|------|---------|---------|---------|---------|
| RAID 0 | N배 향상 | N배 향상 | 없음 | 100% |
| RAID 1 | 향상(읽기) | 같음 | 1개 | 50% |
| RAID 5 | 향상 | 약간 저하 | 1개 | (N-1)/N |
| RAID 6 | 향상 | 더 저하 | 2개 | (N-2)/N |
| RAID 10 | 향상 | 향상 | 각 미러셋 1개 | 50% |

### 재해복구(DR) 시스템 설계

**DR 유형과 RTO/RPO**

| DR 유형 | RTO | RPO | 비용 | 설명 |
|---------|-----|-----|------|------|
| Cold Standby | 수일 | 수 시간~일 | 낮음 | 장비 준비, 수작업 복구 |
| Warm Standby | 수 시간 | 수 분~시간 | 중간 | 스탠바이 시스템 준비 |
| Hot Standby | 수 분 이하 | 수 초~분 | 높음 | 실시간 복제, 빠른 전환 |
| Active-Active | 0 (무중단) | 0 (손실 없음) | 최고 | 양방향 실시간 처리 |

**DR 전략 구성 요소**

- **BCP(Business Continuity Plan)**: 재해 발생 시 비즈니스 연속성 유지 계획
- **DRP(Disaster Recovery Plan)**: 시스템 복구 절차 문서
- **RTO(복구 목표 시간)**: 서비스 재개까지 허용 최대 시간
- **RPO(복구 목표 지점)**: 허용 데이터 손실 범위
- **BIA(Business Impact Analysis)**: 업무 중단 시 비즈니스 영향 분석

### 스플릿 브레인(Split Brain)과 쿼럼

**스플릿 브레인 문제**
- 네트워크 분단으로 두 노드가 서로를 장애로 인식, 둘 다 Active가 되는 문제
- 동일 데이터에 동시 쓰기 → 데이터 손상

**해결책**
- **쿼럼(Quorum)**: 클러스터 노드 과반수가 합의해야 의사결정
- **STONITH(Shoot The Other Node In The Head)**: 장애 의심 노드를 강제 전원 차단/리셋
- **Witness 노드**: 3번째 중재 노드 추가 (2노드 클러스터의 과반수 문제 해결)

### 무중단 배포 전략

**Blue-Green Deployment**
- 현재(Blue) + 새 버전(Green) 환경을 동시에 유지
- 검증 후 로드밸런서 트래픽을 Green으로 전환 (즉시 롤백 가능)

**Canary Deployment**
- 전체의 5~10% 트래픽만 신 버전으로 라우팅
- 오류율 모니터링 후 점진적 확대

**Rolling Update**
- 구 버전 인스턴스를 하나씩 신 버전으로 교체
- K8s Deployment 기본 전략

| 전략 | 위험도 | 롤백 속도 | 인프라 비용 |
|------|--------|---------|-----------|
| Rolling Update | 중간 | 중간 | 1배 |
| Blue-Green | 낮음 | 빠름 | 2배 |
| Canary | 낮음 | 빠름 | 1배 |
| Recreate | 높음 | 없음 | 1배 |

### UPS 유형과 전력 이중화

**UPS 유형 비교**

| 유형 | 전환 시간 | 전압 조정 | 특징 |
|------|---------|---------|------|
| 오프라인(Standby) | 5~25ms | 없음 | 소형 서버, 저비용 |
| 라인 인터랙티브 | 2~4ms | AVR 있음 | 중소기업 서버실 |
| 온라인(Double Conversion) | 0ms | 항상 정제 | 데이터센터, 미션크리티컬 |

**전력 이중화 (서버 이중 전원)**
- PSU1 → PDU-A → UPS-A → 분전반 A
- PSU2 → PDU-B → UPS-B → 분전반 B
- 한쪽 전원 계통 장애 시에도 서버 무중단 운영

### 서버 가상화 기술 심화

**하이퍼바이저 유형**

| 유형 | 설명 | 예시 |
|------|------|------|
| Type 1 (Bare Metal) | 하드웨어 위에 직접 설치 | VMware ESXi, KVM, Hyper-V |
| Type 2 (Hosted) | 기존 OS 위에 설치 | VirtualBox, VMware Workstation |

**KVM(Kernel-based Virtual Machine)**
- Linux 커널 내장 Type 1 하이퍼바이저
- AWS EC2, GCP CE 등 퍼블릭 클라우드 기반 기술
- QEMU와 결합하여 CPU 에뮬레이션

**컨테이너 핵심 Linux 기술**

- **Namespace**: 프로세스 격리 (PID, Network, Mount, UTS, IPC, User)
- **cgroups**: CPU, 메모리, I/O 자원 제한
- **Union FS**: 이미지 레이어 합성 (overlayfs, aufs)

### 보안: Zero Trust 및 RBAC

**Zero Trust 보안 모델**

"신뢰하지 않고, 항상 검증하라 (Never Trust, Always Verify)"
- 내부 네트워크도 공개 네트워크처럼 취급
- 최소 권한 원칙 + 접근마다 재인증·재인가

**접근 제어 모델 비교**

| 모델 | 결정 주체 | 설명 | 예시 |
|------|---------|------|------|
| DAC | 자원 소유자 | 임의 접근 제어 | Unix chmod |
| MAC | 시스템 정책 | 강제 접근 제어 | SELinux |
| RBAC | 역할 정의 | 역할 기반 | DB Role, K8s RBAC |
| ABAC | 속성 조합 | 동적 속성 기반 | 시간/위치 조건 접근 |

### 파일시스템 종류와 저널링

**주요 파일시스템 비교**

| 파일시스템 | OS | 최대 파일 크기 | 특징 |
|----------|-----|------------|------|
| ext4 | Linux | 16TB | Linux 기본, 저널링 |
| XFS | Linux | 8EB | 대용량, 고성능, RHEL 기본 |
| Btrfs | Linux | 16EB | CoW, 스냅샷, 서브볼륨 |
| ZFS | FreeBSD/Linux | 16EB | 무결성 검사, 압축, 스냅샷 |
| NTFS | Windows | 16TB | Windows 기본, ACL |
| FAT32 | 범용 | 4GB | USB, 호환성 최대 |
| exFAT | 범용 | 128PB | FAT32 대체, 대용량 USB |

**저널링(Journaling)**: 파일 시스템 변경 전 저널(로그)에 기록 → 비정상 종료 후 빠른 복구 가능. ext4, XFS, Btrfs 모두 지원.

### 클러스터 파일시스템 (Shared Storage)

클러스터 파일시스템은 여러 서버가 동일한 스토리지 볼륨에 동시 읽기/쓰기할 수 있는 파일시스템이다.

| 파일시스템 | 특징 | 주요 사용처 |
|----------|------|----------|
| GFS2 (Red Hat) | RHEL 기반 클러스터 | Pacemaker 클러스터 |
| OCFS2 (Oracle) | Oracle RAC 지원 | Oracle DB 클러스터 |
| GPFS/Spectrum Scale | IBM 고성능 | HPC, 빅데이터 |
| Lustre | 병렬 파일시스템 | 슈퍼컴퓨터, HPC |
| Ceph | 분산 객체/블록/파일 | 클라우드 스토리지 |

**Ceph 스토리지 플랫폼**
- 오픈소스 분산 스토리지 — 객체(S3 호환), 블록, 파일시스템 동시 제공
- 데이터 자동 3복제, Scale-out 지원
- OpenStack Cinder(블록), Manila(파일), Swift(객체) 백엔드 활용

### 서버 성능 벤치마크 지표

**성능 측정 주요 지표**

| 지표 | 설명 | 단위 | 도구 |
|------|------|------|------|
| IOPS | 초당 입출력 작업 수 | ops/sec | fio, iozone |
| 처리량 (Throughput) | 초당 전송 데이터 양 | MB/s, GB/s | fio |
| 지연(Latency) | 요청~응답 시간 | ms, μs | fio, ping |
| TPS | 초당 트랜잭션 수 | tps | pgbench, sysbench |
| QPS | 초당 쿼리 수 | qps | mysqlslap |

```bash
# fio로 디스크 IOPS 측정
fio --name=randread --ioengine=libaio --iodepth=32 \
    --rw=randread --bs=4k --numjobs=4 \
    --size=4G --runtime=60 --group_reporting

# sysbench로 MySQL 성능 테스트
sysbench /usr/share/sysbench/oltp_read_write.lua \
    --mysql-host=127.0.0.1 --mysql-user=test \
    --tables=10 --table-size=1000000 \
    --threads=16 --time=60 run
```

### 서버 보안 취약점과 패치 관리

**CVE (Common Vulnerabilities and Exposures)**

- 공개 보안 취약점에 고유 번호를 부여하는 국제 표준
- 형식: CVE-연도-일련번호 (예: CVE-2021-44228 = Log4Shell)

**패치 관리 프로세스**

```
1. 취약점 공지 수신 (KISA, NVD, CVE)
2. 영향 받는 시스템 식별
3. 패치 테스트 (개발/스테이징 환경)
4. 패치 배포 계획 수립 (유지보수 윈도우)
5. 운영 환경 패치 적용
6. 검증 및 결과 문서화
```

**RHEL/CentOS 보안 패치 관리**

```bash
# 보안 업데이트만 적용
yum update --security
# 또는
dnf upgrade --security

# 특정 CVE 패치 확인
yum info --security CVE-2021-44228

# 패키지 업데이트 자동화 (dnf-automatic)
dnf install dnf-automatic
# /etc/dnf/automatic.conf: apply_updates = yes
systemctl enable --now dnf-automatic.timer
```

### 가상화 환경의 HA (VMware vSphere HA)

**VMware vSphere HA**

- vSphere 클러스터 내 호스트 장애 시 가상머신을 다른 호스트에서 자동 재시작
- **FT(Fault Tolerance)**: VM 수준 실시간 미러링 → 호스트 장애 시 0 다운타임

| 기능 | HA | FT |
|------|----|----|
| 복구 방법 | 재시작 | 실시간 전환 |
| 다운타임 | 수 분 | 0 |
| vCPU 제한 | 없음 | 8 vCPU 이하 |
| 스토리지 | 공유 스토리지 | vSAN/공유 스토리지 |
| 비용 | 낮음 | 높음 (2배 자원) |

### 네트워크 고가용성: LACP/본딩

**NIC 본딩(Bonding) / 팀(Teaming)**

여러 물리 네트워크 인터페이스를 논리적으로 묶어 대역폭 향상 + 이중화를 제공한다.

| 모드 | 설명 | 특징 |
|------|------|------|
| mode=0 (Round-Robin) | 패킷을 순서대로 분산 | 부하 분산, 이중화 |
| mode=1 (Active-Backup) | 1개 활성, 나머지 대기 | 이중화 전용 |
| mode=2 (XOR) | 송신지 MAC 해시 기반 분산 | 부하 분산 |
| mode=4 (802.3ad/LACP) | IEEE 표준 링크 집계 | 스위치 협업 필요 |
| mode=6 (ALB) | 수신 부하 분산 | 스위치 변경 불필요 |

```bash
# Linux 본딩 설정 (mode=4 LACP)
# /etc/network/interfaces (Debian/Ubuntu)
auto bond0
iface bond0 inet static
    address 192.168.1.100
    netmask 255.255.255.0
    gateway 192.168.1.1
    bond-slaves eth0 eth1
    bond-mode 802.3ad
    bond-miimon 100
    bond-lacp-rate fast
```

**VRRP(Virtual Router Redundancy Protocol) 상세**

```
[VRRP 동작 예시]

Master Router (우선순위 100):
  실제 IP: 192.168.1.1
  가상 IP: 192.168.1.254 (VIP) ← 서비스 IP
  VRRP 광고 1초 주기

Backup Router (우선순위 90):
  실제 IP: 192.168.1.2
  Master 광고 수신 대기 (3초 이상 없으면 Failover)

장애 발생:
  Master 다운 → Backup이 광고 없음 감지
  → Backup이 Master로 승격 (우선순위 높은 것이 Master)
  → 가상 IP(192.168.1.254) 인계
  → 클라이언트 연결 끊김 없이 계속 서비스
```

### 서버 인벤토리 및 CMDB

**CMDB(Configuration Management Database)**

- IT 인프라의 모든 구성 항목(CI: Configuration Item)을 체계적으로 관리하는 데이터베이스
- ITIL(IT Infrastructure Library) 프레임워크의 핵심 요소
- 내용: 서버(모델, CPU, 메모리, OS), 네트워크(스위치, 라우터, 포트), 소프트웨어(버전, 라이선스)

**자동화 도구**

| 도구 | 기능 | 특징 |
|------|------|------|
| Ansible | 에이전트리스 설정 관리 | YAML Playbook, SSH |
| Puppet | 에이전트 기반 설정 관리 | 선언적 DSL |
| Chef | 에이전트 기반 설정 관리 | Ruby DSL |
| SaltStack | 에이전트 기반, 빠른 실행 | ZeroMQ 통신 |
| Terraform | 인프라 코드화(IaC) | 멀티클라우드 지원 |

### SELinux 정책 유형

**SELinux 정책 유형**

| 정책 | 설명 | 배포판 |
|------|------|--------|
| Targeted | 특정 서비스(httpd, named 등)만 제어 | RHEL 기본 |
| MLS | 다중 수준 보안 (군사·정부용) | NSA 전용 |
| Strict | 모든 프로세스 제어 (매우 엄격) | 특수 환경 |

**SELinux 파일 타입 레이블 예시**

| 레이블 | 설명 |
|--------|------|
| `httpd_sys_content_t` | Apache 웹 서버가 읽을 수 있는 파일 |
| `httpd_exec_t` | Apache 실행 파일 |
| `var_log_t` | 로그 파일 기본 타입 |
| `sshd_exec_t` | SSH 데몬 실행 파일 |
| `ssh_home_t` | SSH 홈 디렉터리 키 파일 |
| `shadow_t` | /etc/shadow 비밀번호 파일 |

**AppArmor 프로필 예시**

```
# /etc/apparmor.d/usr.sbin.nginx
/usr/sbin/nginx {
  # 필요한 네트워크 접근 허용
  network inet tcp,
  network inet6 tcp,

  # 실행 파일
  /usr/sbin/nginx mr,

  # 설정 파일 읽기
  /etc/nginx/** r,

  # 웹 콘텐츠 읽기
  /var/www/html/** r,

  # 로그 파일 쓰기
  /var/log/nginx/*.log w,

  # PID 파일
  /run/nginx.pid rw,

  # 거부: 그 외 모든 접근
  deny /etc/shadow r,
  deny /etc/passwd r,
}
```

### 서버 하드웨어 구성 요소

**서버 주요 구성 요소**

| 구성 요소 | 설명 | 서버 특화 기능 |
|---------|------|------------|
| CPU | Intel Xeon, AMD EPYC | ECC 메모리 지원, 코어 수 많음 |
| RAM | DDR5 ECC Registered | ECC: 오류 자동 수정 |
| 스토리지 | NVMe SSD, SAS HDD | Hot-swap (교체 중단 없음) |
| 네트워크 | 10GbE, 25GbE, 100GbE | 이중화, 본딩 지원 |
| 전원 | 이중 PSU (750W~2400W) | Hot-swap, 80 PLUS 인증 |
| 원격 관리 | iDRAC(Dell), iLO(HPE), IPMI | 원격 전원제어, KVM over IP |

**ECC(Error Correcting Code) 메모리**
- 메모리 비트 오류를 자동 감지·수정
- 단일 비트 오류: 자동 수정
- 이중 비트 오류: 감지만 가능 (시스템 중단)
- 서버, 워크스테이션에서 필수적으로 사용

**원격 관리 인터페이스**
- **IPMI(Intelligent Platform Management Interface)**: 서버 하드웨어 원격 관리 표준
- **iDRAC(Dell)**, **iLO(HPE)**: 제조사별 원격 관리 솔루션
- 기능: 원격 전원 제어, 콘솔 접근(KVM over IP), 하드웨어 이벤트 로그, PXE 부팅

### NAS 고급 기능 및 운영

**NAS 주요 기능**

| 기능 | 설명 | 활용 |
|------|------|------|
| RAID | 내결함성 스토리지 구성 | 데이터 보호 |
| 스냅샷 | 특정 시점 데이터 복사본 | 빠른 복구, 실수 방지 |
| 복제 | 원격 NAS로 데이터 동기화 | DR, 백업 |
| 암호화 | 볼륨 수준 암호화 | 보안 준수 |
| 파일 공유 | NFS(Unix), SMB(Windows), FTP | 다중 OS 접근 |
| 할당량(Quota) | 사용자·그룹별 용량 제한 | 용량 관리 |
| 중복 제거(Dedup) | 중복 데이터 블록 압축 | 공간 효율 |

**주요 NAS 제조사**

| 제조사 | 제품 라인 | 특징 |
|--------|---------|------|
| Synology | DiskStation | 개인/SMB, 풍부한 앱 |
| QNAP | TurboNAS | 고성능, 확장성 |
| NetApp | ONTAP | 엔터프라이즈, 씬 프로비저닝 |
| Dell EMC | Isilon/PowerScale | 스케일아웃 NAS |
| IBM | Spectrum Scale | HPC, 빅데이터 |

### 스토리지 고급 기능

**씬 프로비저닝(Thin Provisioning)**

- 실제로 사용하는 공간만 물리 디스크에서 할당 (가상 용량 > 물리 용량 가능)
- 1TB 볼륨 선언 시 실제 데이터가 100GB이면 100GB만 사용
- 장점: 물리 스토리지 효율 극대화
- 주의: 실제 사용량이 물리 용량 초과 시 오류 (Over-provisioning 관리 필요)

**씩 프로비저닝(Thick Provisioning)**

- 볼륨 생성 시 선언 용량을 즉시 물리 디스크에서 예약
- Eager Zeroed: 생성 시 전체 공간을 0으로 초기화 (고성능, 느린 생성)
- Lazy Zeroed: 필요 시 0으로 초기화 (빠른 생성)

**스토리지 계층화(Tiering)**

| 계층 | 스토리지 타입 | 성능 | 비용 | 용도 |
|------|-----------|------|------|------|
| 계층 0 | NVMe SSD | 최고 | 최고 | 핫 데이터, 캐시 |
| 계층 1 | SAS SSD / 빠른 SAS HDD | 높음 | 높음 | 활성 DB, 빈번 접근 |
| 계층 2 | SATA HDD | 중간 | 중간 | 일반 파일, 백업 |
| 계층 3 | 테이프 / 클라우드 아카이브 | 낮음 | 최저 | 장기 보관 |

자동 계층화(Auto-Tiering): 접근 패턴 분석 → 핫 데이터를 자동으로 빠른 계층으로 이동.

### Keepalived와 VRRP 실무 구성

```bash
# Keepalived 설정 (/etc/keepalived/keepalived.conf)
# Master 노드 설정

vrrp_script chk_nginx {
    script "/usr/bin/pgrep nginx"
    interval 2    # 2초마다 점검
    weight -20    # 스크립트 실패 시 우선순위 20 감소
}

vrrp_instance VI_1 {
    state MASTER
    interface eth0
    virtual_router_id 51
    priority 100          # Master의 우선순위 (높을수록 우선)
    advert_int 1         # VRRP 광고 주기 (초)

    authentication {
        auth_type PASS
        auth_pass secret123
    }

    virtual_ipaddress {
        192.168.1.100/24  # 가상 IP (VIP)
    }

    track_script {
        chk_nginx         # nginx 다운 시 우선순위 20 감소
    }
}
```

### Pacemaker/Corosync HA 클러스터 운영

**Pacemaker 리소스 관리**

```bash
# 클러스터 상태 확인
pcs status
crm_mon -1

# 리소스 이동 (수동 Failover)
pcs resource move WebService node2

# Standby 모드 (유지보수)
pcs node standby node1
pcs node unstandby node1

# 클러스터 설정 확인
pcs config show

# 리소스 강제 재시작
pcs resource restart WebService

# 클러스터 이벤트 로그
journalctl -u corosync -u pacemaker --since "1 hour ago"
```

**STONITH 장치 설정 (iLO 예시)**

```bash
# HPE iLO STONITH 장치 등록
pcs stonith create ilo-node1 fence_ilo \
    ipaddr=192.168.10.11 \
    login=admin password=admin_pass \
    op monitor interval=60s

# STONITH 테스트
pcs stonith fence node2 --verbose
```

### 데이터센터 운영 지표 및 SLA

**SLA(Service Level Agreement) 가용성 지표**

| 가용성 | 표기 | 연간 다운타임 | 월간 다운타임 |
|-------|------|------------|------------|
| 99% | 2 Nines | 87.6시간 | 7.31시간 |
| 99.9% | 3 Nines | 8.76시간 | 43.8분 |
| 99.95% | - | 4.38시간 | 21.9분 |
| 99.99% | 4 Nines | 52.6분 | 4.38분 |
| 99.999% | 5 Nines | 5.26분 | 26.3초 |

**MTBF와 MTTR**

- **MTBF(Mean Time Between Failures)**: 평균 고장 간격 — 신뢰성 지표
- **MTTR(Mean Time To Repair)**: 평균 복구 시간 — 유지보수성 지표
- **가용성 = MTBF / (MTBF + MTTR)**

```
예시:
  MTBF = 1000시간 (월 2번 정도 고장)
  MTTR = 1시간 (평균 복구 시간)
  가용성 = 1000 / (1000 + 1) = 99.9% (3 Nines)
```

**SRE(Site Reliability Engineering)**

- Google이 개발한 소프트웨어 엔지니어링 관점의 인프라 운영 방법론
- **Error Budget**: 허용 오류 예산 (예: SLA 99.9% → 0.1% = 연간 8.76시간이 Error Budget)
- Error Budget 소진 시 신기능 개발 중단, 안정성 개선 집중

### 핵심 정리: 서버장비 운영 암기 포인트

**반드시 암기할 내용**

```
[Secure-OS 대표 제품]
SELinux      → Linux MAC, NSA 개발, RHEL/Fedora 기본
AppArmor     → Ubuntu/Debian 기본, 프로필 기반
Tomoyo Linux → 경로 기반 MAC, 일본 NTT Data
TrustedBSD   → BSD 계열 MAC 프레임워크

[스토리지 3종 비교]
DAS: 직접 연결, SATA/SAS, 공유 불가, 성능 최고
NAS: 네트워크 파일 공유, NFS/SMB, 파일 수준
SAN: 전용 스토리지 네트워크, FC/iSCSI, 블록 수준

[RAID 최소 디스크 수 & 내결함성]
RAID 0: 2개, 내결함성 없음
RAID 1: 2개, 1개 장애 허용
RAID 5: 3개, 1개 장애 허용
RAID 6: 4개, 2개 장애 허용
RAID 10: 4개, 각 미러 셋 1개 장애 허용

[HA 구성]
Active-Active: 모두 서비스, 부하 분산
Active-Passive: 1개 서비스, 나머지 대기
Heartbeat: 생존 신호 메커니즘
VRRP: 가상 라우터 이중화 (RFC 5798)
Pacemaker: Linux HA 클러스터 리소스 관리자

[RTO vs RPO]
RTO = 서비스 복구까지 허용 시간 (다운타임)
RPO = 허용 데이터 손실 범위 (마지막 복구 지점)
```
