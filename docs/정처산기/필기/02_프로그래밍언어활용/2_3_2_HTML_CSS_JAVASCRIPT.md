---
title: "HTML, CSS, JAVASCRIPT"
subject: 정처산기
track: 필기
과목: "프로그래밍언어 활용"
과목번호: 2
대영역: "프로그램 구현"
대영역번호: 2
중영역: "화면 구현"
중영역번호: 3
세세번호: 2
slug: "2_3_2_HTML_CSS_JAVASCRIPT"
outline_path: "docs/정처산기/필기/02_프로그래밍언어활용/_outline.md"
prev: 2_3_1_UI_프레임워크.md
next: 2_4_1_보안_취약성_개념.md
related:
  - 2_3_1_UI_프레임워크.md
  - 1_2_3_스크립트_언어.md
  - 1_1_1_데이터_타입.md
est_read_min: 27
word_count_target: 9500
tags: ["정처산기", "필기", "프로그래밍언어활용", "HTML", "CSS", "JavaScript", "웹프론트엔드"]
status: generated
generated_by: claude-opus-4-6
generated_at: "2026-04-14"
---

## 학습 목표

- 웹 프론트엔드를 구성하는 세 기둥인 HTML(HyperText Markup Language), CSS(Cascading Style Sheets), JavaScript의 역할 분리와 상호작용 원리를 설명할 수 있다.
- HTML5 의미론 태그(header, nav, main, section, article, aside, footer)와 폼 요소, 접근성(ARIA) 속성, 메타태그의 용도를 정확히 구분할 수 있다.
- CSS의 선택자 종류와 우선순위(specificity), 박스 모델(box model), Flexbox 및 Grid 레이아웃의 주요 속성을 활용하여 반응형 레이아웃을 설계할 수 있다.
- JavaScript의 변수 선언(var·let·const), 함수, 화살표 함수, 객체·배열 리터럴, 프로미스(Promise), async/await, DOM(Document Object Model) 조작, 이벤트 처리의 차이와 동작 원리를 설명할 수 있다.
- HTML·CSS·JavaScript 결합 예제를 구성하여 완결된 하나의 상호작용 컴포넌트를 구현하는 흐름을 이해하고, 시험 빈출 개념(호이스팅·선택자 우선순위·의미론 태그 구분)에 답할 수 있다.

## 1. 개념 정의

HTML(HyperText Markup Language), CSS(Cascading Style Sheets), JavaScript는 웹 브라우저 기반 사용자 인터페이스를 구현하기 위한 세 가지 표준 기술이다. HTML은 문서의 **구조(structure)**를 정의하는 선언형 마크업 언어로, 콘텐츠의 의미와 뼈대를 태그로 표현한다. CSS는 문서의 **표현(presentation)**을 정의하는 스타일시트 언어로, 색상·폰트·여백·레이아웃 등 시각적 표현을 선언한다. JavaScript는 문서의 **행위(behavior)**를 정의하는 객체지향 스크립트 언어로, 사용자 상호작용·동적 갱신·비동기 통신을 담당한다. 이 세 기술은 관심사의 분리(Separation of Concerns) 원칙에 따라 각자 독립된 역할을 수행하지만, 브라우저의 렌더링 엔진(rendering engine)과 자바스크립트 엔진(JavaScript engine) 안에서 긴밀하게 결합하여 동작한다.

넓게 보면 HTML은 W3C(World Wide Web Consortium)·WHATWG(Web Hypertext Application Technology Working Group)가 제정하는 마크업 표준이며, CSS는 CSS Working Group이 관리하는 선언형 스타일 규칙 언어이고, JavaScript는 ECMA International이 ECMAScript라는 이름으로 표준화한 범용 스크립트 언어이다. 현대의 프론트엔드 개발은 이 세 언어를 바탕으로 UI 프레임워크(React·Vue·Angular 등, [관련: 2_3_1_UI_프레임워크.md] 참고)를 쌓아 올린다.

## 2. 배경과 필요성

초기의 HTML은 1991년 팀 버너스리(Tim Berners-Lee)가 CERN에서 문서 간 하이퍼링크 연결을 위해 설계한 단순 마크업이었다. 최초의 HTML은 제목·단락·목록·링크 정도만 정의했고, 시각적 표현 역시 브라우저가 제공하는 기본 스타일에 전적으로 의존했다. 그러나 월드 와이드 웹이 폭발적으로 성장하면서 문서는 단순한 텍스트에서 벗어나 복잡한 시각 디자인과 상호작용을 요구하게 되었다.

이 과정에서 초기 HTML은 `<font>`·`<center>` 같은 표현 전용 태그를 흡수하여 구조와 표현이 뒤섞이는 문제를 드러냈다. 구조와 표현이 한 문서에 뒤섞이면 유지보수가 어렵고 재사용성이 떨어지며 접근성(accessibility)에도 불리하다. 이러한 한계를 극복하기 위해 1996년 CSS1이 제정되어 표현 규칙을 별도 파일로 분리할 수 있게 되었고, 1995년 넷스케이프(Netscape)에서 브렌던 아이크(Brendan Eich)가 개발한 JavaScript가 행위 계층을 담당하게 되면서 오늘날의 역할 분리 모델이 확립되었다.

HTML은 4.01을 거쳐 2014년 HTML5로 대규모 확장을 이루면서 의미론 태그(semantic tag), 멀티미디어 태그(video·audio), 캔버스(canvas), 웹 스토리지(Web Storage), 폼 검증 강화, 오프라인 캐싱 등을 도입하였다. CSS는 CSS2.1, CSS3를 거치며 미디어 쿼리(media query), 트랜지션(transition), 애니메이션(animation), Flexbox, Grid 같은 현대적 레이아웃 기법을 확보하였다. JavaScript는 ECMAScript 5(2009)로 엄격 모드(strict mode)와 JSON 내장 지원을 더했고, ECMAScript 6(ES2015)에서 let·const·화살표 함수·클래스·모듈·프로미스 같은 대규모 문법 개편을 거친 뒤 매년 점진적으로 새 기능을 추가하고 있다.

이러한 진화의 공통된 흐름은 **구조·표현·행위의 분리 강화**, **접근성과 표준 준수**, **선언형 API 확장**으로 요약된다. 정처산기 시험 역시 이러한 배경을 이해하고 있는지를 묻는 문제를 꾸준히 출제한다.

## 3. 원리와 구성요소

### 3.1. 세 기술의 역할 분리

브라우저는 HTML을 파싱(parsing)하여 **DOM(Document Object Model)**이라는 트리 형태의 객체 모델을 만든다. CSS는 파싱 결과로 **CSSOM(CSS Object Model)**을 만들어 DOM과 결합한 **렌더 트리(render tree)**를 구성한다. 이후 레이아웃(layout) 단계에서 각 노드의 기하 정보를 계산하고, 페인트(paint) 단계에서 실제 픽셀이 화면에 그려진다. JavaScript는 자바스크립트 엔진이 실행하며, DOM과 CSSOM API를 통해 이미 구성된 트리를 조작한다.

```mermaid
flowchart LR
    HTML["HTML<br/>(구조)"] --> DOM["DOM 트리"]
    CSS["CSS<br/>(표현)"] --> CSSOM["CSSOM 트리"]
    DOM --> RT["렌더 트리<br/>(Render Tree)"]
    CSSOM --> RT
    RT --> Layout["레이아웃<br/>계산"]
    Layout --> Paint["페인트"]
    Paint --> Screen["화면 표시"]
    JS["JavaScript<br/>(행위)"] -->|DOM API| DOM
    JS -->|CSSOM API| CSSOM
    JS -->|이벤트 핸들러| RT
```

이 그림은 세 기술이 관심사의 분리를 지키면서도 실행 파이프라인 안에서 서로 교차하는 지점을 명확히 보여 준다. HTML은 뼈대, CSS는 피부, JavaScript는 근육에 자주 비유되며, 이 중 어느 하나만 빠져도 완전한 웹 문서가 되지 않는다.

### 3.2. DOM과 이벤트 모델

DOM은 문서의 각 요소를 노드(node)로 표현하며, 자바스크립트가 접근·조작할 수 있는 프로그래밍 인터페이스를 제공한다. 브라우저는 사용자의 행위(클릭·입력·스크롤 등)와 문서의 생명주기(DOMContentLoaded·load·unload) 등에서 **이벤트 객체(event object)**를 발생시키고, 등록된 리스너(listener)에게 전파한다. 전파는 **캡처링(capturing) → 타깃(target) → 버블링(bubbling)**의 3단계로 이루어진다.

```mermaid
sequenceDiagram
    participant U as 사용자
    participant B as 브라우저
    participant D as DOM 트리
    participant H as 핸들러
    U->>B: 버튼 클릭
    B->>D: 이벤트 객체 생성
    D->>D: 캡처링 단계(document→target)
    D->>H: 타깃 단계에서 리스너 호출
    H-->>D: DOM 수정·상태 변경
    D->>D: 버블링 단계(target→document)
    D->>B: 기본 동작 실행 또는 preventDefault
    B-->>U: 화면 갱신(리플로우·리페인트)
```

### 3.3. CSS 박스 모델

모든 HTML 요소는 **박스 모델(box model)** 위에서 렌더링된다. 하나의 박스는 콘텐츠(content)·패딩(padding)·테두리(border)·마진(margin)의 네 영역으로 구성되며, `box-sizing` 속성에 따라 너비 계산 방식이 달라진다. `box-sizing: content-box`(기본값)는 `width`에 콘텐츠만 포함하지만, `box-sizing: border-box`는 `width`에 콘텐츠·패딩·테두리까지 포함한다.

```mermaid
classDiagram
    class BoxModel {
        +Margin margin
        +Border border
        +Padding padding
        +Content content
        +calculateWidth() number
        +calculateHeight() number
    }
    class Margin {
        +top: length
        +right: length
        +bottom: length
        +left: length
    }
    class Border {
        +width: length
        +style: string
        +color: color
    }
    class Padding {
        +top: length
        +right: length
        +bottom: length
        +left: length
    }
    class Content {
        +width: length
        +height: length
    }
    BoxModel *-- Margin
    BoxModel *-- Border
    BoxModel *-- Padding
    BoxModel *-- Content
```

## 4. 분류·종류·비교

### 4.1. 세 언어의 역할 비교

| 구분 | HTML | CSS | JavaScript |
|---|---|---|---|
| 역할 | 구조(structure) | 표현(presentation) | 행위(behavior) |
| 언어 유형 | 선언형 마크업 | 선언형 스타일시트 | 명령형·객체지향 스크립트 |
| 표준 기관 | W3C / WHATWG | W3C(CSS WG) | ECMA International(ECMAScript) |
| 확장자 | `.html` | `.css` | `.js` |
| 실행 방식 | 브라우저 파서가 DOM 구성 | 브라우저 엔진이 CSSOM 구성 | 자바스크립트 엔진(V8·SpiderMonkey 등)이 실행 |
| 대표 기능 | 의미론 태그, 폼, 접근성 | 선택자, 박스 모델, 레이아웃 | 변수, 함수, DOM 조작, 비동기 |

### 4.2. HTML5 주요 의미론 태그

