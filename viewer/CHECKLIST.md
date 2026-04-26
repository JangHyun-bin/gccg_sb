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

## 8. Mobile UX Polish (iPhone Safari)

Spec `docs/superpowers/specs/2026-04-24-모바일-UX-폴리시-design.md` §9 Success Criteria.

### 하단 탭바
- [ ] 4탭(📋 목록 / 🔍 검색 / 🔖 북마크 / ⚙︎ 설정) 모두 노출
- [ ] 현재 페이지에 해당하는 탭 하이라이트 (색상 변화)
- [ ] "검색" 탭 탭 시 SearchModal 즉시 열림
- [ ] 탭바 높이 49pt + safe-bottom 반영 (홈 인디케이터에 안 가림)
- [ ] 데스크톱(≥769px) 에선 탭바 숨김

### Scroll-aware chrome
- [ ] 아래로 50+ px 스크롤 시 상단 헤더 + 페이지바 + 탭바 모두 200ms 이내 숨김
- [ ] 위로 30+ px 스크롤 시 즉시 복귀
- [ ] 최상단(scrollY < 24px) 에선 항상 보임
- [ ] 📑 목차 시트 열림 중 스크롤 시 탭바 상태 변화 없음 (chrome-lock)
- [ ] 검색 모달 열림 중 동일 (chrome-lock)

### Safe area
- [ ] 노치 있는 iPhone (Pro/Max/Plus) 에서 상단 헤더가 상태바 아래
- [ ] 홈 인디케이터 있는 iPhone 에서 탭바 콘텐츠가 인디케이터 위

### MobileHeader
- [ ] 토픽/북마크/설정/offline/404 페이지: `←` + 제목 표시
- [ ] 홈: `GCCG` 로고 + "GCCG Study Viewer" 제목
- [ ] `←` 탭 시 브라우저 history.back() 동작 (없으면 `/` 폴백)
- [ ] 제목 길면 … 처리 (ellipsis)

### PageActionBar (토픽 페이지만)
- [ ] ◀ / 📑 / ☆ / ▶ 4개 버튼 노출
- [ ] prev/next 없는 체인 끝 토픽에서 해당 버튼 disabled
- [ ] 📑 탭 → TOCSheet 열림
- [ ] ☆ 탭 → 북마크 토글, 별 모양 변화
- [ ] 홈/북마크/검색결과/설정 페이지에서는 PageActionBar 숨김

### 터치 타깃
- [ ] 모든 탭바 항목 ≥ 44×44 pt
- [ ] 페이지바 버튼 ≥ 44×44 pt
- [ ] 헤더 `←` 버튼 ≥ 44×44 pt

### 시스템 폰트
- [ ] iOS 에서 본문 기본 폰트가 San Francisco / SF Pro 계열로 렌더
- [ ] Pretendard 는 폴백으로만 사용됨 (한글 자소 일부에서)

### /settings 페이지
- [ ] 진입 시 탭바의 ⚙︎ 설정 하이라이트
- [ ] 테마 토글 즉시 반영 (모든 페이지)
- [ ] 글자 크기 3단계 즉시 반영

### 홈 RecentCards
- [ ] 방문한 토픽이 1개 이상 있으면 "최근 방문" 카드 노출
- [ ] 없으면 카드 자체 숨김
- [ ] 링크 클릭 시 해당 토픽 이동

### 회귀(데스크톱)
- [ ] 1024px 이상 뷰에서 3단 레이아웃(사이드바/본문/우측패널) 그대로 유지
- [ ] 데스크톱 헤더에 검색·북마크·테마 토글 여전히 존재
- [ ] Lighthouse PWA ≥ 이전 점수

## 9. 실기 track (Spec D)

Spec D 설계 `docs/superpowers/specs/2026-04-24-정처산기-실기-design.md` §12 기준.

### 데이터
- [ ] `docs/정처산기/실기/` 에 20 topic .md 파일 존재
- [ ] 모든 파일에 frontmatter `subject: 정처산기, track: 실기, 대영역번호, 중영역번호, slug, related_pilgi` 유효
- [ ] 모든 파일 크기 60-115 KB 범위 (4-5 수행준거 topic 은 상한 ~115 KB 허용)
- [ ] 각 topic 의 `related_pilgi` ≥ 2 이고 실제 필기 slug 에 매칭

### 뷰어 통합
- [ ] Astro 빌드 95 pages (기존 75 + 실기 20)
- [ ] SubjectTree: 정처산기 > 실기 > 대영역(7) > 중영역(20 leaf)
- [ ] 실기 topic 페이지 URL: `/jeongcheosangi/silgi/{slug}`
- [ ] Breadcrumb 에 과목 대신 대영역부터 표시
- [ ] PageActionBar: prev/next 실기 체인(1_1→…→7_4) 동작, 1_1 은 prev disabled, 7_4 는 next disabled
- [ ] RelatedList 에 "📘 관련 필기 개념" 섹션이 `관련 항목` 과 분리 노출
- [ ] 필기 링크 클릭 → 필기 topic 정상 이동

