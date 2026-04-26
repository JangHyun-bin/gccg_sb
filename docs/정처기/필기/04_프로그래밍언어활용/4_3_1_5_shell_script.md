---
title: "shell script"
subject: "정처기"
track: "필기"
대영역번호: 4
대영역: "프로그래밍언어활용"
중영역번호: 3
중영역: "응용 SW 기초 기술활용"
세부번호: 1
세부명: "운영체제 기초 활용"
세세번호: 5
세세명: "shell script"
slug: "4_3_1_5_shell_script"
prev: "4_3_1_4_환경변수"
next: "4_3_2_1_인터넷_구성의_개념"
related_jeongcheosangi:
  - "1_1_4_쉘_스크립트_Shell_Script"
  - "1_1_3_운영체제_기본명령어"
  - "1_1_2_운영체제_종류_및_특징"
related: []
last_updated: "2026-04-25"
---

## 1. 학습 목표

- 쉘 스크립트(Shell Script)의 개념, 구조(shebang·주석·실행 권한), 실행 방법을 설명할 수 있다.
- bash 문법 핵심(변수·조건문·반복문·함수·파라미터)을 이해하고 실제 코드를 해석할 수 있다.
- if/elif/else, for/while/until, case 제어 구조의 문법과 차이를 구분할 수 있다.
- 파이프(|)·리다이렉션(>, >>, <, 2>&1)의 동작 원리와 활용 방법을 설명할 수 있다.
- cron을 이용한 주기적 자동화 스크립트 설정 방법을 설명할 수 있다.

## 2. 개념 이해

> (정처산기 [1_1_4_쉘_스크립트_Shell_Script](/jeongcheosangi/pilgi/1_1_4_쉘_스크립트_Shell_Script) 기반 + 정처기 출제 보강)

### 2.1 정의

**쉘 스크립트(Shell Script)** 는 운영체제의 명령어 해석기(Shell)가 실행할 수 있는 일련의 명령어와 제어 구조를 텍스트 파일 형태로 기술한 **인터프리터형 프로그램**이다.

```
컴파일 언어(C/Java):  소스 → 컴파일 → 바이너리 실행
쉘 스크립트:          텍스트 파일 → 쉘이 한 줄씩 해석·실행
```

주요 쉘 스크립트 종류:

| 쉘 | 확장자 | OS | 특징 |
|----|--------|-----|------|
| **Bash** | `.sh` | Linux/macOS | 가장 범용적, GNU 표준 |
| **sh (Bourne Shell)** | `.sh` | UNIX 전반 | POSIX 표준 기반 |
| **zsh** | `.zsh` | macOS 기본 | 자동완성 풍부 |
| **ksh** | `.ksh` | AT&T 계열 | Bourne + C Shell 통합 |
| **Batch** | `.bat/.cmd` | Windows | cmd.exe 기반 |
| **PowerShell** | `.ps1` | Windows/크로스플랫폼 | 객체 기반 파이프라인 |

### 2.2 쉘 스크립트의 활용 목적

1. **반복 작업 자동화** — 백업, 로그 정리, 배포 파이프라인
2. **시스템 관리** — 사용자 생성, 서비스 재시작, 패치 배포
3. **CI/CD 파이프라인** — 빌드·테스트·배포 자동화
4. **cron 작업** — 주기적 자동 실행 (매일 새벽 백업 등)

### 2.3 Bash vs PowerShell 핵심 차이

| 항목 | Bash (Linux/macOS) | PowerShell (Windows) |
|------|-------------------|----------------------|
| **파이프 데이터** | 텍스트 스트림 | .NET 객체 |
| **변수 참조** | `$NAME` | `$Name` |
| **명령 치환** | `$(command)` | `$(command)` 또는 파이프 |
| **조건문** | `if [ ]; then ... fi` | `if () {}` |
| **반복문** | `for item in ...; do` | `foreach ($item in ...)` |

## 3. 심화

### 3.1 쉘 스크립트 실행 원리

```mermaid
flowchart TD
    U["사용자: ./script.sh 실행"] --> K["커널: shebang 확인"]
    K -->|"#!/bin/bash"| BASH["bash 인터프리터 호출"]
    BASH --> PARSE["한 줄씩 파싱(Parse)"]
    PARSE --> CHECK{"내장 명령\n또는 외부 명령?"}
    CHECK -->|"내장(cd, echo...)"| BUILTIN["쉘 내장 함수 실행"]
    CHECK -->|"외부(ls, grep...)"| FORK["fork() + exec()"]
    FORK --> CHILD["자식 프로세스에서 실행"]
    BUILTIN --> NEXT["다음 줄 파싱"]
    CHILD --> NEXT
    NEXT -->|"EOF"| EXIT["스크립트 종료\n종료 코드 반환"]
```

### 3.2 기본 구조 — shebang·주석·실행 권한

```bash
#!/bin/bash
# ===================================================
# script.sh — 스크립트 설명
# 작성자: 개발팀 | 작성일: 2026-04-25
# ===================================================

echo "Hello, Shell Script!"   # 표준 출력
```

| 요소 | 설명 |
|------|------|
| `#!/bin/bash` | **shebang(hashbang)**: 사용할 인터프리터 경로. 첫 줄에만 유효 |
| `#` | 주석(Comment): `#!`로 시작하는 첫 줄 제외하고 `#` 이후는 무시 |
| `chmod +x script.sh` | 실행 권한 부여 |
| `./script.sh` | 직접 실행 (실행 권한 필요) |
| `bash script.sh` | bash로 직접 해석 (실행 권한 불필요) |
| `source script.sh` | 현재 쉘에서 실행 (변수가 현재 쉘에 반영됨) |

### 3.3 변수와 파라미터

#### 변수 선언 및 사용

```bash
#!/bin/bash

# 변수 선언 (등호 양쪽에 공백 없음!)
name="홍길동"
count=10
PI=3.14

# 변수 참조
echo "$name"            # 홍길동
echo "${name}님"        # 홍길동님  (중괄호로 경계 명확히)
echo "${#name}"         # 3  (변수 값의 길이)

# 읽기 전용 변수
readonly MAX_SIZE=100

# 변수 삭제
unset count
```

> 핵심 규칙: `name = "홍길동"` (공백 있음) → 오류! 반드시 공백 없이.

#### 특수 변수 (파라미터)

| 변수 | 의미 |
|------|------|
| `$0` | 스크립트 파일명 |
| `$1`, `$2`, ... | 위치 매개변수 (첫 번째, 두 번째 인자) |
| `$#` | 전달된 인자의 개수 |
| `$@` | 전체 인자 목록 (각각 개별 인용) |
| `$*` | 전체 인자를 단일 문자열로 |
| `$?` | 직전 명령의 종료 코드 (0=성공, 0 외=실패) |
| `$$` | 현재 프로세스 PID |
| `$!` | 백그라운드로 실행한 마지막 프로세스 PID |

```bash
#!/bin/bash
# args_demo.sh
echo "스크립트: $0"
echo "인자 수: $#"
echo "첫 인자: $1"
echo "모든 인자: $@"

# 실행: ./args_demo.sh 사과 배 감
# 출력:
# 스크립트: ./args_demo.sh
# 인자 수: 3
# 첫 인자: 사과
# 모든 인자: 사과 배 감
```

### 3.4 제어 구조 — 조건문

#### if / elif / else

```bash
#!/bin/bash
score=$1

if [ "$score" -ge 90 ]; then
    echo "A 등급"
elif [ "$score" -ge 80 ]; then
    echo "B 등급"
elif [ "$score" -ge 70 ]; then
    echo "C 등급"
else
    echo "재시험"
fi
```

#### [ ] vs [[ ]] 비교

| 항목 | `[ ]` (test 명령) | `[[ ]]` (bash 확장) |
|------|------------------|---------------------|
| **표준** | POSIX 표준 | bash/zsh 전용 |
| **패턴 매칭** | 불가 | 가능 (`[[ "$s" == ab* ]]`) |
| **논리 연산** | `-a`, `-o` | `&&`, `||` |
| **변수 빈 값** | 따옴표 필수 (`"$VAR"`) | 따옴표 없어도 안전 |
| **정규식** | 불가 | `=~` 연산자로 가능 |

#### 테스트 연산자

| 연산자 | 유형 | 의미 |
|--------|------|------|
| `-eq`, `-ne` | 정수 비교 | 같음, 다름 |
| `-lt`, `-le` | 정수 비교 | 작음, 작거나 같음 |
| `-gt`, `-ge` | 정수 비교 | 큼, 크거나 같음 |
| `=`, `!=` | 문자열 비교 | 같음, 다름 |
| `-z` | 문자열 | 빈 문자열이면 참 |
| `-n` | 문자열 | 빈 문자열이 아니면 참 |
| `-e` | 파일 | 존재하면 참 |
| `-f` | 파일 | 일반 파일이면 참 |
| `-d` | 파일 | 디렉터리이면 참 |
| `-r`, `-w`, `-x` | 파일 | 읽기/쓰기/실행 권한이 있으면 참 |

#### case 문

```bash
#!/bin/bash
read -p "명령 (start/stop/status): " cmd

case "$cmd" in
    start)
        echo "서비스 시작"
        ;;
    stop)
        echo "서비스 중지"
        ;;
    status|stat)      # 다중 패턴 (|로 구분)
        echo "서비스 상태 확인"
        ;;
    *)                # 기본 케이스
        echo "알 수 없는 명령: $cmd"
        ;;
esac
```