| 태그 | 용도 | 비고 |
|---|---|---|
| `<header>` | 문서나 섹션의 머리글(로고·내비게이션) | 페이지에 여러 개 가능 |
| `<nav>` | 내비게이션 링크 모음 | 보조 내비는 제외 |
| `<main>` | 문서의 주요 콘텐츠 영역 | 한 문서에 1개만 |
| `<section>` | 관련 콘텐츠 그룹 | 일반적으로 제목 포함 |
| `<article>` | 독립적으로 배포 가능한 콘텐츠 | 블로그 글·뉴스 기사 |
| `<aside>` | 부가 정보(사이드바) | 본문과 간접 관련 |
| `<footer>` | 섹션이나 문서의 꼬리말 | 저작권·연락처 등 |
| `<figure>`/`<figcaption>` | 본문과 분리 가능한 도해 | 이미지·코드 블록 |

### 4.3. CSS 선택자의 종류와 우선순위

| 선택자 유형 | 예시 | 우선순위(specificity) |
|---|---|---|
| 전체(universal) | `*` | 0,0,0,0 |
| 요소(type) | `p`, `h1` | 0,0,0,1 |
| 가상 요소 | `::before`, `::after` | 0,0,0,1 |
| 클래스 | `.btn` | 0,0,1,0 |
| 속성 | `[type="text"]` | 0,0,1,0 |
| 가상 클래스 | `:hover`, `:nth-child(2)` | 0,0,1,0 |
| ID | `#main` | 0,1,0,0 |
| 인라인 스타일 | `style="..."` | 1,0,0,0 |
| `!important` | 모든 규칙 | 가장 높음 |

우선순위의 일반 규칙은 **인라인 스타일 > ID > 클래스·속성·가상 클래스 > 요소·가상 요소**이며, 동일 우선순위에서는 **나중에 선언된 규칙**이 이긴다. `!important`는 우선순위를 무시하므로 남발하면 유지보수가 어렵다.

> **조합 선택자 (a,b,c,d) 실제 계산 예시** — 각 카테고리별 개수를 누적한 4튜플을 사전식으로 비교한다.
>
> | 선택자 | 풀이(인라인, ID, 클래스/속성/가상, 요소/가상요소) | 튜플 |
> |---|---|---|
> | `p` | 요소 1 | `(0,0,0,1)` |
> | `.btn` | 클래스 1 | `(0,0,1,0)` |
> | `#id .class` | ID 1 + 클래스 1 | `(0,1,1,0)` |
> | `#form input.text:hover` | ID 1 + 클래스 1 + 가상 클래스 1 + 요소 1 | `(0,1,2,1)` |
> | `ul li a:hover` | 요소 3 + 가상 클래스 1 | `(0,0,1,3)` |
> | `style="color:red"` | 인라인 | `(1,0,0,0)` |
>
> `(0,1,1,0)` 은 `(0,0,1,3)` 보다 크다 — ID 가 있는 쪽이 클래스·요소 개수에 관계없이 더 높은 특이도를 가진다.

### 4.4. 변수 선언 키워드 비교

| 키워드 | 스코프 | 재선언 | 재할당 | 호이스팅 | 비고 |
|---|---|---|---|---|---|
| `var` | 함수 스코프 | 가능 | 가능 | 선언만 끌어올림(undefined 초기화) | ES5 이전 표준 |
| `let` | 블록 스코프 | 불가 | 가능 | TDZ(Temporal Dead Zone) 적용 | ES6 도입 |
| `const` | 블록 스코프 | 불가 | 불가 | TDZ 적용 | 상수 선언, 객체 내부는 변경 가능 |

## 5. 상세 설명

### 5.1. HTML: 구조를 설계하는 언어

HTML 문서는 **DOCTYPE 선언 → `<html>` 루트 요소 → `<head>` → `<body>`** 순서의 기본 골격을 가진다. DOCTYPE은 브라우저에 표준 모드(standards mode) 렌더링을 지시하는 역할을 하며, HTML5에서는 `<!DOCTYPE html>` 한 줄이면 충분하다. `<head>` 영역에는 메타 정보·스타일·스크립트 링크가, `<body>` 영역에는 실제 사용자에게 보이는 콘텐츠가 들어간다.

#### 5.1.1. 기본 골격과 메타태그

```html
<!DOCTYPE html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="정처산기 HTML/CSS/JS 예제" />
    <title>카운터 예제</title>
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body>
    <!-- 본문 -->
    <script src="app.js" defer></script>
  </body>
</html>
```

주요 메타태그는 다음과 같다.

- `charset`: 문서의 문자 인코딩을 지정한다. 현대 웹에서는 **UTF-8**이 사실상 표준이다.
- `viewport`: 모바일 기기에서의 뷰포트 너비와 초기 배율을 지정해 반응형 웹의 기준을 설정한다.
- `description`·`keywords`: 검색 엔진 최적화(SEO)에 사용된다.
- `robots`: 검색 엔진 크롤링 허용 여부를 지정한다.

`<script>` 태그의 `defer` 속성은 HTML 파싱이 끝난 뒤에 스크립트를 실행하게 해 **DOMContentLoaded** 이벤트 발생 이전에 스크립트가 준비되도록 돕는다. `async`는 다운로드가 끝나는 즉시 실행되므로 실행 순서를 보장하지 않는다는 점에서 구분된다.

#### 5.1.2. 의미론 태그와 접근성(ARIA)

HTML5의 의미론 태그는 시각적으로는 `<div>`와 동일하게 렌더링되지만, 스크린 리더(screen reader)와 검색 엔진이 문서 구조를 이해할 수 있게 해 준다. 접근성을 한 단계 더 보완하기 위해 **ARIA(Accessible Rich Internet Applications)** 속성을 사용한다. 대표적인 속성은 다음과 같다.

- `role`: 요소의 역할을 명시한다. 예: `role="button"`, `role="navigation"`.
- `aria-label`: 텍스트가 없는 요소에 접근성 라벨을 제공한다.
- `aria-hidden`: 보조 기술에서 요소를 숨긴다.
- `aria-live`: 콘텐츠가 갱신될 때 어떻게 알릴지 결정한다.

단, HTML5의 의미론 태그가 있는 경우 **의미론 태그를 우선 사용**하는 것이 원칙이며, ARIA는 보완 수단으로 쓰인다.

#### 5.1.3. 폼 요소

폼(form)은 사용자 입력을 서버로 전송하기 위한 대표적 구성 요소이다.

```html
<form action="/login" method="post" autocomplete="on">
  <label for="email">이메일</label>
  <input id="email" type="email" name="email" required placeholder="you@example.com" />

  <label for="pwd">비밀번호</label>
  <input id="pwd" type="password" name="password" minlength="8" required />

  <fieldset>
    <legend>알림 수신</legend>
    <label><input type="checkbox" name="noti" value="email" /> 이메일</label>
    <label><input type="checkbox" name="noti" value="sms" /> 문자</label>
  </fieldset>

  <button type="submit">로그인</button>
</form>
```

HTML5 폼의 핵심 신기능은 **내장 검증(built-in validation)**이다. `required`, `minlength`, `maxlength`, `pattern`, `type="email"`·`type="url"`·`type="number"` 같은 속성만으로도 기본 검증이 가능해져, 간단한 폼은 자바스크립트 없이도 사용자 입력을 검증할 수 있다.

### 5.2. CSS: 표현을 선언하는 언어

#### 5.2.1. 선택자와 우선순위

CSS 규칙은 `선택자 { 속성: 값; }` 구조로 작성한다. 한 요소에 여러 규칙이 적용될 때는 **우선순위(specificity)**와 **등장 순서**, **상속(inheritance)**, **캐스케이드(cascade)** 규칙이 순차 적용된다.

- **캐스케이드**: 같은 속성에 대해 사용자 에이전트 → 사용자 → 저작자 → `!important` 순으로 우선순위가 계산된다.
- **상속**: `color`·`font-family`·`line-height` 등 텍스트 속성은 부모에서 자식으로 자동 상속되지만, `width`·`margin` 같은 박스 속성은 상속되지 않는다.
- **우선순위 계산**: 각 선택자에 대해 (인라인, ID, 클래스/속성/가상, 요소/가상요소) 튜플을 매긴 뒤 사전식 비교로 비교한다.

예를 들어 `#main .btn:hover`와 `body div.btn`이 동시에 같은 요소에 적용될 경우, 전자는 (0,1,1,1), 후자는 (0,0,1,2)이므로 전자가 우선한다.

#### 5.2.2. 박스 모델과 display 속성

박스 모델의 핵심 이해 포인트는 다음과 같다.

- **content**: 텍스트·이미지 등 실제 내용 영역이다.
- **padding**: 콘텐츠와 테두리 사이의 안쪽 여백이다. 배경색이 적용된다.
- **border**: 콘텐츠와 패딩을 둘러싸는 테두리이다.
- **margin**: 박스 바깥쪽 여백이다. 인접 요소와의 간격을 만든다. 세로 방향 마진은 **마진 상쇄(margin collapse)**가 발생할 수 있다.

`display` 속성은 박스가 어떤 방식으로 배치되는지를 결정한다.

- `block`: 가로 전체를 차지, 너비·높이 지정 가능, 세로 흐름에 배치.
- `inline`: 콘텐츠 크기만 차지, 너비·높이 무시, 가로 흐름에 배치.
- `inline-block`: 인라인처럼 배치하지만 너비·높이 지정 가능.
- `flex`: 플렉스 컨테이너(Flexbox 레이아웃).
- `grid`: 그리드 컨테이너(Grid 레이아웃).
- `none`: 박스를 생성하지 않는다(공간도 차지하지 않음).

`visibility: hidden`은 공간은 그대로 두고 보이지 않게 하며, `opacity: 0`은 보이지 않지만 이벤트를 받는다는 점에서 구분해야 한다.

#### 5.2.3. Flexbox 레이아웃

Flexbox(Flexible Box Layout)는 **1차원 레이아웃**을 위한 모델이다. 한 축(주축, main axis)을 따라 항목을 나열하고, 남은 공간을 유연하게 배분한다. 대표 속성은 다음과 같다.

- `display: flex`: 요소를 플렉스 컨테이너로 만든다.
- `flex-direction`: 주축 방향(`row`·`row-reverse`·`column`·`column-reverse`).
- `justify-content`: 주축 방향 정렬(`flex-start`·`center`·`space-between`·`space-around`·`space-evenly`).
- `align-items`: 교차축 방향 정렬(`stretch`·`flex-start`·`center`·`flex-end`·`baseline`).
- `flex-wrap`: 줄 바꿈 여부(`nowrap`·`wrap`·`wrap-reverse`).
- `gap`: 항목 사이 간격.
- 자식 요소의 `flex`: `flex-grow`, `flex-shrink`, `flex-basis`를 합친 단축 속성.

```css
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
}
.toolbar .spacer { flex: 1; }
```

#### 5.2.4. Grid 레이아웃

Grid는 **2차원 레이아웃**을 위한 모델이다. 행(row)과 열(column)을 동시에 정의해 격자 형태로 항목을 배치한다. 대표 속성은 다음과 같다.

- `display: grid`: 그리드 컨테이너 선언.
- `grid-template-columns`, `grid-template-rows`: 각 축의 트랙 정의. `fr` 단위는 남은 공간을 비율로 배분한다.
- `grid-template-areas`: 영역 이름으로 레이아웃을 선언적으로 구성.
- `gap`: 행·열 사이 간격.
- `grid-column`, `grid-row`: 항목이 점유할 시작/끝 라인.

```css
.page {
  display: grid;
  grid-template-columns: 240px 1fr;
  grid-template-rows: 64px 1fr 48px;
  grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";
  min-height: 100vh;
  gap: 0;
}
.page > header  { grid-area: header; }
.page > aside   { grid-area: sidebar; }
.page > main    { grid-area: main; }
.page > footer  { grid-area: footer; }
```

