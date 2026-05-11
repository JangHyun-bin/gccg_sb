# 정보처리기사·산업기사 스터디 (Jeongcheogi & Sanupgisa Study)

> 한국산업인력공단(Q-Net) **정보처리기사** 필기와 **정보처리산업기사** 필기·실기를 단일 학습 자료로 정리한 오픈 스터디 프로젝트.

- 🌐 웹 뷰어: <https://gccg-sb.vercel.app> (PWA · 오프라인 지원 · 모바일/데스크톱)
- 📚 콘텐츠: [`docs/`](docs/README.md) — 한국어 마크다운 ~280토픽
- 🧪 파이프라인: [`scripts/`](scripts) — PDF/HWP 파서 + LLM 생성 결과 검증
- 🖥️ 뷰어: [`viewer/`](viewer) — Astro 5 + Svelte 5 PWA

## ⚠️ 디스클레이머 (반드시 읽어주세요)

본 자료는 **LLM(Claude Sonnet 4.6)으로 생성된 학습 보조 자료**입니다.

- ❌ **한국산업인력공단의 공식 시험 자료가 아닙니다.**
- ✅ 공식 출제기준을 골격으로 재구성한 변형 학습 자료입니다.
- ✅ 실제 응시 전에는 반드시 **공식 출제기준 + 시중 교재**로 보충 학습하세요.
- ✅ 콘텐츠 오류·오개념 발견 시 GitHub Issue로 제보 부탁드립니다.

## 수록 현황

### 정보처리기사 (Engineer Information Processing)

- **필기**: 5개 대영역 × 187 세세항목
  - `01_소프트웨어설계`
  - `02_소프트웨어개발`
  - `03_데이터베이스구축`
  - `04_프로그래밍언어활용`
  - `05_정보시스템구축관리`

### 정보처리산업기사 (Industrial Engineer Information Processing)

- **필기**: 3개 과목 × 70 토픽
  - `01_정보시스템기반기술` (28)
  - `02_프로그래밍언어활용` (21)
  - `03_데이터베이스활용` (21)
- **실기** (정보처리실무): 21 토픽

각 토픽은 7섹션 구조(학습목표·개념·심화·실무·오개념·기출변형·출제트렌드)로 구성되어 있으며,
정처기↔정처산기 간 cross-link로 연결되어 있습니다.

## 빠른 시작

### 의존성

- Python 3.11+, [`uv`](https://docs.astral.sh/uv/) (Python 패키지 관리)
- Node.js 22+, [`pnpm`](https://pnpm.io/) 9.x

### 명령

```bash
# 1) 의존성 설치
uv sync                  # Python
make viewer-install      # pnpm install in viewer/

# 2) 뷰어 빌드/개발
make viewer-link-docs    # docs/ 를 viewer/src/content/docs 에 심볼릭 링크
make viewer-dev          # http://localhost:4321 (Astro dev)
make viewer-build        # 프로덕션 빌드 (dist/)
make viewer-preview      # dist/ 정적 서버

# 3) 검증
make viewer-check        # astro check + tsc --noEmit
make viewer-test         # vitest
uv run pytest tests/ -v  # Python 파이프라인 테스트
```

## 라이선스

이 프로젝트는 **이중 라이선스**로 배포됩니다.

| 대상 | 라이선스 |
|---|---|
| **코드** (`scripts/`, `viewer/`, `tests/`) | [MIT License](LICENSE) |
| **콘텐츠** (`docs/`) | [CC BY-NC-SA 4.0](LICENSE-CONTENT) — 출처 표기·비상업·동일 조건 |

콘텐츠를 재배포·변형하실 경우 **출처 표기**(아래)와 **동일한 라이선스 적용**이 필요합니다.

> "정보처리기사·산업기사 스터디" — Hyunbin Jang (Rhizome),
> CC BY-NC-SA 4.0, <https://github.com/JangHyun-bin/gccg_sb>

## 보안

코드·배포·파이프라인에서 보안 취약점을 발견하셨다면, GitHub Issue 대신
[.github/SECURITY.md](.github/SECURITY.md) 에 안내된 비공개 채널로 제보 부탁드립니다.

## 기여

- **콘텐츠 오류**: GitHub Issue → `content` 라벨
- **버그 / UX**: GitHub Issue → `bug` / `ux` 라벨
- **새 자격 추가 제안**: Issue 또는 Discussion
- **PR**: 가능하면 사전에 Issue로 의도 공유 후 진행해주세요.

## 연락

| 항목 | 정보 |
|---|---|
| **저자** | Hyunbin Jang |
| **소속** | Rhizome |
| **이메일** | <narnia0981@gmail.com> |
| **저장소** | <https://github.com/JangHyun-bin/gccg_sb> |
| **배포** | <https://gccg-sb.vercel.app> |

## 출처 (Acknowledgements)

- 한국산업인력공단(Q-Net) 공식 출제기준 (공공저작물)
- IETF RFC 시리즈 — IETF Trust License
- POSIX / Linux man pages — 퍼블릭 도메인 또는 GPL
- TTA 정보통신 용어집 — 공공
- 콘텐츠 생성: Anthropic Claude Sonnet 4.6
