# Spec B 진척

마지막 업데이트: 2026-04-21 (Batch 2 완료 반영)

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
- [ ] batch 3 (0/10) — Task 13
- [ ] batch 4 (0/10) — Task 14
- [ ] batch 5 (0/10) — Task 15
- [ ] batch 6 (0/10) — Task 16
- [ ] batch 7 (0/9) — Task 17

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
| (Batch 3~7 대상 49 topics) | — | pending | — | — | — | — |

**Batch 1 메모**: interleave 순서(system → network → development → database)로 10개 생성, 1 fixup. Batch 2부터는 interleaved_order의 다음 인덱스부터.

**Batch 2 메모** (2026-04-21): 10/10 완료, fixup 0. 평균 82 KB, 평균 mermaid 10.4, 평균 sources 11. 모든 파일 invariants 통과(size 80-150KB, mermaid ≥8, 신규 문제 5, verify ✓).

## Fixup queue
- (SPEC_B_fixup_queue.md 참조)

## Failure log
- (없음)