#### 5.2.5. 반응형과 미디어 쿼리, CSS 변수

반응형 웹(responsive web)은 기기의 뷰포트에 맞추어 레이아웃을 조정하는 기법이다. 핵심은 **미디어 쿼리(media query)**이다.

```css
:root {
  --brand: #1e6feb;
  --text: #222;
  --bg: #fff;
  --radius: 8px;
}

body { color: var(--text); background: var(--bg); }

.card {
  padding: 16px;
  border-radius: var(--radius);
  border: 1px solid #e4e4e7;
}

@media (max-width: 768px) {
  .page {
    grid-template-columns: 1fr;
    grid-template-areas:
      "header"
      "main"
      "sidebar"
      "footer";
  }
}
```

`:root` 선택자에 선언한 **CSS 변수(사용자 정의 속성, custom property)**는 `var()` 함수로 참조할 수 있으며 상속된다. 테마 전환이나 디자인 토큰 관리에 유용하다.

### 5.3. JavaScript: 행위를 정의하는 언어

#### 5.3.1. 변수와 자료형

JavaScript의 원시 자료형(primitive type)은 `string`, `number`, `boolean`, `null`, `undefined`, `symbol`, `bigint`의 7종이며, 그 외는 객체(`object`)로 취급한다. 변수는 `var`, `let`, `const`로 선언한다. 실무에서는 재할당이 필요한 경우에만 `let`을, 그 외에는 `const`를 기본으로 사용하고, `var`는 레거시 호환 목적 외에는 지양한다.

`var`는 함수 스코프(function scope)를 가지며 **호이스팅(hoisting)** 시 선언부가 스코프 최상단으로 끌어올려지고 `undefined`로 자동 초기화된다. 반면 `let`과 `const`는 블록 스코프(block scope)에 속하며, 선언 이전에 참조하면 `ReferenceError`가 발생하는 **TDZ(Temporal Dead Zone)**가 적용된다.

```javascript
console.log(a); // undefined (호이스팅)
var a = 1;

console.log(b); // ReferenceError: Cannot access 'b' before initialization
let b = 2;
```

#### 5.3.2. 함수와 화살표 함수

함수는 일급 시민(first-class citizen)이어서 변수에 담고, 인자로 전달하며, 반환값으로 쓸 수 있다. 함수 선언문은 호이스팅되어 선언 위치보다 위에서도 호출할 수 있지만, 함수 표현식(function expression)과 화살표 함수(arrow function)는 변수 호이스팅 규칙을 따른다.

```javascript
// 함수 선언문
function add(a, b) { return a + b; }

// 함수 표현식
const sub = function (a, b) { return a - b; };

// 화살표 함수
const mul = (a, b) => a * b;
const square = x => x * x;

// 기본값·나머지 매개변수
function greet(name = "게스트", ...tags) {
  return `${name}: ${tags.join(",")}`;
}
```

화살표 함수는 **자기 자신의 `this`를 가지지 않으며**, 상위 스코프의 `this`를 그대로 사용한다는 점이 일반 함수와 다르다. 따라서 DOM 이벤트 핸들러에서 `this`가 필요한 경우에는 일반 함수가 더 적합할 수 있고, 반대로 콜백에서 외부 `this`를 유지하고 싶을 때는 화살표 함수가 유용하다.

#### 5.3.3. 객체와 배열, ES6+ 문법

```javascript
// 객체 리터럴과 단축 속성, 계산된 속성 이름
const name = "홍길동";
const key = "age";
const user = { name, [key]: 20, greet() { return `hi, ${this.name}`; } };

// 디스트럭처링
const { name: who, age } = user;
const [first, second, ...rest] = [1, 2, 3, 4, 5];

// 스프레드
const merged = { ...user, role: "admin" };
const copy = [...rest];

// 템플릿 리터럴
const msg = `${who}(${age})`;

// Optional chaining·Nullish coalescing
const city = user?.address?.city ?? "미입력";
```

#### 5.3.4. 배열 고차 함수

배열은 `map`, `filter`, `reduce`, `forEach`, `find`, `some`, `every` 같은 고차 함수(higher-order function)를 내장한다. 순수 함수형 스타일로 반복을 표현하는 대표적인 예시이다.

```javascript
const nums = [1, 2, 3, 4, 5];
const doubled = nums.map(n => n * 2);             // [2,4,6,8,10]
const evens = nums.filter(n => n % 2 === 0);     // [2,4]
const sum = nums.reduce((acc, n) => acc + n, 0); // 15
```

#### 5.3.5. 비동기 처리: 콜백 → 프로미스 → async/await

JavaScript는 단일 스레드(single-thread) 이벤트 루프(event loop) 기반이므로 **비동기(asynchronous)** 처리가 핵심이다. 초기에는 콜백 함수를 중첩해 비동기 흐름을 이어 붙였지만, 콜백 지옥(callback hell) 문제가 발생하여 ES6에서 프로미스(Promise)가 도입되었고, ES2017에서는 `async/await` 문법이 추가되어 비동기 코드를 동기 코드처럼 작성할 수 있게 되었다.

```javascript
// 프로미스 기반
function fetchUser(id) {
  return fetch(`/api/users/${id}`)
    .then(res => {
      if (!res.ok) throw new Error("fetch failed");
      return res.json();
    });
}

// async/await 기반
async function showUser(id) {
  try {
    const user = await fetchUser(id);
    console.log(user.name);
  } catch (e) {
    console.error(e);
  }
}
```

프로미스는 `pending`, `fulfilled`, `rejected`의 세 상태를 가지며, 한 번 상태가 확정되면 변하지 않는다. `Promise.all`, `Promise.race`, `Promise.allSettled` 같은 정적 메서드로 여러 비동기 작업을 조합할 수 있다.

#### 5.3.6. DOM 조작과 이벤트 처리

브라우저 환경에서 JavaScript는 `document` 전역 객체를 통해 DOM에 접근한다. 자주 쓰이는 API는 다음과 같다.

- `document.getElementById(id)`: 지정된 ID를 가진 요소 하나를 반환한다.
- `document.querySelector(selector)`: CSS 선택자로 첫 번째 요소를 반환한다.
- `document.querySelectorAll(selector)`: 선택자에 매칭되는 모든 요소 NodeList를 반환한다.
- `element.addEventListener(type, handler, options)`: 이벤트 리스너를 등록한다.
- `element.classList.add/remove/toggle(name)`: 클래스 목록을 조작한다.
- `element.setAttribute / getAttribute / removeAttribute`: HTML 속성을 다룬다.
- `element.textContent`·`element.innerHTML`: 텍스트 또는 HTML 문자열을 읽거나 쓴다. `innerHTML`은 XSS(Cross-Site Scripting) 위험이 있으므로 사용자 입력을 그대로 대입하지 않는다.

이벤트 등록 시 세 번째 인자로 `{ capture: true }`를 주면 캡처링 단계에서, 생략하면 버블링 단계에서 실행된다. `event.stopPropagation()`으로 전파를 멈추고, `event.preventDefault()`로 기본 동작(링크 이동·폼 전송 등)을 막을 수 있다.

### 5.4. HTML·CSS·JS 결합 예제: 카운터 버튼

다음은 세 기술을 결합한 간단한 완결 예제이다. 카운터 값을 `+` 버튼으로 증가, `-` 버튼으로 감소시키며, 10 이상이면 경고 색을 띤다.

#### 5.4.1. HTML (`index.html`)

```html
<!DOCTYPE html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>카운터 예제</title>
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body>
    <main class="counter" aria-labelledby="counter-title">
      <h1 id="counter-title">카운터</h1>
      <p class="value" id="value" aria-live="polite">0</p>
      <div class="actions">
        <button type="button" id="dec" aria-label="감소">-</button>
        <button type="button" id="reset">초기화</button>
        <button type="button" id="inc" aria-label="증가">+</button>
      </div>
    </main>
    <script src="app.js" defer></script>
  </body>
</html>
```

#### 5.4.2. CSS (`styles.css`)

```css
:root {
  --brand: #1e6feb;
  --text: #1a1a1a;
  --bg: #f7f7f9;
  --warn: #d6336c;
  --radius: 10px;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: "Pretendard", sans-serif;
  color: var(--text);
  background: var(--bg);
  min-height: 100vh;
  display: grid;
  place-items: center;
}

.counter {
  background: #fff;
  padding: 24px 32px;
  border-radius: var(--radius);
  box-shadow: 0 4px 16px rgba(0,0,0,0.06);
  text-align: center;
  min-width: 280px;
}

.counter .value {
  font-size: 56px;
  font-weight: 700;
  margin: 8px 0 16px;
}

.counter .value.warn { color: var(--warn); }

.actions {
  display: flex;
  gap: 8px;
  justify-content: center;
}

.actions button {
  flex: 1;
  padding: 10px 0;
  border: 1px solid #d4d4d8;
  background: #fafafa;
  border-radius: 8px;
  font-size: 18px;
  cursor: pointer;
}

.actions button:hover { background: #f0f0f4; }
.actions button:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }

@media (max-width: 480px) {
  .counter { width: 92vw; min-width: 0; }
}
```

#### 5.4.3. JavaScript (`app.js`)

```javascript
const valueEl = document.getElementById("value");
const incBtn  = document.getElementById("inc");
const decBtn  = document.getElementById("dec");
const resetBtn = document.getElementById("reset");

let count = 0;
const THRESHOLD = 10;

function render() {
  valueEl.textContent = String(count);
  valueEl.classList.toggle("warn", count >= THRESHOLD);
}

function update(delta) {
  count += delta;
  render();
}

incBtn.addEventListener("click", () => update(1));
decBtn.addEventListener("click", () => update(-1));
resetBtn.addEventListener("click", () => {
  count = 0;
  render();
});

// 키보드 접근성: ↑ / ↓ 로도 조작
document.addEventListener("keydown", (e) => {
  if (e.key === "ArrowUp")   update(1);
  if (e.key === "ArrowDown") update(-1);
});

render();
```

이 예제는 세 기술의 역할이 어떻게 결합되는지 보여 준다. HTML은 구조(제목·값·버튼 영역)를, CSS는 표현(색·크기·플렉스 정렬)을, JavaScript는 행위(이벤트·상태 변경·재렌더)를 담당한다. `aria-live="polite"`와 `aria-label`은 접근성을 보완하고, 미디어 쿼리는 좁은 화면 대응을 담당한다.

### 5.5. 모듈과 번들링

ES6부터는 `import`·`export` 문법을 사용하는 **ECMAScript 모듈(ESM)**이 표준화되었다. 각 파일이 고유의 모듈 스코프를 가지며, 명시적으로 내보낸 심볼만 외부에서 접근할 수 있다. 브라우저에서는 `<script type="module" src="...">` 형태로 모듈을 불러오며, 이 경우 `defer` 속성이 기본 적용되어 파싱 종료 후 실행된다.

```javascript
// math.js
export const PI = 3.14159;
export function area(r) { return PI * r * r; }

// main.js
import { area, PI } from "./math.js";
console.log(area(3), PI);
```

실무에서는 Webpack·Vite·esbuild 같은 **번들러(bundler)**가 다수의 모듈을 최적화된 몇 개의 파일로 묶어 배포한다. 이러한 도구 체계 위에서 UI 프레임워크가 동작한다([관련: 2_3_1_UI_프레임워크.md] 참고).

