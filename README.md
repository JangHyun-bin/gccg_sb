# 정보처리기사·산업기사 스터디

> 한국 **정보처리기사**(필기 187 토픽)와 **정보처리산업기사**(필기 70 + 실기 21 토픽)를
> 단일 학습 자료로 묶은 무료·오픈소스 스터디 프로젝트.

[![Code License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content License: CC BY-NC-SA 4.0](https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-orange.svg)](CONTENT_LICENSE.md)

🌐 **웹 뷰어**: <https://gccg-sb.vercel.app> · PWA · 오프라인 지원 · 모바일/데스크톱

---

## ⚠️ DISCLAIMER

본 자료는 **LLM(대규모 언어모델)으로 생성·구조화된 학습 보조 자료**입니다.

- ❌ 한국산업인력공단(Q-Net) **공식 시험 자료가 아닙니다.**
- ✅ 공식 출제기준을 골격으로 재구성한 변형 학습 자료입니다.
- ✅ 실제 응시 전에는 **공식 출제기준 + 시중 교재**로 반드시 보충 학습하세요.
- ✅ 콘텐츠 오류·오개념 발견 시 GitHub Issue 또는 PR 부탁드립니다.

---

## ✨ 특징

- 📚 **278개 토픽** — 7섹션 표준 구조(학습목표·개념·심화·실무·오개념·기출변형·출제트렌드)
- 📈 **Mermaid 다이어그램** 700+개로 시각화
- 🔍 **클라이언트 전문 검색** (FlexSearch)
- 🎨 **다크/라이트 테마** · 폰트 크기 조절 · 북마크 · 최근 방문 기록

---

## 📚 수록 현황

### 정보처리기사 (Engineer Information Processing)

5 대영역 · 187 세세항목 (필기)

| # | 대영역 | 세세항목 |
|---|---|---|
| 1 | 소프트웨어 설계 | 34 |
| 2 | 소프트웨어 개발 | 36 |
| 3 | 데이터베이스 구축 | 30+ |
| 4 | 프로그래밍 언어 활용 | 30+ |
| 5 | 정보시스템 구축 관리 | 50+ |

### 정보처리산업기사 (Industrial Engineer Information Processing)

- **필기**: 3 과목 × 70 토픽
- **실기** (정보처리실무): 21 토픽

---

## 🚀 빠른 시작 (개발자)

### 요구사항

- Python 3.11+, [`uv`](https://docs.astral.sh/uv/)
- Node.js 22+, [`pnpm`](https://pnpm.io/) 9.x

### 명령

```bash
# 의존성 설치
uv sync                  # Python 파이프라인
make viewer-install      # 뷰어 (pnpm)

# 뷰어 빌드/개발
make viewer-link-docs    # docs/ 심볼릭 링크
make viewer-dev          # http://localhost:4321
make viewer-build        # 프로덕션 빌드 (dist/)
make viewer-preview      # 정적 서버 (PWA 검증)

# 검증
make viewer-check        # astro check + tsc --noEmit
make viewer-test         # vitest
uv run pytest tests/ -v  # Python 파이프라인 테스트
```

---

## 🗂 프로젝트 구조

```
docs/                # 한국어 마크다운 콘텐츠 (오픈)
  정처기/필기/...      187 세세항목
  정처산기/{필기,실기}/  70 + 21 토픽
  <자격>/_meta.json    자격 매니페스트 (확장 진입점)

viewer/              Astro 5 + Svelte 5 PWA
  src/{components,islands,pages,lib,layouts}
  scripts/link-docs.mjs · build-search-index.mjs

scripts/             Python 파이프라인
  parsers/           PDF/HTML/RFC/GfG/TTA 소스 파서
  render_*.py        Markdown 렌더링
  build_index.py     매니페스트 자동 발견 → index.json

archive/             분리된 콘텐츠 (독학사 등)
.github/             CI workflows, Dependabot, SECURITY policy
```

---

## 📜 라이선스 (이중)

| 대상 | 라이선스 |
|---|---|
| **코드** (`scripts/`, `viewer/`, `tests/`) | [MIT](LICENSE) |
| **콘텐츠** (`docs/`) | [CC BY-NC-SA 4.0](CONTENT_LICENSE.md) — 출처표기·비상업·동일조건 |

콘텐츠 재배포·변형 시 다음 출처 표기 필요:

> "정보처리기사·산업기사 스터디" — Hyunbin Jang (Rhizome),
> CC BY-NC-SA 4.0, <https://github.com/JangHyun-bin/gccg_sb>

---

## 📮 연락처

| 항목 | 정보 |
|---|---|
| **OWNER** | Hyunbin Jang |
| **이메일** | <narnia0981@gmail.com> |
| **저장소** | <https://github.com/JangHyun-bin/gccg_sb> |
| **배포** | <https://gccg-sb.vercel.app> |

---

## 🙏 출처 (Acknowledgements)

- **한국산업인력공단(Q-Net)** 공식 출제기준 (공공저작물, 자유이용)
- **IETF RFC 시리즈** — IETF Trust License
- **POSIX / Linux man pages** — 퍼블릭 도메인 또는 GPL
- **TTA 정보통신 용어집** — 공공자료
- **콘텐츠 생성**: LLM (AI 기반 자동 생성, 사람이 골격·검수)

---

