# Spec B 하이브리드 경로 — 중간 점검 + 완주 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 2026-04-18 bulk L3 계획의 Batch 1이 사실상 완료(11/70)된 시점에서, 인프라를 현실에 동기화하고 샘플 흡수율로 다음 경로를 확정한 뒤 Batch 2~7을 완주한다.

**Architecture:** 3단계 체크게이트 — (1) 인프라 동기화 (progress + gitignore), (2) 흡수율 측정으로 Spec B가 Phase C Medium 이슈를 얼마나 자동 흡수하는지 정량화, (3) 흡수율 ≥70% 분기 시 Batch 2~7 연속 실행 + Phase C/D/E 사후 재측정 / <70% 분기 시 L3 프롬프트 보강 후 Batch 2 재시작.

**Tech Stack:** 기존 (pyyaml, pydantic, pytest). 신규 의존성 없음.

**Related:**
- 선행 계획: `docs/superpowers/plans/2026-04-18-spec-b-bulk-l3-plan.md`
- Phase E 체크리스트: `work/review/수정_체크리스트.md`
- 과목별 Medium 이슈: `work/review/과목_{1,2,3}_리뷰.md`

**Worktree:** None — main 직접 (bulk-l3-plan 관행 유지).

---

## File Structure

### 신규 파일
| 경로 | 책임 |
|---|---|
| `work/review/SPEC_B_absorption_sample.md` | Phase 2 흡수율 측정 산출물 (3개 샘플 파일 × Medium 이슈 매핑) |
| `work/review/SPEC_B_decision_gate.md` | Phase 2 결정 기록 (흡수율 %, 선택 경로, 근거) |

### 수정 파일
| 경로 | 변경 |
|---|---|
| `work/review/SPEC_B_progress.md` | "초기화" → Batch 1 완료(11/70) 반영 + per-topic 표 11행 채우기 |
| `.gitignore` | `.pytest_cache/` 1줄 추가 |
| (조건부) `scripts/prompts/l3_{domain}.md` | 흡수율 <70% 시 Medium 이슈 흡수 강화 |
| (Phase 3) 59 × `docs/정처산기/필기/**/*.md` | Batch 2~7로 L3 재생성 |
| (Phase 4) `work/review/수정_체크리스트.md` | Phase C/D/E 남은 이슈 축약 재작성 |
| (Phase 4) `~/.claude/projects/.../memory/*.md` | 최종 상태 반영 |

---

## Phase 1 — 인프라 동기화 (Tasks 1-3)

목표: SPEC_B_progress.md가 현실을 반영하고, .gitignore 미비 정리. 30분 예상.

---

### Task 1: SPEC_B_progress.md 현실 동기화

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_progress.md`

**배경:** 파일은 2026-04-18 "초기화" 시점의 상태로 고정돼 있지만 git log에는 Batch 1용 L3 commit 10개 + fixup 1개가 이미 들어갔다. 이대로 두면 다른 세션에서 상태 파악 실패.

- [ ] **Step 1.1: git log에서 Spec B commit 추출**

Run:
```bash
git log --all --format='%h|%s' | grep -E '(Spec B s[0-9]/|fixup Spec B s[0-9]/)' | head -20
```

Expected: 11개 line (10 주제 + 1 fixup). 각 줄에서 catalog_key(s1/1_1_2 형식), size_kb, mermaid count 파싱 가능.

- [ ] **Step 1.2: per-topic 표 업데이트**

`work/review/SPEC_B_progress.md`의 "Per-topic 상태" 섹션을 다음 형식으로 재작성 (11행 + 59행 pending):

```markdown
## Per-topic 상태 (70)