### 5.6. CSS 특이도(Specificity)와 `!important`

CSS 선언 중 같은 요소에 여러 규칙이 경합할 때 적용 우선순위는 **특이도**로 결정된다.

**특이도 계산** (A, B, C, D 4개 숫자):

| 순위 | 기준 | 예시 |
|---|---|---|
| **A**: 인라인 스타일 | `style="..."` | +1000 |
| **B**: ID 선택자 | `#header` | +100 |
| **C**: 클래스·속성·가상 클래스 | `.btn`, `[type="submit"]`, `:hover` | +10 |
| **D**: 요소·가상 요소 | `div`, `::before` | +1 |

```css
#nav .item:hover   /* 100 + 10 + 10 = 120 */
div.item           /* 10 + 1       = 11  */
```

**우선순위 계산 흐름** (상위가 승):

1. **`!important` 선언** (사용자 에이전트·사용자·작성자 순, 단 사용자 에이전트가 위일 때는 역전)
2. **인라인 스타일**
3. **특이도 높은 선택자**
4. **같은 특이도면 나중에 선언된 것**

```css
.btn { color: blue !important; }
.btn.primary { color: red; }        /* 더 구체적이지만 !important 에 짐 */
```

**`!important` 의 덫**: 초기엔 간편하지만 사용이 퍼지면 특이도 체계 전체가 붕괴한다 — `!important` 끼리 경합해서 다시 특이도·순서로 되돌아온다. 원칙: **사용자 설정 덮어쓰기**, **외부 라이브러리 강제 재정의** 외에는 쓰지 말 것.

### 5.7. JavaScript 이벤트 루프 · 마이크로태스크

JS 의 동시성 모델은 **단일 스레드 + 이벤트 루프**다. 이벤트 루프는 매 틱마다 다음 순서로 작업을 처리한다.

```
┌───────────────────┐
│   Call Stack      │   ← 현재 실행 중인 함수
└───────────────────┘
          ↓ 비면
┌───────────────────┐
│ Microtask Queue   │   ← Promise.then, queueMicrotask, MutationObserver
└───────────────────┘
          ↓ 비면
┌───────────────────┐
│ Task (Macro) Queue│   ← setTimeout, setInterval, I/O, DOM 이벤트
└───────────────────┘
          ↓
    [렌더링 기회]
```

**마이크로태스크 > 매크로태스크**: 한 매크로태스크가 끝날 때마다 **마이크로태스크 큐를 전부 비우고** 다음 매크로로 넘어간다.

```js
console.log('1');
setTimeout(() => console.log('2'), 0);
Promise.resolve().then(() => console.log('3'));
console.log('4');
// 출력: 1, 4, 3, 2
//  이유: 동기(1,4) → 마이크로태스크(3) → 매크로태스크(2)
```

**실무 주의**: 마이크로태스크 큐 안에서 또 마이크로태스크를 계속 추가하면 **매크로태스크가 기아(starvation)** 에 빠져 렌더링이 멈춘다.

### 5.8. 호이스팅 · TDZ

**호이스팅(Hoisting)**: JavaScript 엔진이 실행 전에 **변수·함수 선언을 스코프의 맨 위로 끌어올리는 것처럼 보이는** 동작.

| 키워드 | 선언 호이스팅 | 초기화 | TDZ |
|---|---|---|---|
| `var` | ✓ | `undefined` 로 초기화 | 없음 |
| `let` | ✓ | **초기화 안 됨** | **O** |
| `const` | ✓ | **초기화 안 됨** | **O** |
| 함수 선언 (`function f(){}`) | ✓ | 함수 객체로 | 없음 |
| 함수 표현식 (`var f = function(){}`) | `var` 만 호이스팅 | `undefined` | 없음 |
| 클래스 선언 | ✓ | **초기화 안 됨** | **O** |

**TDZ (Temporal Dead Zone, 일시적 사각지대)**: `let`·`const`·`class` 의 선언 직전까지, 해당 식별자를 참조하면 `ReferenceError` 를 던지는 구간.

```js
console.log(a);   // undefined (var 호이스팅)
console.log(b);   // ReferenceError (TDZ)

var a = 1;
let b = 2;
```

**팁**: `let`·`const` 는 호이스팅되지만 사용 시점이 선언 이전이면 오류를 내는 것이 `var` 의 `undefined` 문제를 개선한다. 실무에서는 항상 선언 이전 사용을 피하라.

## 6. 실무·시험 관점

### 6.1. 정처산기 출제 포인트

정처산기 필기 "화면 구현" 중영역에서 이 세세항목은 매우 기초적인 웹 프론트엔드 개념을 묻는 방식으로 꾸준히 출제된다. 빈출 포인트는 다음과 같다.

1. **세 언어의 역할 분리**: "HTML은 구조, CSS는 표현, JavaScript는 행위"라는 한 문장을 뼈대로 두고 문제를 읽는다. 역할이 바뀐 보기는 오답이다.
2. **HTML5 의미론 태그**: `header`·`nav`·`main`·`section`·`article`·`aside`·`footer` 태그의 용도 구분. "독립적으로 배포 가능한 콘텐츠는?" → `article`처럼 바로 답을 떠올릴 수 있어야 한다.
3. **CSS 선택자 우선순위**: **인라인 > ID > 클래스·속성·가상 클래스 > 요소·가상 요소** 순서와 `!important` 예외. 가중치 튜플을 계산해 비교하는 유형 역시 출제된다.
4. **박스 모델**: 요소 너비 계산 방식. `box-sizing: border-box`에서는 `width`에 패딩과 테두리가 포함된다는 점이 포인트이다.
5. **Flexbox와 Grid**: 1차원 vs 2차원, 주축·교차축 개념, `justify-content`와 `align-items`의 방향 구분.
6. **JavaScript 변수 선언**: `var`·`let`·`const`의 스코프와 호이스팅 차이. 특히 `var`의 함수 스코프와 호이스팅으로 인한 `undefined` 결과는 단골 문제이다.
7. **함수와 화살표 함수**: 화살표 함수가 자신의 `this`를 가지지 않는다는 사실과 선언 시점 스코프의 `this`를 참조한다는 점.
8. **DOM 조작 API**: `getElementById`, `querySelector`, `addEventListener`의 용도 구분. 이벤트 전파 3단계.
9. **비동기 처리**: 콜백·프로미스·`async/await`의 등장 배경과 상태(`pending`·`fulfilled`·`rejected`).
10. **접근성**: ARIA 속성의 용도와 "의미론 태그가 우선"이라는 원칙.

선택지에 자주 등장하는 오답 패턴으로는 "CSS가 행위를 정의한다", "HTML5의 `<main>` 태그는 여러 개 사용할 수 있다", "`let`은 함수 스코프이다", "`var`는 호이스팅되지 않는다", "화살표 함수는 자신만의 `this`를 가진다" 같은 문장이 있다. 이런 문장은 모두 오답이므로 즉시 걸러낼 수 있어야 한다.

### 6.2. 실무 활용

실무에서는 이 세 기술을 직접 손으로 작성하는 경우도 있지만, 대부분의 프로젝트는 UI 프레임워크와 번들러, 전처리기(Sass 등) 위에서 개발한다. 그러나 프레임워크가 생성하는 결과물도 결국에는 HTML·CSS·JS이며, 성능·접근성·SEO 문제를 디버깅할 때는 반드시 저수준 표준으로 돌아와야 한다. 다음과 같은 상황에서 기본기가 직접 드러난다.

- **디자인 시스템 구현**: 박스 모델·Flexbox·Grid·CSS 변수로 공용 컴포넌트의 레이아웃·테마를 설계한다.
- **접근성 개선**: 시맨틱 태그·ARIA·키보드 포커스·대비(contrast)를 점검한다.
- **성능 최적화**: 크리티컬 렌더링 경로 이해, 이미지 지연 로딩, `defer`·`async` 적절 사용.
- **브라우저 간 호환성**: 표준 사양 확인과 폴리필(polyfill) 적용.
- **보안**: `innerHTML` 남용 금지, 사용자 입력 이스케이프, CSP(Content Security Policy) 설정([관련: 2_4_1_보안_취약성_개념.md] 참고).

## 7. 자주 틀리는 점 · 암기 포인트

- **역할 분리 암기**: "HTML=뼈대(구조), CSS=피부(표현), JS=근육(행위)" — 시험에서 역할이 바뀐 보기는 무조건 오답.
- **`<main>`은 한 문서에 하나만** 사용하며, `<section>`은 여러 개 가능. `<article>`은 "독립적으로 배포 가능한" 콘텐츠를 담는다는 문구를 꼭 기억한다.
- **CSS 우선순위**: 인라인 > ID > 클래스·속성·가상 클래스 > 요소·가상 요소. `!important`는 캐스케이드 일반 규칙을 무시한다.
- **박스 모델 순서(안→밖)**: content → padding → border → margin. 이것을 거꾸로 표기한 보기는 오답이다.
- **`display`와 가시성 구분**: `display: none`은 공간도 차지하지 않는다. `visibility: hidden`은 공간은 있지만 보이지 않음. `opacity: 0`은 이벤트를 받는다.
- **`var` 호이스팅**: 선언만 끌어올려지고 값은 `undefined`로 초기화되어 `TypeError`가 아닌 `undefined`가 출력된다. 반면 `let`·`const`는 선언 전에 접근하면 `ReferenceError`가 발생한다(TDZ).
- **화살표 함수의 `this`**: 화살표 함수는 자신만의 `this`를 갖지 않는다. `arguments`도 없다.
- **`==` vs `===`**: `==`는 암묵적 형 변환 후 비교, `===`는 형까지 일치해야 하는 엄격 비교. 시험·실무 모두 **`===` 권장**.
- **프로미스 상태 세 가지**: 대기(pending) → 이행(fulfilled) 또는 거부(rejected). 상태는 한 번 확정되면 변하지 않는다.
- **이벤트 전파 3단계(캡처→타깃→버블링)**: `addEventListener`의 세 번째 인자로 캡처링 단계 지정 가능. 기본은 버블링.
- **Flexbox=1차원, Grid=2차원**. Flexbox는 주축 하나를 따라 정렬, Grid는 행·열을 동시에 정의.

암기용 두문자어·문장 예시.

- **HNM SAAF**: `header`·`nav`·`main`·`section`·`article`·`aside`·`footer` — HTML5 의미론 태그 일곱 가지.
- **CPB M**: content·padding·border·margin — 박스 모델 안쪽에서 바깥쪽.
- **VLC**: `var`=함수 스코프, `let`·`const`=블록 스코프, `const`는 재할당 금지.

## 8. 연습 문제

### 문제 1 (4지선다)

다음 중 HTML5 의미론 태그와 용도가 **잘못** 짝지어진 것은?

① `<header>` — 문서나 섹션의 머리글(로고·내비게이션)
② `<nav>` — 내비게이션 링크 모음
③ `<aside>` — 문서의 주요 콘텐츠 영역
④ `<article>` — 독립적으로 배포 가능한 콘텐츠 단위

**[정답]** ③  
**해설:** `<aside>`는 본문과 간접적으로 관련된 부가 정보(사이드바 등)를 담는 태그이다. 문서의 주요 콘텐츠 영역에 해당하는 태그는 `<main>`이며, 한 문서에 한 번만 사용한다.

### 문제 2 (4지선다)

다음 CSS가 주어졌을 때, `<p id="msg" class="text">...</p>` 요소의 최종 글자 색상으로 옳은 것은?

