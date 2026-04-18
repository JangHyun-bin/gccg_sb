# Per-batch dispatch procedure (controller 참조용)

각 Phase 1 batch task (Spec B Tasks 11-17)에서 controller가 따라야 할 절차.

## 입력
- batch_topics: 10 catalog_key list (인터리브 순, 's<subject>/<slug>' 형식)
- library: work/sources_library.yaml
- catalog: work/sources_catalog.yaml

## 절차 (per topic, 순차)

각 catalog_key 마다:

### 1. Domain 식별

```python
from batch_helpers import classify_domain, parse_catalog_key, slug_to_subject_dir
domain = classify_domain(catalog_key)  # "system" | "network" | "development" | "database"
subject_no, slug = parse_catalog_key(catalog_key)  # (1, "1_1_1_운영체제_개념") 등
subject_dir = slug_to_subject_dir(subject_no)  # "01_정보시스템기반기술" 등
md_path = f"docs/정처산기/필기/{subject_dir}/{slug}.md"
```

### 2. Catalog resolve

```python
from schema import load_catalog, load_library, resolve_catalog
catalog = load_catalog(Path("work/sources_catalog.yaml"))
library = load_library(Path("work/sources_library.yaml"))
topic = catalog.topics[catalog_key]
sources = resolve_catalog(topic, library)  # list[SourceEntry]
```

### 3. pull_sources 실행

> 주의: 현재 pull_sources.py는 catalog의 평면 sources를 기대 (POC 호환).
> Spec B의 use[] 형식은 controller가 resolve 후 임시 카탈로그를 만들거나 pull_sources를 확장해야 함.
> 가장 단순한 방법: controller가 raw_sources/<catalog_key_safe>/ 디렉토리 만들고 직접 파서 호출.
> catalog_key_safe = catalog_key.replace("/", "_") (예: 's1_1_1_1_운영체제_개념')

```python
from parsers import PARSERS
from pathlib import Path

raw_dir = Path("work/raw_sources") / catalog_key.replace("/", "_")
raw_dir.mkdir(parents=True, exist_ok=True)
ROOT = Path("/Users/janghyunbin/Desktop/gccg_sb")

for entry in sources:
    parser = PARSERS[entry.type]
    target = raw_dir / f"{entry.id}.txt"
    try:
        text = parser(entry, ROOT)
        target.write_text(f"# {entry.id} | {entry.type} | {entry.url or entry.term} | <iso8601>\n{text}", encoding="utf-8")
    except Exception as e:
        target.write_text(f"# ERROR\n<ERROR: {type(e).__name__}: {e}>\n", encoding="utf-8")
```

### 4. Subagent dispatch (general-purpose)

```python
prompt_path = Path(f"scripts/prompts/l3_{domain}.md")
domain_prompt = prompt_path.read_text(encoding="utf-8")

subagent_prompt = f"""{domain_prompt}

## 컨텍스트 주입 (controller가 채움)

- catalog_key: {catalog_key}
- 파일 경로: {md_path}
- raw_sources: work/raw_sources/{catalog_key.replace("/", "_")}/
- 도메인: {domain}

기존 .md 끝 ("## 관련 항목" 섹션 직전)에 §9 부록 추가하라.

## 보고 형식
완료 시 다음 보고:
- size_kb: 최종 파일 크기 (KB)
- mermaid_count: 신규 Mermaid 개수
- exercise_count: 신규 연습문제 개수
- sources_used: 인용한 source 수
- commit_sha: git commit SHA
"""

# Agent tool dispatch
```

### 5. Invariant 체크 (subagent report 받은 후)

```bash
size = wc -c {md_path}
mermaid = grep -c '^```mermaid' {md_path}
exercises = grep -cE '^####? 문제 ' {md_path}
verify = uv run python scripts/verify.py 2>&1 | grep "{slug}"
```

조건:
- 80,000 ≤ size ≤ 150,000
- mermaid ≥ (이전 + 5)
- exercises ≥ (이전 + 3)
- verify ✓ + 실패 0

### 6. Commit (subagent가 이미 했으면 skip)

```bash
git commit -m "Spec B {catalog_key}: L3 보강 — {domain} ({size_kb} KB, {mermaid_n} mermaid)"
```

### 7. Progress 업데이트

`SPEC_B_progress.md` 의 해당 row → done + size + mermaid + sources

## Batch 종료

### 8. Push

```bash
git push origin main
```

### 9. Build_index 재생성

```bash
uv run python scripts/build_index.py
git add docs/index.json docs/README.md
git commit -m "Spec B batch N: index 재생성"
git push
```

### 10. 사용자 report

```
Batch N 완료 (10/10 ✓):
- {catalog_key}: ({domain}, {size}KB, {mermaid} mermaid, {sources} sources)
- ...

Sample review 권장: 무작위 1-2개 spot check.

다음 batch 자동 시작 OK?
```

## 실패 처리

| 시나리오 | 대응 |
|---|---|
| Source 1개 fetch fail (HTTP 4xx/5xx) | ERROR marker 기록 후 진행 (POC 패턴) |
| 50% 이상 fail | SKIP, fixup_queue 추가, 다음 주제 |
| 완성본 < 60KB | escalate (사용자 결정) |
| 완성본 > 250KB | escalate |
| Subagent BLOCKED/NEEDS_CONTEXT | 즉시 사용자 |
| TTA term 0건 | marker 그대로, fixup_queue 추가 |
| GfG HTTP 403 (Cloudflare) | retry 1회, 또 fail시 그 source 없이 진행 |
| Network timeout | retry 2회 (back-off 1→3초), 그래도 fail 시 ERROR |
| verify.py 실패 (frontmatter 오류 등) | subagent 재dispatch 1회, 또 fail 시 escalate |