| catalog_key | domain | status | size_kb | mermaid | sources |
|---|---|---|---:|---:|---:|
| s1/1_1_1_운영체제_개념 | system | done (POC) | 103 | 11 | 7 |
| s1/1_1_2_운영체제_종류_및_특징 | system | done | 80 | 10 | ? |
| s1/1_1_3_운영체제_기본명령어 | system | done | 60.9→80+ (fixup) | 8 | ? |
| s1/1_1_4_쉘_스크립트_Shell_Script | system | done | 89 | 8 | ? |
| s1/1_2_1_프로토콜 | network | done | 85 | 8 | ? |
| s2/1_1_1_데이터_타입 | development | done | 80 | 8 | ? |
| s2/1_1_2_변수 | development | done | 93 | 5 | ? |
| s2/1_1_3_연산자_및_명령문 | development | done | 86 | 13 | ? |
| s3/1_1_1_데이터베이스_개념 | database | done | 80 | 5 | ? |
| s3/1_1_2_데이터베이스_유형_및_특징 | database | done | 94 | 8 | ? |
| s3/1_1_3_데이터_무결성 | database | done | 93 | 8 | ? |
| (Batch 2~7 대상 59 topics) | - | pending | - | - | - |
```

sources 칸은 각 파일을 읽어 §9 참고자료 수를 세는 대신 "추후 수집"으로 표시해도 됨 (필수 아님).

- [ ] **Step 1.3: Per-batch 상태 업데이트**

같은 파일의 "Per-batch 상태" 섹션에서 다음 변경:
```markdown
- [x] batch 1 (10/10) — Task 11 ✅ (11개 commit, 1개 fixup 포함)
- [ ] batch 2 (0/10) — Task 12
...
```

- [ ] **Step 1.4: 마지막 업데이트 타임스탬프 갱신**

파일 상단의 `마지막 업데이트: 2026-04-18 (초기화)` → `마지막 업데이트: 2026-04-19 (Batch 1 완료 반영)`.

- [ ] **Step 1.5: 변경 확인**

Run:
```bash
git diff work/review/SPEC_B_progress.md | head -80
```

Expected: Per-batch Batch 1 체크, Per-topic 표 확장, 타임스탬프 변경 모두 diff에 보임.

- [ ] **Step 1.6: 커밋**

```bash
git add work/review/SPEC_B_progress.md
git commit -m "$(cat <<'EOF'
Spec B progress: Batch 1 완료 반영 (10/10 + 1 fixup)

Per-topic 표 11행 채움 (POC 포함). Per-batch status Batch 1을 done으로 마크.
stale "초기화" 상태를 2026-04-19 현실에 동기화.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 2: .gitignore에 .pytest_cache/ 추가

**Files:**
- Modify: `/Users/janghyunbin/Desktop/gccg_sb/.gitignore`

**배경:** `.venv/`는 무시되지만 `.pytest_cache/`는 규칙 없음. 테스트 실행 시 캐시가 추적될 위험.

- [ ] **Step 2.1: 현재 .gitignore 확인**

Run:
```bash
cat .gitignore
```

Expected: `.pytest_cache/` 문자열 없음.

- [ ] **Step 2.2: 한 줄 추가**

`.gitignore` 끝에 다음 줄 추가 (이미 있다면 스킵):

```
.pytest_cache/
```

- [ ] **Step 2.3: 실제로 tracked된 .pytest_cache 파일 없는지 확인**

Run:
```bash
git ls-files | grep pytest_cache
```

Expected: 출력 없음 (이미 tracked라면 `git rm --cached` 필요하지만 아닐 것).

- [ ] **Step 2.4: 커밋**

```bash
git add .gitignore
git commit -m "$(cat <<'EOF'
gitignore: .pytest_cache/ 추가

전수조사 중 발견된 누락 규칙. 향후 pytest 실행 시 캐시 추적 방지.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 3: 흡수율 측정 — 샘플 L3 파일 3개 vs Medium 이슈 cross-check

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_absorption_sample.md`
- Read: 3개 L3 완료 파일 + 과목_{1,2,3}_리뷰.md Medium 섹션

**배경:** Spec B 완주 결정 전, L3 재생성이 Phase C Medium 이슈를 얼마나 자동 흡수하는지 확인해야 중복 작업을 피할 수 있다. 3개 샘플이면 과목 전체 흡수율을 ±15% 이내로 추정 가능.