```css
p          { color: black; }
.text      { color: blue; }
#msg       { color: red; }
p.text     { color: green; }
```

① black  ② blue  ③ red  ④ green

**[정답]** ③  
**해설:** 선택자 우선순위(specificity)를 튜플로 비교하면 `p` = (0,0,0,1), `.text` = (0,0,1,0), `#msg` = (0,1,0,0), `p.text` = (0,0,1,1) 이다. 가장 큰 값은 `#msg` (0,1,0,0)이므로 ID 선택자가 이기고 글자색은 **red**가 된다.

### 문제 3 (4지선다)

다음 JavaScript 코드를 실행했을 때 **콘솔 출력 결과**로 옳은 것은?

```javascript
console.log(a);
var a = 10;

console.log(b);
let b = 20;
```

① `undefined`, `undefined`
② `undefined`, `ReferenceError`
③ `ReferenceError`, `ReferenceError`
④ `10`, `20`

**[정답]** ②  
**해설:** `var`는 선언이 호이스팅되면서 `undefined`로 초기화되므로 선언 이전 참조 시 `undefined`가 출력된다. 반면 `let`은 블록 스코프이고 TDZ(Temporal Dead Zone)가 적용되어 선언 이전 참조 시 `ReferenceError: Cannot access 'b' before initialization`이 발생한다.

### 문제 4 (4지선다)

Flexbox와 Grid 레이아웃에 대한 설명으로 **옳은 것**은?

① Flexbox는 2차원 레이아웃, Grid는 1차원 레이아웃이다.
② Flexbox의 `justify-content`는 교차축 방향 정렬을 결정한다.
③ Grid는 `grid-template-columns`와 `grid-template-rows`로 행·열을 동시에 정의할 수 있다.
④ `display: flex`를 선언하면 자식 요소가 자동으로 절대 위치(`position: absolute`)를 가진다.

**[정답]** ③  
**해설:** Flexbox는 주축 한 방향을 따라 배치하는 **1차원 레이아웃**이고, Grid는 행과 열을 동시에 정의하는 **2차원 레이아웃**이다. `justify-content`는 **주축** 방향 정렬을 담당하며, `display: flex`가 자식 요소의 `position`을 절대 위치로 바꾸지 않는다.

### 문제 5 (약술형)

CSS 박스 모델(box model)의 네 가지 구성 요소를 안쪽부터 바깥쪽 순서로 쓰고, `box-sizing: border-box` 속성이 요소의 너비 계산에 미치는 영향을 설명하시오.

**[정답]**

박스 모델의 구성 요소는 안쪽부터 **콘텐츠(content) → 패딩(padding) → 테두리(border) → 마진(margin)** 순서이다. 기본값인 `box-sizing: content-box`에서는 `width`가 콘텐츠 영역만을 의미하므로, 실제 요소가 차지하는 가로 공간은 `width + padding(좌우) + border(좌우)`가 된다. 반면 `box-sizing: border-box`에서는 `width`에 패딩과 테두리가 포함되므로, 지정한 `width`가 곧 콘텐츠·패딩·테두리를 모두 합친 크기가 된다. 이 때문에 `border-box`를 사용하면 너비 계산이 직관적이며 반응형 레이아웃에서 오차를 줄일 수 있어 실무에서 기본값처럼 쓰이는 경우가 많다.

## 9. 부록: 외부 권위자료 통합 (L3 보강)

이 부록은 정처산기 필기 범위를 넘어서 MDN(Mozilla Developer Network) 공식 문서, IETF RFC 7230(HTTP/1.1), Refactoring Guru 디자인 패턴, TTA 정보통신용어사전을 기반으로 HTML·CSS·JavaScript 의 최신 표준과 실무 관용을 심화한다. §1~§8 본문에서 설명한 개념을 국제 표준과 교차 검증하고, 시험 범위 밖이지만 실무에서 반드시 알아야 할 WHATWG·W3C·TC39 표준화 체계, HTML5·CSS3·ES2024 진화, 웹 플랫폼 확장(Web Components·Service Worker·WebAssembly)을 다룬다.

### 9.1 공식 spec · docs 핵심 발췌

#### 9.1.1 MDN — HTML 정의와 역할

> **MDN Web Docs — HTML: HyperText Markup Language** (developer.mozilla.org/en-US/docs/Web/HTML 발췌·번역)
>
> HTML(HyperText Markup Language)은 웹의 가장 기본적인 구성 블록이다. HTML은 웹 콘텐츠의 **의미와 구조(meaning and structure)**를 정의한다. HTML 외의 다른 기술들은 일반적으로 웹 페이지의 외관·표현(CSS)이나 기능·행위(JavaScript)를 기술하기 위해 사용된다. "하이퍼텍스트(Hypertext)"는 한 웹 사이트 안에서든 서로 다른 웹 사이트 사이에서든 페이지들을 연결하는 링크를 뜻한다. HTML은 마크업(markup)을 사용해 텍스트·이미지·기타 콘텐츠를 웹 브라우저에서 표시하기 위해 주석처럼 태그를 붙인다. HTML 마크업은 `<head>`, `<title>`, `<body>`, `<header>`, `<footer>`, `<article>`, `<section>`, `<p>`, `<div>`, `<nav>`, `<aside>` 등 특수한 "요소(element)"들을 포함한다. HTML 요소는 문서에서 `<` 와 `>` 로 둘러싸인 **태그(tag)**로 다른 텍스트와 구분된다. 태그 이름은 대소문자를 구분하지 않으나, 관례와 권장 사항은 태그를 소문자로 작성하는 것이다.
>
> *원문: "HTML (HyperText Markup Language) is the most basic building block of the Web. It defines the meaning and structure of web content. ... HTML markup includes special "elements" such as <head>, <title>, <body>, <header>, <footer>, <article>, <section>..."*

이 발췌는 본문 §1·§2 에서 다룬 "HTML=구조(structure)" 정의를 국제 표준 문서로 재확인한다. 특히 MDN 은 HTML 을 **의미(meaning)**와 **구조(structure)** 두 축으로 정의하는데, 이는 시맨틱 태그(semantic tag)의 존재 이유를 설명한다. 단순히 화면에 무언가를 배치하는 것이 아니라 "이 영역은 내비게이션이다", "이 섹션은 기사 본문이다" 같은 의미를 문서에 새겨, 스크린 리더·검색 엔진·브라우저 확장이 구조를 이해할 수 있도록 돕는 것이다.

#### 9.1.2 MDN — CSS 모듈화·버저닝

> **MDN Web Docs — CSS: Cascading Style Sheets** (developer.mozilla.org/en-US/docs/Web/CSS 발췌·번역)
>
> CSS(Cascading Style Sheets)는 HTML 이나 XML(SVG·MathML·XHTML 같은 XML 계통 포함)로 작성된 문서의 표현(presentation)을 기술하는 스타일시트 언어이다. CSS 는 요소가 화면·종이·음성·기타 매체에서 어떻게 렌더링될지를 기술한다. CSS 는 개방형 웹(open web)의 핵심 언어 중 하나이며, W3C 규격에 따라 웹 브라우저 전반에서 표준화되어 있다. 과거에는 CSS 규격의 여러 부분이 동기적으로(synchronously) 개발되었고, 이를 통해 가장 최신의 권고안을 버전 관리할 수 있었다 — CSS1, CSS2.1, 심지어 CSS3 라는 이름을 들어 보았을 것이다. **CSS3 나 CSS4 는 앞으로도 없을 것이다 — 이제는 모두 그냥 "CSS"이며, 개별 CSS 모듈이 자체 버전 번호를 가진다.** CSS 2.1 이후 규격의 범위가 크게 확장되면서 각 모듈의 진도가 서로 크게 달라졌기 때문에, 이제는 모듈별로 분리하여 개발·릴리스하는 편이 더 효율적이다. W3C 는 이제 CSS 규격 전체를 버저닝하는 대신 주기적으로 **최신 안정 상태의 스냅샷(snapshot)**을 찍으며, 개별 모듈은 CSS Color Module Level 5 처럼 **레벨(level)** 번호를 가진다.
>
> *원문: "There will never be a CSS3 or a CSS4; rather, everything is now just "CSS" with individual CSS modules having version numbers. ... Instead of versioning the CSS specification, W3C now periodically takes a snapshot of the latest stable state of the CSS specification and individual modules progress."*

이 발췌는 본문 §2 에서 "CSS3"라고 언급한 부분을 보완하는 중요한 맥락이다. 실무와 시험 기출에서는 여전히 **CSS3**라는 관습적 용어가 쓰이지만, W3C 공식 관점에서는 2011 년 CSS 2.1 을 마지막으로 통합 버전 번호가 사라졌고, 지금은 **Selectors Level 4**, **CSS Grid Layout Module Level 2**, **CSS Color Module Level 5** 같은 **모듈별 레벨링(modular leveling)** 체계로 진행된다. 컨테이너 쿼리(container queries, 2022), CSS nesting(2023), `@layer` cascade layers(2022), `:has()` 부모 선택자(2022) 같은 최신 기능도 각자 속한 모듈의 레벨로 추적된다.

#### 9.1.3 MDN — JavaScript 언어 특성과 ECMAScript

> **MDN Web Docs — JavaScript** (developer.mozilla.org/en-US/docs/Web/JavaScript 발췌·번역)
>
> JavaScript(JS)는 **일급 함수(first-class functions)**를 가진 가볍고 해석형(interpreted) 또는 JIT(just-in-time) 컴파일형 프로그래밍 언어이다. 웹 페이지의 스크립트 언어로 가장 잘 알려져 있지만, Node.js, Apache CouchDB, Adobe Acrobat 같은 비-브라우저 환경에서도 사용된다. JavaScript 는 **프로토타입 기반(prototype-based), 가비지 수집형(garbage-collected), 동적(dynamic)** 언어이며, 명령형(imperative)·함수형(functional)·객체지향(object-oriented) 등 여러 패러다임을 지원한다. JavaScript 의 표준은 **ECMAScript Language Specification (ECMA-262)**과 **ECMAScript Internationalization API specification (ECMA-402)**이다. 자바스크립트를 자바 프로그래밍 언어와 혼동하지 말 것 — JavaScript 는 "해석된 자바(Interpreted Java)"가 아니다. "Java"와 "JavaScript"는 모두 Oracle 의 미국 및 기타 국가 등록 상표이지만, 두 언어는 문법·의미론·용도가 매우 다르다.
>
> *원문: "JavaScript (JS) is a lightweight interpreted (or just-in-time compiled) programming language with first-class functions. ... JavaScript is a prototype-based, garbage-collected, dynamic language, supporting multiple paradigms such as imperative, functional, and object-oriented. ... The standards for JavaScript are the ECMAScript Language Specification (ECMA-262) and the ECMAScript Internationalization API specification (ECMA-402)."*

이 발췌는 본문 §1 에서 "JavaScript는 ECMA International이 ECMAScript라는 이름으로 표준화"한다고 짧게 언급한 사실을 공식 표준명까지 확인해 준다. 핵심 키워드는 **일급 함수**(함수를 값처럼 다룸), **프로토타입 기반**(클래스가 아닌 프로토타입 체인으로 상속), **다중 패러다임** 세 가지이다. 시험에서는 "JavaScript 는 Java 와 문법적으로 유사한 언어이다"라는 선지가 자주 출제되는데, MDN 공식 문서는 이를 **명백한 오답**으로 못 박고 있다.

