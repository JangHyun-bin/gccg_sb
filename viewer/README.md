# 정보처리기사·산업기사 스터디 — Viewer

루트 `docs/` 아래의 정보처리기사·산업기사 학습 자료(약 280토픽)를 폰·태블릿·데스크톱에서
오프라인으로 읽기 위한 Astro 5 + Svelte 5 PWA.

## 빠른 시작

```bash
# 루트에서 (처음 1회)
make viewer-install
make viewer-link-docs

# 개발
make viewer-dev         # http://localhost:4321
make viewer-build       # 프로덕션 빌드 (dist/)
make viewer-preview     # dist/ 정적 서버 (PWA 동작 검증)
make viewer-check       # astro check + tsc
make viewer-test        # vitest
```

## 기술 스택

- **Astro 5** + Svelte 5 Islands + TypeScript 5
- **Mermaid** 클라이언트 SVG 렌더 (`rehype-mermaid` pre-mermaid 전략)
- **Shiki** 코드 구문 강조 (light/dark 동적)
- **FlexSearch** 클라이언트 전문 검색
- **@vite-pwa/astro** Service Worker + Workbox precache
- **Vercel** 호스팅 (자동 배포)

## docs/ 불가침

`viewer/src/content/docs`는 `../../../docs` 심볼릭링크(Unix) 또는 junction(Windows).
`docs/`는 루트 Python 파이프라인의 산출물이며 뷰어는 **읽기 전용**으로만 소비합니다.

## Spec & Plan

- Spec: `docs/superpowers/specs/2026-04-24-크로스플랫폼-뷰어-design.md`
- Plan: `docs/superpowers/plans/2026-04-24-크로스플랫폼-뷰어-plan.md`

## 라이선스

코드: [MIT](../LICENSE) · 콘텐츠: [CC BY-NC-SA 4.0](../LICENSE-CONTENT)

## 연락

Hyunbin Jang (Rhizome) — <narnia0981@gmail.com>