**샘플 선정:** 과목별 L3 완료 파일 중 "Medium 이슈가 많은 파일" 우선:
- 과목 1 (system): `docs/정처산기/필기/01_정보시스템기반기술/1_1_2_운영체제_종류_및_특징.md`
- 과목 2 (development): `docs/정처산기/필기/02_프로그래밍언어활용/1_1_2_변수.md`
- 과목 3 (database): `docs/정처산기/필기/03_데이터베이스활용/1_1_2_데이터베이스_유형_및_특징.md`

- [ ] **Step 3.1: 과목_1_리뷰.md에서 1_1_2_운영체제_종류 Medium 이슈 추출**

Run:
```bash
grep -n "1_1_2_운영체제_종류" work/review/과목_1_리뷰.md
grep -n "^### Medium\|^### M-" work/review/과목_1_리뷰.md | head -30
```

해당 파일 관련 Medium 이슈 전부(번호·제목·"추가할 내용" 요약) 수동 추출.

- [ ] **Step 3.2: 1_1_2_운영체제_종류 L3 생성본 스캔**

Run:
```bash
wc -l docs/정처산기/필기/01_정보시스템기반기술/1_1_2_운영체제_종류_및_특징.md
grep -n "^## \|^### " docs/정처산기/필기/01_정보시스템기반기술/1_1_2_운영체제_종류_및_특징.md
```

L3 파일의 섹션 구조 파악. 그다음 Step 3.1에서 뽑은 각 Medium 이슈가 해당 섹션에 실제로 반영됐는지 Read로 스팟 체크.

- [ ] **Step 3.3: 과목 2, 과목 3도 같은 절차 반복**

- 과목 2: `과목_2_리뷰.md` → `1_1_2_변수.md` Medium 항목 매핑
- 과목 3: `과목_3_리뷰.md` → `1_1_2_데이터베이스_유형_및_특징.md` Medium 항목 매핑

- [ ] **Step 3.4: SPEC_B_absorption_sample.md 작성**

다음 구조로 산출물 파일 생성:

```markdown
# Spec B 흡수율 샘플 측정

작성일: 2026-04-19
목적: Batch 1 완료 파일 3개가 Phase C Medium 이슈를 자동 흡수했는지 정량화하고, Batch 2~7 계속/보류를 결정한다.

## 샘플 1: 과목 1 — 1_1_2_운영체제_종류_및_특징

**원 Medium 이슈 (과목_1_리뷰.md에서 추출):**
- M-X: [이슈 제목] — [요약]
- M-Y: ...

**L3 생성본 반영 여부:**
| Medium 이슈 | 반영? | 근거 (섹션/인용) |
|---|---|---|
| M-X | ✅ | §5.N "XXX" 에 해당 내용 문단 ~5줄 포함 |
| M-Y | ❌ | 언급 없음 — 별도 수정 필요 |
| ... |

흡수율: X/Y = Z%

## 샘플 2: 과목 2 — 1_1_2_변수
(동일 형식)

## 샘플 3: 과목 3 — 1_1_2_데이터베이스_유형_및_특징
(동일 형식)

## 종합
- 전체 흡수율: 합계 해결 / 합계 이슈 = W%
- 과목별 편차: 과목 1 = X%, 과목 2 = Y%, 과목 3 = Z%
- **권장**: W ≥ 70% → Spec B 완주 (Batch 2~7 연속). W < 70% → L3 프롬프트 보강 필요.
```

- [ ] **Step 3.5: 커밋**

```bash
git add work/review/SPEC_B_absorption_sample.md
git commit -m "$(cat <<'EOF'
Spec B 흡수율 샘플 측정 — 3개 과목 × Medium 이슈 매핑

Batch 2~7 완주 경로 결정을 위한 정량 근거. 샘플 3개 L3 파일이
Phase C Medium 이슈를 얼마나 자동 해결했는지 교차 검증.

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

## Phase 2 — 분기 결정 (Task 4)

---

### Task 4: 결정 게이트 — 흡수율 결과 읽고 경로 선택

**Files:**
- Create: `/Users/janghyunbin/Desktop/gccg_sb/work/review/SPEC_B_decision_gate.md`

- [ ] **Step 4.1: SPEC_B_absorption_sample.md 종합 수치 확인**

Task 3의 "종합" 섹션에서 전체 흡수율(W%) 읽기.

- [ ] **Step 4.2: 결정 문서 작성**

`SPEC_B_decision_gate.md`:

```markdown
# Spec B 분기 결정 게이트