#### 9.1.4 RFC 7230 — HTTP/1.1 요청·응답 기본

> **IETF RFC 7230 — Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing** (R. Fielding, J. Reschke, June 2014, §2.1 Client/Server Messaging 발췌·번역)
>
> HTTP 는 신뢰할 수 있는 전송계층 또는 세션계층 "연결(connection)"을 통해 메시지를 교환하며 동작하는 **무상태(stateless) 요청/응답 프로토콜**이다. HTTP "클라이언트"는 하나 이상의 HTTP 요청을 보내기 위해 서버에 연결을 수립하는 프로그램이다. HTTP "서버"는 HTTP 응답을 보냄으로써 HTTP 요청을 서비스하기 위해 연결을 수락하는 프로그램이다. **"사용자 에이전트(user agent)"**라는 용어는 요청을 개시하는 다양한 클라이언트 프로그램을 지칭하며, 이는 브라우저, 스파이더(spider, 웹 기반 로봇), 명령줄 도구, 커스텀 애플리케이션, 모바일 앱 등을 포함한다(이에 국한되지 않음). HTTP 는 **Uniform Resource Identifier(URI)** 표준 [RFC3986] 에 의존하여 대상 리소스와 리소스 간 관계를 나타낸다. 대부분의 HTTP 통신은 URI 로 식별된 어떤 리소스의 표현에 대한 **검색 요청(GET)**으로 구성된다.
>
> *원문: "HTTP is a stateless request/response protocol that operates by exchanging messages across a reliable transport- or session-layer "connection". An HTTP "client" is a program that establishes a connection to a server for the purpose of sending one or more HTTP requests. ... The term "user agent" refers to any of the various client programs that initiate a request, including (but not limited to) browsers, spiders, command-line tools..."*

이 RFC 7230 발췌는 본문에서 다루지 않았던 **브라우저-서버 상호작용의 저수준 프로토콜**을 보완한다. JavaScript 의 `fetch()`, `XMLHttpRequest`, 또는 HTML 의 `<form action>`, `<a href>` 모두 결국 이 HTTP 메시지를 주고받는 것이다. 특히 **무상태(stateless)** 라는 특성 때문에 쿠키(Cookie), 세션 ID, JWT(JSON Web Token) 같은 추가 메커니즘으로 상태를 유지해야 함을 기억해야 한다.

#### 9.1.5 Refactoring Guru — 디자인 패턴 카탈로그

> **Refactoring Guru — Design Patterns** (refactoring.guru/design-patterns 발췌·번역)
>
> 디자인 패턴(design patterns)은 소프트웨어 설계에서 자주 발생하는 공통 문제에 대한 전형적인 해결책이다. 각 패턴은 당신의 코드에서 특정 설계 문제를 해결하기 위해 맞춤화할 수 있는 **청사진(blueprint)**과 같다. 패턴 카탈로그는 의도(intent)에 따라 그룹화된 22 개의 고전적 디자인 패턴 목록이다. 패턴은 소프트웨어 설계의 공통 문제에 대한 해결책의 도구 상자(toolkit)이다. 패턴은 팀이 더 효율적으로 의사소통할 수 있도록 돕는 **공통 언어(common language)**를 정의한다. 디자인 패턴은 복잡성·상세도·적용 범위에 따라 다르다. 또한 의도에 의해 분류될 수 있고, 크게 세 그룹으로 나뉜다 — **생성(Creational)·구조(Structural)·행위(Behavioral)**.
>
> *원문: "Design patterns are typical solutions to common problems in software design. Each pattern is like a blueprint that you can customize to solve a particular design problem in your code. ... they can be categorized by their intent and divided into three groups."*

JavaScript 실무에서 자주 쓰이는 디자인 패턴은 **Module(모듈), Singleton(싱글톤), Observer(옵저버, EventEmitter·pub-sub), Factory(팩토리), Decorator(데코레이터, HOC·프록시), Strategy(전략)** 등이며, 모두 GoF 23 패턴의 직계 자손이다. React 의 `useReducer` 훅은 Command 패턴·Redux 는 Observer+Command 조합, Vue 의 reactivity 는 Proxy+Observer 조합에 해당한다.

### 9.2 WHATWG·W3C·TC39 — 웹 표준화 삼각 체계

현대 웹 플랫폼은 세 기관이 서로 역할을 분담한다. HTML 은 **WHATWG(Web Hypertext Application Technology Working Group)**이 **Living Standard** 방식으로 관리하고, CSS 와 기타 웹 API 는 **W3C(World Wide Web Consortium)**이 모듈별로 **Level** 을 매겨 관리하며, JavaScript 언어 자체는 **TC39(Technical Committee 39 of Ecma International)**이 매년 **ECMAScript** 판본을 발표한다.

**WHATWG HTML Living Standard** 는 "버전"이 없다는 점이 특이하다. HTML5(2014 W3C Recommendation) 이후, WHATWG 는 더 이상 HTML6·HTML7 같은 새 버전을 만들지 않고, `html.spec.whatwg.org` 에 상시 업데이트되는 단일 문서로 진화한다. 2019 년 W3C 와 WHATWG 가 **HTML 및 DOM 사양은 WHATWG 가 단독 관리**하도록 합의하여 현재는 실질적으로 WHATWG 가 원본(source of truth)이다. `<dialog>`, `<details>`, `<picture>`, 폼 검증 API, Web Components 같은 기능도 이 Living Standard 에서 추가된 것이다.

**CSS Working Group** 은 개별 모듈을 **Level 1, 2, 3, 4, 5...** 로 단계별 발전시킨다. 예를 들어 **Selectors Level 4** 는 `:is()`, `:where()`, `:has()` 를, **CSS Color Module Level 4** 는 `hsl()`·`hwb()`·`lab()`·`lch()`·`color()` 함수를, **CSS Grid Layout Module Level 2** 는 `subgrid` 를 추가했다. 시험에서 "CSS3"를 묻는 문제가 출제되어도 이는 관행적 표현이며, 실무에서는 "이 기능은 Selectors Level 4 이상이 필요하다" 같은 식으로 모듈 단위로 말한다.

**ECMAScript(ECMA-262)** 는 TC39 가 매년 새 판본을 발행하는 언어 규격이다. ES5(2009) → ES6/ES2015(2015) 가 대전환점이었고, 이후 ES2016·ES2017·...·ES2024 처럼 매년 소폭 개선된다. 새 기능은 **Stage 0(strawperson) → Stage 1(proposal) → Stage 2(draft) → Stage 3(candidate) → Stage 4(finished)**의 5 단계 TC39 프로세스를 거친 뒤 규격에 편입된다. `async/await` 는 ES2017, 옵셔널 체이닝(`?.`)·널 병합(`??`)은 ES2020, 톱 레벨 `await` 는 ES2022, `Array.prototype.group` 은 ES2024 에 추가되었다. 이 제안 상태를 추적하는 공식 저장소는 `github.com/tc39/proposals` 이다.

