# Viewer MVP Manual Verification Checklist

Spec `docs/superpowers/specs/2026-04-24-크로스플랫폼-뷰어-design.md` §11 Success Criteria 기준.

실행 시점: Vercel 첫 배포 성공 후, 공유/사용 전.

## 1. 자동화 게이트 (이미 CI 통과 요구)

- [ ] `pnpm verify` 로컬 통과 (check · test · build)
- [ ] `pnpm build` 내부에서 "Link check OK — 70 entries, 0 errors" 메시지 확인
- [ ] `astro check` 0 error, 0 warning
- [ ] vitest: 29개 테스트 전부 통과
- [ ] Mermaid 소스 블록 700+ 개가 dist/*/index.html 에 `<pre class="mermaid">` 로 포함
- [ ] `dist/search-index.json` gzip < 1.2 MB (현재 ~230 KB)

## 2. 렌더링 (실기기 3종 이상)

### iOS Safari (실기기 또는 Simulator)
- [ ] 홈(`/`) 로드 — SubjectTree 트리 정상
- [ ] 임의 topic 1개 전체 읽기 (예: `/jeongcheosangi/pilgi/1_1_1_운영체제_개념`)
- [ ] Mermaid 다이어그램 SVG 렌더 확인
- [ ] 다크 ↔ 라이트 토글 동작 (버튼 클릭시 전체 반영)
- [ ] 폰트 크기 S/M/L 조절 동작
- [ ] 햄버거(☰) 탭 → 좌측 드로어에서 전체 토픽 트리 네비
- [ ] 바텀 "📑 목차" 버튼 → 시트 올라옴, 링크 클릭시 스크롤
- [ ] prev/next 바 동작

### Android Chrome (실기기 또는 BrowserStack)
- [ ] 위 iOS 항목 모두 재확인
- [ ] 설치 프롬프트 표시 (주소창 하단 또는 팝업) → "홈 화면에 추가"
- [ ] 홈 화면에서 앱 아이콘 탭 → standalone 모드로 뜸

### Desktop Chrome / Edge
- [ ] 3단 레이아웃 (좌 트리 / 중 본문 / 우 PageTOC)
- [ ] `Ctrl+K` 로 검색 모달 열림, "운영체제" / "TCP" / "IDE" / "인덱스" 각 3+ 매칭
- [ ] BookmarkButton 동작: ☆ → ★, 새로고침해도 유지
- [ ] `/bookmarks` 페이지에서 추가/삭제 정상
- [ ] 최근 방문 드롭다운: topic 2-3개 방문 후 헤더 "최근" 클릭 → 목록 표시
- [ ] 설치 프롬프트(주소창 우측 ⊕) 보임, 설치시 독립 창

## 3. Lighthouse (Desktop + Mobile 프로필)

```bash
cd viewer && pnpm preview  # 별도 터미널에서 실행
pnpm dlx lighthouse http://localhost:4321 --view --preset=desktop
pnpm dlx lighthouse http://localhost:4321 --view --form-factor=mobile
```

- [ ] Desktop PWA 스코어 ≥ 90
- [ ] Mobile Performance ≥ 85
- [ ] Accessibility ≥ 90 (수동 수정 여지 있음)
- [ ] Best Practices ≥ 90

## 4. 오프라인 동작

1. 첫 방문 후 SW 등록 확인 (DevTools → Application → Service Workers)
2. 홈 + topic 3개 브라우징
3. DevTools → Network → "Offline" 체크
4. 새 탭에서 방문했던 topic URL 직접 접근 → 즉시 렌더 (SW cache)
5. 미방문 topic URL 접근 → `/offline` 폴백 페이지 표시
6. 북마크 페이지 `/bookmarks` 오프라인에서도 접근 가능

- [ ] 방문 topic 오프라인 즉시 렌더
- [ ] 미방문 경로는 offline 폴백
- [ ] 새로고침 후 localStorage (bookmarks/recent/theme/fontSize) 유지

## 5. 업데이트 루프

1. 로컬에서 viewer 코드 1줄 변경 (예: Header.astro 텍스트 수정)
2. `git push origin main` → Vercel 자동 배포 완료까지 대기 (~5분)
3. 기존 열린 탭에서 브라우저 새로고침

- [ ] 배포 완료 후 탭에서 "🔄 새 버전이 있습니다" 토스트 표시
- [ ] "새로고침" 버튼으로 즉시 반영
- [ ] "나중에" 버튼으로 dismiss 가능 (force 모드 아닐때)

## 6. 배포 검증

- [ ] `main` push → Vercel 자동 빌드 < 8분
- [ ] Preview URL PR별 자동 생성 (PR 만들어 테스트)
- [ ] `gccg-sb.vercel.app` 프로덕션 접근 정상
- [ ] 한글 URL 경로 (예: `/jeongcheosangi/pilgi/1_1_1_운영체제_개념`) 인코딩 정상

## 7. 브라우저 호환성

- [ ] Chrome 120+ (Desktop, Android)
- [ ] Safari 17+ (Desktop, iOS)
- [ ] Edge 120+
- [ ] Firefox 최신 (best-effort)

## 결과 기록

항목 완료시 체크 + 발견된 이슈는 `work/review/viewer_mvp_verification.md`에 기록.
Critical 이슈는 즉시 수정, non-critical은 V2 backlog.