작성일: 2026-04-19
근거: work/review/SPEC_B_absorption_sample.md

## 측정 결과
- 전체 흡수율: W%
- 과목별: 과목 1 = X%, 과목 2 = Y%, 과목 3 = Z%

## 결정

### Case A (W ≥ 70%): Spec B 완주 경로
- 선택: [YES | NO]
- 근거: ...
- 다음 행동: Phase 3a 진행 (Batch 2 → 3 → ... → 7 연속 실행)

### Case B (W < 70%): L3 프롬프트 보강 경로
- 선택: [YES | NO]
- 근거: 미흡수 이슈 패턴 분석 (예: 연습문제 부족, 특정 도메인 개념 누락)
- 다음 행동: Phase 3b 진행 (scripts/prompts/l3_{domain}.md 보강 후 Batch 2 재시작)

## 선택된 경로
**경로:** [A | B]

**상세 실행 단계:** (Phase 3a 또는 3b 참조)
```

- [ ] **Step 4.3: 커밋**

```bash
git add work/review/SPEC_B_decision_gate.md
git commit -m "Spec B decision gate — 경로 [A|B] 확정

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Phase 3a — (W ≥ 70%) Spec B 완주

6개 배치 (Batch 2~7) 연속 실행. 각 배치는 10개 주제 (마지막 Batch 7은 9개). 기존 `2026-04-18-spec-b-bulk-l3-plan.md` 의 Task 12~17 절차 따른다.

### 실행 원칙
- Batch 당 약 1-2시간 (병렬화 시 30분~1시간)
- 각 배치 종료 시: `make verify` → `make index` → commit + push
- Fixup issue는 `work/review/SPEC_B_fixup_queue.md` 누적
- 배치 1개 완료마다 SPEC_B_progress.md 표 업데이트

### Task 5: Batch 2 실행 (10주제)
- 상세 절차: `docs/superpowers/plans/2026-04-18-spec-b-bulk-l3-plan.md` Task 12
- 주제 선택: `scripts/batch_helpers.py`의 `interleaved_order()` + `make_batches()` 기준 Batch 2 index

### Task 6: Batch 3 실행 (10주제)
- bulk-l3-plan Task 13

### Task 7: Batch 4 실행 (10주제)
- bulk-l3-plan Task 14

### Task 8: Batch 5 실행 (10주제)
- bulk-l3-plan Task 15

### Task 9: Batch 6 실행 (10주제)
- bulk-l3-plan Task 16

### Task 10: Batch 7 실행 (9주제)
- bulk-l3-plan Task 17

### Task 11: 최종 검증
- [ ] `uv run python scripts/verify.py` — 70/70 pass
- [ ] `uv run python scripts/build_index.py` — index.json 갱신
- [ ] `find docs/정처산기/필기 -name "*.md" -not -name "_outline*" | xargs -I{} stat -f "%z %N" {} | awk '{size_kb=$1/1024; if (size_kb > 60) n++; total++} END {printf "전체 %d개 중 60KB 이상 %d개\n", total, n}'` — 결과 70/70 확인

---

## Phase 3b — (W < 70%) 프롬프트 보강 경로

### Task 5': 미흡수 Medium 이슈 패턴 분석

**Files:**
- Read: `work/review/SPEC_B_absorption_sample.md`
- Create: `work/review/SPEC_B_prompt_gap.md`

- [ ] **Step 5'.1:** 미흡수 항목(❌ 표시)을 도메인별로 그룹핑
- [ ] **Step 5'.2:** 각 도메인별 공통 누락 패턴 추출 (예: "system 도메인 연습문제 난이도 부족", "database 도메인 격리수준 실전 시나리오 결여")
- [ ] **Step 5'.3:** 각 도메인별 프롬프트 보강 지시문 초안 작성

