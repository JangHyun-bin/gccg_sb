# GCCG Study Viewer

정처산기 필기 70개 L3 자료(상위 `docs/`)를 폰·태블릿·데스크톱에서 오프라인으로 읽기 위한 PWA.

## 빠른 시작

```bash
# 루트에서 (처음 1회)
make viewer-install
make viewer-link-docs

# 개발
make viewer-dev         # http://localhost:4321
make viewer-build       # 프로덕션 빌드
make viewer-preview     # dist/ 정적 서버 (PWA 동작 검증)
make viewer-check       # astro check + tsc
make viewer-test        # vitest
```

## 기술 스택

- **Astro 5** + Svelte 5 Islands + TypeScript 5
- **Mermaid** 빌드시 SVG 프리렌더 (`rehype-mermaid`)
- **Shiki** 코드 구문 강조
- **FlexSearch** 클라이언트 전문 검색
- **@vite-pwa/astro** Service Worker + Workbox precache
- **Vercel** 호스팅 (자동 배포)

## docs/ 불가침

`viewer/src/content/docs`는 `../../../docs` 심볼릭링크(Unix) 또는 junction(Windows). `docs/`는 기존 Python 파이프라인의 산출물이며 뷰어는 읽기 전용으로만 소비합니다.

## Spec & Plan

- Spec: `docs/superpowers/specs/2026-04-24-크로스플랫폼-뷰어-design.md`
- Plan: `docs/superpowers/plans/2026-04-24-크로스플랫폼-뷰어-plan.md`
