---
title: "UI/UX 개념"
subject: 정처산기
track: 필기
과목: "정보시스템 기반 기술"
과목번호: 1
대영역: "테스트 및 배포"
대영역번호: 3
중영역: "UI 테스트"
중영역번호: 2
세세번호: 1
slug: "3_2_1_UI_UX_개념"
outline_path: "docs/정처산기/필기/01_정보시스템기반기술/_outline.md"
prev: 3_1_5_애플리케이션_결함_관리.md
next: 3_2_2_UI_테스트_기법.md
related:
  - 3_2_2_UI_테스트_기법.md
  - 3_1_5_애플리케이션_결함_관리.md
est_read_min: 25
word_count_target: 8000
tags: ["정처산기", "필기", "정보시스템기반기술", "UI", "UX", "사용성"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- 사용자 인터페이스(User Interface, UI)와 사용자 경험(User Experience, UX)의 정의를 구분하여 설명할 수 있다.
- UI의 다섯 가지 유형(CLI·GUI·NUI·VUI·OUI)의 특징과 차이를 비교하여 말할 수 있다.
- UI를 구성하는 네 가지 기본 요소(입력 컨트롤·탐색 컴포넌트·정보 컴포넌트·컨테이너)의 역할과 대표 예시를 제시할 수 있다.
- ISO 9241 기반의 설계 원칙과 닐슨(Jakob Nielsen)의 사용성 5요소를 연결 지어 설명할 수 있다.
- 정보 설계(IA), 와이어프레임, 프로토타입, 디자인 시스템, 웹 접근성의 관계를 한 흐름으로 서술할 수 있다.

## 1. 개념 정의

**사용자 인터페이스(User Interface, UI)** 는 사람과 컴퓨터 시스템 사이에서 정보와 명령이 오가는 접점(接點)을 총칭하는 용어이다. 사용자는 UI를 매개로 시스템에 입력(Input)을 전달하고, 시스템은 UI를 매개로 처리 결과(Output)를 사용자에게 제시한다. 좁게는 화면상의 버튼, 메뉴, 입력 상자와 같은 시각 요소를 가리키며, 넓게는 키보드·마우스·터치스크린·음성 인식·제스처 등 물리적·논리적 입출력 수단 전체를 포함한다.

**사용자 경험(User Experience, UX)** 은 제품이나 서비스를 사용하기 전, 사용하는 동안, 사용한 후에 사용자가 느끼는 모든 인지적·감정적·행동적 반응을 통칭하는 개념이다. 국제 표준 ISO 9241-210에서는 UX를 "제품, 시스템, 서비스의 사용 또는 예상된 사용으로부터 발생하는 사람의 지각(perception)과 반응(response)"으로 정의한다. UX는 단순한 시각적 디자인이 아니라 기능성, 사용성, 접근성, 브랜드 인식, 정서적 만족까지 포괄한다.

따라서 UI는 "어떻게 생겼는가(What it looks like and works with)"에 가깝고, UX는 "어떻게 느껴지고 기억되는가(How it feels and is remembered)"에 가깝다. UI는 UX를 구성하는 여러 요소 중 하나이며, 좋은 UI가 반드시 좋은 UX로 이어지지는 않지만 나쁜 UI는 거의 반드시 나쁜 UX로 이어진다.

## 2. 배경과 필요성

초창기 컴퓨터 시스템은 주로 연구자와 숙련된 운영자가 다루는 대상이었기 때문에 UI는 명령어 중심의 콘솔(Console)에 머물러 있었다. 1970~1980년대 Xerox PARC의 연구를 기반으로 애플의 Lisa(1983)와 Macintosh(1984), 그리고 마이크로소프트 Windows(1985)가 등장하면서 **그래픽 사용자 인터페이스(Graphical User Interface, GUI)** 가 대중화되었다. GUI는 아이콘·창(Window)·메뉴·포인터 등 시각적 은유(Visual Metaphor)를 도입하여 비전문가도 컴퓨터를 다룰 수 있게 만들었다.

2000년대 중반 이후 스마트폰과 터치스크린이 보편화되면서 손끝의 직접 조작을 활용하는 **자연 사용자 인터페이스(Natural User Interface, NUI)** 가 부상하였고, 2010년대 후반부터는 인공지능 스피커와 대화형 에이전트의 확산으로 **음성 사용자 인터페이스(Voice User Interface, VUI)** 가 또 다른 축을 형성하였다. 이처럼 입력 수단이 다양해지고 사용 맥락(Context)이 복잡해지면서, 화면 디자인만으로는 사용자의 만족을 담보할 수 없게 되었다. 여기에서 "화면 밖의 경험"까지 포괄하는 **UX 디자인(User Experience Design)** 이 독립된 전문 영역으로 자리 잡았다.

정처산기 출제 범위에서 UI/UX 개념이 "테스트 및 배포 > UI 테스트"의 첫 세세항목으로 배치된 이유도 이와 맞닿아 있다. UI 테스트(이웃 세세항목 `3_2_2_UI_테스트_기법.md` 참고)가 효과를 내려면 먼저 "무엇을 좋은 UI/UX라 부르는가"에 대한 공통의 기준이 필요하다. 기준이 있어야 결함(Defect)이 정의되고, 결함이 정의되어야 테스트가 가능하다. 앞선 세세항목 `3_1_5_애플리케이션_결함_관리.md` 에서 다룬 결함 관리의 흐름이 UI 영역으로 연장되는 지점이 바로 이 절이다.

## 3. 원리와 구성요소

### 3.1. UI와 UX의 관계

UI는 UX를 구성하는 가시적 표층(Surface)이고, UX는 그 표층 아래에 놓인 정보 구조·상호작용·비즈니스 목표·감정적 반응까지 포괄하는 다층 구조이다. 보통 UX 디자이너 제이스 제임스 가렛(Jesse James Garrett)이 제시한 "UX 5계층 모델(Five Planes of UX)"로 설명한다.

```mermaid
flowchart TD
    S["전략(Strategy): 사용자 요구·비즈니스 목표"] --> SC["범위(Scope): 기능 요구·콘텐츠 요구"]
    SC --> ST["구조(Structure): 상호작용·정보 구조"]
    ST --> SK["뼈대(Skeleton): 내비게이션·인터페이스·정보 디자인"]
    SK --> SU["표층(Surface): 시각 디자인 = UI"]
    SU --> UX["최종 사용자 경험(UX)"]
```

가장 아래의 "전략"이 흔들리면 위의 모든 계층이 흔들린다. 반대로 표층(UI)만 다듬는다고 해서 아래 계층의 문제가 해결되지는 않는다. 이 관계는 UI 테스트에서 "겉보기 버그"와 "구조적 버그"를 구분하는 중요한 근거가 된다.

### 3.2. UI 유형(CLI·GUI·NUI·VUI·OUI)

UI 유형은 입력 수단과 상호작용 방식에 따라 다음과 같이 분류한다.

```mermaid
flowchart TD
    UI["사용자 인터페이스(UI)"] --> CLI["CLI(명령어 기반)"]
    UI --> GUI["GUI(그래픽 기반)"]
    UI --> NUI["NUI(자연 동작 기반)"]
    UI --> VUI["VUI(음성 기반)"]
    UI --> OUI["OUI(맥락 기반·Organic)"]

    CLI --> CLI1["키보드 명령어"]
    GUI --> GUI1["창·아이콘·메뉴·포인터"]
    NUI --> NUI1["터치·제스처·멀티터치"]
    VUI --> VUI1["음성 인식·TTS"]
    OUI --> OUI1["센서·주변 환경 인식"]
```

- **CLI(Command Line Interface)**: 키보드로 명령어 문자열을 입력해 시스템과 상호작용한다. 학습 곡선은 가파르지만 자동화·스크립트화에 유리하여 개발자와 운영자가 즐겨 사용한다. 리눅스 bash·zsh, Windows PowerShell이 대표 예이다.
- **GUI(Graphical User Interface)**: 창(Window)·아이콘(Icon)·메뉴(Menu)·포인터(Pointer)를 뜻하는 WIMP 패러다임으로 구현된 시각 중심 인터페이스이다. 직관성과 학습성이 우수하여 대중 소프트웨어의 표준이 되었다.
- **NUI(Natural User Interface)**: 터치·펜·제스처 등 사람이 일상에서 쓰는 자연스러운 동작을 입력으로 받아들인다. 스마트폰·태블릿의 멀티터치, 키오스크가 여기에 해당한다.
- **VUI(Voice User Interface)**: 음성 인식(Speech Recognition)과 음성 합성(Text-To-Speech, TTS)을 기반으로 대화하듯 상호작용한다. AI 스피커·차량용 인포테인먼트·콜센터 ARS 등이 대표적이다.
- **OUI(Organic User Interface)**: 주변 환경·센서 데이터·사용자 상태 등 맥락(Context)을 능동적으로 인식하여 선제적으로 반응하는 차세대 인터페이스이다. 유비쿼터스 컴퓨팅·사물인터넷(IoT) 환경에서 논의된다.

다섯 유형은 배타적인 관계가 아니라 **혼합 인터페이스(Multimodal UI)** 의 형태로 공존한다. 예컨대 최신 스마트폰은 GUI(화면)·NUI(터치)·VUI(음성 비서)가 동시에 제공된다.

### 3.3. UI 구성요소 4 분류

UI 안쪽을 들여다보면 화면 요소들은 역할에 따라 크게 네 가지 범주로 나뉜다. 정처산기 시험에서 구성요소 분류는 단골 출제 포인트이므로 각 범주에 속하는 대표 위젯(Widget)을 함께 기억해 둔다.

```mermaid
classDiagram
    class UIComponents {
        +입력컨트롤
        +탐색컴포넌트
        +정보컴포넌트
        +컨테이너
    }
    class 입력컨트롤 {
        버튼(Button)
        체크박스(Checkbox)
        라디오버튼(Radio)
        텍스트필드(TextField)
        드롭다운(Dropdown)
        토글(Toggle)
    }
    class 탐색컴포넌트 {
        메뉴(Menu)
        탭(Tab)
        브레드크럼(Breadcrumb)
        페이지네이션(Pagination)
        검색창(Search Bar)
    }
    class 정보컴포넌트 {
        알림(Alert)
        툴팁(Tooltip)
        진행표시(Progress Bar)
        메시지박스(Message Box)
        아이콘배지(Badge)
    }
    class 컨테이너 {
        패널(Panel)
        카드(Card)
        모달(Modal)
        아코디언(Accordion)
        사이드바(Sidebar)
    }
    UIComponents --> 입력컨트롤
    UIComponents --> 탐색컴포넌트
    UIComponents --> 정보컴포넌트
    UIComponents --> 컨테이너
```

- **입력 컨트롤(Input Controls)**: 사용자의 의사를 시스템으로 전달하는 요소. 버튼·체크박스·라디오버튼·텍스트 필드·드롭다운·토글·슬라이더·데이트피커 등이 속한다.
- **탐색 컴포넌트(Navigational Components)**: 사용자가 원하는 위치로 이동할 수 있도록 안내하는 요소. 메뉴 바·탭·브레드크럼(Breadcrumb)·페이지네이션·검색 창·사이드 내비게이션이 대표 예이다.
- **정보 컴포넌트(Informational Components)**: 시스템의 상태나 결과를 사용자에게 알리는 요소. 알림(Alert)·툴팁(Tooltip)·진행 표시줄(Progress Bar)·메시지 박스·아이콘 배지·상태 표시줄이 여기 속한다.
- **컨테이너(Containers)**: 앞의 세 요소들을 논리적으로 묶어 화면 구조를 형성하는 그릇 역할의 요소. 패널(Panel)·카드(Card)·모달(Modal)·아코디언(Accordion)·사이드바(Sidebar) 등이 속한다.

### 3.4. UX 프로세스: 더블 다이아몬드 모델

UX 디자인의 업무 흐름은 영국 디자인 카운슬(Design Council)이 제시한 **더블 다이아몬드(Double Diamond)** 모델로 자주 설명한다. 이 모델은 "발견(Discover) → 정의(Define) → 개발(Develop) → 전달(Deliver)"의 네 단계로 구성되며, 각 단계는 확산(Divergent)과 수렴(Convergent)을 번갈아 반복한다.

```mermaid
flowchart LR
    A["① 발견(Discover) - 확산"] --> B["② 정의(Define) - 수렴"]
    B --> C["③ 개발(Develop) - 확산"]
    C --> D["④ 전달(Deliver) - 수렴"]
    A -.->|"사용자 리서치·관찰"| A1[문제 공간]
    B -.->|"페르소나·문제 진술"| B1[핵심 문제]
    C -.->|"아이디어·프로토타입"| C1[해결안 후보]
    D -.->|"테스트·런칭·측정"| D1[최종 솔루션]
```

- **발견(Discover)**: 사용자 인터뷰·설문·현장 관찰·데이터 분석을 통해 문제 공간을 넓게 탐색한다.
- **정의(Define)**: 수집한 자료를 정리하여 페르소나·사용자 여정 지도·핵심 문제 진술문(Problem Statement)을 확정한다.
- **개발(Develop)**: 해결책 아이디어를 다양하게 발산하고, 와이어프레임과 프로토타입을 만들어 빠르게 검증한다.
- **전달(Deliver)**: 최종 디자인을 구현·출시하고, 실사용 데이터로 성과를 측정한 뒤 다시 발견 단계로 순환한다.

이 네 단계는 애자일(Agile) 개발 주기와 짝을 이루는 경우가 많아, 정처산기 실무 문항에서 "UX 프로세스를 개발 생명주기(SDLC)에 어떻게 통합하는가"를 묻는 지문으로 등장하기도 한다.

## 4. 분류·종류·비교

### 4.1. UI와 UX의 대비

| 비교 관점 | UI (사용자 인터페이스) | UX (사용자 경험) |
| --- | --- | --- |
| 정의 | 사람과 시스템의 접점 | 사용 전·중·후의 모든 지각과 반응 |
| 관심 대상 | 버튼·아이콘·레이아웃·색상 | 목표 달성·만족도·감정·브랜드 |
| 주요 산출물 | 목업(Mock-up), 스타일 가이드 | 페르소나, 사용자 여정 지도, KPI |
| 대표 기법 | 시각 디자인, 레이아웃 설계 | 리서치, 인터뷰, 테스트, 분석 |
| 표준 | ISO 9241-11(사용성), WCAG | ISO 9241-210(인간 중심 설계) |
| 평가 지표 | 일관성·가독성·반응 속도 | 과업 성공률·CSAT·NPS·이탈률 |

### 4.2. UI 유형 비교

| 유형 | 입력 수단 | 장점 | 단점 | 대표 예 |
| --- | --- | --- | --- | --- |
| CLI | 키보드 텍스트 명령 | 자동화·경량·정확성 | 학습 곡선 가파름 | bash, PowerShell |
| GUI | 마우스·키보드 | 직관성·학습 용이 | 자원 소모·속도 제한 | Windows, macOS |
| NUI | 터치·제스처·펜 | 자연스러움·몰입감 | 오인식 가능성 | 스마트폰, 키오스크 |
| VUI | 음성 | 양손 자유·접근성 | 소음·사생활 문제 | AI 스피커, ARS |
| OUI | 센서·맥락 데이터 | 선제적 서비스 | 프라이버시·복잡성 | 스마트홈, IoT |

### 4.3. 사용성(ISO 9241-11) 3요소와 닐슨의 5요소

ISO 9241-11에서는 사용성(Usability)을 "특정 사용자가 특정 맥락에서 특정 목표를 **효과성(Effectiveness)**, **효율성(Efficiency)**, **만족도(Satisfaction)**" 세 축으로 달성할 수 있는 정도"로 정의한다. 이와 별도로 UX 분야의 권위자 제이콥 닐슨(Jakob Nielsen)은 사용성을 다섯 가지 하위 속성으로 세분화하였다. 정처산기 시험에서는 닐슨의 5요소가 거의 그대로 출제되므로 외워 두는 편이 안전하다.

| 닐슨 사용성 5요소 | 한국어 용어 | 핵심 질문 |
| --- | --- | --- |
| Learnability | 학습 용이성 | 처음 사용자가 얼마나 빨리 기본 과업을 완수할 수 있는가? |
| Efficiency | 효율성 | 숙련 사용자가 얼마나 빠르게 과업을 수행하는가? |
| Memorability | 기억 용이성 | 오랜만에 다시 쓸 때 사용법을 얼마나 쉽게 떠올릴 수 있는가? |
| Errors | 오류 | 오류가 얼마나 자주·얼마나 심각하게 발생하는가? 복구는 쉬운가? |
| Satisfaction | 만족도 | 사용한 뒤 기분이 좋은가? 다시 쓰고 싶은가? |

### 4.4. ISO 9241 기반 UI 설계 원칙 4대 원칙

정처산기 출제기준에서 가장 빈번하게 등장하는 네 가지 원칙은 다음과 같다.

| 설계 원칙 | 의미 | 구현 방안 |
| --- | --- | --- |
| 직관성(Intuitiveness) | 별도의 학습 없이도 사용 방법을 쉽게 이해할 수 있어야 한다. | 은유, 표준 아이콘, 일관된 레이아웃 |
| 유효성(Effectiveness) | 사용자가 원하는 목표를 정확하게 달성할 수 있어야 한다. | 명확한 피드백, 과업 지향 메뉴 |
| 학습성(Learnability) | 쉽게 배울 수 있고, 배운 내용을 오래 기억할 수 있어야 한다. | 온보딩 가이드, 점진적 노출 |
| 유연성(Flexibility) | 다양한 사용자·환경·과업에 적응할 수 있어야 한다. | 단축키, 개인화, 접근성 옵션 |

### 4.5. Nielsen 의 사용성 10 휴리스틱 (Heuristics)

제이콥 닐슨은 1994년 전문가가 UI를 평가할 때 참고하는 10가지 경험 법칙을 제안했다. "휴리스틱 평가(Heuristic Evaluation)" 라 불리는 사용성 평가 기법의 기준표로, 실무와 시험 양쪽에서 표준 체크리스트로 쓰인다.

| # | 휴리스틱 | 한국어 | 의미 |
|:---:|---|---|---|
| 1 | Visibility of system status | **시스템 상태의 가시성** | 사용자에게 현재 어떤 일이 일어나고 있는지 적절한 피드백을 즉시 제공한다. 로딩 스피너·진행바·상태 메시지 등. |
| 2 | Match between system and the real world | **시스템과 실세계의 일치** | 사용자가 익숙한 언어·개념·은유를 사용한다. 기술 용어 대신 업무 용어. |
| 3 | User control and freedom | **사용자 제어와 자유** | 실수한 작업을 쉽게 되돌릴 수 있도록 Undo·Redo·취소 경로를 제공한다. |
| 4 | Consistency and standards | **일관성과 표준** | 동일한 개념은 같은 단어·아이콘·위치로 표현한다. 플랫폼 관례를 따른다. |
| 5 | Error prevention | **오류 방지** | 오류가 발생할 상황 자체를 설계로 제거한다. 위험한 작업 전 확인 대화상자. |
| 6 | Recognition rather than recall | **기억보다 인식** | 사용자가 외우지 않아도 되도록 선택지·최근 항목·도움말을 눈앞에 둔다. |
| 7 | Flexibility and efficiency of use | **유연성과 사용 효율** | 초보자용 기본 경로와 전문가용 단축키·매크로를 동시 제공한다. |
| 8 | Aesthetic and minimalist design | **미학적이고 최소주의적인 설계** | 관련 없는 정보는 화면에 싣지 않는다. "적을수록 좋다". |
| 9 | Help users recognize, diagnose, and recover from errors | **오류 인식·진단·복구** | 오류 메시지는 평이한 언어로 문제를 설명하고 해결 방법을 제시한다. |
| 10 | Help and documentation | **도움말과 문서** | 이상적으로는 필요 없어야 하지만, 필요할 때 즉시 찾을 수 있어야 한다. |

**휴리스틱 평가 절차**: 3~5명의 평가자가 각자 독립적으로 UI 를 탐색하며 위 10 휴리스틱에 위반되는 지점을 목록화한다. 각 문제에 **심각도(Severity) 0~4** 를 매긴다(0 = 문제 아님, 4 = 재앙). 평가자 간 결과를 통합해 수정 우선순위를 정한다. 사용자 테스트(User Test) 보다 저렴하고 빠르지만, 실제 사용자의 행동을 대체하지는 못하므로 보완적으로 사용한다.

## 5. 상세 설명

### 5.1. 정보 설계(Information Architecture, IA)

**정보 설계(IA)** 는 서비스가 다루는 콘텐츠와 기능을 어떤 논리로 묶고, 어떤 이름을 붙이며, 어떤 순서로 배치할 것인가를 결정하는 작업이다. IA가 부실하면 아무리 화려한 UI도 "찾을 수 없는 기능"이 되기 때문에 UX의 뼈대라고 부른다. IA의 대표 산출물은 다음과 같다.

- **사이트맵(Sitemap)**: 계층 구조를 그린 트리 다이어그램. 최상위 섹션과 하위 페이지 사이의 부모-자식 관계를 보여 준다.
- **콘텐츠 인벤토리(Content Inventory)**: 서비스에 존재하는 페이지·문서·미디어를 표로 정리한 목록.
- **택소노미(Taxonomy)**: 콘텐츠를 분류하는 범주 체계. 카테고리, 태그, 필터가 모두 이에 속한다.
- **내비게이션 모델(Navigation Model)**: 글로벌 내비게이션·로컬 내비게이션·컨텍스트 내비게이션을 어떻게 조합할지 설계한다.

IA 설계 시 카드 소팅(Card Sorting)과 트리 테스트(Tree Test)가 자주 활용된다. 전자는 사용자가 주제를 스스로 묶어 보는 방법이고, 후자는 만들어진 구조에서 특정 정보를 찾을 수 있는지 검증하는 방법이다.

### 5.2. 와이어프레임·프로토타입·디자인 시스템

```mermaid
flowchart LR
    A[스케치] --> B[와이어프레임]
    B --> C[목업]
    C --> D[프로토타입]
    D --> E[실제 구현]
    F[디자인 시스템] -.->|가이드 제공| B
    F -.->|가이드 제공| C
    F -.->|가이드 제공| D
    F -.->|가이드 제공| E
```

- **와이어프레임(Wireframe)**: 색상과 이미지 없이 구조와 배치만을 선과 박스로 표현한 저충실도(Low-fidelity) 설계 문서이다. 이해관계자와 빠르게 구조를 논의할 때 사용한다.
- **목업(Mockup)**: 와이어프레임에 색·타이포그래피·아이콘·이미지를 입혀 실제 화면과 유사하게 만든 고충실도(High-fidelity) 정적 산출물이다.
- **프로토타입(Prototype)**: 사용자가 실제로 클릭·입력·이동해 볼 수 있도록 상호작용을 부여한 모형이다. 종이 프로토타입·디지털 프로토타입 모두 가능하며, Figma·Axure 같은 도구가 대표적이다.
- **디자인 시스템(Design System)**: 색상·타이포그래피·아이콘·컴포넌트·코드 스니펫·사용 규칙을 한 세트로 묶은 공용 자산. 대표 사례로 Google Material, Apple HIG(Human Interface Guidelines)가 있다. 디자인 시스템을 사용하면 화면 간 일관성이 보장되고, 개발 속도와 UI 테스트의 효율이 함께 오른다.

### 5.3. HTML 폼으로 본 UI 구성요소

입력 컨트롤·정보 컴포넌트·컨테이너를 하나의 HTML 폼 예시로 살펴보자. 아래 코드는 회원 가입 화면의 단순화된 구현이며, 각 UI 구성요소가 어떻게 매핑되는지 주석으로 표시하였다.

```html
<!-- 컨테이너: 카드 형태의 패널 -->
<section class="card signup-card" aria-labelledby="signup-title">
  <h2 id="signup-title">회원 가입</h2>

  <!-- 입력 컨트롤: 텍스트 필드 -->
  <label for="email">이메일</label>
  <input type="email" id="email" name="email" required
         placeholder="example@domain.com" autocomplete="email">

  <!-- 입력 컨트롤: 비밀번호 -->
  <label for="pw">비밀번호</label>
  <input type="password" id="pw" name="pw" minlength="8" required>

  <!-- 정보 컴포넌트: 진행 표시 -->
  <progress id="strength" max="100" value="30">비밀번호 강도 30%</progress>

  <!-- 입력 컨트롤: 체크박스 -->
  <label>
    <input type="checkbox" name="terms" required>
    이용약관에 동의합니다.
  </label>

  <!-- 입력 컨트롤: 버튼 -->
  <button type="submit">가입하기</button>

  <!-- 정보 컴포넌트: 실패 메시지 영역 -->
  <p class="error" role="alert" hidden>입력 값을 확인해 주세요.</p>
</section>
```

이 예시는 다음과 같은 설계 원칙을 따른다.

1. `label` 과 `for` 속성을 짝지어 **접근성(Accessibility)** 을 확보하고, 스크린 리더 사용자도 항목을 이해할 수 있도록 한다.
2. `type="email"`, `minlength` 와 같은 HTML5 제약(Constraint)을 활용해 **오류를 사전에 예방**한다(닐슨 사용성 5요소의 Errors).
3. `progress` 와 `role="alert"` 을 이용해 **즉각적인 피드백**을 제공한다. 피드백은 UI 설계 원칙 중 유효성과 직결된다.
4. `autocomplete` 속성을 통해 **학습성·효율성**을 높인다. 사용자는 반복 입력 부담이 줄어든다.

### 5.4. 와이어프레임 텍스트 설명 예시

이미지를 그리지 않고도 와이어프레임은 텍스트 형태로 충분히 공유 가능하다. 다음은 모바일 로그인 화면의 저충실도 와이어프레임을 텍스트로 설명한 예이다.

- 화면 상단(상단 영역, 높이 56px): 좌측에 "←" 뒤로 가기 아이콘, 중앙에 "로그인" 제목, 우측은 비움.
- 본문 상단(상단에서 120px 지점): 서비스 로고 이미지(가로 120px, 가운데 정렬).
- 본문 중앙: 입력 필드 2개를 세로로 배치. 위 필드는 "이메일" 플레이스홀더, 아래 필드는 "비밀번호" 플레이스홀더. 각 필드 높이 48px, 좌우 여백 24px.
- 비밀번호 필드 아래: 우측 정렬된 "비밀번호 찾기" 텍스트 링크.
- 본문 하단: "로그인" 1차 액션 버튼(가로 전체, 높이 52px). 아래 20px 간격으로 "회원 가입" 보조 링크.
- 화면 최하단(하단 영역): 안내 문구 "만 14세 미만은 가입이 제한됩니다."를 회색 작은 글자로 표시.

이 설명만으로도 개발자는 레이아웃을 구현할 수 있고, 기획자는 추가 규칙(예: 이메일 자동 완성, 오류 메시지 영역)을 덧붙일 수 있다. 와이어프레임이 텍스트로 정리되면 버전 관리 시스템(Git)에도 쉽게 저장되고, 이후 UI 테스트 케이스의 기초 자료로 활용된다.

### 5.5. 웹 접근성(Web Accessibility)과 WCAG 개요

웹 접근성은 장애 여부, 연령, 기기, 네트워크 환경에 관계없이 모든 사용자가 웹 콘텐츠에 동등하게 접근할 수 있도록 보장하는 원칙이다. 국제 표준으로는 W3C WAI가 제정한 **WCAG(Web Content Accessibility Guidelines)** 가 널리 쓰이며, 국내에서는 이를 기반으로 한 "한국형 웹 콘텐츠 접근성 지침(KWCAG)"이 적용된다. WCAG는 다음 네 가지 원칙(POUR)을 제시한다.

| 원칙 | 영문 | 핵심 의미 |
| --- | --- | --- |
| 인식의 용이성 | Perceivable | 모든 사용자가 콘텐츠를 인지할 수 있어야 한다. 대체 텍스트, 자막 등을 제공한다. |
| 운용의 용이성 | Operable | 모든 기능이 키보드만으로도 조작 가능해야 한다. 충분한 클릭 영역, 시간 제한 조절. |
| 이해의 용이성 | Understandable | 콘텐츠와 조작 방법이 예측 가능하고 일관적이어야 한다. |
| 견고성 | Robust | 다양한 보조 기술과 호환되어야 한다. 표준 HTML·ARIA 속성을 준수한다. |

적합성 수준은 A → AA → AAA 순으로 강화되며, 공공 웹사이트는 보통 AA 이상을 목표로 설계한다. UI 테스트(다음 세세항목) 단계에서 자동화 도구로 일부 WCAG 항목을 검증할 수 있지만, 대체 텍스트의 적절성 같은 의미적 평가는 사람의 검토가 필요하다.

### 5.6. 모바일 UX: 반응형과 적응형

스마트폰이 주 사용 기기가 되면서 UX 설계는 "데스크톱 우선"에서 "모바일 우선(Mobile First)"으로 이동하였다. 다양한 화면 크기를 다루는 방식은 크게 두 가지로 나뉜다.

- **반응형 웹(Responsive Web)**: 하나의 HTML·CSS·JS 소스를 유지하되, CSS 미디어 쿼리(`@media`)로 화면 너비에 따라 레이아웃이 유연하게 조정되도록 한다. 유지 보수가 쉽고 URL이 통일된다는 장점이 있다.
- **적응형 웹(Adaptive Web)**: 서버 또는 클라이언트에서 사용자 에이전트(User-Agent)와 뷰포트를 판별해 **미리 정의된 몇 개의 레이아웃** 중 하나를 선택하여 전송한다. 각 레이아웃을 정교하게 다듬을 수 있지만, 지원해야 하는 조합이 늘면 유지 보수 부담이 커진다.

모바일 UX에서 추가로 고려할 사항은 다음과 같다.

1. **손가락 크기**에 맞춘 최소 터치 영역(일반적으로 44×44 pt 이상).
2. 한 손 조작을 위한 **하단 탐색 바(Bottom Navigation)** 배치.
3. 화면 전환 시 과도한 애니메이션을 피하고, 결과를 즉시 확인할 수 있는 **지연 최소화**.
4. 데이터 절약을 위해 이미지 용량·API 호출 수를 최소화하는 **성능 중심 설계**.
5. 오프라인 상태에서도 일부 기능이 동작하도록 하는 **점진적 개선(Progressive Enhancement)**.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

정처산기 필기에서 UI/UX 개념은 아래와 같은 패턴으로 자주 출제된다.

1. **정의형 문항**: "UI와 UX의 차이점으로 가장 옳은 것은?"과 같이 정의와 관심 대상을 묻는 4지선다. 선택지에는 "UI는 시각 요소, UX는 경험 전체"와 유사한 표현이 정답으로 배치된다.
2. **분류형 문항**: CLI·GUI·NUI·VUI·OUI 중 하나의 정의를 묻거나, 특정 사례가 어떤 유형에 속하는지 고르게 한다. 사례는 "터치스크린 키오스크", "음성 비서", "쉘 스크립트" 등이 자주 쓰인다.
3. **구성요소 문항**: 입력 컨트롤·탐색·정보·컨테이너 네 범주 중 하나에 속하지 **않는** 위젯을 고르게 한다. "브레드크럼이 입력 컨트롤인가?"와 같은 오답 선지가 흔하다.
4. **원칙 연결형 문항**: 직관성·유효성·학습성·유연성, 그리고 닐슨 사용성 5요소(학습·효율·기억·오류·만족)를 사례와 매칭시킨다. 예: "단축키 제공은 어떤 원칙과 가장 가까운가?" → **효율성**.
5. **표준 인용 문항**: ISO 9241, WCAG의 핵심 개념과 번호를 간단하게 묻는다. "인간 중심 설계 표준은?" → **ISO 9241-210**.

시험 팁은 다음과 같다.

- 닐슨 5요소의 두문자어 **"학·효·기·오·만"** 을 외워 두면 순서 뒤섞기형 문항에 강해진다.
- UI 유형 5종은 "CLI → GUI → NUI → VUI → OUI" 순서로 발전했음을 기억하면 "OUI" 같은 생소한 용어도 맞출 수 있다.
- "UI ⊂ UX" 관계를 문장으로 외워 두면 정의형 문항에서 흔들리지 않는다.
- "사용성 3요소(효과성·효율성·만족도)" 와 "닐슨 5요소" 를 혼동하지 않도록 주의한다.

### 6.2. 실무 활용

현장에서 UI/UX 개념은 여러 직군이 공유하는 **공통 언어** 역할을 한다. 기획자는 IA와 사용자 여정을 정의하고, 디자이너는 디자인 시스템을 기반으로 와이어프레임·목업·프로토타입을 만들며, 프론트엔드 개발자는 이를 HTML/CSS/JavaScript 컴포넌트로 구현한다. QA 엔지니어는 구현 결과를 "사용성 원칙"과 "접근성 지침"에 비추어 점검하고, 발견된 결함은 `3_1_5_애플리케이션_결함_관리.md` 의 결함 관리 절차에 따라 등록·추적된다. 이후 실제 UI 검증 기법은 다음 세세항목 `3_2_2_UI_테스트_기법.md` 에서 다룬다.

UX 지표로는 과업 성공률(Task Success Rate), 과업 소요 시간(Time on Task), **시스템 사용성 척도(System Usability Scale, SUS)**, **고객 만족도(CSAT)**, **순추천지수(NPS, Net Promoter Score)** 가 대표적이다. 이 지표들은 UI 테스트 결과와 결합되어 개선 사항의 우선순위 결정에 활용된다.

**시스템 사용성 척도(SUS) 10문항** — John Brooke 가 1986년에 제안한 간단하고 검증된 사용성 설문이다. 각 문항을 1(강한 부정) ~ 5(강한 동의) 로 평가하며, 홀수 문항은 긍정형, 짝수 문항은 부정형으로 교차 배치해 편향을 줄인다. 최종 점수는 0~100 스케일로 변환되며 **70 이상이면 양호**, 80 이상이면 우수로 본다. 10문항은 다음과 같다.

1. 이 시스템을 자주 이용하고 싶다.
2. 이 시스템은 불필요하게 복잡하다.
3. 이 시스템은 쉽게 사용할 수 있다.
4. 이 시스템을 사용하려면 기술적 지원이 필요하다.
5. 이 시스템의 기능들은 잘 통합되어 있다.
6. 이 시스템은 일관성이 부족하다.
7. 대부분의 사람들은 이 시스템을 빠르게 배울 수 있을 것이다.
8. 이 시스템은 다루기가 번거롭다.
9. 이 시스템을 사용하는 데 자신이 있다.
10. 이 시스템을 사용하기 전에 많은 것을 학습해야 한다.

SUS 는 응답자 10명 정도만으로도 신뢰할 만한 결과를 낼 수 있고 산업 분야별 평균 점수 벤치마크(업계 평균 약 68점)가 공개되어 있어, 한 시스템의 개선 전후를 비교하는 데 특히 유용하다.

## 7. 자주 틀리는 점 · 암기 포인트

- **UI와 UX는 같은 개념이 아니다.** UI는 접점, UX는 경험 전체이다. "UI ⊂ UX" 관계를 기억하자.
- **NUI와 VUI를 혼동하지 말 것.** NUI는 신체 동작(터치·제스처·펜) 기반이고, VUI는 음성 기반이다. "터치 = NUI, 말 = VUI".
- **OUI는 맥락 인식 UI** 이다. 단순히 "유기적"이 아니라 **센서·환경 정보**를 기반으로 선제 대응한다는 점이 핵심이다.
- **구성요소 4분류**: 입력·탐색·정보·컨테이너. "입·탐·정·컨"으로 암기한다. 브레드크럼은 **탐색**, 툴팁은 **정보**, 모달은 **컨테이너**이다.
- **닐슨 사용성 5요소**: **학·효·기·오·만** (학습 용이·효율·기억 용이·오류·만족도). "학효기오만"으로 외운다.
- **ISO 9241의 두 얼굴**: ISO 9241-11은 **사용성 정의**, ISO 9241-210은 **인간 중심 설계 프로세스**. 숫자까지 묻는 문항도 있으니 구분하자.
- **WCAG POUR 4원칙**: 인식(Perceivable)·운용(Operable)·이해(Understandable)·견고(Robust). 영문 머릿글자 "POUR"로 외우면 순서가 고정된다.
- **와이어프레임 vs 프로토타입**: 와이어프레임은 **정적**, 프로토타입은 **상호작용 가능**. 고·저충실도는 색·이미지·타이포의 유무로 결정된다.
- **반응형 vs 적응형**: 반응형은 **한 소스, 유연한 레이아웃**, 적응형은 **서버 감지, 고정 레이아웃 선택**. 유지 보수가 쉬운 쪽은 반응형이다.

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 UI와 UX의 관계를 가장 정확하게 설명한 것은?

① UI와 UX는 완전히 같은 의미이며 용어만 다르다.  
② UX는 UI의 하위 요소이며 UI가 UX를 포함한다.  
③ UI는 사람과 시스템의 접점이며, UX는 그 접점을 포함한 사용 전·중·후의 경험 전체를 뜻한다.  
④ UI는 서버 측 구성이고, UX는 클라이언트 측 구성이다.

**[정답]** ③  
**해설:** UI는 사용자와 시스템 간의 접점을 의미하고, UX는 그 접점을 포함해 사용 전·중·후의 지각·반응까지 포괄한다. 따라서 "UI ⊂ UX"의 관계가 맞다. ①은 두 개념을 동일시한 오답이고, ②는 포함 관계를 뒤집은 오답이며, ④는 기술 스택 구분으로 본 왜곡된 설명이다.

### 문제 2 (4지선다)

다음 UI 유형 중 "터치스크린 기반 스마트폰의 제스처 조작"에 가장 잘 부합하는 것은?

① CLI (Command Line Interface)  
② GUI (Graphical User Interface)  
③ NUI (Natural User Interface)  
④ OUI (Organic User Interface)

**[정답]** ③  
**해설:** NUI는 사람이 일상에서 사용하는 자연스러운 동작(터치·제스처·펜·멀티터치)을 입력으로 받아들이는 인터페이스로, 스마트폰 터치스크린이 대표 예이다. CLI는 명령어 기반, GUI는 마우스·키보드 기반 시각 인터페이스, OUI는 맥락·센서 기반 선제형 인터페이스이다.

### 문제 3 (4지선다)

다음 중 UI 구성요소의 네 가지 범주(입력 컨트롤·탐색 컴포넌트·정보 컴포넌트·컨테이너)에 대한 예시로 옳지 **않은** 것은?

① 입력 컨트롤 — 체크박스(Checkbox)  
② 탐색 컴포넌트 — 브레드크럼(Breadcrumb)  
③ 정보 컴포넌트 — 툴팁(Tooltip)  
④ 컨테이너 — 라디오 버튼(Radio Button)

**[정답]** ④  
**해설:** 라디오 버튼은 여러 선택지 중 하나를 고르게 하는 **입력 컨트롤**에 속한다. 컨테이너의 대표 예는 패널(Panel), 카드(Card), 모달(Modal), 아코디언(Accordion), 사이드바(Sidebar) 등이다. 나머지 ①·②·③ 예시는 모두 올바르게 매칭된 설명이다.

### 문제 4 (4지선다)

닐슨(Jakob Nielsen)이 제시한 사용성(Usability) 5요소에 해당하지 **않는** 것은?

① 학습 용이성(Learnability)  
② 기억 용이성(Memorability)  
③ 확장성(Scalability)  
④ 만족도(Satisfaction)

**[정답]** ③  
**해설:** 닐슨의 사용성 5요소는 학습 용이성(Learnability), 효율성(Efficiency), 기억 용이성(Memorability), 오류(Errors), 만족도(Satisfaction)이다. 확장성(Scalability)은 시스템 아키텍처의 성능 특성이며 사용성 5요소에 포함되지 않는다.

### 문제 5 (약술형)

**문항:** 웹 접근성 표준인 WCAG의 네 가지 기본 원칙(POUR)을 나열하고, 각 원칙의 의미를 한 문장씩 서술하시오.

**[정답]**

- **인식의 용이성(Perceivable):** 모든 사용자가 콘텐츠의 정보를 인지할 수 있어야 하며, 이미지에는 대체 텍스트, 영상에는 자막 등을 제공해야 한다.
- **운용의 용이성(Operable):** 마우스를 쓸 수 없는 사용자를 위해 모든 기능이 키보드만으로도 조작 가능해야 하고, 시간 제한이 있을 경우 연장·해제 수단이 제공되어야 한다.
- **이해의 용이성(Understandable):** 텍스트와 조작 방식이 예측 가능하고 일관성을 유지해야 하며, 오류 발생 시 원인과 수정 방법을 명확히 안내해야 한다.
- **견고성(Robust):** HTML 표준과 WAI-ARIA 속성을 준수하여 다양한 보조 기술(스크린 리더, 음성 브라우저 등)과 안정적으로 호환되어야 한다.

## 9. 부록: 외부 권위자료 통합 (L3 보강)

본 §9 부록은 사용자 인터페이스(User Interface, UI)와 사용자 경험(User Experience, UX) 설계의 국제 표준·공식 권위 자료를 묶어 제시한다. 본문 §1~§8 이 닐슨의 5요소·ISO 9241·WCAG·UI 유형 5종·UX 프로세스를 "한국 정처산기 시험 범위" 기준으로 정리했다면, §9 부록은 같은 주제를 Mozilla Developer Network(MDN), Refactoring Guru, TTA 정보통신용어사전, Nielsen Norman Group, W3C WAI 의 원전 발췌를 통해 다시 한 번 교차 검증하고, Donald Norman(1988) 의 UX 용어 정립 이래 쌓여 온 방법론(Design Thinking · User-Centered Design · Lean UX · 5 Planes of UX)을 비교 표와 심화 박스로 재구성한다. 실무 프론트엔드 개발자(HTML/CSS/JavaScript)와 수험생 모두에게 신뢰할 만한 2차 근거로 활용되도록 설계했다.

### 9.1. 공식 spec · 권위자료 핵심 발췌

#### 9.1.1. MDN — HTML (HyperText Markup Language) 정의

> **MDN Web Docs — "HTML: HyperText Markup Language"** (developer.mozilla.org/en-US/docs/Web/HTML 발췌·번역)
>
> HTML(HyperText Markup Language)은 웹을 구성하는 가장 기본적인 빌딩 블록이다. 웹 콘텐츠의 의미와 구조(meaning and structure)를 정의한다. HTML 이외의 기술은 일반적으로 웹 페이지의 외형·표현(CSS) 또는 기능·동작(JavaScript)을 기술하는 데 사용된다. "Hypertext" 는 웹 페이지를 상호 연결하는 링크를 의미하며, 이는 웹의 근본 속성이다. HTML 은 "마크업(markup)" 을 사용해 텍스트·이미지·기타 콘텐츠를 브라우저 표시용으로 주석 처리하며, `<head>`·`<title>`·`<body>`·`<header>`·`<footer>`·`<article>`·`<section>`·`<nav>`·`<search>`·`<output>`·`<progress>` 등 수많은 시맨틱 요소를 제공한다.
>
> *원문: "HTML (HyperText Markup Language) is the most basic building block of the Web. It defines the meaning and structure of web content. ... HTML uses 'markup' to annotate text, images, and other content for display in a Web browser."*

본문 §5.3 의 회원 가입 폼 예시(`<section>`·`<label>`·`<input type="email">`·`<progress>`·`role="alert">`)는 MDN 이 강조한 "시맨틱 마크업"의 정확한 적용이다. `<label for="email">` 과 `<input id="email">` 의 짝, `<progress>` 의 피드백, `role="alert"` 의 라이브 리전(live region)은 모두 구조(structure)와 의미(meaning)를 명시해 접근성 트리(Accessibility Tree)에 올바르게 반영되도록 한다. HTML5 가 도입한 제약 검증(Constraint Validation API) — `required`·`type="email"`·`minlength`·`pattern` — 은 닐슨 휴리스틱 5번 "오류 방지(Error prevention)" 와 직결되며, JavaScript 없이도 클라이언트 측 유효성 검증을 가능하게 한다 [MDN — HTML].

#### 9.1.2. MDN — CSS (Cascading Style Sheets) 정의

> **MDN Web Docs — "CSS: Cascading Style Sheets"** (developer.mozilla.org/en-US/docs/Web/CSS 발췌·번역)
>
> CSS(Cascading Style Sheets)는 HTML 또는 XML(SVG·MathML·XHTML 등 XML 방언 포함)로 작성된 문서의 표현(presentation)을 기술하는 스타일시트 언어이다. CSS 는 화면·용지·음성·기타 미디어상에서 요소가 어떻게 렌더링되는지를 기술한다. CSS 는 W3C 규격에 따라 웹 브라우저 전반에 표준화되어 있으며, CSS 1·2.1·3 같은 통합 버전은 더 이상 존재하지 않고 개별 모듈(Color Module Level 5, Flexible Box, Grid, Media Queries 등)이 각자의 버전(level)을 갖는다. 핵심 기능으로는 **특이성(specificity)**, **상속(inheritance)**, **캐스케이드(cascade)**, **박스 모델(Box Model)**, **미디어·컨테이너 쿼리(Media / Container Queries)**, **Flex / Grid 레이아웃**, **애니메이션·트랜지션·변환(Animations / Transitions / Transforms)** 이 포함된다.
>
> *원문: "Cascading Style Sheets (CSS) is a stylesheet language used to describe the presentation of a document written in HTML or XML ... CSS describes how elements should be rendered on screen, on paper, in speech, or on other media."*

본문 §5.6 의 **반응형 웹(Responsive Web)** 이 "CSS 미디어 쿼리 `@media` 로 화면 너비에 따라 레이아웃을 조정" 한다고 설명했는데, MDN 은 이를 CSS 의 핵심 guides 섹션에 "Media and container queries" 로 명시한다. 2020 년대 이후에는 **컨테이너 쿼리(`@container`)** 가 추가되어, 뷰포트(viewport) 너비가 아닌 **부모 컨테이너 너비** 기준으로 자식 요소의 레이아웃을 결정할 수 있게 되었다 — 이는 UI 컴포넌트의 재사용성을 크게 높였다. **Flex / Grid** 는 2015~2017 년 표준화되며 사실상 모바일 퍼스트(Mobile First) 반응형 설계의 기반이 되었다 [MDN — CSS].

#### 9.1.3. MDN — JavaScript 언어 정의

> **MDN Web Docs — "JavaScript"** (developer.mozilla.org/en-US/docs/Web/JavaScript 발췌·번역)
>
> JavaScript(JS)는 일급 함수(first-class functions)를 지원하는 경량·인터프리트(또는 just-in-time 컴파일) 프로그래밍 언어이다. 웹 페이지용 스크립팅 언어로 가장 잘 알려져 있지만 Node.js·Apache CouchDB·Adobe Acrobat 등 비(非) 브라우저 환경에서도 널리 사용된다. JavaScript 는 **프로토타입 기반(prototype-based)**, **가비지 컬렉션(garbage-collected)**, **동적(dynamic)** 언어이며 명령형·함수형·객체 지향(Object-Oriented) 등 여러 패러다임을 지원한다. 표준은 ECMAScript Language Specification (ECMA-262) 과 ECMAScript Internationalization API (ECMA-402) 이다. Java 프로그래밍 언어와 혼동하지 말 것 — 이름은 비슷하나 문법·의미·용도가 전혀 다르다.
>
> *원문: "JavaScript (JS) is a lightweight interpreted (or just-in-time compiled) programming language with first-class functions. ... JavaScript is a prototype-based, garbage-collected, dynamic language, supporting multiple paradigms such as imperative, functional, and object-oriented."*

UI 관점에서 JavaScript 는 **상호작용(Interactivity)** 과 **상태 관리(State Management)** 의 엔진이다. 본문 §5.3 의 폼에서 `role="alert"` 영역을 JavaScript 로 토글해 실시간 오류 피드백을 제공하는 패턴은 MDN 의 "Asynchronous JavaScript" 와 "Client-side web APIs" 가이드가 기반이 된다. 최신 프레임워크(React·Vue·Svelte)는 JavaScript 의 **클로저(Closures)**, **프로토타입 체인(Prototype Chain)**, **이벤트 루프(Event Loop)** 위에 컴포넌트 모델을 쌓아 올린 결과물이다 [MDN — JavaScript].

#### 9.1.4. Refactoring Guru — Design Patterns 정의

> **Refactoring Guru — "Design Patterns"** (refactoring.guru/design-patterns 발췌·번역)
>
> 디자인 패턴(Design Patterns)은 소프트웨어 설계에서 자주 나타나는 공통 문제에 대한 전형적(typical) 해결책이다. 각 패턴은 당신의 코드 안에서 특정 설계 문제를 해결하기 위해 맞춤화(customize)할 수 있는 청사진(blueprint)과 같다. 패턴은 복잡성·상세 수준·적용 범위에 따라 다르며, 의도(intent)에 따라 **생성(Creational)**, **구조(Structural)**, **행위(Behavioral)** 세 그룹으로 분류된다. 패턴은 팀원 간 소통을 효율화하는 **공통 언어(common language)** 를 제공하며, 22 개의 고전 GoF(Gang of Four) 패턴 카탈로그가 널리 알려져 있다.
>
> *원문: "Design patterns are typical solutions to common problems in software design. Each pattern is like a blueprint that you can customize to solve a particular design problem in your code."*

UI 컴포넌트 아키텍처에서 자주 쓰이는 디자인 패턴은 다음과 같다. **Observer(관찰자)** — 데이터 바인딩(data binding)과 이벤트 구독 모델의 기반으로, React 의 `useState`/`useEffect`, Vue 의 reactivity system, RxJS 의 Observable 이 모두 이 패턴의 구현이다. **Command(명령)** — Undo/Redo 기능, 사용자 액션 로깅, 매크로 실행(닐슨 휴리스틱 3번 "User control and freedom")의 기반이다. **Composite(복합체)** — 트리 구조 UI(메뉴·내비게이션·폴더 뷰)를 균일한 인터페이스로 처리한다. **Strategy(전략)** — 같은 UI 컴포넌트가 런타임에 다른 레이아웃·검증 규칙을 선택하도록 한다. **MVC(Model-View-Controller)** · **MVVM(Model-View-ViewModel)** · **MVP(Model-View-Presenter)** 는 UI 와 비즈니스 로직을 분리하는 아키텍처 패턴의 대표 예이다 [Refactoring Guru — Design Patterns], [GeeksforGeeks — Software Design Patterns].

#### 9.1.5. GeeksforGeeks — Design Pattern 특성 요약

> **GeeksforGeeks — "Software Design Patterns"** (geeksforgeeks.org/software-design-patterns/ 발췌·번역)
>
> 디자인 패턴은 재사용 가능한(reusable) 해결책으로서 객체 생성(Creational)·구조(Structural)·행위(Behavioral) 관련 문제를 해결한다. 주요 특성은 **재사용성(Reusability)**, **표준화(Standardization, 공통 용어)**, **효율성(Efficiency, 반복 문제의 검증된 해법)**, **유연성(Flexibility, 다양한 시나리오 적응)** 네 가지이다. 고급 주제로는 SOLID 원칙·DRY(Don't Repeat Yourself)·KISS(Keep It Simple, Stupid)·YAGNI(You Aren't Gonna Need It)·Dependency Injection·Composition vs Inheritance·Event-Driven Architecture·CQRS·Event Sourcing·Repository Pattern·MVC 가 포함된다.
>
> *원문: "Design patterns are reusable solutions to common software design problems that help developers build cleaner and more maintainable systems. They act as templates for solving issues related to object creation, structure, and behavior."*

UI/UX 설계에서 SOLID 의 S(Single Responsibility) 는 "하나의 컴포넌트는 하나의 책임만 진다" 로 해석된다 — `<Button>` 컴포넌트는 시각 표현만 담당하고, 클릭 후 비즈니스 로직은 상위로 위임한다. O(Open/Closed) 는 "기존 컴포넌트를 수정하지 않고 확장" — 테마(theme) prop 주입, 슬롯(slot) 패턴이 이에 해당한다. DRY 는 디자인 시스템(Design System)의 존재 이유 그 자체이다 — 동일한 버튼 스타일을 여러 화면에 복붙하지 않고, 공용 `<Button>` 을 재사용한다 [GeeksforGeeks — Design Patterns].

#### 9.1.6. TTA 정보통신용어사전 — 사용자 경험(UX) 정의

> **TTA 정보통신용어사전 — "사용자 경험(User Experience, UX)"** (terms.tta.or.kr, word_seq 059261-1 발췌)
>
> 사용자가 어떤 시스템, 제품 혹은 서비스를 직간접적으로 이용하면서 느끼고 생각하게 되는 총체적 경험. 단순히 기능이나 절차상의 만족뿐 아니라 전반적으로 지각 가능한 모든 면에서 사용자가 참여, 사용, 관찰하고 상호 교감을 통해서 알 수 있는 가치 있는 경험이다. 긍정적 사용자 경험의 창출은 산업 디자인, 소프트웨어 공학, 마케팅 및 경영학의 주요 과제이며 이는 사용자의 니즈(needs)의 만족, 브랜드의 충성도 향상, 시장에서의 성공을 가져다 줄 수 있는 주요 사항이다.

TTA 정의는 본문 §1 의 ISO 9241-210 정의("제품·시스템·서비스의 사용 또는 예상된 사용으로부터 발생하는 사람의 지각과 반응")와 맥을 같이하되, "직간접적 이용", "총체적 경험", "브랜드 충성도·시장 성공" 을 강조한다. 실무에서 UX 는 단순히 화면 디자인이 아니라 **산업 디자인(Industrial Design) + 소프트웨어 공학(Software Engineering) + 마케팅 + 경영학** 의 교차 영역이며, 따라서 KPI 로 순추천지수(NPS)·고객만족도(CSAT)·시스템 사용성 척도(SUS)·과업 성공률(Task Success Rate) 이 함께 관리된다 [TTA — 사용자 경험].

### 9.2. 표준·관용·Best Practice — Nielsen 10 Heuristics · ISO 9241 · WCAG 심화

본 절은 본문 §4.5 의 닐슨 10 휴리스틱, §4.3 의 ISO 9241-11 사용성 3요소, §5.5 의 WCAG POUR 4 원칙을 권위 출처(Nielsen Norman Group, ISO, W3C WAI)의 원전 수준으로 한 번 더 해설한다.

#### 9.2.1. Nielsen Norman Group — 10 Usability Heuristics 확장 해설

제이콥 닐슨(Jakob Nielsen)은 1990년 Rolf Molich 와 공동으로 초기 9 개 휴리스틱을 발표하고, 1994년 저서 *"Usability Engineering"* 에서 현재의 10 개 목록으로 확정했다. 2020년 NN/g(Nielsen Norman Group) 공식 페이지 개편에서도 원본 10 항목은 그대로 유지되었으며, 각 항목에 대한 현대 예시·안티패턴이 보강되었다. 본문 §4.5 에서 나열한 10 항목에 대한 NN/g 공식 해석을 요약하면 다음과 같다.

- **H1. Visibility of system status(시스템 상태 가시성)** — "The system should always keep users informed about what is going on, through appropriate feedback within reasonable time." 합리적 시간 내에 적절한 피드백을 준다. 지연 0.1 초 이내는 "즉각", 1 초 이내는 "방해 없음", 10 초 초과는 진행바(Progress Bar) 필수.
- **H2. Match between system and the real world(현실 세계와의 일치)** — 사용자 모국어·업무 용어·익숙한 은유 사용. "파일 저장" 대신 "디스크에 바이트 플러시" 같은 기술 용어 금지.
- **H3. User control and freedom(사용자 통제·자유)** — "Emergency exit" 제공: Undo/Redo, 취소(Cancel), 닫기(Close), 뒤로(Back). Command 패턴(§9.1.4)의 실무 구현.
- **H4. Consistency and standards(일관성·표준)** — 동일 개념은 같은 단어·아이콘·위치. 플랫폼 관례(Apple HIG · Material Design) 존중.
- **H5. Error prevention(오류 방지)** — 슬립(slip, 부주의) 과 미스테이크(mistake, 오해)를 모두 막는다. 확인 대화상자(Confirmation Dialog), 제약 검증(Constraint Validation), 위험한 버튼은 파괴적 색상(빨강).
- **H6. Recognition rather than recall(기억보다 인식)** — 작업 기억(working memory) 부하 최소화. 최근 항목·자동 완성·선택 목록 제공.
- **H7. Flexibility and efficiency of use(유연성·효율성)** — 초보자용 기본 경로 + 전문가용 단축키·매크로·개인화 동시 제공.
- **H8. Aesthetic and minimalist design(미학·최소주의)** — "No irrelevant information" — 관련 없는 정보는 제거. 모든 픽셀이 목적을 가져야 한다.
- **H9. Help users recognize, diagnose, and recover from errors(오류 인식·진단·복구)** — 오류 코드 대신 평이한 한국어로 문제·원인·해결책 제시. "500 Internal Server Error" 가 아니라 "일시적인 문제가 발생했습니다. 1분 뒤 다시 시도해 주세요."
- **H10. Help and documentation(도움말·문서)** — 이상적으로는 필요 없어야 하지만, 필요할 땐 즉시 접근 가능. 컨텍스트 민감 도움말(Context-sensitive help), 검색 가능한 FAQ.

**심각도 등급(Severity Rating) 0~4** 은 NN/g 가 제시한 공식 척도이다 — 0(문제 아님), 1(미적 문제, 우선순위 낮음), 2(사소한 사용성 문제), 3(중대한 사용성 문제, 높은 우선순위), 4(재앙, 제품 출시 전 반드시 수정). 평가자 3~5 명이 독립 평가 후 심각도 평균을 내어 수정 우선순위를 결정한다 [Nielsen — 10 Usability Heuristics (1994)].

#### 9.2.2. ISO 9241 패밀리 — Usability 와 Human-Centred Design

ISO 9241 는 "Ergonomics of human-system interaction" 을 다루는 400 번대 이상의 하위 파트(part)로 구성된 방대한 표준군이다. 정처산기 범위에서 핵심이 되는 두 파트는 다음과 같다.

- **ISO 9241-11:2018 "Usability: Definitions and concepts"** — 사용성(Usability)을 "specified users achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use" 로 정의한다. 즉 **효과성(Effectiveness, 목표 달성의 정확성·완전성)**, **효율성(Efficiency, 투입 자원 대비 결과)**, **만족도(Satisfaction, 사용자의 편안함·긍정적 태도)** 세 축이다. 2018 년 개정판은 사용자(User) 정의를 "개인 + 조직"으로 확장했고, 사용 맥락(Context of use) = 사용자 + 과업 + 장비 + 환경(물리·사회·조직) 로 명시했다.
- **ISO 9241-210:2019 "Human-centred design for interactive systems"** — 인간 중심 설계(Human-Centred Design, HCD) 프로세스의 6 원칙을 정의한다. ① 사용자·과업·환경의 명시적 이해에 기반. ② 설계·개발 전체에 사용자 참여. ③ 사용자 중심 평가(user-centred evaluation)로 설계를 주도·개선. ④ 반복(iterative) 프로세스. ⑤ 전체 사용자 경험을 다룸. ⑥ 다학제(multi-disciplinary) 팀 구성. HCD 프로세스 4 활동: Plan(계획) → Understand and specify context of use(사용 맥락 이해) → Specify user requirements(사용자 요구사항 명시) → Produce design solutions(설계 해법 생성) → Evaluate designs against requirements(요구사항 대비 평가) → Meet user requirements(요구사항 충족) — 반복.

시험 함정: "ISO 9241-11 = 인간 중심 설계" 는 **오답**. 인간 중심 설계는 **ISO 9241-210** 이다. 숫자 뒤 자리(`-11` vs `-210`)를 반드시 구분해야 한다 [ISO 9241-11:2018], [ISO 9241-210:2019].

#### 9.2.3. W3C WAI — WCAG 2.1/2.2 와 POUR 심화

**WCAG(Web Content Accessibility Guidelines)** 는 W3C WAI(Web Accessibility Initiative)가 제정한 웹 접근성 표준이다. 2008 년 WCAG 2.0, 2018 년 WCAG 2.1(모바일·저시력 사용자 13개 새 성공 기준 추가), 2023 년 WCAG 2.2(9 개 새 성공 기준 추가)로 진화했다. **POUR(Perceivable·Operable·Understandable·Robust)** 4 원칙 각각에 **지침(Guideline)** 이 소속되고, 지침 아래 **성공 기준(Success Criterion)** 이 A · AA · AAA 세 등급으로 배치된다. 공공 웹사이트는 AA, 인터랙티브 콘텐츠 일부는 AAA 가 권장된다.

대표적인 성공 기준 예시는 다음과 같다.

- **SC 1.1.1 Non-text Content(A)** — 모든 비(非) 텍스트 콘텐츠는 대체 텍스트(alt text) 제공.
- **SC 1.4.3 Contrast (Minimum)(AA)** — 텍스트와 배경의 명암비 4.5:1 이상(큰 글자는 3:1).
- **SC 1.4.11 Non-text Contrast(AA, 2.1 신규)** — UI 컴포넌트·그래픽도 3:1 명암비.
- **SC 2.1.1 Keyboard(A)** — 모든 기능이 키보드로 조작 가능.
- **SC 2.4.7 Focus Visible(AA)** — 키보드 포커스가 시각적으로 식별 가능.
- **SC 2.5.8 Target Size (Minimum)(AA, 2.2 신규)** — 터치 타깃 최소 24×24 CSS 픽셀.
- **SC 3.2.1 On Focus(A)** — 포커스 시 예기치 않은 컨텍스트 변화 금지.
- **SC 3.3.7 Redundant Entry(A, 2.2 신규)** — 같은 정보를 다시 입력 요구하지 않음.
- **SC 4.1.2 Name, Role, Value(A)** — UI 컴포넌트의 이름·역할·값을 보조 기술이 읽을 수 있어야 함(ARIA 속성).

한국에서는 이를 기반으로 **한국형 웹 콘텐츠 접근성 지침(KWCAG) 2.2** 가 국가표준(KS X OT0003)으로 제정되었고, **장애인 차별 금지 및 권리 구제 등에 관한 법률(장차법)** 에 따라 공공기관 웹사이트는 의무 준수 대상이다 [W3C WAI — WCAG 2.1], [W3C WAI — WCAG 2.2], [KWCAG 2.2].

### 9.3. UX 방법론 비교 — Design Thinking · UCD · Lean UX · 5 Planes

UX 디자인의 프로세스 프레임워크는 시대와 학파에 따라 여러 형태로 발전했다. 아래 표는 정처산기 범위를 넘어 실무에서 자주 거론되는 네 가지 주요 방법론을 비교한다.

| 비교 관점 | Design Thinking(디자인 씽킹) | UCD(User-Centered Design, 사용자 중심 설계) | Lean UX(린 UX) | 5 Planes of UX(5 계층 모델) |
| --- | --- | --- | --- | --- |
| 제안자·연도 | Stanford d.school · IDEO(Tim Brown, 2009) | Donald Norman(1986) · ISO 9241-210 | Jeff Gothelf & Josh Seiden(2013) | Jesse James Garrett(2002, *The Elements of User Experience*) |
| 핵심 단계 | Empathize → Define → Ideate → Prototype → Test | 사용 맥락 이해 → 요구사항 명시 → 설계 생성 → 평가(반복) | Think → Make → Check(MVP → 측정 → 학습) | Strategy → Scope → Structure → Skeleton → Surface |
| 강조점 | 인간 공감(Empathy), 발산·수렴 | ISO 9241-210 준수, 사용자 참여 | 최소 기능 제품(MVP), 가설 검증, 페어링 | 추상 → 구체의 5 계층, UI 가 최상층 "Surface" |
| 산출물 | 공감 지도(Empathy Map), 페르소나, 여정 지도, 프로토타입 | 페르소나, 시나리오, 사용성 테스트 보고서, 설계 사양 | 가설 캔버스, MVP, 학습 로그 | 전략 비전, 기능 요구, 와이어프레임, 비주얼 목업 |
| 개발 방법론 궁합 | 탐색·신제품(Discovery) | 워터폴·V-모델·애자일 모두 | 애자일·스크럼·Lean Startup | 모든 방법론, 구조 도식화용 |
| 대표 도구 | 포스트잇, 화이트보드, Miro | 사용성 랩, 아이트래커, 설문 | Trello, 칸반, 가설 카드 | 사이트맵, 와이어프레임 툴(Figma, Axure) |
| 한계 | 정량 검증 약함 | 느린 사이클, 문서 과다 | 리서치 깊이 얕아질 수 있음 | 프로세스라기보다 사고 모델 |

표 해석: 네 방법론은 대체재라기보다 **상호 보완재**이다. 실무에서는 Discovery 단계에 Design Thinking 을 쓰고, 사용자 리서치·사용성 테스트는 UCD 원칙을 따르며, 실제 개발 이터레이션은 Lean UX 로 돌리고, 전체 아키텍처 설명은 5 Planes 로 한다. 정처산기 시험에서는 **"UX 5계층의 최상층 = Surface(UI)"**, **"ISO 9241-210 = 인간 중심 설계 = UCD 프로세스"**, **"Design Thinking 5 단계의 첫 단계 = 공감(Empathize)"** 같은 용어 매칭을 자주 묻는다 [Garrett 2002 — The Elements of User Experience], [Brown 2009 — Change by Design], [Gothelf & Seiden 2013 — Lean UX], [Norman 1988 — The Design of Everyday Things].

### 9.4. 신규 Mermaid 다이어그램

#### 9.4.1. Design Thinking 5 단계 프로세스

디자인 씽킹(Design Thinking)은 Stanford d.school 과 IDEO 가 체계화한 문제 해결 프레임워크로, 공감·정의·아이디어·프로토타입·테스트의 5 단계를 반복한다. 각 단계는 이전 단계로 되돌아갈 수 있는 비선형(non-linear) 구조를 가진다. 본문 §3.4 의 더블 다이아몬드 모델과 짝을 이루어 자주 사용된다.

```mermaid
flowchart LR
    E["① 공감(Empathize)"] --> D["② 정의(Define)"]
    D --> I["③ 아이디어(Ideate)"]
    I --> P["④ 프로토타입(Prototype)"]
    P --> T["⑤ 테스트(Test)"]
    T -.->|"발견 후 재진입"| E
    T -.->|"문제 재정의"| D
    P -.->|"새 아이디어"| I
    E -.-> E1["사용자 인터뷰·관찰·섀도잉"]
    D -.-> D1["페르소나·문제 진술문"]
    I -.-> I1["브레인스토밍·HMW 질문"]
    P -.-> P1["종이·디지털 프로토타입"]
    T -.-> T1["사용성 테스트·A/B 실험"]
```

디자인 씽킹의 핵심은 "사용자와의 공감"을 출발점으로 삼는다는 점이다. ① 공감 단계에서 인터뷰·섀도잉·관찰로 사용자의 진짜 문제를 발견하고, ② 정의 단계에서 페르소나와 문제 진술문(Problem Statement, "POV")으로 압축하며, ③ 아이디어 단계에서 "How Might We(HMW)" 질문을 던져 해결안을 발산한다. ④ 프로토타입과 ⑤ 테스트는 종이 프로토타입부터 디지털 목업까지 빠르게 만들고 검증하며, 테스트 결과는 앞 단계로 되돌아가는 피드백이 된다 [IDEO — Design Thinking], [Stanford d.school — Bootcamp Bootleg].

#### 9.4.2. Nielsen 10 Usability Heuristics 매핑

본문 §4.5 의 10 휴리스틱을 UI 설계 대상(피드백 제공·오류 처리·학습 지원·일관성)의 네 갈래로 묶어 보면 각 휴리스틱이 어떤 설계 결정에 직접 영향을 주는지 한눈에 파악할 수 있다.

```mermaid
flowchart TD
    N["Nielsen 10 Heuristics(1994)"] --> F["피드백·가시성"]
    N --> E["오류 관련"]
    N --> L["학습·기억"]
    N --> C["일관성·미학"]

    F --> H1["H1: 시스템 상태 가시성"]
    F --> H10["H10: 도움말·문서"]

    E --> H3["H3: 사용자 제어·자유(Undo)"]
    E --> H5["H5: 오류 방지"]
    E --> H9["H9: 오류 인식·진단·복구"]

    L --> H2["H2: 실세계 일치"]
    L --> H6["H6: 기억보다 인식"]
    L --> H7["H7: 유연성·효율"]

    C --> H4["H4: 일관성·표준"]
    C --> H8["H8: 미학·최소주의"]
```

분류는 배타적이지 않다. 예컨대 H3(사용자 제어) 는 "오류 회복" 관점에서도 중요하지만, "자유로운 전문가 사용(H7 효율성)" 관점에서도 해석될 수 있다. 휴리스틱 평가(Heuristic Evaluation) 를 수행할 때 3~5명의 평가자가 이 매트릭스에 위반 사례를 모으고 심각도(Severity 0~4)를 매긴 뒤 중복 제거·우선순위화를 거친다 [Nielsen Norman Group — 10 Heuristics].

#### 9.4.3. WCAG 2.1 POUR 4 원칙과 성공 기준 구조

WCAG 는 원칙(Principle) → 지침(Guideline) → 성공 기준(Success Criterion, A/AA/AAA) 의 3 계층 구조이다. 아래 다이어그램은 POUR 각 원칙 아래의 대표 지침과 적합성 등급을 요약한다.

```mermaid
flowchart TD
    WCAG["WCAG 2.1/2.2"] --> P["인식의 용이성(Perceivable)"]
    WCAG --> O["운용의 용이성(Operable)"]
    WCAG --> U["이해의 용이성(Understandable)"]
    WCAG --> R["견고성(Robust)"]

    P --> P1["1.1 대체 텍스트(alt)"]
    P --> P2["1.3 적응 가능(의미 구조)"]
    P --> P3["1.4 구별 가능(명암비 4.5:1)"]

    O --> O1["2.1 키보드 접근(Keyboard)"]
    O --> O2["2.4 탐색 가능(Focus Visible)"]
    O --> O3["2.5 입력 방식(Target Size 24px)"]

    U --> U1["3.1 읽기 가능(lang)"]
    U --> U2["3.2 예측 가능(On Focus)"]
    U --> U3["3.3 입력 지원(Error Messages)"]

    R --> R1["4.1 호환 가능(Name/Role/Value)"]
```

POUR 각 원칙은 실제 측정 가능한 성공 기준으로 구체화되며, 자동화 도구(axe DevTools, WAVE, Lighthouse)가 자동으로 검증할 수 있는 항목과 사람의 판단이 필요한 항목으로 나뉜다. 예를 들어 1.4.3 명암비는 도구가 정확히 계산하지만, 1.1.1 의 대체 텍스트 **적절성**(단순히 존재 여부가 아니라 **의미 등가성**)은 사람이 평가해야 한다 [W3C WAI — WCAG 2.1], [KWCAG 2.2].

#### 9.4.4. UX 5 Planes — 전략에서 표층까지

Jesse James Garrett 의 *The Elements of User Experience*(2002) 는 UX 를 5 개의 추상 계층으로 설명한다. 본문 §3.1 의 다이어그램을 더 상세한 구성 요소와 함께 재구성하면 다음과 같다.

```mermaid
flowchart TD
    subgraph Plane5["⑤ Surface Plane(표층) — UI"]
        S1["시각 디자인(Visual Design)"]
        S2["타이포그래피·색상·아이콘"]
    end
    subgraph Plane4["④ Skeleton Plane(뼈대)"]
        SK1["인터페이스 디자인"]
        SK2["내비게이션 디자인"]
        SK3["정보 디자인"]
    end
    subgraph Plane3["③ Structure Plane(구조)"]
        ST1["상호작용 디자인"]
        ST2["정보 아키텍처(IA)"]
    end
    subgraph Plane2["② Scope Plane(범위)"]
        SC1["기능 명세"]
        SC2["콘텐츠 요구사항"]
    end
    subgraph Plane1["① Strategy Plane(전략)"]
        STR1["사용자 요구"]
        STR2["제품·비즈니스 목표"]
    end

    Plane1 --> Plane2 --> Plane3 --> Plane4 --> Plane5
    Plane5 --> UX["최종 사용자 경험(UX)"]
```

각 계층은 아래 계층의 제약 하에서 결정된다 — "뼈대" 를 아무리 잘 설계해도 "전략" 이 불분명하면 무의미하다. Garrett 은 이를 두고 "The user experience development process is all about ensuring that no aspect of the user's experience with your product happens without your conscious, explicit intent(사용자 경험 개발 프로세스의 핵심은, 사용자 경험의 어떤 측면도 **의식적·명시적 의도 없이** 일어나지 않도록 보장하는 것)" 라고 했다 [Garrett 2002 — The Elements of User Experience].

#### 9.4.5. 프론트엔드 UI 구현 스택 — HTML · CSS · JS · 디자인 패턴

실무 UI 는 HTML 구조(§9.1.1), CSS 표현(§9.1.2), JavaScript 상호작용(§9.1.3), 그리고 디자인 패턴(§9.1.4)이 층층이 쌓여 완성된다. 아래는 브라우저 UI 의 렌더링 파이프라인과 그 위에 올라가는 아키텍처 패턴의 관계를 도식화한 것이다.

```mermaid
flowchart LR
    HTML["HTML(구조·시맨틱)"] --> DOM["DOM 트리"]
    CSS["CSS(표현·레이아웃)"] --> CSSOM["CSSOM 트리"]
    DOM --> RT["Render Tree"]
    CSSOM --> RT
    RT --> L["Layout(Reflow)"]
    L --> P["Paint"]
    P --> CP["Composite"]
    CP --> SC["화면(Screen)"]

    JS["JavaScript(상호작용·상태)"] -.->|"DOM 조작"| DOM
    JS -.->|"스타일 변경"| CSSOM
    JS -.->|"이벤트 처리"| EV["Event Loop"]

    PAT["디자인 패턴(Observer / MVC / MVVM)"] -.->|"상태 동기화"| JS
    DS["디자인 시스템(Material / HIG)"] -.->|"컴포넌트·토큰"| HTML
    DS -.->|"컴포넌트·토큰"| CSS
```

렌더링 파이프라인(DOM → CSSOM → Render Tree → Layout → Paint → Composite)에서 **리플로우(Reflow, Layout)** 가 가장 비싼 연산이므로, UI 성능 최적화는 불필요한 리플로우를 피하는 데 집중된다 — `transform`·`opacity` 기반 애니메이션(Composite 레이어만 변경), `will-change` 힌트, 가상 스크롤(Virtual Scrolling) 등. MVC·MVVM 패턴은 JS 가 DOM·CSSOM 을 효율적으로 동기화하도록 돕고, 디자인 시스템은 HTML·CSS 레이어에 재사용 가능한 컴포넌트와 디자인 토큰(Design Token)을 주입한다 [MDN — HTML], [MDN — CSS], [MDN — JavaScript], [Refactoring Guru — MVC].

### 9.5. 심화 박스

#### 💡 심화: Donald Norman 과 "UX" 용어의 탄생

도널드 노먼(Donald A. Norman)은 인지과학자이자 인지 심리학자로, 1988년 저서 *The Design of Everyday Things*(원제 *The Psychology of Everyday Things*)에서 "사용자 중심 설계(User-Centered Design)" 라는 용어를 정립하고 **어포던스(Affordance)**, **시그니파이어(Signifier)**, **매핑(Mapping)**, **피드백(Feedback)**, **제약(Constraint)** 이라는 설계 5 원칙을 제시했다. 그는 1993년 Apple 에 합류해 "User Experience Architect" 직함을 처음 사용했고, 이후 "UX" 라는 약어가 학계와 업계 전반에 퍼졌다.

노먼의 핵심 통찰은 "**사용자가 제품 사용에서 겪는 실수는 대부분 사용자의 무능 때문이 아니라, 제품 설계의 결함 때문이다**" 라는 것이다. 당기는 문인데 밀어야 하는 "노먼 문(Norman Door)" 은 이 개념의 상징이 되었다. 실무에서 어포던스(물체가 제공하는 행동 가능성)와 시그니파이어(그 행동 가능성을 알려 주는 신호 — 색·모양·라벨)를 구분해 설계하는 것은 지금도 UX 원론이다.

이후 노먼은 Jakob Nielsen 과 함께 Nielsen Norman Group(NN/g)을 공동 창립(1998)해 UX 연구·컨설팅 업계의 표준을 세웠다. 정처산기 시험에서는 "UX 용어 정립자 = Donald Norman", "어포던스 = 객체가 제공하는 행동 가능성", "UX = 제품 사용 전·중·후의 총체적 경험" 을 자주 묻는다 [Norman 1988/2013 — The Design of Everyday Things].

#### 💡 심화: Mobile-First vs Desktop-First 반응형 전략

본문 §5.6 의 반응형 웹(Responsive Web)을 구현할 때 미디어 쿼리(`@media`) 작성 순서에는 두 가지 철학이 있다.

- **Desktop-First(데스크톱 우선)**: 데스크톱용 큰 레이아웃을 기본(base)으로 작성하고, `@media (max-width: ...)` 로 작은 화면용 오버라이드를 쓴다. 2000~2010 년대 초 기업 웹의 전통적 방식. 단점은 모바일 환경이 CSS 를 "덮어쓰기" 로 받아 불필요한 다운로드·계산이 발생한다는 점.
- **Mobile-First(모바일 우선)**: 모바일용 작고 단순한 레이아웃을 기본으로 작성하고, `@media (min-width: ...)` 로 큰 화면용 확장을 쌓아 올린다. 2010 년대 중반 이후 사실상 표준. 모바일 브라우저가 CSS 를 과도하게 계산하지 않아 성능이 좋고, "Progressive Enhancement" 철학과 일치한다.

```css
/* Mobile-First 예시 */
.card { padding: 12px; font-size: 14px; } /* 기본 = 모바일 */
@media (min-width: 768px)  { .card { padding: 20px; font-size: 16px; } } /* 태블릿 */
@media (min-width: 1280px) { .card { padding: 32px; font-size: 18px; } } /* 데스크톱 */
```

구글의 "Mobile-First Indexing"(2019 년 전면 전환)은 검색 랭킹에도 모바일 버전을 기준으로 삼으며, 실무에서는 `max-width` 기반 Desktop-First 는 legacy 로 간주된다. 본문 §5.6 에서 언급한 "모바일 퍼스트(Mobile First)" 원칙은 MDN 의 CSS Media Queries 가이드와도 정확히 일치한다 [MDN — CSS Media Queries], [Google — Mobile-First Indexing].

#### 💡 심화: 다크 패턴(Dark Pattern)과 윤리적 UX

UX 디자이너 해리 브리그넘(Harry Brignull)이 2010년 제안한 **다크 패턴(Dark Pattern)** 은 사용자의 의사를 왜곡하거나 인지 편향을 악용해 의도치 않은 행동을 유도하는 UI 설계를 말한다. 대표 유형은 다음과 같다.

- **Bait and Switch(미끼 교체)** — 원래 기대한 행동을 유도하지만 다른 결과를 낸다.
- **Confirmshaming(확정 수치화)** — 거절 버튼에 부정적 문구("아니요, 돈 낭비할래요")를 넣어 죄책감을 자극.
- **Roach Motel(바퀴벌레 숙소)** — 가입·구독은 쉬운데 탈퇴는 극도로 어렵게 만든다.
- **Misdirection(오도)** — 시선을 엉뚱한 곳으로 끌어 실제 중요한 정보(요금·자동 갱신)를 놓치게 한다.
- **Hidden Costs(숨은 비용)** — 최종 결제 직전에야 추가 수수료를 드러낸다.
- **Privacy Zuckering(개인정보 주커링)** — 과도한 개인정보 공유를 유도하는 설정 기본값.

다크 패턴은 단기 전환율을 높일 수 있으나 장기적으로는 브랜드 신뢰·CSAT·NPS 를 파괴한다. EU **GDPR(2018)** 과 **DSA(Digital Services Act, 2024)** 는 "동의 획득은 적극적(opt-in)·평등(equal prominence)해야 한다" 고 규정해 쿠키 배너의 "Accept All" 과 "Reject All" 버튼이 **같은 크기·색상·위치**를 가질 것을 요구한다. 한국도 **전자상거래법** 과 **개인정보 보호법** 에서 이와 유사한 규제를 강화하고 있다.

UX 전문가는 H3(사용자 제어·자유), H5(오류 방지), H9(오류 인식·복구) 휴리스틱을 다크 패턴과 대치되는 "윤리적 UX" 의 근거로 인용한다 [Brignull 2010 — Deceptive Design (구 Dark Patterns.org)], [EU GDPR Art. 7], [EU DSA 2024].

#### 💡 심화: 어포던스(Affordance)와 시그니파이어(Signifier) — 노먼의 구분

Donald Norman 이 1988 년 최초 도입한 **어포던스(Affordance)** 는 원래 지각 심리학자 James Gibson(1979)의 용어를 차용한 것이다. Gibson 의 정의는 "환경이 동물에게 제공(afford)하는 행동 가능성" 인데, Norman 은 이를 제품 설계에 적용하면서 혼동이 생겼다. 2013 년 개정판 *The Design of Everyday Things* 에서 Norman 은 다음과 같이 재정리했다.

- **Affordance(어포던스)** — 객체와 행위자 간의 **관계(relationship)**. 행위자가 할 수 있는 행동 가능성. 예: 문 손잡이는 "돌리기"·"당기기"·"밀기" 어포던스를 가진다.
- **Signifier(시그니파이어)** — 어포던스가 **어떤 것인지 알려 주는 단서**. 예: 문의 "PUSH" 라벨, 손잡이의 홈 위치, 화살표 아이콘. 시그니파이어 없는 어포던스는 사용자가 발견할 수 없다.

디지털 UI 에서도 이 구분이 중요하다. 링크는 "클릭 가능" 어포던스를 가지지만, 시그니파이어(밑줄·파란색·커서 모양)가 없으면 사용자는 그것이 링크인지 알 수 없다. **Flat Design** 이 2013 년 이후 유행하면서 그림자·그라데이션 같은 시그니파이어가 줄어들어 "뭐가 버튼인지 모르겠다" 는 문제가 속출했고, **Material Design**(Google 2014) 은 이를 보완하기 위해 "종이 비유(Paper metaphor)" 와 미묘한 그림자를 재도입했다. 닐슨 휴리스틱 H4(일관성·표준)와 H6(기억보다 인식)은 이 시그니파이어 설계와 직결된다 [Norman 2013 — The Design of Everyday Things 2판], [Gibson 1979 — The Ecological Approach to Visual Perception].

### 9.6. 추가 연습문제

#### 문제 6 (4지선다 — Nielsen Norman Group 출처)

다음 중 닐슨(Jakob Nielsen)이 1994년에 정립한 사용성 10 휴리스틱에 포함되지 **않는** 것은?

① Visibility of system status (시스템 상태의 가시성)
② Match between system and the real world (시스템과 실세계의 일치)
③ Scalability of architecture (아키텍처의 확장성)
④ Aesthetic and minimalist design (미학적이고 최소주의적인 설계)

**[정답]** ③
**해설:** Nielsen 10 Heuristics 의 공식 목록은 H1~H10 으로, ① H1, ② H2, ④ H8 에 해당한다. ③ "Scalability of architecture" 는 시스템 아키텍처 성능 특성(비기능 요구 사항)이지 사용성 휴리스틱이 아니다. 본문 §4.5 의 10 항목 표와 §9.2.1 확장 해설을 참고하면 쉽게 구분된다.
**근거:** Nielsen Norman Group — 10 Usability Heuristics for User Interface Design (nngroup.com/articles/ten-usability-heuristics/), 본문 §4.5.

#### 문제 7 (4지선다 — ISO 9241 / W3C WAI 출처)

다음 중 국제 표준·권위자료와 그 정의를 **올바르게** 짝지은 것은?

① ISO 9241-11 은 "인간 중심 설계 프로세스(Human-Centred Design)"를 정의한다.
② ISO 9241-210 은 사용성(Usability)을 "효과성·효율성·만족도" 로 정의한다.
③ WCAG 의 POUR 4 원칙은 Perceivable·Operable·Understandable·Robust 이다.
④ WCAG 2.2 적합성 등급은 "A → B → C → D" 순으로 강화된다.

**[정답]** ③
**해설:** ① 은 오답 — ISO 9241-11 은 **사용성 정의**(Usability: effectiveness·efficiency·satisfaction), 인간 중심 설계는 **ISO 9241-210** 이다. ② 는 숫자를 뒤바꾼 오답. ④ WCAG 적합성 등급은 **A → AA → AAA** 이지 B·C·D 가 아니다. ③ 만이 정확한 서술로, P(Perceivable 인식)·O(Operable 운용)·U(Understandable 이해)·R(Robust 견고)은 WCAG 2.0 이후 모든 버전에서 동일하게 유지되는 4 원칙이다.
**근거:** ISO 9241-11:2018, ISO 9241-210:2019, W3C WAI — WCAG 2.1/2.2, 본문 §5.5 및 §9.2.2~9.2.3.

#### 문제 8 (4지선다 — MDN / 코드 분석)

다음 HTML 코드에서 **접근성(Accessibility)과 오류 방지(Error Prevention)** 관점으로 가장 부적절한 부분은?

```html
<form>
  <div>이메일</div>
  <input type="text" name="email" placeholder="이메일">
  <button onclick="alert('ok')">확인</button>
</form>
```

① `<div>이메일</div>` 로 라벨을 표시한 점(`<label>` 미사용).
② `<input type="text">` 로 이메일을 받는 점(`type="email"` 미사용).
③ `<button>` 에 `type` 이 명시되지 않아 기본값이 `submit` 이 되는 점.
④ 위 ①·②·③ 이 **모두** 부적절하다.

**[정답]** ④
**해설:** ① `<div>` 는 시맨틱 라벨이 아니므로 스크린 리더가 input 과의 연관 관계를 인식하지 못한다. `<label for="email">이메일</label><input id="email">` 로 바꿔야 WCAG SC 1.3.1(Info and Relationships)과 SC 4.1.2(Name, Role, Value)를 만족한다. ② `type="text"` 는 브라우저의 이메일 제약 검증(Constraint Validation)을 받지 못하고, 모바일 키보드도 일반 문자 키보드로 떠서 효율성이 떨어진다. `type="email"` 로 바꾸면 내장 유효성 검증(`:invalid` 가상 클래스)과 이메일용 키보드가 적용되어 닐슨 H5(오류 방지)를 만족한다. ③ `<button>` 의 기본 `type` 은 `submit` 이므로 `<form>` 안에 있으면 의도치 않은 폼 제출을 유발한다. 명시적으로 `type="button"` 또는 `type="submit"` 을 적는 것이 안전하다. 따라서 세 항목이 모두 부적절하다.
**근거:** MDN — `<label>` (developer.mozilla.org/en-US/docs/Web/HTML/Element/label), MDN — `<input type="email">`, MDN — `<button type>` attribute, 본문 §5.3.

#### 문제 9 (4지선다 — Refactoring Guru / 디자인 패턴 매칭)

다음 UI 시나리오와 디자인 패턴이 **잘못** 짝지어진 것은?

① "사용자 액션을 기록하고 Undo/Redo 를 지원한다" — Command 패턴(Behavioral)
② "앱 전역에서 단 하나의 로거 인스턴스만 갖는다" — Singleton 패턴(Creational)
③ "메뉴·폴더·파일을 같은 인터페이스로 순회한다" — Observer 패턴(Behavioral)
④ "런타임에 정렬 알고리즘을 바꿔 끼운다" — Strategy 패턴(Behavioral)

**[정답]** ③
**해설:** "메뉴·폴더·파일을 같은 인터페이스로 순회" 는 트리 구조의 부분(part)과 전체(whole)를 동일한 인터페이스로 다루는 **Composite(복합체)** 패턴(Structural)이다. Observer(관찰자) 는 한 객체의 상태 변화가 여러 구독자에게 통지되는 패턴으로, React 의 `useState`·이벤트 리스너·RxJS Observable 이 이에 해당한다. ① Command 는 액션을 객체로 캡슐화해 Undo 스택을 만들 수 있게 하고, ② Singleton 은 전역에서 유일 인스턴스를 보장하며, ④ Strategy 는 알고리즘 군(family)을 교체 가능하게 만든다. 셋 모두 올바른 매칭이다.
**근거:** Refactoring Guru — Design Patterns (refactoring.guru/design-patterns), GeeksforGeeks — Software Design Patterns, 본문 §9.1.4~9.1.5.

#### 문제 10 (약술형 — UX 5 Planes)

**문항:** Jesse James Garrett 의 *The Elements of User Experience*(2002)에서 제시한 **UX 5 계층 모델**의 다섯 계층을 아래에서 위로(전략 → 표층) 순서대로 쓰고, 각 계층의 핵심 산출물을 한 가지씩 서술하시오.

**[정답]**

1. **전략(Strategy)** — 사용자 요구와 제품·비즈니스 목표. 산출물: 비전 문서, 제품 전략(Product Strategy), 성공 지표(KPI).
2. **범위(Scope)** — 기능 명세와 콘텐츠 요구사항. 산출물: 기능 요구사항 정의서(FRD), 콘텐츠 인벤토리(Content Inventory).
3. **구조(Structure)** — 상호작용 디자인과 정보 아키텍처(IA). 산출물: 사이트맵(Sitemap), 사용자 흐름도(User Flow), 택소노미(Taxonomy).
4. **뼈대(Skeleton)** — 인터페이스·내비게이션·정보 디자인. 산출물: 와이어프레임(Wireframe), 내비게이션 모델, 레이아웃 다이어그램.
5. **표층(Surface)** — 시각 디자인(=UI). 산출물: 비주얼 목업(Mockup), 스타일 가이드, 디자인 시스템.

다섯 계층은 추상(전략) → 구체(표층) 로 진행되며, 위 계층의 결정은 반드시 아래 계층의 제약 내에서 이루어진다. 따라서 UI(Surface) 만 다듬어서는 하위 계층(Strategy·Scope·Structure)의 결함을 해결할 수 없다.

**근거:** Jesse James Garrett, *The Elements of User Experience: User-Centered Design for the Web and Beyond*, 2nd ed., 2010, New Riders; 본문 §3.1 과 §9.4.4 다이어그램.

### 9.7. 추가 읽을거리

| 소스 | 형식 | 위치 |
| --- | --- | --- |
| MDN Web Docs — HTML | Web | https://developer.mozilla.org/en-US/docs/Web/HTML |
| MDN Web Docs — CSS | Web | https://developer.mozilla.org/en-US/docs/Web/CSS |
| MDN Web Docs — JavaScript | Web | https://developer.mozilla.org/en-US/docs/Web/JavaScript |
| Refactoring Guru — Design Patterns | Web | https://refactoring.guru/design-patterns |
| GeeksforGeeks — Software Design Patterns | Web | https://www.geeksforgeeks.org/software-design-patterns/ |
| Nielsen Norman Group — 10 Usability Heuristics | Web | https://www.nngroup.com/articles/ten-usability-heuristics/ |
| ISO 9241-11:2018 Usability | Spec | https://www.iso.org/standard/63500.html |
| ISO 9241-210:2019 Human-centred design | Spec | https://www.iso.org/standard/77520.html |
| W3C WAI — WCAG 2.1 | Spec | https://www.w3.org/TR/WCAG21/ |
| W3C WAI — WCAG 2.2 | Spec | https://www.w3.org/TR/WCAG22/ |
| KWCAG 2.2 (한국형 웹 콘텐츠 접근성 지침) | Spec | https://www.wah.or.kr/Participation/guide.asp |
| TTA 정보통신용어사전 — 사용자 경험(UX) | 용어집 | https://terms.tta.or.kr/dictionary/dictionaryView.do?word_seq=059261-1 |
| Jesse James Garrett — The Elements of User Experience (2002/2010) | Book | ISBN 978-0321683687 |
| Donald Norman — The Design of Everyday Things (1988/2013) | Book | ISBN 978-0465050659 |
| Jakob Nielsen — Usability Engineering (1994) | Book | ISBN 978-0125184069 |
| Jeff Gothelf & Josh Seiden — Lean UX (2013/2021, 3rd ed.) | Book | ISBN 978-1492053620 |
| Google Material Design | Web | https://m3.material.io |
| Apple Human Interface Guidelines (HIG) | Web | https://developer.apple.com/design/human-interface-guidelines |
| Deceptive Design (구 Dark Patterns) — Harry Brignull | Web | https://www.deceptive.design |
| Stanford d.school — Design Thinking Bootleg | PDF | https://dschool.stanford.edu/resources/design-thinking-bootleg |

## 관련 항목

- [이전: 애플리케이션 결함 관리](3_1_5_애플리케이션_결함_관리.md)
- [다음: UI 테스트 기법](3_2_2_UI_테스트_기법.md)
- **같은 중영역 항목**: [UI 테스트 기법](3_2_2_UI_테스트_기법.md)