### Task 6': L3 프롬프트 보강

**Files:**
- Modify: `scripts/prompts/l3_{system,network,development,database}.md` (해당 도메인만)

- [ ] **Step 6'.1:** 각 도메인 프롬프트에 Task 5'에서 도출한 "필수 포함 항목" 섹션 추가
- [ ] **Step 6'.2:** 테스트 생성 1회 (기존 완료 파일 중 1개 재생성해 개선 여부 확인)
- [ ] **Step 6'.3:** 커밋

### Task 7': Batch 2부터 재시작
→ Phase 3a의 Task 5~11 그대로 실행

---

## Phase 4 — 사후 재측정 + 정리 (Task 12-14)

### Task 12: Phase C/D/E 남은 이슈 재측정

**Files:**
- Modify: `work/review/수정_체크리스트.md`
- Create: `work/review/PHASE_C_D_E_residual.md`

- [ ] **Step 12.1:** Spec B 완주 후 70개 파일을 L3 상태로 확보
- [ ] **Step 12.2:** 과목_{1,2,3}_리뷰.md의 Medium(40) + Low(61) 각 항목을 70개 파일에 대해 재체크
- [ ] **Step 12.3:** 해결된 항목 vs 남은 항목 분류 → `PHASE_C_D_E_residual.md` 작성
- [ ] **Step 12.4:** `수정_체크리스트.md` Phase C/D/E 섹션을 축약된 residual 기준으로 재작성
- [ ] **Step 12.5:** 커밋

### Task 13: 메모리 업데이트

**Files:**
- Modify: `~/.claude/projects/-Users-janghyunbin-Desktop-gccg-sb/memory/spec_b_l3_progress.md`
- Modify: `~/.claude/projects/-Users-janghyunbin-Desktop-gccg-sb/memory/phase_e_fix_checklist.md`
- Modify: `~/.claude/projects/-Users-janghyunbin-Desktop-gccg-sb/memory/MEMORY.md`

- [ ] **Step 13.1:** spec_b_l3_progress.md — "완주 완료, 70/70 L3 달성" 반영
- [ ] **Step 13.2:** phase_e_fix_checklist.md — residual 이슈 수로 업데이트
- [ ] **Step 13.3:** MEMORY.md 상단 한 줄 요약 갱신

### Task 14: 최종 검증 + 푸시

- [ ] `make verify` + `make index` + `uv run pytest tests/ -v`
- [ ] `git push origin main`

---

## Self-Review

### Spec coverage
- [x] Phase 1 인프라 동기화 (SPEC_B_progress 동기화, .gitignore)
- [x] Phase 2 흡수율 측정 샘플 3개 × Medium 이슈 매핑
- [x] Phase 3 분기 (3a 완주 / 3b 프롬프트 보강)
- [x] Phase 4 사후 재측정 및 메모리 업데이트
- [x] 기존 bulk-l3-plan Task 12~17을 3a에서 재사용

### Placeholder scan
- "sources 칸은 ? (추후 수집)" — 의도된 deferral (필수 아님 명시)
- Phase 3a의 Task 5~10은 기존 plan 참조로 축약 — 의도된 DRY, 실제 코드는 2026-04-18 plan에 있음

### Type consistency
- `catalog_key`, `domain`, `size_kb`, `mermaid`, `sources` 칼럼명 SPEC_B_progress.md와 일치
- Medium 이슈 ID 포맷 `M-X` — 과목_X_리뷰.md 관행 따름

---

## Execution Handoff

이 계획 완성. 두 가지 실행 옵션:

**1. Inline (메인 세션)** — 사용자가 "바로 시작하자" 했으므로 권장
**2. Subagent-Driven** — 각 Task를 fresh subagent로 dispatch (Phase 1은 간단해서 비용만 증가)

**추천:** Phase 1 (Task 1-3) Inline으로 즉시 시작. Phase 3a의 Batch 실행은 기존 bulk-l3-plan이 subagent-driven을 상정하고 쓰여 있으므로 그때 전환 고려.
