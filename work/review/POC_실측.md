# POC 실측 — 1_1_1_운영체제_개념 L3 심화

**작성일**: 2026-04-18 (POC 종료일)
**대상 파일**: `docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md`
**스펙**: `docs/superpowers/specs/2026-04-18-source-augmentation-poc-design.md`
**Plan**: `docs/superpowers/plans/2026-04-18-source-augmentation-poc-plan.md`

## 측정치

| 항목 | 값 | 비고 |
|---|---:|---|
| 최종 파일 크기 | 103,488 B (~101 KB) | 시작 ~54KB → 약 1.9배 |
| 최종 글자 수 (공백제외) | 46,585 자 | |
| raw 덤프 합계 크기 | 116 KB | work/raw_sources/1_1_1_*/ |
| 사용 소스 개수 | 7 (TTA fail) | 스펙 요건 5~8 충족 |
| Mermaid 블록 수 | 11 | 기존 6 + 신규 5. 스펙 요건 ≥5 충족 |
| 연습 문제 수 | 12 | 기존 7 + 신규 5. 스펙 요건 3~5 추가 충족 |
| Claude Code 세션 turn 수 | 약 30 | Tasks 1~13 합산 |
| 번역 한국어 분량 | 약 3,000 자 | OSTEP 발췌 4 블록 합 |
| Git 커밋 수 | 17 (POC 13 + fixup 4) | Task 1~13 + 4건의 review fixup |

## DoD 체크리스트 (스펙 10절)

- [x] verify.py 80KB 하드캡 제거, soft warn 동작 확인 (Task 2 — `WARN_SIZE = 500*1024`)
- [x] sources_catalog.yaml 스키마 정의 + 검증 통과 (Tasks 3, 10 — 7-test pydantic suite)
- [x] 파서 5종 각각 최소 1개 소스로 성공적 raw 덤프 생성 (Task 11 — 7/8 success, 단 TTA degraded)
- [x] work/raw_sources/1_1_1/에 5~8개 덤프 파일 존재 (Task 11 — 8 파일, 7 substantive + 1 marker-only)
- [x] 1_1_1_운영체제_개념.md L3 완성본 (스펙 5.2 조건 만족) (Task 12 — 103KB, 5+ Mermaid, 4 OSTEP 번역, 4 심화 박스, 5 신규 문제, 8 출처)
- [x] make verify 통과 (실패 0)
- [x] work/review/POC_실측.md 작성 (이 문서)
- [x] git commit 연속 커밋 (Tasks 1~13)

## Open Questions 해소 결과 (스펙 8절)

| # | 질문 | 결과 |
|---|---|---|
| 1 | OS 교재 PDF (Tanenbaum/Silberschatz) `ref/`에 추가? | **N** — OSTEP만 URL fetch로 진행. 결과적으로 5/8 source가 OSTEP/POSIX/Linux man의 1차 소스라 Tier 1+2 강도 충분. Tanenbaum 추가 시 history/discussion 섹션 강화 가능. |
| 2 | TTA 조회 방식 | **웹 스크레이프 시도 → POC 실패 → 후속 fixup F6에서 해결**. 자세한 내용은 아래 "TTA 진단" 참조. |
| 3 | GfG 요청 속도 | 1req/2sec 충분 (2 GfG 모두 성공). Cloudflare 차단 없음. UA를 표준 Safari로 (gccg-sb 마커 제거) 변경한 fixup이 효과적이었을 것으로 추측. |
| 4 | 카탈로그 작성 참여도 | Claude 초안 + 사용자 일괄 승인 (default Subagent 모드). Spec B에서 69개 bulk 시 동일 패턴 권장 — 토픽당 평균 5분 미만으로 카탈로그 1건 작성 가능 추정. |

## TTA 진단 (POC 후속 fixup F6에서 해결)

> **Update 2026-04-18 (POC 종료 후 fixup)**: F6 (commit `5da9471`)에서 TTA 파서를
> `terms.tta.or.kr` 2-step fetch로 재작성하여 정상 작동. `tta_운영체제` source가
> 1378자 substantive content를 produce. 아래는 POC Task 11 시점의 진단 기록 (역사 보존).

`scripts/parsers/tta.py` 가 사용한 endpoint·selector가 실제 TTA 사이트와 fundamentally 다름:

| 항목 | 파서 가정 | 실제 TTA |
|---|---|---|
| Host | `word.tta.or.kr` | `terms.tta.or.kr` |
| Endpoint | `/dictionary/dictionaryView.do` (단일 term 상세) | `/dictionary/searchList.do` (검색 리스트) |
| Method | GET ?word_seq=&searchWord=... | POST + 15+ form fields + JSESSIONID |
| Selector | `.word-result/.word-title/.word-definition` (합성 fixture) | `ul.mb_35 > li > dl > dt > a > b` (실제) |

**Spec B 작업 항목**:
1. tta.py를 2-step fetch (GET /main.do로 cookie 확보 → POST /dictionary/searchList.do with `div_big_cd=51`)로 재작성. ~50-70 LOC.
2. 실 응답 fixture로 `tests/fixtures/tta_운영체제.html` 교체.
3. 검색 결과 → detail page (`/dictionary/dictionaryView.do?word_seq=051045-3`) 따라가기 추가.

## 70 주제 bulk 외삽

- POC 1주제 = ~30 Claude Code turn (Tasks 1~13 + fixup 4건). 인프라 구축 13 turn, 콘텐츠 1건 17 turn 비율.
- Spec B에서 인프라는 재사용. 주제당 작업 = catalog 작성(1) + pull_sources 실행(1) + L3 markdown 편집(~15) ≈ **17 turn/주제**.
- 70주제 외삽: 70 × 17 = **1190 turn**. 1 turn ≈ 1~2분으로 보면 **20~40 시간** 작업.
- 실제 큐 정리·검토·중간 휴식 포함 시 **3~6 주** (주당 7~10시간 작업 가정).
- POC 대비 1주제 콘텐츠 비용: 50KB → 100KB로 ~2배 증가에 17 turn 소요.

## 발견한 위험 / 마찰 지점

1. **TTA endpoint 가정 오류** — 가장 큰 리스크. POC 후속 작업에서 우선 처리.
2. **GfG는 의외로 통과** — Cloudflare 안 걸림. 표준 Safari UA + 2초 sleep + 2 fetch 만 수행해서 그럴 수도. 70주제 bulk 시 fetch 빈도 증가하면 차단 가능.
3. **HTML 인라인 element 회귀** (Task 6 fixup) — Plan 작성 시 Task 5 fix를 잊고 Task 6에 동일 패턴 다시 spec해서 재작업. Spec B에서 plan template 정리 필요.
4. **80KB 캡 폐기 후 모바일 UX** — 103KB는 모바일에서도 읽을 만함. 200KB 넘으면 ## 목차 블록 의무화 필요할 듯. (Task 12에서 §9.X 목차 자동 추가 논의 가능.)
5. **TTA 같은 Korean source 부재 시 한국어 용어 grounding 약화** — POSTECH 정보과학용어집·KISA 지침 등 대안 source 검토 필요.

## 결론

POC 목표 5가지 (G1-G5) 모두 달성. Spec B 착수 가능.

다음 액션:
1. (선택) TTA 파서 재작성 — POC 외 별도 commit
2. Spec B 작성 — 69 주제 bulk 작업 계획
3. (선택) 모바일 viewer에서 103KB 파일 dogfooding — UX 검증