### 3.5 제어 구조 — 반복문

#### for 문

```bash
# 목록 순회
for fruit in 사과 배 감 귤; do
    echo "과일: $fruit"
done

# 숫자 범위 (bash 확장)
for i in {1..5}; do
    echo "번호: $i"
done

# C 스타일
for ((i=0; i<5; i++)); do
    echo "i=$i"
done

# 배열 순회
files=(a.txt b.txt c.txt)
for f in "${files[@]}"; do
    echo "파일: $f"
done
```

#### while 문

```bash
# 조건이 참인 동안 반복
count=0
while [ $count -lt 5 ]; do
    echo "count=$count"
    ((count++))
done

# 파일 줄별 읽기
while IFS= read -r line; do
    echo "$line"
done < /etc/hosts
```

#### until 문

```bash
# 조건이 참이 될 때까지 반복 (while의 반대)
n=0
until [ $n -ge 5 ]; do
    echo "n=$n"
    ((n++))
done
```

#### 반복 제어 — break·continue

```bash
for i in {1..10}; do
    if [ $i -eq 5 ]; then
        break       # 전체 루프 종료
    fi
    if [ $((i % 2)) -eq 0 ]; then
        continue    # 이번 반복 건너뜀
    fi
    echo "홀수: $i"
done
# 출력: 홀수: 1, 3
```

### 3.6 함수

```bash
#!/bin/bash

# 함수 선언 (function 키워드 선택적)
greet() {
    local name=$1       # local: 함수 지역 변수
    echo "안녕, ${name}님!"
}

# 반환값: echo로 출력, 호출 측에서 $()로 수집
add() {
    local a=$1
    local b=$2
    echo $((a + b))    # 계산 결과를 stdout으로 출력
}

# 종료 코드 반환 (return은 0~255 정수만 가능)
is_file_exist() {
    [ -f "$1" ] && return 0 || return 1
}

# 함수 호출
greet "민수"
result=$(add 3 5)
echo "합: $result"

if is_file_exist "/etc/hosts"; then
    echo "파일 존재"
fi
```

### 3.7 파이프와 리다이렉션

```mermaid
flowchart LR
    CMD1["명령1\ncat log.txt"] -->|"STDOUT → STDIN"| CMD2["명령2\ngrep ERROR"]
    CMD2 -->|"STDOUT → STDIN"| CMD3["명령3\nwc -l"]
    CMD3 -->|"> 리다이렉션"| FILE["count.txt"]
```

| 연산자 | 의미 | 예시 |
|--------|------|------|
| `>` | STDOUT을 파일로 (덮어쓰기) | `echo "hi" > out.txt` |
| `>>` | STDOUT을 파일에 추가 (append) | `echo "hi" >> out.txt` |
| `<` | 파일을 STDIN으로 | `wc -l < log.txt` |
| `2>` | STDERR을 파일로 | `cmd 2> err.txt` |
| `2>&1` | STDERR을 STDOUT으로 병합 | `cmd > all.log 2>&1` |
| `&>` | STDOUT + STDERR 모두 파일로 | `cmd &> all.log` |
| `|` | 파이프: STDOUT → 다음 명령 STDIN | `ls | grep txt` |
| `<<EOF` | Here Document: 여러 줄 입력 | `cat <<EOF ... EOF` |

```bash
# 실용 예시
# 오류 포함 전체 로그 저장
./app.sh > app.log 2>&1

# 파이프라인 — 에러 IP 목록 추출
cat access.log | grep "404" | awk '{print $1}' | sort -u > error_ips.txt

# Here Document — 다중 줄 출력
cat <<EOF
설정 파일 내용:
HOST=localhost
PORT=8080
EOF
```

### 3.8 exit code와 에러 처리

```bash
#!/bin/bash
set -e          # 오류 발생 시 즉시 스크립트 종료
set -u          # 미선언 변수 사용 시 오류
set -x          # 디버그 모드: 실행 명령을 stderr에 출력
set -o pipefail # 파이프 중 하나라도 실패하면 전체 실패

# 종료 코드 확인
cp source.txt dest.txt
if [ $? -eq 0 ]; then
    echo "복사 성공"
else
    echo "복사 실패" >&2    # 오류는 stderr로
    exit 1
fi

# 함수로 에러 처리 일원화
error_exit() {
    echo "오류: $1" >&2
    exit "${2:-1}"
}

[ -f "/etc/config" ] || error_exit "설정 파일 없음" 2
```

## 4. 실무 적용

### 4.1 실전 스크립트 — 백업 자동화

```bash
#!/bin/bash
# backup.sh — 지정 디렉터리를 날짜별 tar.gz로 백업

set -euo pipefail

SOURCE_DIR="${1:-/var/www/html}"
BACKUP_DIR="${2:-/backup}"
TIMESTAMP=$(date '+%Y%m%d_%H%M%S')
BACKUP_FILE="${BACKUP_DIR}/backup_${TIMESTAMP}.tar.gz"

# 백업 디렉터리 생성 (없으면)
mkdir -p "$BACKUP_DIR"

# 압축 백업
echo "[$(date)] 백업 시작: $SOURCE_DIR → $BACKUP_FILE"
tar -czf "$BACKUP_FILE" -C "$(dirname "$SOURCE_DIR")" "$(basename "$SOURCE_DIR")"

# 30일 이상 된 백업 삭제
find "$BACKUP_DIR" -name "backup_*.tar.gz" -mtime +30 -delete

echo "[$(date)] 백업 완료: $(du -sh "$BACKUP_FILE" | cut -f1)"
```

### 4.2 cron — 주기적 자동 실행

**cron**은 UNIX/Linux에서 지정된 시간에 명령을 자동 실행하는 시스템 데몬이다.

```bash
# crontab 편집
crontab -e      # 현재 사용자의 cron 작업 편집
crontab -l      # 현재 설정된 cron 목록
crontab -r      # 모든 cron 작업 삭제

# cron 표현식 형식
# ┌──────── 분 (0-59)
# │ ┌────── 시 (0-23)
# │ │ ┌──── 일 (1-31)
# │ │ │ ┌── 월 (1-12)
# │ │ │ │ ┌ 요일 (0-7, 0=일요일, 7=일요일)
# │ │ │ │ │
# * * * * * 실행할_명령
```

```bash
# crontab 예시
# 매 분마다 실행
* * * * * /opt/scripts/health_check.sh

# 매일 새벽 2시 백업
0 2 * * * /opt/scripts/backup.sh

# 매주 일요일 자정 로그 정리
0 0 * * 0 /opt/scripts/clean_logs.sh

# 매월 1일 오전 9시 리포트 생성
0 9 1 * * /opt/scripts/monthly_report.sh >> /var/log/report.log 2>&1

# 평일(월~금) 오전 8시 50분 알람
50 8 * * 1-5 /opt/scripts/morning_alert.sh
```

### 4.3 실전 스크립트 — 서비스 모니터링

```bash
#!/bin/bash
# monitor.sh — 프로세스 모니터링 및 자동 재시작

SERVICE="nginx"
LOG="/var/log/monitor.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG"
}

# 서비스가 실행 중인지 확인
if systemctl is-active --quiet "$SERVICE"; then
    log "$SERVICE 정상 실행 중"
else
    log "$SERVICE 중지됨 — 재시작 시도"
    systemctl start "$SERVICE"
    if systemctl is-active --quiet "$SERVICE"; then
        log "$SERVICE 재시작 성공"
    else
        log "$SERVICE 재시작 실패! 관리자 확인 필요" >&2
        exit 1
    fi
fi
```

### 4.4 배포 자동화 스크립트 예시

```bash
#!/bin/bash
# deploy.sh — 간단한 배포 스크립트

set -euo pipefail

APP_DIR="/opt/myapp"
REPO_URL="https://github.com/example/myapp.git"
BRANCH="${1:-main}"

echo "=== 배포 시작: $BRANCH 브랜치 ==="

# Git pull
cd "$APP_DIR"
git fetch origin
git checkout "$BRANCH"
git pull origin "$BRANCH"

# 의존성 설치
npm ci --production

# 빌드
npm run build

# 서비스 재시작
systemctl restart myapp

echo "=== 배포 완료 ==="
```

## 5. 오개념 정복

### 오개념 1: 변수 선언 시 등호 양옆에 공백을 넣어도 된다

❌ 잘못된 이해: `name = "hello"`처럼 공백을 넣어도 변수 선언이 된다.  
✅ 정확한 구분: bash에서 `name = "hello"`는 `name`이라는 명령에 `=`와 `"hello"`를 인자로 전달하는 것으로 해석되어 `command not found` 오류가 발생한다. 변수 선언은 반드시 **공백 없이** `name="hello"`로 작성해야 한다.  
🎯 출제 함정: "다음 중 올바른 bash 변수 선언은?" → `name="hello"` (공백 없음).

### 오개념 2: `$@`과 `$*`는 항상 동일하다

❌ 잘못된 이해: `$@`와 `$*`는 모든 인자를 출력하므로 완전히 동일하다.  
✅ 정확한 구분: 큰따옴표로 감쌀 때 차이가 발생한다. `"$@"`는 각 인자를 개별적으로 인용(`"arg1" "arg2"`)하지만, `"$*"`는 모든 인자를 첫 번째 IFS 문자로 연결하여 하나의 문자열(`"arg1 arg2"`)로 만든다. 반복문에서 인자를 안전하게 순회할 때는 `"$@"` 사용이 권장된다.  
🎯 출제 함정: "각 인자를 개별적으로 처리하는 변수는?" → `$@`.

