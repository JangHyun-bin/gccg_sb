# Spec B 분기 결정 게이트

작성일: 2026-04-19
근거: `work/review/SPEC_B_absorption_sample.md`
계획 참조: `docs/superpowers/plans/2026-04-19-spec-b-hybrid-continuation.md` Phase 2 Task 4

## 측정 결과

| 지표 | 값 |
|---|---|
| 샘플 수 | 3개 L3 완료 파일 (과목별 1개) |
| 총 Medium 이슈 (샘플 관련) | 7건 |
| 완전 반영(✅) | 6건 |
| 부분 반영(⚠️) | 0건 |
| 미반영(❌) | 1건 (과목 2 M-4 `kebab-case` 표 항목) |
| **종합 흡수율** | **~86% (6/7)** |
| 과목별 흡수율 | 과목 1 = 100%, 과목 2 = 75%, 과목 3 = 100% |

## 결정

### Case A (≥ 70%): Spec B 완주 경로
- **선택: YES** ✅
- **근거**:
  1. 종합 흡수율 86% 가 기준선(70%)을 16%p 초과
  2. 과목 1·3은 100%, 과목 2의 75%도 기준 상회
  3. 미반영 이슈(M-4)는 "표에 kebab-case 행 1개 추가" 수준의 저비용 Edit으로 Phase C 재측정 시 일괄 처리 가능
  4. 프롬프트 보강 시간 대비, Batch 2~7 바로 진행이 더 효율적
- **다음 행동**: Phase 3a (Batch 2 → 7 연속 실행)

### Case B (< 70%): L3 프롬프트 보강 경로
- **선택: NO**
- **근거**: 흡수율 기준 미달이 아니므로 프롬프트 보강 전제 불성립. 단, Batch 2~7 도중 특정 도메인 흡수율이 급락하면 `SPEC_B_fixup_queue.md` 경로로 대응.

## 선택된 경로

**경로: A (Spec B 완주)**

### 실행 순서 (Phase 3a)
계획서 `2026-04-19-spec-b-hybrid-continuation.md` 의 Task 5-11에 정의된 순서를 따른다. 각 Batch 세부 절차는 선행 계획 `2026-04-18-spec-b-bulk-l3-plan.md` 의 Task 12-17 참조.

| 단계 | 작업 | 대상 수 | 참조 |
|---|---|---:|---|
| Task 5 | Batch 2 | 10 주제 | bulk-l3-plan Task 12 |
| Task 6 | Batch 3 | 10 주제 | bulk-l3-plan Task 13 |
| Task 7 | Batch 4 | 10 주제 | bulk-l3-plan Task 14 |
| Task 8 | Batch 5 | 10 주제 | bulk-l3-plan Task 15 |
| Task 9 | Batch 6 | 10 주제 | bulk-l3-plan Task 16 |
| Task 10 | Batch 7 | 9 주제 | bulk-l3-plan Task 17 |
| Task 11 | 최종 검증 | — | verify + index + 70개 60KB+ 확인 |

### 모니터링 포인트 (재분기 트리거)
Batch 2~7 실행 도중 다음 조건 하나라도 충족 시 잠정 중단 + 원인 분석:
- 특정 Batch에서 생성 파일 중 80KB 미달이 50% 초과
- 특정 도메인 프롬프트의 Mermaid 다이어그램 수가 평균 5개 미만
- `SPEC_B_fixup_queue.md` 항목이 5건 이상 누적

### Phase 4 (사후 재측정)
Batch 7 완료 후:
1. `과목_X_리뷰.md` Medium(40) + Low(61) 전수를 70개 L3 파일에 대해 재체크
2. 해결된 항목 / 남은 항목 분류 → `PHASE_C_D_E_residual.md` 작성
3. `수정_체크리스트.md` Phase C/D/E 섹션을 residual 기준으로 축약 재작성
4. 메모리 파일 업데이트