| 기관 | 소관 | 방식 | 대표 문서 |
|---|---|---|---|
| WHATWG | HTML·DOM·Fetch API | Living Standard (상시 업데이트) | html.spec.whatwg.org |
| W3C CSS WG | CSS 전 모듈 | 모듈별 Level 1~5+ | www.w3.org/Style/CSS/ |
| TC39 (Ecma Int'l) | ECMAScript (JS 언어) | 연 1회 판본 (ES2015, ES2024...) | tc39.es/ecma262/ |
| IETF | HTTP·URI·MIME | RFC (Request for Comments) | rfc-editor.org |

이 삼각 체계는 브라우저 업체들(Google·Mozilla·Apple·Microsoft)과 커뮤니티가 공동 참여하며, 각 기능은 **Can I use (caniuse.com)**에서 브라우저 지원 현황을 실시간 확인할 수 있다. 실무에서 새 기능을 도입할 때는 반드시 "우리 사용자의 브라우저 풀에서 이 기능이 지원되는가?"를 검증해야 한다.

### 9.3 HTML5·CSS3·ES2024 기능 진화 비교

HTML 은 1993 년 초기 HTML 에서 출발하여 2014 년 HTML5 로 대형 개정을 거쳤다. CSS 는 1996 년 CSS1 에서 출발하여 2011 년 CSS 2.1 이후 모듈별 발전이 이어지고 있다. JavaScript 는 1995 년 최초 릴리스 이후 1997 년 ES1 → 2015 년 ES6 → 2024 년 ES15 로 진화했다. 다음은 시험·실무에 자주 등장하는 기능들을 판본별로 정리한 것이다.

| 기술 | 판본 | 해(년) | 주요 신기능 |
|---|---|---|---|
| HTML | HTML 4.01 | 1999 | 프레임셋·스크립트 속성 표준화, XHTML 기초 |
| HTML | HTML5 | 2014 (W3C Rec) | 시맨틱 태그(header/nav/article/section/aside/footer), `<video>`·`<audio>`·`<canvas>`, 폼 검증, localStorage, Web Workers |
| HTML | Living Standard | 2019~ | `<dialog>`, `<details>`, `<picture>`, Web Components(Custom Elements·Shadow DOM), Fetch API |
| CSS | CSS 2.1 | 2011 | 미디어 타입, 복잡한 선택자, 포지셔닝, 테이블, 페이지 레이아웃 |
| CSS | CSS3 (모듈 시작) | 2012 ~ | 미디어 쿼리, `border-radius`, `transform`·`transition`·`animation`, `@font-face`, gradient |
| CSS | Flexbox L1 | 2012 W3C CR | `display:flex`, `justify-content`, `align-items`, `flex-grow/shrink/basis` |
| CSS | Grid L1 | 2017 W3C CR | `display:grid`, `grid-template-columns/rows`, `grid-template-areas`, `gap` |
| CSS | Container Queries | 2022 W3C CR | `@container`, `container-type`, `container-name` |
| CSS | `:has()` 부모 선택자 | 2022 Selectors L4 | 부모·형제 요소를 자식 조건으로 선택 |
| CSS | CSS Nesting | 2023 CSS Nesting L1 | Sass 없이 CSS 에서 셀렉터 중첩 |
| JS | ES5 | 2009 | `strict mode`, `Array.prototype.forEach/map/filter/reduce`, `JSON`, `Object.create`/`defineProperty` |
| JS | ES6 / ES2015 | 2015 | `let`·`const`, 화살표 함수, 클래스, 모듈 `import/export`, 디스트럭처링, 스프레드, Promise, Symbol, Map/Set, 템플릿 리터럴 |
| JS | ES2016 | 2016 | `Array.prototype.includes`, 지수 연산자 `**` |
| JS | ES2017 | 2017 | `async/await`, `Object.entries`·`values`, `String.prototype.padStart`·`padEnd` |
| JS | ES2018 | 2018 | Rest/Spread for objects, `Promise.prototype.finally`, async iteration |
| JS | ES2019 | 2019 | `Array.prototype.flat`·`flatMap`, `Object.fromEntries`, optional catch binding |
| JS | ES2020 | 2020 | 옵셔널 체이닝 `?.`, 널 병합 `??`, BigInt, `Promise.allSettled`, dynamic import |
| JS | ES2021 | 2021 | `String.prototype.replaceAll`, logical assignment `&&=`·`\|\|=`·`??=`, `Promise.any`, WeakRef |
| JS | ES2022 | 2022 | 톱 레벨 await, 클래스 private fields `#`, `.at()` 메서드, `Object.hasOwn` |
| JS | ES2023 | 2023 | `Array.prototype.toSorted`·`toReversed`·`toSpliced`, Hashbang 문법 |
| JS | ES2024 | 2024 | `Array.prototype.group`·`groupToMap`(stage 4 재도전), Promise.withResolvers, 정규식 v 플래그 |

이 표는 본문 §2 에서 짧게 다룬 "매년 점진적으로 새 기능을 추가하고 있다"는 설명을 구체화한다. 정처산기 시험은 주로 ES5·ES6 수준에서 출제되지만, 실무 프로젝트는 ES2020 이상의 옵셔널 체이닝과 널 병합을 기본으로 쓰며, React 18·Vue 3 같은 프레임워크도 ES2022+ 기능을 내부적으로 사용한다.

### 9.4 신규 Mermaid 다이어그램

#### 9.4.1 브라우저 렌더링 파이프라인 상세

HTML 문서가 DOM 트리가 되고, CSS 가 CSSOM 이 되어 렌더 트리로 합쳐지는 과정은 본문 §3.1 에서 언급했다. 여기서는 이를 더 자세히 확장하여 **파싱 → 스타일 계산 → 레이아웃 → 페인트 → 합성(composite)**의 5 단계를 보인다. 합성 단계는 GPU 가 레이어를 합성하는 최종 단계로, `transform`·`opacity`·`will-change` 속성이 성능에 큰 영향을 준다.

```mermaid
flowchart LR
    A["HTML 바이트 스트림"] --> B["토크나이저(Tokenizer)"]
    B --> C["DOM 트리"]
    D["CSS 바이트 스트림"] --> E["CSS 파서"]
    E --> F["CSSOM 트리"]
    C --> G["렌더 트리<br/>(Render Tree)"]
    F --> G
    G --> H["레이아웃<br/>(Layout/Reflow)"]
    H --> I["페인트<br/>(Paint)"]
    I --> J["합성<br/>(Composite)"]
    J --> K["화면 출력"]
    L["JavaScript"] -.DOM API.-> C
    L -.CSSOM API.-> F
    L -.requestAnimationFrame.-> J
```

이 다이어그램은 성능 최적화 관점에서 중요하다. `width`·`height` 변경은 레이아웃을 재계산시키고(reflow), `background-color` 변경은 페인트만 재실행되며, `transform`·`opacity` 변경은 합성 단계만 건드려 **GPU 가속(GPU acceleration)**이 가능하다. 60fps 애니메이션을 위해서는 가능한 한 합성 단계 속성만 변경해야 한다.

#### 9.4.2 이벤트 루프와 큐 우선순위

본문 §5.7 에서 이벤트 루프를 텍스트 블록으로 그렸으나, 여기서는 Mermaid 로 **Call Stack → Microtask Queue → Render → Macrotask Queue** 흐름과 각 큐를 채우는 API 를 명시한다.

```mermaid
flowchart TD
    Stack["Call Stack<br/>(실행 중)"] -->|비우면| MicroQ["Microtask Queue"]
    MicroQ -->|Promise.then<br/>queueMicrotask<br/>MutationObserver| Stack
    MicroQ -->|전부 비우면| Render["렌더링 기회<br/>(requestAnimationFrame·paint)"]
    Render -->|다음 틱| MacroQ["Macrotask Queue"]
    MacroQ -->|setTimeout<br/>setInterval<br/>I/O 콜백<br/>DOM 이벤트| Stack
    MacroQ -->|하나만 꺼내서| Stack
```

마이크로태스크 큐는 "한 매크로태스크가 끝날 때마다 **전부** 비우고" 넘어가지만, 매크로태스크 큐는 "한 틱에 **하나만** 처리하고" 렌더링 기회를 본다. 따라서 `setTimeout(fn, 0)` 과 `Promise.resolve().then(fn)` 은 **항상 후자가 먼저 실행**된다.

#### 9.4.3 CSS 선택자 우선순위(Specificity) 계산 흐름

본문 §4.3·§5.6 에서 (a, b, c, d) 4튜플 계산을 설명했다. 이를 플로우차트로 단계화하여 **!important 검사 → 인라인 → ID → 클래스·속성·가상 → 요소·가상요소 → 선언 순서** 흐름을 명시한다.

```mermaid
flowchart TD
    Start["두 규칙이 같은 속성을 놓고 경합"] --> Imp{"!important 가<br/>한쪽만 붙었는가?"}
    Imp -->|Yes| ImpWin["!important 붙은 쪽 승리"]
    Imp -->|No 또는 둘 다| Inline{"인라인<br/>style 속성?"}
    Inline -->|Yes| InlineWin["인라인 승리<br/>(특이도 A=1)"]
    Inline -->|No| IDCount{"ID 선택자<br/>개수 비교"}
    IDCount -->|다름| IDWin["ID 많은 쪽 승리<br/>(특이도 B)"]
    IDCount -->|같음| ClsCount{"클래스·속성·<br/>가상 클래스 개수"}
    ClsCount -->|다름| ClsWin["많은 쪽 승리<br/>(특이도 C)"]
    ClsCount -->|같음| ElemCount{"요소·가상 요소<br/>개수 비교"}
    ElemCount -->|다름| ElemWin["많은 쪽 승리<br/>(특이도 D)"]
    ElemCount -->|같음| Order["선언 순서 — 나중 것 승리"]
```

이 흐름은 시험 문제에서 여러 CSS 규칙 중 최종 적용되는 값을 묻는 유형을 풀 때 그대로 따라가면 된다. `!important` 는 우선순위 체계 전체 위에 군림하므로 가장 먼저 검사한다.

#### 9.4.4 HTTP 요청·응답 메시지 구조 (RFC 7230)

`fetch()`·`XMLHttpRequest`·`<form>` 이 실제로 주고받는 HTTP 메시지의 구조를 RFC 7230 기반으로 나타낸다. 요청 라인(Request Line) → 헤더 필드 → 빈 줄 → 본문(Body) 구조이다.

```mermaid
sequenceDiagram
    participant UA as "User Agent<br/>(브라우저)"
    participant O as "Origin Server"
    UA->>O: "Request Line: GET /hello.txt HTTP/1.1"
    UA->>O: "Headers: Host, User-Agent, Accept-Language"
    UA->>O: "빈 줄 (CRLF)"
    UA->>O: "Body (선택, POST 등에서)"
    O-->>UA: "Status Line: HTTP/1.1 200 OK"
    O-->>UA: "Headers: Date, Server, Content-Type, Content-Length"
    O-->>UA: "빈 줄 (CRLF)"
    O-->>UA: "Body: Hello World! ..."
```

이 구조는 HTTP/1.1 의 텍스트 기반 메시지를 그대로 반영한 것이다. HTTP/2·HTTP/3 에서는 바이너리 프레이밍을 사용하지만, 의미론(메서드·URI·헤더·본문)은 동일하다. `fetch("/api").then(r => r.json())` 호출이 내부적으로 이 5 줄짜리 텍스트 메시지를 만들어 서버로 보낸다.

#### 9.4.5 Web Components·Shadow DOM 캡슐화 모델

HTML5 Living Standard 의 핵심 기능인 Web Components 는 **Custom Elements(사용자 정의 요소) + Shadow DOM(섀도우 돔) + HTML Templates** 세 축으로 구성된다. React·Vue 같은 프레임워크 없이도 재사용 가능한 컴포넌트를 만들 수 있는 웹 플랫폼 표준이다.

```mermaid
classDiagram
    class HTMLElement {
        <<built-in>>
        +attachShadow(init) ShadowRoot
        +connectedCallback()
        +disconnectedCallback()
        +attributeChangedCallback()
    }
    class CustomElement {
        <<custom>>
        +static observedAttributes
        +constructor()
        +render()
    }
    class ShadowRoot {
        +mode: "open | closed"
        +innerHTML
        +스타일_격리: true
    }
    class HTMLTemplate {
        +content: DocumentFragment
    }
    HTMLElement <|-- CustomElement : extends
    CustomElement o-- ShadowRoot : attachShadow
    CustomElement ..> HTMLTemplate : uses
```

Shadow DOM 은 **스타일 격리(style encapsulation)**와 **DOM 격리**를 동시에 제공한다. 외부 CSS 가 컴포넌트 내부를 건드리지 못하고, 내부 CSS 도 밖으로 새지 않는다. `<input type="range">` 같은 브라우저 내장 컴포넌트도 실제로는 Shadow DOM 으로 구현되어 있다.

### 9.5 심화 박스

#### 💡 심화: HTML5 · XHTML · HTML Living Standard — 버전 혼란 정리

수험생들이 가장 자주 헷갈리는 지점이다. **XHTML(2000)**은 HTML 4.01 을 XML 문법으로 엄격하게 재정의한 것으로, 태그를 모두 닫아야 하고(`<br />`) 속성값에 반드시 따옴표를 써야 하며 대소문자를 구분한다. 2009 년 W3C 는 **XHTML 2.0 개발을 중단**하고 HTML5 에 집중하기로 결정했다. **HTML5(2014)**는 W3C Recommendation 으로 공식 표준이 되었고, 시맨틱 태그·멀티미디어·폼 검증·localStorage·Web Workers 를 도입했다. 그러나 웹 플랫폼의 진화 속도가 너무 빨라 W3C 의 버전 관리 방식이 따라잡지 못하게 되자, 2019 년 **W3C-WHATWG 협약**으로 HTML 과 DOM 은 WHATWG 가 단독 관리하는 **Living Standard** 가 되었다. 따라서 2026 년 현재 "최신 HTML 버전"은 공식적으로 존재하지 않으며, WHATWG HTML Living Standard 가 유일한 원본이다. 시험에서는 여전히 "HTML5"라는 이름이 관습적으로 쓰이므로, 이것이 2014 년 이후 추가된 모든 현대 HTML 기능의 통칭이라고 이해하면 된다.

#### 💡 심화: CSS 레이아웃 모델 6 종 진화사

CSS 레이아웃은 6 단계로 진화했다. **(1) Normal Flow(블록·인라인)**는 CSS1 부터의 기본 흐름이다. **(2) Float 레이아웃**은 본래 이미지를 텍스트 주위에 감싸기 위해 만들어졌으나, 2000 년대 후반부터 2010 년대 중반까지 사이드바·그리드 레이아웃을 **꼼수로** 구현하는 용도로 쓰였다(`clearfix` hack 탄생). **(3) Positioning(`position: absolute/fixed/sticky`)**은 정밀한 좌표 제어를 제공하지만 문서 흐름에서 벗어나므로 접근성과 반응성을 해친다. **(4) Flexbox(2012 CR, 2017 PR)**는 1차원 레이아웃의 해결사로 등장하여 수직 중앙 정렬(`display:flex; align-items:center`) 같은 오랜 숙제를 단 두 줄로 해결했다. **(5) Grid(2017 CR)**는 행·열을 동시에 정의하는 2차원 레이아웃을 표준화했다. **(6) Subgrid(2023)·Container Queries(2022)**는 컴포넌트 지향 레이아웃의 마지막 조각을 맞춘다. 현대 실무에서는 페이지 전체는 Grid, 컴포넌트 내부는 Flexbox 를 쓰고, 반응형 미세 조정에 container query 를 사용하는 것이 표준 조합이다.

#### 💡 심화: JavaScript 동등성 비교 — `==`, `===`, `Object.is`

MDN 은 JavaScript 가 **세 가지 동등성 비교**를 제공한다고 명시한다. **`===` 엄격 동등(strict equality)**은 타입과 값이 모두 같아야 `true` 이다. **`==` 느슨한 동등(loose equality)**은 암묵적 타입 변환(type coercion) 후 비교하므로 `"0" == false` 가 `true` 가 되는 등 예측하기 어려운 결과를 낳는다(eslint `eqeqeq` 규칙이 기본 `===` 만 허용하는 이유). **`Object.is(a, b)`** 는 `===` 와 거의 같지만 두 가지 차이가 있다 — `Object.is(NaN, NaN)` 은 `true` 이고(`NaN === NaN` 은 `false`), `Object.is(+0, -0)` 은 `false` 이다(`+0 === -0` 은 `true`). React 의 `useMemo`·`useEffect` 의존성 배열 비교에 내부적으로 `Object.is` 가 쓰이므로 참조 동일성을 깊이 이해하려면 이 세 함수의 차이를 구분해야 한다.

#### 💡 심화: Service Worker · Web Worker · WebAssembly — 브라우저 외 실행 환경

JavaScript 는 원래 브라우저 메인 스레드에서만 실행되었으나, 현대 웹 플랫폼은 세 가지 추가 실행 환경을 제공한다. **Web Worker(2009)**는 메인 스레드와 분리된 배경 스레드에서 JS 를 실행하여 긴 계산이 UI 를 멈추지 않게 한다. DOM 에 접근할 수 없고, `postMessage`·`onmessage` 로만 통신한다. **Service Worker(2014~)**는 브라우저와 네트워크 사이에 **프록시처럼** 앉아 네트워크 요청을 가로채고 캐시 전략(Cache-First, Network-First, Stale-While-Revalidate)을 구현한다. PWA(Progressive Web App)·오프라인 앱의 핵심이다. **WebAssembly(Wasm, 2017 W3C Rec)**은 브라우저에서 거의 네이티브 속도로 실행되는 바이너리 포맷이다. C++·Rust·Go 로 작성한 코드를 `.wasm` 으로 컴파일하여 JavaScript 와 상호 운용할 수 있어, Figma·Google Earth·AutoCAD Web 같은 복잡한 애플리케이션을 브라우저에서 실행 가능하게 했다. 이 세 기술은 "JavaScript 는 단일 스레드"라는 본문 §5.3.5 의 설명을 보완하는 확장판이다.

### 9.6 추가 연습문제

#### 문제 6 (4지선다 — MDN 출처)

다음은 JavaScript 의 동등성 비교에 대한 설명이다. **옳지 않은** 것은?

```javascript
console.log(0 == "");         // A
console.log(0 === "");        // B
console.log(Object.is(NaN, NaN));  // C
console.log(NaN === NaN);     // D
```

① A 의 결과는 `true` 이다. `==` 는 타입 변환 후 비교하므로 `0 == ""` 는 `0 == 0` 이 된다.
② B 의 결과는 `false` 이다. `===` 는 타입이 다르면 바로 `false` 이다.
③ C 의 결과는 `true` 이다. `Object.is` 는 `NaN` 을 자기 자신과 같다고 판정한다.
④ D 의 결과는 `true` 이다. 모든 동등성 비교에서 `NaN` 은 자기 자신과 같다.

**[정답]** ④
**해설:** MDN 공식 문서에 따르면 `NaN` 은 `==`·`===` 어느 연산자에서도 자기 자신과 같지 않다 — `NaN === NaN` 은 `false` 이다. **예외는 `Object.is(NaN, NaN)`** 뿐이며, 이 함수는 `NaN` 을 자기 자신과 같다고 판정하도록 특별히 정의되었다. 따라서 ④ 는 오답이다.
**근거:** MDN — Equality comparisons and sameness (developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness)

#### 문제 7 (4지선다 — WHATWG·CSS Working Group 출처)

현대 웹 표준화 체계에 대한 설명으로 **옳은** 것은?

① HTML 의 최신 버전은 HTML5 이며 2014 년 W3C 가 Recommendation 으로 발행한 후 버전이 올라가지 않았다.
② HTML 과 DOM 사양은 현재 W3C 가 단독 관리하며, WHATWG 는 2019 년 협약 이후 참여하지 않는다.
③ CSS 는 2011 년 CSS 2.1 이후 통합 버전 번호가 사라졌고, 각 기능은 모듈별로 Level 번호를 가진다 (예: Selectors Level 4).
④ JavaScript 는 ECMA-262 표준이며 W3C 가 매년 새 판본을 발행한다.

**[정답]** ③
**해설:** ① 은 틀렸다 — HTML 은 2019 년 이후 WHATWG Living Standard 로 관리되며, "HTML5" 는 공식적으로는 2014 년 Recommendation 의 이름일 뿐이고 이후 계속 확장되고 있다. ② 는 거꾸로이다 — 2019 년 W3C-WHATWG 협약으로 **WHATWG 가 단독 관리**하게 되었고 W3C 는 리뷰 역할만 한다. ③ 은 MDN 공식 문서와 CSS Working Group 발표 그대로이다. ④ 는 틀렸다 — JavaScript 는 **ECMA International (TC39)**이 관리하며, 이름도 ECMAScript 이다. W3C 는 CSS 와 기타 웹 API 를 관리한다.
**근거:** MDN — CSS: Cascading Style Sheets (developer.mozilla.org/en-US/docs/Web/CSS), WHATWG HTML Living Standard (html.spec.whatwg.org), TC39 (tc39.es)

#### 문제 8 (코드 분석 — MDN·이벤트 루프)

다음 코드를 실행했을 때 콘솔 출력 순서로 옳은 것은?

```javascript
console.log("1");

setTimeout(() => console.log("2"), 0);

Promise.resolve().then(() => {
  console.log("3");
  return Promise.resolve();
}).then(() => console.log("4"));

queueMicrotask(() => console.log("5"));

console.log("6");
```

① 1, 6, 3, 5, 4, 2
② 1, 2, 3, 4, 5, 6
③ 1, 6, 3, 4, 5, 2
④ 1, 6, 5, 3, 4, 2

**[정답]** ①
**해설:** 먼저 동기 코드 `1`, `6` 이 실행된다. 그다음 마이크로태스크 큐가 비워진다 — 큐에는 `Promise.then(() => log 3)` 과 `queueMicrotask(() => log 5)` 가 등록 순서대로 들어 있어 `3`, `5` 순서로 실행된다. `log 3` 후에 `return Promise.resolve()` 가 **새로운 마이크로태스크를 추가**하여 `log 4` 가 실행된다(이것도 여전히 마이크로태스크 큐 소진 단계에 속함). 마이크로태스크 큐가 완전히 빈 다음에야 매크로태스크 큐에서 `setTimeout` 콜백 `log 2` 가 실행된다. 따라서 **1, 6, 3, 5, 4, 2** 이다.
**근거:** MDN — Event loop (developer.mozilla.org/en-US/docs/Web/JavaScript/EventLoop), WHATWG HTML Living Standard §8.1.5 "Event loops"

#### 문제 9 (HTTP 메시지 구조 — RFC 7230 출처)

RFC 7230 에 따라 HTTP/1.1 요청 메시지 구조에 대한 설명으로 **옳은** 것은?

① 요청 메시지는 `Status-Line → Headers → 빈 줄 → Body` 순서이다.
② 요청 라인(Request-Line)은 `Method SP Request-URI SP HTTP-Version CRLF` 형식이다.
③ HTTP 는 연결 지향(connection-oriented) 상태 유지(stateful) 프로토콜이다.
④ HTTP 메시지는 UTF-8 바이너리 프레임으로 교환된다.

**[정답]** ②
**해설:** ① 은 응답 메시지 설명이다. 요청 메시지는 **Request-Line** 으로 시작한다(Status-Line 이 아니라). ② 는 RFC 7230 §3.1.1 그대로이다. ③ 은 완전히 틀렸다 — RFC 7230 §2 에 "HTTP is a stateless request/response protocol"이라고 명시되어 있다. 쿠키·세션은 상태 유지를 **추가로** 붙인 것일 뿐 HTTP 자체는 무상태이다. ④ 는 HTTP/1.1 이 **텍스트 기반**이라는 점에서 틀렸다 — HTTP/2 부터 바이너리 프레이밍이 도입되었으나 이는 상위 프로토콜 의미는 동일하다.
**근거:** IETF RFC 7230 — Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing, §2.1 Client/Server Messaging (rfc-editor.org/rfc/rfc7230)

#### 문제 10 (패턴 매칭 — Refactoring Guru 출처)

다음 JavaScript 코드가 구현한 디자인 패턴은 무엇인가?

```javascript
class EventBus {
  constructor() {
    if (EventBus._instance) return EventBus._instance;
    this.listeners = new Map();
    EventBus._instance = this;
  }
  on(event, fn) {
    if (!this.listeners.has(event)) this.listeners.set(event, []);
    this.listeners.get(event).push(fn);
  }
  emit(event, data) {
    (this.listeners.get(event) || []).forEach(fn => fn(data));
  }
}
```

① Factory + Decorator
② Singleton + Observer
③ Adapter + Strategy
④ Prototype + Command

**[정답]** ②
**해설:** 생성자에서 `EventBus._instance` 를 검사하여 **이미 있으면 그 인스턴스를 반환**하는 것이 **Singleton(싱글톤)** 패턴이다. `on/emit` 메서드로 이벤트에 리스너를 등록하고, 이벤트 발생 시 등록된 모든 리스너에게 알림을 보내는 구조가 **Observer(옵저버)** 패턴(혹은 pub-sub)이다. 이 조합은 브라우저의 `EventTarget`·Node.js 의 `EventEmitter`·Redux 의 store 구독 모델에 그대로 쓰인다.
**근거:** Refactoring Guru — Singleton Pattern (refactoring.guru/design-patterns/singleton), Observer Pattern (refactoring.guru/design-patterns/observer)

### 9.7 추가 읽을거리

| 소스 | 형식 | 위치 |
|---|---|---|
| MDN Web Docs — HTML | Web | https://developer.mozilla.org/en-US/docs/Web/HTML |
| MDN Web Docs — CSS | Web | https://developer.mozilla.org/en-US/docs/Web/CSS |
| MDN Web Docs — JavaScript | Web | https://developer.mozilla.org/en-US/docs/Web/JavaScript |
| MDN — Equality comparisons and sameness | Web | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness |
| WHATWG HTML Living Standard | Web | https://html.spec.whatwg.org |
| W3C CSS Working Group | Web | https://www.w3.org/Style/CSS/ |
| ECMA-262 ECMAScript Language Specification | Web | https://tc39.es/ecma262/ |
| TC39 Proposals (stage 추적) | Web | https://github.com/tc39/proposals |
| IETF RFC 7230 — HTTP/1.1 Message Syntax | RFC | https://www.rfc-editor.org/rfc/rfc7230 |
| Refactoring Guru — Design Patterns | Web | https://refactoring.guru/design-patterns |
| Can I use — Browser support tables | Web | https://caniuse.com |
| TTA 정보통신용어사전 — 마크업 언어 | Web | https://terms.tta.or.kr |

## 관련 항목

- [이전: UI 프레임워크](2_3_1_UI_프레임워크.md)
- [다음: 보안 취약성 개념](2_4_1_보안_취약성_개념.md)
- **같은 중영역 항목**: [UI 프레임워크](2_3_1_UI_프레임워크.md)
- **연관 세세항목**: [스크립트 언어](1_2_3_스크립트_언어.md), [데이터 타입](1_1_1_데이터_타입.md) (JS `number` 배정도 double 공통 주제)