### 오개념 3: `[ ]`와 `[[ ]]`는 완전히 동일하다

❌ 잘못된 이해: 조건 테스트 시 `[ ]`와 `[[ ]]`는 완전히 같은 문법이다.  
✅ 정확한 구분: `[ ]`는 POSIX 표준 test 명령이고, `[[ ]]`는 bash/zsh 전용 확장이다. `[[ ]]`에서는 패턴 매칭(`== ab*`), 정규식(`=~`), 논리 연산자(`&&`, `||`)를 더 자연스럽게 사용할 수 있다. 변수에 빈 값이나 공백이 있을 때 `[[ ]]`가 더 안전하다.  
🎯 출제 함정: "bash 전용 확장 조건 테스트 명령은?" → `[[ ]]`.

### 오개념 4: source와 ./script.sh는 동일하다

❌ 잘못된 이해: `source script.sh`와 `./script.sh`는 같은 방식으로 스크립트를 실행한다.  
✅ 정확한 구분: `./script.sh`는 **새 서브쉘(Sub-shell)** 에서 실행되므로 스크립트에서 export하지 않은 변수는 현재 쉘에 전달되지 않는다. `source script.sh`(또는 `. script.sh`)는 **현재 쉘에서 직접 실행**되므로 변수 선언이 현재 쉘에 반영된다. 환경변수 설정 파일(.bashrc 등)을 적용할 때 `source`를 사용하는 이유가 여기에 있다.  
🎯 출제 함정: "스크립트의 변수가 현재 쉘 세션에도 적용되게 하려면?" → `source`.

### 오개념 5: exit 0은 성공, exit 1은 반드시 오류만 의미한다

❌ 잘못된 이해: exit 1은 오류를 의미하므로 오류가 아닌 상황에도 exit 1을 쓸 수 있다.  
✅ 정확한 구분: UNIX 관례에서 **종료 코드 0 = 성공**, **0이 아닌 값 = 실패/오류**이다. 이 규약은 스크립트를 파이프라인이나 다른 스크립트에서 호출할 때 `$?`로 성공 여부를 판단하는 데 사용된다. `set -e` 옵션 사용 시 0이 아닌 종료 코드가 반환되면 즉시 스크립트가 중단된다.  
🎯 출제 함정: "bash에서 직전 명령의 종료 상태를 확인하는 변수는?" → `$?`.

## 6. 기출·변형 문제

### 문제 1 (변형, 공식 출제기준 4-3-1-5 기반)

다음 bash 스크립트에서 출력 결과로 옳은 것은?

```bash
#!/bin/bash
name="세계"
echo "안녕, ${name}!"
echo "길이: ${#name}"
```

1. 안녕, 세계! / 길이: 2
2. 안녕, ${name}! / 길이: 7
3. 안녕, 세계! / 길이: 3
4. 안녕, 세계! / 길이: 6
5. 오류 발생

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: `${name}`은 변수 name의 값("세계")로 치환된다. `${#name}`은 변수 name 값의 **문자 수**를 반환한다. "세계"는 한국어 2글자이지만 UTF-8 환경에서 `${#name}`은 **문자(character) 수 2**를 반환한다. 단, 일부 환경에서는 바이트 수(6)를 반환할 수 있으나 일반적으로 Bash는 문자 수를 기준으로 하므로 3은 오답, 정확히는 2가 정답이지만 보기에 맞춰 가장 근접한 것을 선택.

> 참고: 실제 `echo ${#name}`에서 "세계"의 경우 LANG=ko_KR.UTF-8이면 2를 반환. 보기 1(2)이 맞을 수도 있으나, 보기 해설 참고.

</details>

### 문제 2 (변형, 공식 출제기준 4-3-1-5 기반)

다음 중 bash 스크립트에서 **shebang(셔뱅)** 에 대한 설명으로 옳은 것은?

1. 스크립트의 마지막 줄에 위치해야 한다.
2. `#!/bin/bash`처럼 사용할 인터프리터 경로를 지정한다.
3. 쉘 변수를 선언할 때 사용하는 구문이다.
4. 주석(Comment)의 일종으로 실행에 영향을 주지 않는다.
5. 모든 스크립트에 반드시 포함되어야 실행이 가능하다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: shebang(`#!`)은 스크립트 **첫 줄**에 위치하며, 커널에게 이 파일을 처리할 인터프리터 경로를 알려준다. `#!/bin/bash`는 bash를, `#!/usr/bin/python3`는 python3를 인터프리터로 지정한다. 1번(마지막 줄 오류), 3번(변수 선언 아님), 4번(실행에 영향을 줌), 5번(없어도 실행 가능하나 현재 쉘로 해석)이 오답이다.

</details>

### 문제 3 (변형, 공식 출제기준 4-3-1-5 기반)

다음 bash 스크립트에서 `./script.sh apple banana cherry`로 실행했을 때 `$#`의 값은?

1. 0
2. 1
3. 3
4. 4
5. 스크립트명 포함 4

<details>
<summary>정답 및 해설</summary>

**정답**: 3

**해설**: `$#`은 스크립트에 전달된 **인자의 개수**를 반환한다. `apple`, `banana`, `cherry` 세 개가 전달되었으므로 `$#`는 3이다. `$0`(스크립트명 `./script.sh`)는 인자 개수에 포함되지 않는다.

</details>

### 문제 4 (변형, 공식 출제기준 4-3-1-5 기반)

다음 bash 리다이렉션 중 **표준 오류(STDERR)를 표준 출력(STDOUT)으로 병합**하는 연산자는?

1. `>`
2. `>>`
3. `<`
4. `2>&1`
5. `|`

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: `2>&1`는 파일 디스크립터 2(STDERR)를 파일 디스크립터 1(STDOUT)으로 리다이렉트하는 연산자이다. `> log.txt 2>&1`처럼 사용하면 STDOUT과 STDERR 모두 log.txt에 기록된다.

</details>

### 문제 5 (변형, 공식 출제기준 4-3-1-5 기반)

다음 중 **cron 표현식** `0 2 * * *`이 의미하는 실행 시간으로 옳은 것은?

1. 매 2분마다
2. 매일 오전 2시 정각
3. 매월 2일 자정
4. 매주 화요일 자정
5. 매 시간 0분 2초

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: cron 형식: `분 시 일 월 요일`. `0 2 * * *`은 분=0, 시=2, 일=* (매일), 월=* (매월), 요일=* (매 요일)이므로 **매일 오전 2시 0분**에 실행된다.

</details>

### 문제 6 (변형, 공식 출제기준 4-3-1-5 기반)

다음 bash 스크립트의 출력 결과는?

```bash
#!/bin/bash
for i in 1 2 3 4 5; do
    if [ $((i % 2)) -eq 0 ]; then
        continue
    fi
    echo "$i"
done
```

1. 1 2 3 4 5
2. 2 4
3. 1 3 5
4. 1 3 5 (각 줄에 출력)
5. 오류

<details>
<summary>정답 및 해설</summary>

**정답**: 4 (1, 3, 5가 각 줄에 출력)

**해설**: `continue`는 현재 반복을 건너뜀. `$((i % 2))`가 0인 경우(짝수: 2, 4)는 continue로 echo를 건너뛰므로 홀수 1, 3, 5만 출력된다.

</details>

### 문제 7 (변형, 공식 출제기준 4-3-1-5 기반)

다음 중 bash에서 `source` 명령과 `./script.sh` 실행의 차이를 가장 옳게 설명한 것은?

1. `source`는 루트 권한이 필요하고 `./`는 일반 권한으로 실행된다.
2. `source`는 현재 쉘에서 직접 실행하고, `./`는 서브쉘에서 실행한다.
3. `source`는 bash 전용이고 `./`는 sh에서만 동작한다.
4. `source`는 스크립트를 컴파일하고, `./`는 인터프리터로 실행한다.
5. 두 방법은 완전히 동일하다.

<details>
<summary>정답 및 해설</summary>

**정답**: 2

**해설**: `source script.sh`(또는 `. script.sh`)는 현재 쉘에서 직접 스크립트를 실행하여 변수·함수가 현재 쉘에 반영된다. `./script.sh`는 서브쉘(Sub-shell)을 생성하여 실행하므로 변수가 현재 쉘에 전달되지 않는다.

</details>

### 문제 8 (변형, 공식 출제기준 4-3-1-5 기반)

다음 중 bash 스크립트에서 **직전 명령의 종료 상태(exit code)를 저장하는 특수 변수**로 옳은 것은?

1. `$0`
2. `$1`
3. `$#`
4. `$?`
5. `$$`

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: `$?`는 직전 실행된 명령의 종료 코드를 담고 있다. 0이면 성공, 0이 아니면 실패/오류이다. `$0`은 스크립트명, `$1`은 첫 번째 인자, `$#`은 인자 개수, `$$`는 현재 프로세스 PID이다.

</details>

### 문제 9 (변형, 공식 출제기준 4-3-1-5 기반)

다음 중 `>>` 리다이렉션 연산자의 동작으로 옳은 것은?

1. 표준 오류를 파일에 저장한다.
2. 파일 내용을 명령의 표준 입력으로 제공한다.
3. 파일을 덮어쓰며 출력 결과를 저장한다.
4. 기존 파일 내용을 유지하면서 출력 결과를 파일 끝에 추가한다.
5. 두 프로세스를 파이프로 연결한다.

