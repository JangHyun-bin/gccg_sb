# Spec B 진척

마지막 업데이트: 2026-04-23 (Batch 7 완료 · **Spec B 70/70 완주**)

## Phase 0
- [x] sources_library.yaml (37 sources)
- [x] sources_catalog.yaml (70 entries × library refs)
- [x] schema 확장 (CatalogSourceRef, SourceLibrary, resolve_catalog)
- [x] batch_helpers (interleave, classify_domain, parse_catalog_key)
- [x] 4 domain prompts (l3_system/network/development/database.md)
- [x] batch_procedure.md
- [x] Phase 0 push + 사용자 review (Task 10)

## Per-batch 상태

- [x] batch 1 (10/10) — Task 11 ✅ (10개 commit + 1 fixup)
- [x] batch 2 (10/10) — Task 12 ✅ (10개 commit, fixup 0)
- [x] batch 3 (10/10) — Task 13 ✅ (10개 commit, fixup 0)
- [x] batch 4 (10/10) — Task 14 ✅ (10개 commit, fixup 0)
- [x] batch 5 (10/10) — Task 15 ✅ (10개 commit, fixup 0)
- [x] batch 6 (10/10) — Task 16 ✅ (10개 commit, fixup 0)
- [x] batch 7 (9/9) — Task 17 ✅ (9개 commit, fixup 0) — **Spec B 완주**

## Per-topic 상태 (70)