### 검색
- [ ] search-index.json 에 실기 20 topic 포함 (90 docs)
- [ ] "운영체제" · "SQL" · "형상관리" · "배포" 등 키워드가 필기·실기 모두 매칭
- [ ] gzip 크기 < 1.5 MB 유지

### 콘텐츠 품질
- [ ] 학습 목표 "~할 수 있다" 3-5개
- [ ] 수행준거별 답안 프레임워크 모두 채워짐 (수행준거 2-5개)
- [ ] 기출·변형 8-10개, 출처 표기 ("공식 출제기준 X-Y 수행준거 Z 기반 변형")
- [ ] 실제 기출 직접 인용 0건
- [ ] 키워드 체크리스트 100개 이상
- [ ] 연습문제 5-8개 + `<details>` 정답 감춤
- [ ] SQL topic (5_1·5_2) 는 20+ SQL 코드 블록
- [ ] 배포 topic (7_*) 은 Dockerfile·K8s manifest·GHA/Jenkinsfile 코드 포함

### 모바일 UX regression
- [ ] 실기 topic 에서 chrome auto-hide 정상
- [ ] 탭바 4탭 그대로 (실기 전용 탭 없음 — 홈 트리에서 접근)
- [ ] PageActionBar 44pt touch target

### 회귀 (필기·데스크톱)
- [ ] 기존 필기 70 topic URL 모두 정상
- [ ] 데스크톱 3단 레이아웃 regression 0
- [ ] 홈 subject 통계 카드는 필기 기준 (변화 없음)

## 10. 정처기(정보처리기사) 필기 track (Spec E)

Spec E `docs/superpowers/specs/2026-04-25-정처기-필기-design.md` §12 기준.

### 데이터
- [ ] `docs/정처기/필기/` 에 187 토픽 .md 파일 존재 (5 outline + 187 콘텐츠)
- [ ] 모든 파일 frontmatter `subject: 정처기, track: 필기, 대영역번호, 대영역, 중영역번호, 중영역, 세부번호, 세부명, 세세번호, 세세명, slug, prev, next, related_jeongcheosangi` 유효
- [ ] 모든 파일 크기 60-110 KB (5과목 보안만 110 KB 허용)
- [ ] 각 토픽의 `related_jeongcheosangi` 배열 형태, 정처산기 70 slug 매핑

### 뷰어 통합
- [ ] Astro 빌드 277 docs (정처산기 90 + 정처기 187)
- [ ] SubjectTree: 정처기 > 필기 > 대영역(5) > 중영역(21) > 세부(57) collapsible > 토픽
- [ ] 정처기 토픽 페이지 URL: `/jeongcheogi/pilgi/{slug}`
- [ ] Breadcrumb 4단 (대영역 > 중영역 > 세부명 > 세세명)
- [ ] PageActionBar: prev/next 정처기 체인 (1_1_1_1_* → 5_4_2_3_*) 동작
- [ ] RelatedList "📚 관련 정처산기 토픽" 표시 (cross-link 있는 토픽만)

### 콘텐츠 품질
- [ ] 7섹션 (학습목표·개념·심화·실무·오개념·기출변형·출제트렌드) 모두 존재
- [ ] 학습 목표 "~할 수 있다" 3-5개
- [ ] 기출·변형 8-12개 (객관식 5지선다), 출처 "공식 출제기준 X-Y-Z-W 기반 변형"
- [ ] 직접 기출 인용 0건
- [ ] 키워드 체크리스트 30-50개
- [ ] 연습문제 5-10개 + `<details>` 정답 감춤
- [ ] SQL 토픽 (3_*) 는 SQL 코드 블록 ≥10
- [ ] 보안 토픽 (5_3·5_4) 는 KISA/OWASP 표준 인용

### 검색
- [ ] search-index.json 에 정처기 187 토픽 포함 (총 277 docs)
- [ ] gzip < 2 MB (현재 ~634 KB)
- [ ] "OSI 7계층" "Secure SDLC" "디자인 패턴" "DRM" "ETL" "암호 알고리즘" 검색 정상

### Cross-link
- [ ] 154/187 토픽이 `related_jeongcheosangi` 채워짐 (cross-link 매핑 결과)
- [ ] viewer 정처기 토픽 페이지에서 "📚 관련 정처산기 토픽" 섹션 노출 + 링크 클릭 시 정처산기 토픽 이동

### 모바일 UX regression
- [ ] 정처기 토픽에서 chrome auto-hide 정상
- [ ] 탭바 4탭 (변화 없음)
- [ ] 4단 collapsible tree 모바일 가독성 OK
- [ ] PageActionBar 44pt touch target

### 회귀 (정처산기·실기·데스크톱)
- [ ] 기존 정처산기 90 토픽 (필기 70 + 실기 20) URL 모두 정상
- [ ] 데스크톱 3단 레이아웃 regression 0
- [ ] Lighthouse 점수 ≥ 이전