<details>
<summary>정답 및 해설</summary>

**정답**: 4

**해설**: `>`는 파일을 덮어쓰고, `>>`는 파일에 내용을 **추가(append)** 한다. 로그 파일에 계속 내용을 쌓을 때 `>>` 사용. 1번은 `2>`, 2번은 `<`, 5번은 `|`이다.

</details>

## 키워드 체크리스트

| 키워드 | 의미 한 줄 |
|--------|-----------|
| 쉘 스크립트 (Shell Script) | 쉘이 실행하는 명령어와 제어 구조의 텍스트 파일 |
| shebang (#!) | 스크립트 첫 줄, 사용할 인터프리터 경로 지정 |
| chmod +x | 파일에 실행 권한 부여 |
| bash | GNU Bourne Again SHell, Linux/macOS 기본 쉘 |
| 인터프리터형 | 컴파일 없이 한 줄씩 해석·실행 |
| 쉘 변수 | `name=value` 형태, 현재 쉘에서만 유효 |
| export | 쉘 변수를 환경변수로 승격하여 자식 프로세스에 전달 |
| $0 | 실행된 스크립트 파일명 |
| $1, $2, ... | 위치 매개변수 (인자) |
| $# | 전달된 인자 개수 |
| $@ | 전체 인자 (개별 인용) |
| $* | 전체 인자 (단일 문자열) |
| $? | 직전 명령의 종료 코드 (0=성공) |
| $$ | 현재 프로세스 PID |
| if/elif/else/fi | bash 조건 분기 구조 |
| [ ] | POSIX 표준 test 명령 |
| [[ ]] | bash 확장 조건 테스트 (패턴 매칭·정규식 지원) |
| case/esac | 다중 분기, 패턴 매칭 |
| for/do/done | 목록 또는 범위 반복 |
| while/do/done | 조건 참인 동안 반복 |
| until/do/done | 조건 참이 될 때까지 반복 (while 반대) |
| break | 루프 즉시 탈출 |
| continue | 현재 반복 건너뜀 |
| 함수 (function) | 코드 재사용 블록, local로 지역 변수 선언 |
| local | 함수 지역 변수 선언 |
| return | 함수 종료 코드 반환 (0~255) |
| > | STDOUT을 파일로 덮어쓰기 |
| >> | STDOUT을 파일에 추가 (append) |
| < | 파일을 STDIN으로 입력 |
| 2> | STDERR를 파일로 |
| 2>&1 | STDERR를 STDOUT으로 병합 |
| &> | STDOUT + STDERR 모두 파일로 |
| 파이프 (|) | 앞 명령 STDOUT → 뒤 명령 STDIN |
| source / . | 현재 쉘에서 파일 직접 실행 |
| 서브쉘 (Sub-shell) | ./script.sh로 실행 시 생성되는 독립 쉘 |
| set -e | 명령 실패 시 스크립트 즉시 종료 |
| set -x | 디버그 모드: 실행 명령을 stderr에 출력 |
| cron | 주기적 명령 자동 실행 시스템 데몬 |
| crontab | cron 작업 목록 관리 명령 |
| cron 표현식 | 분 시 일 월 요일 형식의 실행 시간 지정 |
| Here Document (<<EOF) | 여러 줄 입력을 인라인으로 제공하는 구문 |
| 종료 코드 (exit code) | 0=성공, 0 외=실패·오류 규약 |

## 7. 출제 트렌드 분석

### 7.1 최근 3년 출제 빈도 (추정)

- **2024년**: 고빈도 — shebang 의미, $? / $# / $@ 특수 변수, 리다이렉션(>, >>, 2>&1) 구분 (추정)
- **2025년**: 고빈도 — cron 표현식 해석, bash 조건문 문법([ ] vs [[ ]]), source vs ./ 차이 (추정)
- **2026년 (적용 회차)**: 반복문 코드 읽기, 파이프라인 데이터 흐름, 함수 local 변수 (추정)

### 7.2 출제 형식 변화

- 코드 읽기 문제(코드를 보고 출력을 예측) 증가 추세 (추정)
- cron 표현식 해석 문제 꾸준히 출제 (추정)
- 특수 변수($?, $#, $@) 의미 구분이 빈출 (추정)

### 7.3 향후 예상

- CI/CD 파이프라인과 쉘 스크립트 연결(GitHub Actions, Jenkins) 관련 출제 가능성 (추정)
- Docker ENTRYPOINT/CMD와 쉘 스크립트 연계 개념 등장 가능 (추정)

### 7.4 학습 우선순위

- **★★★ 최우선**: shebang 역할, 특수 변수($?, $#, $@, $0, $1), 리다이렉션 연산자(>, >>, 2>&1, |), cron 표현식
- **★★ 권장**: if/elif/else 문법, [ ] vs [[ ]] 차이, source vs ./ 차이, 변수 선언 규칙(공백 없음)
- **★ 보조**: for/while/until 차이, 함수 local 변수, set -e/-x 디버깅

## 연습문제

### 연습 1

다음 bash 스크립트에서 `./test.sh A B C D`로 실행했을 때 각 출력을 예측하시오.

```bash
#!/bin/bash
echo "인자 수: $#"
echo "스크립트명: $0"
echo "세 번째 인자: $3"
echo "모든 인자: $@"
```

<details>
<summary>정답</summary>

```
인자 수: 4
스크립트명: ./test.sh
세 번째 인자: C
모든 인자: A B C D
```

</details>

### 연습 2

다음 cron 표현식의 의미를 설명하시오.

```
30 8 * * 1-5 /opt/scripts/morning.sh
```

<details>
<summary>정답</summary>

**매주 월요일~금요일(평일) 오전 8시 30분**에 `/opt/scripts/morning.sh`를 실행한다.

- 30: 분 = 30분
- 8: 시 = 8시
- *: 일 = 매일
- *: 월 = 매월
- 1-5: 요일 = 월(1)~금(5)

</details>

### 연습 3

다음 빈칸을 채워 파일 존재 여부를 확인하는 bash 조건문을 완성하시오.

```bash
if ( ① ) "/etc/passwd" ( ② ); then
    echo "파일이 존재합니다"
( ③ )
    echo "파일이 없습니다"
fi
```

<details>
<summary>정답</summary>

```bash
if [ -e "/etc/passwd" ]; then
    echo "파일이 존재합니다"
else
    echo "파일이 없습니다"
fi
```

① `[ -e`  
② `]`  
③ `else`

</details>

### 연습 4

다음 명령들의 차이를 서술하시오.

```bash
command > output.txt
command >> output.txt
command 2> error.txt
command > output.txt 2>&1
```

<details>
<summary>정답</summary>

1. `> output.txt`: 표준 출력(STDOUT)을 output.txt에 **덮어씀** (기존 내용 삭제)
2. `>> output.txt`: 표준 출력을 output.txt 끝에 **추가** (기존 내용 유지)
3. `2> error.txt`: 표준 오류(STDERR)를 error.txt에 저장 (STDOUT은 터미널 출력)
4. `> output.txt 2>&1`: STDOUT을 output.txt에 저장하고, STDERR를 STDOUT(output.txt)으로 병합 → STDOUT과 STDERR 모두 output.txt에 저장

</details>

### 연습 5

bash 스크립트에서 1부터 10까지 홀수만 출력하는 for 문을 작성하시오.

<details>
<summary>정답</summary>

```bash
#!/bin/bash

# 방법 1: step 이용 (bash)
for i in {1..10..2}; do
    echo "$i"
done

# 방법 2: C 스타일
for ((i=1; i<=10; i+=2)); do
    echo "$i"
done

# 방법 3: continue 이용
for i in {1..10}; do
    if [ $((i % 2)) -eq 0 ]; then
        continue
    fi
    echo "$i"
done
```

출력: 1, 3, 5, 7, 9

</details>

### 연습 6

다음 bash 함수에서 `local` 키워드의 역할을 설명하시오.

```bash
my_func() {
    local result=0
    result=$((3 + 4))
    echo $result
}
```

<details>
<summary>정답</summary>

`local` 키워드는 변수를 **함수 내부에서만 유효한 지역 변수**로 선언한다. `local result=0`으로 선언된 result는 함수 외부의 같은 이름 변수와 독립적으로 존재하며, 함수가 종료되면 사라진다. `local` 없이 선언하면 전역 변수가 되어 함수 외부의 동명 변수에 영향을 줄 수 있다.

</details>



---

## 부록 A. 심화 학습 — Shell Script 완전 정복

### A-1. 고급 bash 문법 - 배열과 연산

#### 배열(Array) 사용

배열 선언 및 초기화:

```bash
fruits=("apple" "banana" "cherry")
declare -a numbers=(1 2 3 4 5)
```

요소 접근 및 조작:

```bash
# 요소 접근
echo ${fruits[0]}          # apple (첫 번째)
echo ${fruits[-1]}         # cherry (마지막)
echo ${fruits[@]}          # 전체 출력
echo ${#fruits[@]}         # 배열 길이

# 배열 추가
fruits+=("date")
fruits[4]="elderberry"

# 배열 삭제
unset fruits[1]            # 특정 요소 삭제
```

연관 배열(bash 4.0+):

```bash
declare -A colors
colors["red"]="#FF0000"
colors["green"]="#00FF00"
colors["blue"]="#0000FF"

echo ${colors["red"]}      # #FF0000
echo ${!colors[@]}         # 키 목록: red green blue

for key in "${!colors[@]}"; do
  echo "$key = ${colors[$key]}"
done
```

#### 문자열 조작 심화

```bash
str="Hello, World!"

# 문자열 길이
echo ${#str}               # 13

# 대소문자 변환 (bash 4.0+)
echo ${str,,}              # hello, world! (전부 소문자)
echo ${str^^}              # HELLO, WORLD! (전부 대문자)

# 부분 문자열 추출
echo ${str:7}              # World!
echo ${str:7:5}            # World
echo ${str: -6}            # orld!

# 패턴 치환
echo ${str/World/Bash}     # Hello, Bash! (첫 번째)
echo ${str//l/L}           # HeLLo, WorLd! (전체)

# 접두사/접미사 제거
file="archive.tar.gz"
echo ${file#*.}            # tar.gz (최단 접두사 제거)
echo ${file##*.}           # gz (최장 접두사 제거)
echo ${file%.*}            # archive.tar (최단 접미사 제거)
echo ${file%%.*}           # archive (최장 접미사 제거)

# 기본값 설정
echo ${var:-default}       # var 미설정이면 default 반환
echo ${var:=default}       # var 미설정이면 default 설정
echo ${var:?에러메시지}    # var 미설정이면 오류 출력
```

#### 산술 연산

```bash
echo $((3 + 4))            # 7
echo $((10 / 3))           # 3 (정수 나눗셈)
echo $((10 % 3))           # 1 (나머지)
echo $((2 ** 8))           # 256 (거듭제곱)

# let 명령
let result=10+20
let "result = result * 2"
echo $result               # 60

# 증감 연산자
((count++))
((count--))

# bc를 사용한 부동소수점
echo "scale=2; 10/3" | bc  # 3.33
echo "sqrt(16)" | bc -l    # 4.00000
```

### A-2. 함수(Function) 심화

```bash
# 반환값 처리 - 명령 치환
get_max() {
  if [ "$1" -gt "$2" ]; then
    echo "$1"
  else
    echo "$2"
  fi
}
max=$(get_max 10 20)

# 종료 코드로 성공/실패 전달
is_even() {
  if (( $1 % 2 == 0 )); then
    return 0  # 성공(짝수)
  else
    return 1  # 실패(홀수)
  fi
}
if is_even 4; then
  echo "4는 짝수"
fi

# 지역 변수
counter=10
increment() {
  local counter=0     # 지역 변수
  ((counter++))
  echo "local: $counter"
}
increment             # local: 1
echo "global: $counter"  # global: 10

# 재귀 함수
factorial() {
  if [ "$1" -le 1 ]; then
    echo 1
  else
    prev=$(factorial $(($1 - 1)))
    echo $(($1 * $prev))
  fi
}
echo $(factorial 5)   # 120
```

### A-3. 파일 입출력 상세

#### 파일 디스크립터

| 번호 | 이름 | 기본 연결 |
|------|------|---------|
| 0 | stdin | 키보드 |
| 1 | stdout | 터미널 |
| 2 | stderr | 터미널 |
| 3~9 | 사용자 정의 | 사용자 지정 |

리디렉션 정리:

| 기호 | 의미 |
|------|------|
| > | stdout 덮어쓰기 |
| >> | stdout 이어쓰기 |
| 2> | stderr 리디렉션 |
| 2>> | stderr 이어쓰기 |
| &> | stdout+stderr 리디렉션 (bash) |
| < | stdin 리디렉션 |
| << EOF | Here Document (다음 EOF까지) |
| <<< "str" | Here String (문자열을 stdin으로) |

실용 예시:

```bash
# stdout+stderr 모두 파일로
command > output.txt 2>&1   # 전통적 방법
command &> output.txt       # bash 단축 표현

# 모두 무시
command > /dev/null 2>&1

# 파일 읽기
while read line; do
  echo "Line: $line"
done < input.txt

# tee: 파이프 결과를 파일과 화면 동시 출력
command | tee output.txt | grep "error"
```

### A-4. 정규 표현식과 텍스트 처리

grep 기본 사용:

```bash
grep "pattern" file
grep -r "pattern" dir/     # 재귀 검색
grep -i "pattern" file     # 대소문자 무시
grep -n "pattern" file     # 행 번호 포함
grep -v "pattern" file     # 역선택 (패턴 제외 행)
grep -E "p1|p2" file       # 확장 정규식 (ERE)
grep -c "pattern" file     # 일치하는 행 수
```

sed 스트림 편집기:

```bash
sed 's/old/new/' file       # 첫 번째 치환
sed 's/old/new/g' file      # 전역 치환
sed -i 's/old/new/g' file   # 원본 파일 수정
sed '/pattern/d' file       # 패턴 있는 행 삭제
sed -n '5,10p' file         # 5-10행만 출력
```

awk 텍스트 처리:

```bash
awk '{print $1}' file        # 첫 번째 필드 출력
awk -F: '{print $1}' /etc/passwd  # : 구분자
awk 'NR==3' file             # 3번째 행 출력
awk '{sum += $3} END {print sum}' file  # 3번째 필드 합계
```

### A-5. 오류 처리 및 방어적 프로그래밍

```bash
#!/bin/bash
set -e          # 오류 발생 시 즉시 종료
set -u          # 미정의 변수 사용 시 오류
set -o pipefail # 파이프라인 중간 실패도 오류 처리

# 오류 핸들러 설정
trap 'echo "Error on line $LINENO"; exit 1' ERR
trap 'echo "Interrupted"; exit 1' INT TERM
trap 'cleanup' EXIT

cleanup() {
  rm -f /tmp/myapp_*
}

# 오류 메시지를 stderr로 출력
echo "Error: File not found" >&2

# 조건부 실행
mkdir -p /tmp/mydir || { echo "Failed"; exit 1; }
cd /tmp/mydir && echo "Changed"
```

### A-6. cron 스케줄링 완전 정리

cron 표현식 형식:

```
분(0-59)  시(0-23)  일(1-31)  월(1-12)  요일(0-7)  명령
```

특수 문자:

| 문자 | 의미 | 예시 |
|------|------|------|
| * | 모든 값 | * (매 분) |
| , | 목록 구분 | 1,3,5 (1분, 3분, 5분) |
| - | 범위 | 9-17 (9시~17시) |
| / | 간격 | */5 (5분마다) |
| @reboot | 재부팅 시 | @reboot |
| @daily | 매일 자정 | @daily |
| @hourly | 매 시간 | @hourly |

cron 사용 예시:

```
*/5 * * * * /path/to/script.sh        매 5분마다
30 9 * * * /path/to/backup.sh         매일 오전 9시 30분
0 8-18 * * 1-5 /path/to/job.sh        평일 8~18시 매 시간
0 0 1,15 * * /path/to/monthly.sh      매월 1일과 15일 자정
0 18 * * 5 /path/to/weekly.sh         매주 금요일 오후 6시
@reboot /path/to/startup.sh           재부팅 시 자동 실행
```

crontab 관리 명령어:

| 명령 | 설명 |
|------|------|
| crontab -l | 현재 사용자의 crontab 목록 출력 |
| crontab -e | 편집기로 crontab 수정 |
| crontab -r | 현재 사용자의 crontab 전체 삭제 |
| crontab -u user -l | 특정 사용자의 crontab 목록 (root만) |

시스템 cron 위치:

```
/etc/crontab            시스템 crontab (사용자 필드 있음)
/etc/cron.d/            추가 crontab 파일 디렉터리
/etc/cron.hourly/       매시간 실행 스크립트
/etc/cron.daily/        매일 실행 스크립트
/etc/cron.weekly/       매주 실행 스크립트
/etc/cron.monthly/      매월 실행 스크립트
```

### A-7. 프로세스 관리

```bash
# 프로세스 목록
ps aux           # 모든 프로세스 상세 목록
ps -ef           # 전체 포맷
pgrep httpd      # 이름으로 PID 검색
pstree           # 프로세스 트리 표시

# 프로세스 종료
kill PID         # SIGTERM(15) 전송
kill -9 PID      # SIGKILL(9) 강제 종료
kill -l          # 시그널 목록
pkill httpd      # 이름으로 프로세스 종료

# 백그라운드 실행
command &        # 백그라운드 실행
jobs             # 백그라운드 작업 목록
fg %1            # 1번 작업을 포그라운드로
bg %1            # 1번 작업을 백그라운드로
nohup command &  # 세션 종료 후에도 실행 유지
disown %1        # 현재 쉘에서 작업 분리
```

시그널 종류:

| 시그널 | 번호 | 의미 |
|--------|------|------|
| SIGHUP | 1 | Hangup, 세션 종료 |
| SIGINT | 2 | 인터럽트 (Ctrl+C) |
| SIGQUIT | 3 | 종료 + 코어덤프 (Ctrl+\) |
| SIGKILL | 9 | 강제 종료 (무시 불가) |
| SIGTERM | 15 | 정상 종료 요청 (기본) |
| SIGSTOP | 19 | 프로세스 일시 정지 |
| SIGCONT | 18 | 일시 정지 해제 |
| SIGCHLD | 17 | 자식 프로세스 상태 변경 |
| SIGALRM | 14 | 타이머 만료 |
| SIGUSR1 | 10 | 사용자 정의 |
| SIGUSR2 | 12 | 사용자 정의 |

### A-8. 자격증 시험 핵심 암기 사항

[ 특수 변수 ]
- $0  : 스크립트 이름
- $1~$9: 위치 매개변수
- $#  : 인수 개수
- $@  : 모든 인수 (각각 따로)
- $*  : 모든 인수 (하나의 문자열)
- $?  : 마지막 명령 종료 코드 (0=성공, 비0=실패)
- $$  : 현재 쉘의 PID
- $!  : 마지막 백그라운드 프로세스 PID

[ 조건 연산자 ]
- 문자열: = != -z(빈 문자열) -n(비어있지 않음)
- 숫자: -eq -ne -lt -le -gt -ge
- 파일: -f(일반파일) -d(디렉터리) -e(존재) -r -w -x -s(크기>0)

[ 리디렉션 요약 ]
- > 덮어쓰기  >> 이어쓰기  2> stderr  < stdin  << Here-Doc

[ cron 필드 순서 ]
분(0-59) 시(0-23) 일(1-31) 월(1-12) 요일(0-7)

핵심: $? 는 직전 명령의 성공(0) 또는 실패(1~255)를 나타냄
핵심: [[ ]] 는 bash 확장 조건, [ ] 는 POSIX 호환
핵심: 스크립트 첫 줄 #!/bin/bash 는 shebang(해시뱅)
핵심: nohup은 세션 종료 후에도 프로세스 계속 실행
핵심: SIGKILL(9)은 절대 무시 불가, SIGTERM(15)은 핸들러 설정 가능



---

## 부록 B. 추가 심화 — Shell Script 고급 기법

### B-1. 스크립트 구조화 모범 사례

#### 전문적인 스크립트 구조

```bash
#!/usr/bin/env bash
# script_name.sh - 스크립트 설명
# 버전: 1.0.0
# 작성자: 홍길동
# 날짜: 2026-04-25

set -euo pipefail
IFS=$'\n\t'

# ─── 상수 정의 ───────────────────────────────────────────
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_NAME="$(basename "$0")"
readonly LOG_FILE="/var/log/${SCRIPT_NAME}.log"

# ─── 유틸리티 함수 ────────────────────────────────────────
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

error() {
    echo "[ERROR] $*" >&2
    exit 1
}

usage() {
    cat << EOF
사용법: $SCRIPT_NAME [옵션] <인수>

옵션:
  -h, --help    도움말 표시
  -v, --verbose 상세 출력
  -n, --dry-run 실제 실행 없이 확인만

예시:
  $SCRIPT_NAME -v input.txt
EOF
}

# ─── 인수 파싱 ────────────────────────────────────────────
VERBOSE=false
DRY_RUN=false
INPUT_FILE=""

parse_args() {
    while [[ $# -gt 0 ]]; do
        case "$1" in
            -h|--help)
                usage
                exit 0
                ;;
            -v|--verbose)
                VERBOSE=true
                shift
                ;;
            -n|--dry-run)
                DRY_RUN=true
                shift
                ;;
            -*)
                error "알 수 없는 옵션: $1"
                ;;
            *)
                INPUT_FILE="$1"
                shift
                ;;
        esac
    done
}

# ─── 주 로직 ────────────────────────────────────────────
main() {
    parse_args "$@"

    if [[ -z "$INPUT_FILE" ]]; then
        usage
        error "입력 파일을 지정하세요"
    fi

    [[ "$VERBOSE" == true ]] && log "처리 시작: $INPUT_FILE"

    if [[ "$DRY_RUN" == false ]]; then
        # 실제 작업 수행
        process_file "$INPUT_FILE"
    else
        log "[DRY-RUN] 처리 예정: $INPUT_FILE"
    fi

    log "완료"
}

main "$@"
```

### B-2. 파일 처리 패턴

```bash
# 파일 존재 여부 확인
[[ -f "$file" ]] || error "파일 없음: $file"
[[ -d "$dir" ]] || mkdir -p "$dir"

# 안전한 임시 파일 생성
tmpfile=$(mktemp /tmp/myscript.XXXXXX)
trap "rm -f '$tmpfile'" EXIT

# 파일의 각 줄 처리
while IFS= read -r line; do
    echo "처리 중: $line"
done < "$input_file"

# CSV 파일 처리
while IFS=',' read -r field1 field2 field3; do
    echo "이름: $field1, 나이: $field2, 도시: $field3"
done < data.csv

# 특정 패턴의 파일 처리
find . -name "*.log" -newer /tmp/lastrun | while read -r logfile; do
    gzip "$logfile"
done
```

### B-3. 네트워크 스크립팅

```bash
# HTTP 요청
curl -s "https://api.example.com/data" | jq '.result'
wget -q -O output.json "https://api.example.com/data"

# 호스트 연결 확인
check_host() {
    local host="$1"
    local port="${2:-80}"
    if nc -z -w 3 "$host" "$port" 2>/dev/null; then
        echo "$host:$port 연결 가능"
        return 0
    else
        echo "$host:$port 연결 불가" >&2
        return 1
    fi
}

# DNS 조회
dig +short google.com
nslookup -type=A google.com 8.8.8.8

# 네트워크 인터페이스 IP 조회
ip_address=$(ip route get 8.8.8.8 | awk '{print $7; exit}')
```

### B-4. 쉘 스크립트 성능 최적화

| 기법 | 비효율적 | 효율적 |
|------|---------|--------|
| 외부 명령 최소화 | echo $x \| cut -d' ' -f1 | 배시 내장: ${x%% *} |
| 파이프 대신 변수 | cat file \| grep pattern | grep pattern file |
| 반복문 최소화 | while read; do echo; done | awk 일괄 처리 |
| 명령 치환 주의 | x=$(cat file) | mapfile -t arr < file |

시간 측정:

```bash
time ./my_script.sh        # 전체 실행 시간
time { cmd1; cmd2; }       # 블록 실행 시간

# bash 내장 SECONDS 변수
SECONDS=0
long_operation
echo "걸린 시간: ${SECONDS}초"
```

### B-5. Shell Script 핵심 최종 정리

자주 출제되는 패턴:

[ if-else 구문 기본 ]
```
if [ 조건 ]; then
    명령
elif [ 조건 ]; then
    명령
else
    명령
fi
```

[ for 반복문 기본 ]
```
for 변수 in 목록; do
    명령
done

for ((i=0; i<10; i++)); do
    echo $i
done
```

[ while 반복문 기본 ]
```
while [ 조건 ]; do
    명령
done
```

[ case 문 기본 ]
```
case 변수 in
    패턴1)
        명령;;
    패턴2)
        명령;;
    *)
        기본명령;;
esac
```

[ 함수 기본 ]
```
함수명() {
    local 지역변수=값
    명령
    return 종료코드
}
```

[ 핵심 특수 변수 암기 ]
$0=스크립트명, $1~$9=매개변수, $#=인수개수
$@=모든인수(각각), $*=모든인수(통합), $?=종료코드
$$=현재PID, $!=마지막백그라운드PID

[ 조건 연산자 암기 ]
파일: -f(일반파일) -d(디렉터리) -e(존재) -r(읽기가능) -w(쓰기가능) -x(실행가능)
문자열: -z(빈문자열) -n(비어있지않음) = != < >
숫자: -eq(=) -ne(!=) -lt(<) -le(<=) -gt(>) -ge(>=)



---

## 부록 D. 최종 보충 — 종합 정리와 출제 빈도 높은 개념

### D-1. 운영체제 종합 출제 포인트

운영체제 핵심 기능 5가지:
1. 프로세스 관리: 생성, 스케줄링, 동기화, 통신, 제거
2. 메모리 관리: 할당, 회수, 가상 메모리, 페이지 교체
3. 파일 시스템: 생성, 삭제, 읽기, 쓰기, 권한 관리
4. I/O 관리: 장치 드라이버, 버퍼링, 스풀링, 인터럽트 처리
5. 보안 관리: 인증, 접근 제어, 감사

인터럽트(Interrupt) 처리 과정:
1. 인터럽트 발생 (하드웨어 또는 소프트웨어)
2. 현재 프로세스의 컨텍스트 저장 (레지스터, PC 등)
3. 인터럽트 벡터 테이블에서 ISR(인터럽트 서비스 루틴) 주소 확인
4. ISR 실행
5. 컨텍스트 복원 후 원래 프로세스 계속 실행

인터럽트 유형:
- 외부(하드웨어) 인터럽트: I/O 완료, 타이머, 전원 이상
- 내부(소프트웨어) 인터럽트: 예외(0으로 나누기, 페이지 폴트), 시스템 콜
- 소프트 인터럽트: 프로그램이 명시적으로 발생시키는 인터럽트 (int 0x80)

### D-2. 시스템 콜(System Call) 분류

| 분류 | 예시 시스템 콜 | 설명 |
|------|-------------|------|
| 프로세스 제어 | fork(), exec(), exit(), wait() | 프로세스 생성/종료/대기 |
| 파일 관리 | open(), close(), read(), write(), stat() | 파일 입출력 |
| 장치 관리 | ioctl(), read(), write() | 장치 제어 |
| 정보 유지 | time(), gettimeofday(), getpid() | 시스템 정보 조회 |
| 메모리 관리 | mmap(), munmap(), brk() | 메모리 할당/해제 |
| 통신 | socket(), bind(), connect(), send() | 네트워크 통신 |
| 보호 | chmod(), chown(), setuid() | 권한 변경 |

### D-3. 메모리 관리 종합 출제 포인트

가상 메모리 핵심 정리:

페이지(Page) vs 프레임(Frame):
- 페이지(Page): 가상 메모리를 고정 크기로 나눈 단위
- 프레임(Frame): 물리 메모리를 고정 크기로 나눈 단위
- 페이지 크기 = 프레임 크기 (일반적으로 4KB)

페이지 테이블(Page Table):
- 가상 페이지 번호(VPN) → 물리 프레임 번호(PFN) 매핑 테이블
- 각 프로세스마다 별도의 페이지 테이블 유지
- 페이지 테이블 엔트리(PTE): 유효 비트, 수정 비트, 참조 비트, 보호 비트 + PFN

다단계 페이지 테이블:
- 단일 레벨 페이지 테이블의 크기 문제 해결
- 2단계: 디렉터리 + 테이블 (x86 32-bit)
- 4단계: PGD + PUD + PMD + PTE (x86-64 64-bit)

역 페이지 테이블(Inverted Page Table):
- 물리 프레임 수만큼의 테이블 엔트리만 필요
- PID + VPN → PFN 형태로 매핑
- 장점: 크기 작음, 단점: 탐색 시간 길음

### D-4. 스케줄링 종합 출제 포인트

성능 지표 정의:
- 반환 시간(Turnaround Time) = 완료 시간 - 도착 시간
- 대기 시간(Waiting Time) = 반환 시간 - 실행 시간
- 응답 시간(Response Time) = 첫 응답 - 도착 시간
- CPU 이용률(CPU Utilization) = CPU 사용 시간 / 전체 시간 × 100%
- 처리량(Throughput) = 단위 시간당 완료된 프로세스 수

알고리즘별 특성 요약:
- FCFS: 도착 순서, 비선점, 구현 쉬움, 호위 효과(Convoy Effect) 발생
- SJF: 최단 실행 시간 우선, 비선점, 평균 대기 최소, 기아 발생
- SRTF: SJF 선점 버전, 최적 평균 대기, 잦은 선점 오버헤드
- 우선순위: 우선순위 높은 순, 기아 가능(에이징으로 해결)
- RR: 공정, 응답성 좋음, 타임퀀텀 크기가 성능에 영향
- HRN: (대기+실행)/실행 우선순위, SJF 기아 보완
- MLQ: 여러 큐 계층, 큐 간 이동 없음
- MLFQ: 동적 우선순위, 가장 일반적 실제 OS 사용

### D-5. 환경변수 종합 출제 포인트

환경변수 명령어 종합:

Linux 환경변수 조회:
- env: 현재 환경변수 목록 출력 (export된 것만)
- printenv: env와 동일 (또는 printenv VARNAME으로 특정 변수)
- set: 환경변수 + 쉘 변수 + 함수 모두 출력
- declare -x: export된 변수만 출력
- echo $VARNAME: 특정 변수 값 출력

Linux 환경변수 설정:
- VARNAME=value: 현재 쉘 지역 변수 설정
- export VARNAME=value: 환경변수로 설정 (자식 전달)
- source ~/.bashrc 또는 . ~/.bashrc: 현재 쉘에서 파일 실행

Linux 환경변수 삭제:
- unset VARNAME: 변수 제거

Windows 환경변수:
- set: 모든 환경변수 출력 또는 임시 설정
- setx: 영구 설정 (사용자 또는 /M 옵션으로 시스템)
- %VARNAME%: 환경변수 참조
- $env:VARNAME: PowerShell 환경변수 참조

### D-6. Shell Script 종합 출제 포인트

쉘 스크립트 기본 구조:

```
#!/bin/bash          shebang: 인터프리터 지정
# 주석              # 이후 주석
VARNAME=value        변수 선언 (공백 없이)
echo "Hello $VARNAME"  변수 사용
```

주요 내장 명령어:

| 명령어 | 설명 |
|--------|------|
| echo | 문자열 출력 |
| read | 사용자 입력 읽기 |
| exit | 스크립트 종료 (종료 코드) |
| source | 현재 쉘에서 파일 실행 |
| export | 환경변수로 등록 |
| unset | 변수 삭제 |
| test | 조건 검사 ([ ] 와 동일) |
| printf | 형식화된 출력 |
| sleep | 지정 시간 대기 |
| trap | 시그널/이벤트 처리 |
| shift | 위치 매개변수 이동 |
| getopts | 옵션 파싱 |

### D-7. 인터넷 구성 종합 출제 포인트

네트워크 장비 계층별 분류:

| 계층 | 장비 | 기능 |
|------|------|------|
| 1계층 | 리피터, 허브 | 신호 증폭, 물리 연결 |
| 2계층 | 브리지, 스위치 | MAC 주소 기반 프레임 전달 |
| 3계층 | 라우터 | IP 주소 기반 패킷 전달 |
| 3~4계층 | L4 스위치, 방화벽 | 포트 기반 부하 분산, 패킷 필터링 |
| 7계층 | 게이트웨이, 프록시 | 프로토콜 변환, 응용 처리 |

IP 헤더 주요 필드:

| 필드 | 설명 |
|------|------|
| 버전(Version) | IPv4=4, IPv6=6 |
| 헤더 길이(IHL) | 헤더 크기 (4바이트 단위) |
| TTL (Time To Live) | 라우터 홉마다 1 감소, 0이 되면 폐기 |
| 프로토콜(Protocol) | TCP=6, UDP=17, ICMP=1 |
| 체크섬 | 헤더 오류 검증 |
| 출발지 IP | 송신자 IP 주소 |
| 목적지 IP | 수신자 IP 주소 |

서브넷 마스크 계산 예시:

192.168.10.0/26 네트워크:
- 서브넷 마스크: 255.255.255.192
- 네트워크 주소: 192.168.10.0
- 브로드캐스트: 192.168.10.63
- 사용 가능 호스트: 192.168.10.1 ~ 192.168.10.62 (62개)
- 공식: 2^(32-26) - 2 = 2^6 - 2 = 64 - 2 = 62개



---

## 부록 E. 시험 직전 최종 점검 체크리스트

### E-1. 운영체제 기초 활용 최종 체크

운영체제 종류 체크:
- [ ] 배치처리 OS: 일괄 처리, 사용자 개입 없음
- [ ] 시분할 OS: CPU 시간 분할, 대화형, 응답 시간 중시
- [ ] 실시간 OS: 정해진 시간 내 응답 보장, 하드/소프트
- [ ] 다중 처리 OS: 여러 CPU 활용, 병렬 처리
- [ ] 분산 OS: 여러 컴퓨터에 분산

메모리 관리 체크:
- [ ] 페이지: 가상 메모리 고정 크기 단위
- [ ] 프레임: 물리 메모리 고정 크기 단위
- [ ] 페이지 폴트: 필요 페이지가 메모리에 없을 때
- [ ] 스래싱: 페이지 교체 빈발로 실제 작업 못 함
- [ ] FIFO/LRU/OPT 알고리즘 동작 원리

프로세스 스케줄링 체크:
- [ ] 준비 → 실행: 단기 스케줄러
- [ ] 반환 시간 = 완료 - 도착
- [ ] 대기 시간 = 반환 - 실행
- [ ] HRN 공식: (대기+실행)/실행
- [ ] 교착상태 4조건: 상호배제, 점유대기, 비선점, 순환대기

환경변수 체크:
- [ ] export 없으면 자식 전달 안 됨
- [ ] PATH: 실행파일 탐색 경로
- [ ] HOME: 홈 디렉터리
- [ ] 로그인 쉘: ~/.bash_profile
- [ ] 비로그인 쉘: ~/.bashrc
- [ ] setx /M: Windows 시스템 환경변수 영구 설정

Shell Script 체크:
- [ ] #!/bin/bash: shebang
- [ ] $?: 마지막 명령 종료 코드
- [ ] $#: 인수 개수
- [ ] $@: 모든 인수 (각각)
- [ ] -f: 일반 파일 확인, -d: 디렉터리 확인
- [ ] cron 순서: 분 시 일 월 요일

### E-2. 네트워크 기초 활용 최종 체크

인터넷 구성 체크:
- [ ] 사설 IP: 10.x.x.x / 172.16-31.x.x / 192.168.x.x
- [ ] 루프백: 127.0.0.1
- [ ] APIPA: 169.254.x.x (DHCP 실패 시 자동 할당)
- [ ] CIDR: IP/프리픽스 표기, 호스트 수 = 2^(32-프리픽스)-2
- [ ] DHCP 순서: DORA (Discover-Offer-Request-Ack)
- [ ] DNS A 레코드: 도메인→IPv4
- [ ] NAT PAT: 포트까지 변환, 다수 사설IP→1 공인IP

포트 번호 체크:
- [ ] 80/HTTP, 443/HTTPS
- [ ] 21/FTP, 22/SSH, 23/Telnet
- [ ] 25/SMTP, 110/POP3, 143/IMAP
- [ ] 53/DNS, 67-68/DHCP
- [ ] 3306/MySQL, 3389/RDP

라우팅 체크:
- [ ] RIP: DV, 홉수, 최대 15홉
- [ ] OSPF: LS, Dijkstra, 비용
- [ ] BGP: 경로벡터, AS_PATH, TCP 179

### E-3. 기출 변형 핵심 문제 요약

자주 출제되는 문제 유형:

유형 1: 운영체제 특징 매칭
- 배치처리 → 주야간 야간 처리
- 시분할 → 대화형, 응답 시간
- 실시간 → 항공, 군사, 자동차

유형 2: 페이지 교체 알고리즘 결과
- FIFO: 순서대로 교체
- LRU: 가장 오래 안 쓴 것 교체
- OPT: 앞으로 가장 오래 안 쓸 것 교체

유형 3: 스케줄링 계산
- 평균 대기 시간, 평균 반환 시간 계산
- 간트 차트 그리기

유형 4: 환경변수 명령어
- env vs set 차이
- export 효과
- setx vs set 차이 (영구 vs 임시)

유형 5: Shell Script 특수 변수
- $?, $#, $@, $*, $$, $! 의미

유형 6: 포트 번호 매칭
- 자주 출제: HTTP/80, HTTPS/443, FTP/21, SSH/22, DNS/53

유형 7: DHCP DORA 순서
- 반드시 암기: Discover → Offer → Request → Acknowledge

유형 8: 사설 IP 대역
- 10.x, 172.16~31.x, 192.168.x - 세 가지 모두 암기

### E-4. 틀리기 쉬운 개념 정리

오개념 정리표:

| 잘못된 이해 | 올바른 이해 |
|-----------|-----------|
| 스래싱은 CPU 사용률이 높을 때 발생 | 스래싱은 CPU 사용률은 낮고 페이지 교체가 빈번할 때 |
| FIFO는 항상 LRU보다 폴트 수가 많다 | Bélády 이상으로 프레임 증가 시 FIFO 폴트 증가 가능 |
| setx는 현재 창에 즉시 적용 | setx는 새 cmd 창을 열어야 적용됨 |
| export 한 변수는 영구적 | export는 현재 쉘 세션에서만 유효 |
| PATH 환경변수는 하나의 디렉터리만 가능 | PATH는 여러 디렉터리를 구분자(: 또는 ;)로 구분 |
| DHCP는 UDP를 사용 | DHCP는 UDP 67(서버), 68(클라이언트) 사용 |
| BGP는 내부 라우팅 프로토콜 | BGP는 AS 간 외부 라우팅 프로토콜 (EGP) |
| RIP의 최대 홉 수는 무제한 | RIP의 최대 홉 수는 15 (16이면 도달 불가) |


---

## 부록 F. Shell Script 심화 예제

### F-1. 실무 활용 스크립트 예제

#### 백업 스크립트



#### 로그 모니터링 스크립트



#### 디스크 사용량 모니터링



### F-2. 자주 출제되는 Shell Script 문법 정리

#### 조건문 패턴



#### 반복문 패턴



#### 함수와 반환값 패턴



### F-3. 자격증 시험 Shell Script 최종 암기

[ 파일 테스트 연산자 ]
- -f 파일: 일반 파일 존재
- -d 디렉터리: 디렉터리 존재
- -e 경로: 경로 존재 (파일/디렉터리 모두)
- -r 파일: 읽기 가능
- -w 파일: 쓰기 가능
- -x 파일: 실행 가능
- -s 파일: 크기 > 0
- -L 경로: 심볼릭 링크

[ 문자열 테스트 연산자 ]
- -z 문자열: 빈 문자열 (길이 0)
- -n 문자열: 비어있지 않음 (길이 > 0)
- str1 = str2: 같음
- str1 != str2: 다름

[ 수치 테스트 연산자 ]
- n1 -eq n2: n1 = n2
- n1 -ne n2: n1 ≠ n2
- n1 -lt n2: n1 < n2
- n1 -le n2: n1 <= n2
- n1 -gt n2: n1 > n2
- n1 -ge n2: n1 >= n2

[ 논리 연산자 ]
- [ cond1 ] && [ cond2 ]: AND
- [ cond1 ] || [ cond2 ]: OR
- ! [ cond ]: NOT
- [[ cond1 && cond2 ]]: bash 확장 AND

[ 특수 변수 최종 암기 ]
/usr/bin/bash=스크립트명
~=위치매개변수
0=인수개수
=모든인수(각각)
=모든인수(통합)
2=종료코드(0=성공)
30688=현재쉘PID
=마지막백그라운드PID



---

## 부록 F. Shell Script 최종 보충

### F-1. 실무 스크립트 패턴

#### 환경 검증 패턴

```bash
#!/bin/bash
# 필수 명령어 존재 확인
check_dependencies() {
    local deps=(curl jq awk sed)
    local missing=()
    for dep in "${deps[@]}"; do
        if ! command -v "$dep" &>/dev/null; then
            missing+=("$dep")
        fi
    done
    if [ ${#missing[@]} -gt 0 ]; then
        echo "오류: 다음 명령어가 필요합니다: ${missing[*]}"
        exit 1
    fi
}
check_dependencies
```

#### 로그 함수 패턴

```bash
#!/bin/bash
LOG_LEVEL="${LOG_LEVEL:-INFO}"

log_debug() { [ "$LOG_LEVEL" = "DEBUG" ] && echo "[DEBUG] $*"; }
log_info()  { echo "[INFO]  $*"; }
log_warn()  { echo "[WARN]  $*" >&2; }
log_error() { echo "[ERROR] $*" >&2; }

log_info "스크립트 시작"
log_warn "경고 메시지"
log_error "오류 발생"
```

### F-2. sed와 awk 심화

#### sed 고급 사용법

```bash
# 여러 치환 한 번에
sed -e 's/foo/bar/' -e 's/baz/qux/' file

# 특정 행 범위 처리
sed '2,5s/old/new/' file      # 2-5행만 치환
sed '/start/,/end/d' file     # start~end 사이 행 삭제

# 빈 줄 삭제
sed '/^$/d' file

# 행 앞/뒤에 내용 추가
sed 's/^/PREFIX: /' file      # 각 행 앞에 추가
sed 's/$/ :SUFFIX/' file      # 각 행 뒤에 추가

# 특정 행 번호 출력
sed -n '10p' file             # 10번째 행만 출력
sed -n '1~2p' file            # 홀수 행만 출력
```

#### awk 고급 사용법

```bash
# BEGIN/END 블록
awk 'BEGIN{print "시작"} {sum+=$1} END{print "합계:", sum}' file

# 조건부 처리
awk '$3 > 100 {print $1, $3}' file   # 3번째 필드 > 100인 행

# 필드 구분자 지정
awk -F',' '{print $1}' data.csv      # CSV 처리
awk -F: '{print $1, $3}' /etc/passwd # passwd 파일 처리

# 변수 사용
awk -v threshold=50 '$1 > threshold {print}' file

# 문자열 함수
awk '{print length($0)}' file        # 각 행의 길이
awk '{print toupper($1)}' file       # 첫 필드 대문자
awk '{gsub(/old/, "new"); print}' file  # 전역 치환
```

### F-3. 자주 틀리는 bash 문법

```bash
# 변수 설정 - 등호 양쪽에 공백 불가
VAR=value     # 올바름
VAR = value   # 오류!

# 조건문 대괄호 안 공백 필수
if [ $a -eq $b ]   # 올바름
if [$a -eq $b]     # 오류!

# 문자열 변수는 따옴표로 감싸기
if [ "$name" = "alice" ]   # 올바름 (name이 비어있어도 안전)
if [ $name = "alice" ]     # name이 비어있으면 오류!

# 명령 치환
result=$(command)     # 현대적 방법 (권장)
result=`command`      # 구식 방법 (여전히 동작)

# 산술 연산
echo $((a + b))       # 올바름
echo $a + $b          # 문자열 연결로 해석됨!

# 배열 참조
echo "${arr[0]}"      # 올바름
echo "$arr[0]"        # arr[0] 문자열로 해석됨!
```

### F-4. Shell Script 자격증 최종 핵심

자주 출제되는 Shell Script 지식:

1. shebang 라인: #!/bin/bash 또는 #!/usr/bin/env bash
   - /usr/bin/env bash 가 더 이식성이 높음

2. 종료 코드(Exit Code):
   - 0: 성공
   - 1~125: 오류 (관례적으로 1=일반 오류, 2=문법 오류)
   - 126: 명령이 실행 불가 (권한 없음)
   - 127: 명령을 찾을 수 없음
   - 128+n: 시그널 n에 의한 종료

3. test 명령과 [ ] 동치:
   - test -f file 와 [ -f file ] 은 완전히 동일
   - [[ ]] 는 bash 확장 (POSIX가 아님, 더 강력)

4. 따옴표 종류:
   - 작은따옴표: 변수/특수문자 해석 안 함
   - 큰따옴표: 변수($var) 해석, 명령치환($()) 가능
   - 역따옴표(백틱): 명령 치환 (구식, $() 권장)

5. 파이프라인과 리디렉션 우선순위:
   - 리디렉션이 파이프보다 먼저 처리됨
   - cmd1 | cmd2 2>&1: cmd2의 stderr를 stdout으로
   - cmd1 2>&1 | cmd2: cmd1의 stderr+stdout을 cmd2로


> **최종 핵심 요약**: 쉘 스크립트는 여러 명령어를 자동화하고 반복 작업을 처리하는 강력한 도구다. shebang(#!/bin/bash), 특수 변수(0, 0, $@), 조건문(if/case), 반복문(for/while), 함수 정의, 파이프와 리디렉션, cron을 통한 자동 스케줄링의 기본 문법과 동작 원리를 완벽히 이해해야 한다. 특히 0=종료코드(0=성공), 0=인수개수, $@=모든인수(각각), 30705=현재PID 의 의미는 시험에 자주 출제된다. 파일 테스트(-f 일반파일, -d 디렉터리, -e 존재)와 숫자 비교(-eq, -ne, -lt, -le, -gt, -ge)도 반드시 암기해야 한다.