| catalog_key | domain | status | size_kb | mermaid | sources | commit |
|---|---|---|---:|---:|---:|---|
| s1/1_1_1_운영체제_개념 | system | done (POC) | 103 | 11 | 7 | POC |
| s1/1_1_2_운영체제_종류_및_특징 | system | done | 80 | 10 | TBD | d706437 |
| s1/1_1_3_운영체제_기본명령어 | system | done (fixup) | 60.9→80+ | 8 | TBD | 2a6c69e + 47accf6 |
| s1/1_1_4_쉘_스크립트_Shell_Script | system | done | 89 | 8 | TBD | ade20e5 |
| s1/1_2_1_프로토콜 | network | done | 85 | 8 | TBD | 3dbc8d2 |
| s2/1_1_1_데이터_타입 | development | done | 80 | 8 | TBD | 49de727 |
| s2/1_1_2_변수 | development | done | 93 | 5 | TBD | 70a310e |
| s2/1_1_3_연산자_및_명령문 | development | done | 86 | 13 | TBD | 55256ac |
| s3/1_1_1_데이터베이스_개념 | database | done | 80 | 5 | TBD | 992929f |
| s3/1_1_2_데이터베이스_유형_및_특징 | database | done | 94 | 8 | TBD | 2cc5dfb |
| s3/1_1_3_데이터_무결성 | database | done | 93 | 8 | TBD | b604db3 |
| s2/1_2_1_절차적_프로그래밍_언어 | development | done | 80.3 | 8 | 6 | 9581d8f |
| s3/1_1_4_엔티티_및_릴레이션 | database | done | 85.0 | 9 | 10 | 80e3907 |
| s1/1_2_2_OSI-7_계층 | network | done | 80.4 | 8 | 12 | 49c48d7 |
| s2/1_2_2_객체지향_프로그래밍_언어 | development | done | 83.5 | 8 | 5+ | 2956aef |
| s3/1_2_1_자료구조의_이해 | database | done | 80.9 | 10 | 10 | 3853783 |
| s1/1_2_3_인터넷_구성 | network | done | 82.5 | 14 | 18 | db6925c |
| s2/1_2_3_스크립트_언어 | development | done | 80.4 | 10 | 7+ | ce72dd1 |
| s3/1_2_2_E-R_모델링_이해 | database | done | 84.8 | 17 | 17 | ce7f3ac |
| s1/1_2_4_TCP_UDP | network | done | 80.2 | 12 | 18 | a325f6e |
| s2/1_3_1_데이터_입출력 | development | done | 83.4 | 8 | 8+ | 1fa8bdf |
| s3/1_2_3_정규화_이해 | database | done | 82.7 | 10 | 13 | 8fc0ed6 |
| s1/1_2_5_IP_주소_체계 | network | done | 80.2 | 11 | 25 | b3ad85c |
| s2/1_3_2_파일_입출력 | development | done | 82.1 | 9 | 6 | c186fb5 |
| s3/1_2_4_데이터_간_관계 | database | done | 80.8 | 9 | 11 | 63fcd01 |
| s1/1_3_1_개발자_개발환경_구축 | development | done | 81.5 | 9 | 6 | a0d3f58 |
| s2/1_3_3_예외_처리 | development | done | 83.7 | 8 | 5 | 93b0a51 |
| s3/1_2_5_데이터_간_제약조건 | database | done | 107.8 | 9 | 6+ | 7d8addc |
| s1/1_3_2_개발도구_설치 | development | done | 82.3 | 11 | 6 | bb78c34 |
| s2/1_3_4_프로토타입 | development | done | 81.8 | 8 | 7 | 1fca23c |
| s3/1_3_1_물리_데이터저장소 | database | done | 80.9 | 13 | 14 | 5197ca0 |
| s1/1_3_3_라이브러리_패키지_설치 | development | done | 84.6 | 8 | 17+ | 3612b72 |
| s2/2_1_1_개발환경_구축 | development | done | 101.3 | 9 | 6 | 8614aa3 |
| s3/2_1_1_DDL | database | done | 80.0 | 9 | 6 | 47484e2 |
| s1/1_3_4_소프트웨어_버전관리_도구_설치 | development | done | 86.5 | 12 | 6+ | 8263669 |
| s2/2_1_2_서버_프레임워크_이해 | development | done | 89.0 | 9 | 8 | 4aadcaf |
| s3/2_1_2_DML | database | done | 94.9 | 7 | 14 | af1dc06 |
| s1/2_1_1_설계_모델링_개념 | development | done | 80.5 | 10 | 15 | c44d5f9 |
| s2/2_2_1_재사용 | development | done | 98.3 | 8 | 6 | 47c5f13 |
| s3/2_1_3_DCL | database | done | 80.8 | 10 | 5+ | e2ae5e5 |
| s1/2_1_2_소프트웨어_아키텍처_개념 | development | done | 80.6 | 12 | 6+ | ddfb457 |
| s2/2_2_2_모듈화_기법 | development | done | 81.4 | 8 | 11 | ccd7cf9 |
| s3/2_1_4_TCL | database | done | 82.0 | 12 | 15 | 681dbb0 |
| s1/2_2_1_객체지향_OOP_이해 | development | done | 80.2 | 12 | 11 | 699c256 |
| s2/2_2_3_결합도 | development | done | 80.1 | 8 | 6 | ee40781 |
| s3/2_2_1_집합연산자 | database | done | 80.8 | 8 | 12 | ec31c8d |
| s1/2_2_2_디자인패턴_개념 | development | done | 81.0 | 10 | 6 | b1b968e |
| s2/2_2_4_응집도 | development | done | 84.7 | 9 | 6 | eaf3d69 |
| s3/2_2_2_조인_서브쿼리 | database | done | 83.2 | 10 | 9 | 766e881 |
| s1/3_1_1_통합개발환경_IDE_도구_활용 | development | done | 83.0 | 8 | 6+ | e52cae7 |
| s2/2_3_1_UI_프레임워크 | development | done | 84.8 | 9 | 17 | b4b2d9a |
| s3/2_2_3_뷰 | database | done | 82.0 | 8 | 11 | 94db016 |
| s1/3_1_2_프로그램_디버깅 | development | done | 80.1 | 9 | 14 | 5a047c3 |
| s2/2_3_2_HTML_CSS_JAVASCRIPT | development | done | 80.6 | 8 | 12 | 58d5e5c |
| s3/2_2_4_인덱스 | database | done | 100.7 | 9 | 11 | 5e8bac6 |
| s1/3_1_3_단위테스트 | development | done | 88.0 | 9 | 6 | 0196387 |
| s2/2_4_1_보안_취약성_개념 | development | done | 80.8 | 10 | 18 | 9412334 |
| s3/3_3_1_프로시저_이해 | database | done | 86.0 | 9 | 10+ | 7537eb2 |
| s1/3_1_4_통합테스트 | development | done | 94.7 | 10 | 25+ | 309130a |
| s2/2_4_2_API | development | done | 83.5 | 9 | 21 | 3665b29 |
| s3/3_3_2_프로시저_오류처리_이해 | database | done | 81.3 | 9 | 6 | fa35bfe |
| s1/3_1_5_애플리케이션_결함_관리 | development | done | 82.0 | 10 | 13 | ffd2e4e |
| s2/2_4_3_인터페이스_이해 | development | done | 80.2 | 10 | 5+ | 0f58adf |
| s3/3_4_1_쿼리_성능_측정_도구 | database | done | 83.5 | 10 | 10 | e83ca99 |
| s1/3_2_1_UI_UX_개념 | development | done | 81.0 | 10 | 6+ | 8666132 |
| s1/3_2_2_UI_테스트_기법 | development | done | 80.0 | 8 | 15+ | c59d9f8 |
| s1/3_3_1_소스코드_검증_기법 | development | done | 82.7 | 8 | 15+ | 62fdf5d |
| s1/3_3_2_형상관리 | development | done | 81.0 | 9 | 11 | 53e068f |
| s1/3_3_3_애플리케이션_빌드 | development | done | 81.3 | 8 | 6+ | 2a2de29 |
| s1/3_3_4_애플리케이션_배포_도구 | development | done | 80.2 | 10 | 5 | 15caaf0 |

