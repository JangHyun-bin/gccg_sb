# 정보처리기사·산업기사 스터디

> 한국 **정보처리기사**(필기 187 토픽)와 **정보처리산업기사**(필기 70 + 실기 21 토픽)를
> 단일 학습 자료로 묶은 무료·오픈소스 스터디 프로젝트.

[![CI](https://github.com/JangHyun-bin/gccg_sb/actions/workflows/ci.yml/badge.svg)](https://github.com/JangHyun-bin/gccg_sb/actions/workflows/ci.yml)
[![CodeQL](https://github.com/JangHyun-bin/gccg_sb/actions/workflows/codeql.yml/badge.svg)](https://github.com/JangHyun-bin/gccg_sb/actions/workflows/codeql.yml)
[![Code License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content License: CC BY-NC-SA 4.0](https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-orange.svg)](LICENSE-CONTENT)

🌐 **웹 뷰어**: <https://gccg-sb.vercel.app> · PWA · 오프라인 지원 · 모바일/데스크톱

---

## ⚠️ 디스클레이머 (먼저 읽어주세요)

본 자료는 **LLM(대규모 언어모델)으로 생성·구조화된 학습 보조 자료**입니다.

- ❌ 한국산업인력공단(Q-Net) **공식 시험 자료가 아닙니다.**
- ✅ 공식 출제기준을 골격으로 재구성한 변형 학습 자료입니다.
- ✅ 실제 응시 전에는 **공식 출제기준 + 시중 교재**로 반드시 보충 학습하세요.
- ✅ 콘텐츠 오류·오개념 발견 시 GitHub Issue 또는 PR 부탁드립니다.

---

## ✨ 특징

- 📚 **278개 토픽** — 7섹션 표준 구조(학습목표·개념·심화·실무·오개념·기출변형·출제트렌드)
- 🔗 **정처기 ↔ 정처산기 cross-link** — 동일 개념을 두 자격에서 비교 학습
- 📈 **Mermaid 다이어그램** 700+개로 시각화
- 🔍 **클라이언트 전문 검색** (FlexSearch)
- 📴 **오프라인 PWA** — 한 번 로드 후 비행기 모드에서도 학습 가능
- 🎨 **다크/라이트 테마** · 폰트 크기 조절 · 북마크 · 최근 방문 기록
- 🌐 **확장성** — `_meta.json` 매니페스트만 추가하면 새 자격 통합 가능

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

## 🤝 기여 방법

| 종류 | 채널 |
|---|---|
| 🐛 콘텐츠 오류·오타 | GitHub Issue (`content` 라벨) |
| 💡 새 기능 제안 | GitHub Issue (`enhancement` 라벨) |
| 🎓 새 자격 통합 (예: SQLD, 정보보안기사) | Issue로 사전 협의 후 PR |
| 🔧 코드 PR | Issue로 의도 공유 → PR (CI 통과 필수) |
| 🔒 보안 취약점 | [.github/SECURITY.md](.github/SECURITY.md) 의 비공개 채널 |

### PR 가이드라인

1. `main` 에서 기능 브랜치 분기 (`feat/...`, `fix/...`, `content/...`)
2. 코드 변경 시 `make viewer-check && make viewer-test && uv run pytest` 통과
3. 콘텐츠 변경 시 7섹션 구조 유지 (`docs/superpowers/specs/` 참고)
4. commit message에 외부 도구 광고 멘션 포함하지 않기

### 새 자격 추가 절차 (확장성)

1. `docs/<자격명>/_meta.json` 작성 (`docs/정처기/_meta.json` 참고)
2. `docs/<자격명>/` 하위에 토픽 마크다운 추가 (frontmatter 규약 준수)
3. `viewer/src/content/config.ts` `subject` enum 에 자격명 추가
4. `viewer/src/lib/path-mapping.ts` 에 영문 슬러그 매핑 추가
5. `make index && make viewer-build` 로 통합 확인

---

## 📜 라이선스 (이중)

| 대상 | 라이선스 |
|---|---|
| **코드** (`scripts/`, `viewer/`, `tests/`) | [MIT](LICENSE) |
| **콘텐츠** (`docs/`) | [CC BY-NC-SA 4.0](LICENSE-CONTENT) — 출처표기·비상업·동일조건 |

콘텐츠 재배포·변형 시 다음 출처 표기 필요:

> "정보처리기사·산업기사 스터디" — Hyunbin Jang (Rhizome),
> CC BY-NC-SA 4.0, <https://github.com/JangHyun-bin/gccg_sb>

---

## 📮 연락처

| 항목 | 정보 |
|---|---|
| **저자** | Hyunbin Jang |
| **소속** | Rhizome |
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

## ⭐ 별 한 번 눌러주시면

이 자료가 도움이 되셨다면 GitHub Star로 응원해주세요. 사용자가 늘어날수록 콘텐츠 오류 제보·개선이 활발해져서 모두에게 이득입니다.
