# Archive

브랜드 범위를 **정보처리기사·산업기사 통합 스터디**로 좁히면서 분리된 자료를 보관하는 디렉토리.

## 내용물

| 경로 | 원래 위치 | 분리 일자 |
|---|---|---|
| `dokhaksa-docs/` | `docs/독학사/` | 2026-05-11 |
| `render_textbook.py` | `scripts/render_textbook.py` | 2026-05-11 |
| `render_hwp.py` | `scripts/render_hwp.py` | 2026-05-11 |

`dokhaksa-docs/` 는 독학사 컴퓨터공학 3·4단계 출제기준 마크다운(과목 12개, 출제기준 12개)을 보관합니다.
`render_textbook.py` / `render_hwp.py` 는 독학사 교재 PDF/HWP를 출제기준 마크다운으로 렌더링하던 파이프라인 스크립트입니다.

## 분리 사유

- 메인 viewer가 **정보처리기사·정보처리산업기사** 두 자격에 집중하기로 결정 (2026-05-11)
- 독학사 자료는 별도 repo로 분리 예정 (현재 archive 상태로 보관)

## 다시 살리기 / 이전

별도 repo로 옮길 경우:
```bash
# 새 repo 만들고 archive/ 내용물을 그곳으로 이동
git mv archive/dokhaksa-docs <other-repo>/docs/독학사
git mv archive/render_*.py <other-repo>/scripts/
```

이 repo로 다시 통합할 경우:
1. `archive/dokhaksa-docs/` → `docs/독학사/` 로 되돌림
2. `archive/render_*.py` → `scripts/` 로 되돌림
3. `viewer/src/content/config.ts` 와 `viewer/src/lib/path-mapping.ts` 에 `독학사` 항목 재추가
4. `Makefile` 에 `render-hwp` / `render-textbook` 타겟 재추가
5. `scripts/build_index.py` 의 독학사 분기 검증

## 빌드에서 제외됨

- viewer Astro content collection 은 `정처산기/`·`정처기/` 만 glob (config.ts)
- `Makefile` 의 `render` 종합 타겟에서 `render-hwp`·`render-textbook` 제거됨
- archive 디렉토리는 그 외 빌드 도구에서 무시되어야 함