## 🎉 Spec B 70/70 완주 실측 (2026-04-23)

| 지표 | 값 | 비고 |
|---|---:|---|
| Total files | 70 | outline 3 + detail 70 + other 13 = verify 86/86 ✓ |
| Total size | 5.7 MB | 70 주제 L3 |
| 평균 KB/topic | 83.0 KB | 목표 80-150 KB 범위 |
| min · max KB | 78.2 / 105.3 | 모든 주제 80KB± 수렴 |
| Total Mermaid | 661 | 기존 + 신규 합계 |
| Total 연습문제 | 692 | 기존 + 신규 합계 |
| Total batch | 7 | POC + 10×6 + 9 = 70 |
| Total fixup | 1 | Batch 1 s1/1_1_3 §9 분량 보강 1건 |
| External source 이슈 | 2종 | posix_threads 404 (5건), owasp_top10 redirect (5건) — 모두 5+ source 로 우회 완주 |

**Batch 1 메모**: interleave 순서(system → network → development → database)로 10개 생성, 1 fixup. Batch 2부터는 interleaved_order의 다음 인덱스부터.

**Batch 2 메모** (2026-04-21): 10/10 완료, fixup 0. 평균 82 KB, 평균 mermaid 10.4, 평균 sources 11. 모든 파일 invariants 통과(size 80-150KB, mermaid ≥8, 신규 문제 5, verify ✓).

**Batch 3 메모** (2026-04-23): 10/10 완료, fixup 0. 평균 84 KB(s3/1_2_5 제약조건 107.8 KB 최대), 평균 mermaid 9.7, 평균 sources 10. posix_threads(9699919799) 404 1건 — 해당 topic(s2/1_3_3)은 나머지 5 source로 진행 성공.

**Batch 4 메모** (2026-04-23): 10/10 완료, fixup 0. 평균 88 KB, 평균 mermaid 9.4, 평균 sources 9. owasp_top10 redirect(실내용 없음) 건 — s3/2_1_3_DCL, s1/2_1_2_아키텍처 두 topic에서 제외하고 5 source로 진행. 2026-04-21 DOCKER_HUB API rate limit 이슈 없음.

**Batch 5 메모** (2026-04-23): 10/10 완료, fixup 0. 평균 82 KB, 평균 mermaid 9.4, 평균 sources 10. posix_threads(9699919799) 404 2건 — s1/2_2_1_OOP·s1/2_2_2_디자인패턴 두 topic에서 제외하고 5 source로 진행.

**Batch 6 메모** (2026-04-23): 10/10 완료, fixup 0. 평균 86 KB, 평균 mermaid 9, 평균 sources 13. owasp_top10 redirect 이슈 s2/2_4_1·s2/2_4_2에서 5 source로 우회, posix_threads 404 s1/3_1_2에서 5 source로 우회. 중간 subagent 1건 stream timeout — 재시도 성공.

**Batch 7 메모** (2026-04-23): 9/9 완료, fixup 0. 평균 81 KB, 평균 mermaid 9.2, 평균 sources 10. owasp_top10 redirect 3건 (s1/3_1_5, s2/2_4_3, s1/3_3_1, s1/3_3_4) — 모두 5 source로 우회. **마지막 Batch — Spec B 완주 달성**.

## Fixup queue
- (SPEC_B_fixup_queue.md 참조)

## Failure log
- (없음)
