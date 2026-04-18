"""
docs/ 의 모든 .md 파일을 검증한다.

공통 규칙:
- frontmatter 필수 키: title, subject, source (source는 dict 또는 str)
- 헤딩 깊이 ≤ 4
- YAML 파싱 에러 없음
- fenced code block 짝 맞음
- 파일 크기: soft warn at 500 KB (POC L3 심화 콘텐츠 수용)
- $...$ / $$...$$ KaTeX 수식 닫힘 (단순 카운트 검사)

세세항목 detail .md (Phase 2 생성물) 추가 규칙:
- 필수 frontmatter 키: 과목, 과목번호, 대영역번호, 중영역번호, 세세번호, slug, status
- 본문 최소 글자 수: 6,000 (목표 8,000~11,000)
- 필수 섹션: '학습 목표', '1. 개념 정의', '8. 연습 문제' (숫자 prefix 허용)
- 다이어그램이 있다면 ASCII 박스 그림 금지 → 의심 패턴(`┌`, `└`, `├`) 감지

파일 분류 기준:
- `_outline.md` → outline (관대한 규칙)
- 그 외 .md 중 frontmatter에 `slug` 키 존재 → Phase 2 detail (엄격)
- 그 외 → 일반 문서 (기본 규칙만)

실패 시 non-zero exit.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml
from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
console = Console()

WARN_SIZE = 500 * 1024  # soft warn (POC: 80KB 하드캡 폐기)
MIN_DETAIL_CHARS = 6000
TARGET_DETAIL_MIN = 8000

REQUIRED_COMMON_KEYS = ("title", "subject")
REQUIRED_DETAIL_KEYS = (
    "과목",
    "과목번호",
    "대영역",
    "대영역번호",
    "중영역",
    "중영역번호",
    "세세번호",
    "slug",
    "status",
)

ASCII_BOX_CHARS = ("┌", "┐", "└", "┘", "├", "┤", "┬", "┴", "┼", "─", "│")


def _parse_frontmatter(raw: str) -> tuple[dict, str, list[str]]:
    """frontmatter 파싱 후 (fm_dict, body, issues) 반환"""
    issues: list[str] = []
    fm: dict = {}
    body = raw
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        if end < 0:
            issues.append("frontmatter: 닫는 --- 없음")
        else:
            try:
                fm = yaml.safe_load(raw[3:end]) or {}
            except yaml.YAMLError as e:
                issues.append(f"frontmatter: YAML 파싱 실패 ({e})")
            body = raw[end + 4 :]
    else:
        issues.append("frontmatter: 시작 --- 없음")
    return fm, body, issues


def _check_common(fm: dict, body: str, path: Path, kind: str) -> list[str]:
    issues: list[str] = []

    for key in REQUIRED_COMMON_KEYS:
        if not fm.get(key):
            issues.append(f"frontmatter 필수 키 누락: {key}")
    # detail 파일은 outline_path가 source 역할.
    if kind == "detail":
        if not isinstance(fm.get("outline_path"), (str, dict)):
            issues.append("detail frontmatter outline_path 없음 또는 잘못된 타입")
    else:
        if not isinstance(fm.get("source"), (dict, str)):
            issues.append("frontmatter source 없음 또는 잘못된 타입")

    # heading depth
    for line in body.splitlines():
        m = re.match(r"^(#+)\s", line)
        if m:
            depth = len(m.group(1))
            if depth > 4:
                issues.append(f"heading depth > 4: {line.strip()}")
                break

    # fenced code block
    if body.count("```") % 2 != 0:
        issues.append("fenced code block 짝이 맞지 않음")

    # KaTeX display math $$...$$ 짝만 체크 (inline $는 본문의 shell 변수 등 false positive 다수)
    stripped = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    stripped = re.sub(r"`[^`\n]+`", "", stripped)
    if stripped.count("$$") % 2 != 0:
        issues.append("$$ (display math) 짝이 맞지 않음")

    return issues


def _check_detail(fm: dict, body: str) -> list[str]:
    issues: list[str] = []

    # 필수 detail frontmatter 키
    for key in REQUIRED_DETAIL_KEYS:
        if fm.get(key) is None:
            issues.append(f"detail frontmatter 필수 키 누락: {key}")

    # 본문 최소 글자 수
    plain_text = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    plain_text = re.sub(r"`[^`\n]+`", "", plain_text)
    char_count = len(re.sub(r"\s", "", plain_text))
    if char_count < MIN_DETAIL_CHARS:
        issues.append(
            f"본문 글자 수 부족: {char_count} < 최소 {MIN_DETAIL_CHARS} (목표 ≥{TARGET_DETAIL_MIN})"
        )

    # 필수 섹션 — 유연한 정규식 (숫자 prefix 허용)
    def has_section(pattern: str) -> bool:
        return bool(re.search(pattern, body, re.MULTILINE))

    if not has_section(r"^##\s*학습\s*목표"):
        issues.append("필수 섹션 누락: ## 학습 목표")
    if not has_section(r"^##\s*\d*\.?\s*개념"):
        issues.append("필수 섹션 누락: ## 개념 (개념 정의)")
    if not has_section(r"^##\s*\d*\.?\s*연습\s*문제"):
        issues.append("필수 섹션 누락: ## 연습 문제")

    # ASCII 박스 체크: 코드블록 밖에서 **연속 3개 이상** 박스 문자가 **5번 이상** 등장한 경우만 실제 다이어그램으로 판정.
    # 표기법 설명·Crow's Foot 기호(`│` 1~2개) 같은 경우는 false positive라 허용.
    no_code = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    box_class = "".join(re.escape(c) for c in ASCII_BOX_CHARS)
    long_runs = re.findall(f"[{box_class}]{{3,}}", no_code)
    if len(long_runs) >= 5:
        issues.append(
            f"ASCII 박스 다이어그램 의심: 연속 박스 문자 {len(long_runs)}회 — Mermaid로 전환 필요"
        )

    return issues


def check_file(path: Path) -> tuple[list[str], str, list[str]]:
    """파일 검증. (issues, kind, warnings) 반환. kind ∈ {'outline','detail','other'}.

    issues = 빌드 실패 사유 / warnings = soft warn (실패 아님).
    """
    raw = path.read_text(encoding="utf-8")
    fm, body, fm_issues = _parse_frontmatter(raw)

    if path.name == "_outline.md":
        kind = "outline"
    elif isinstance(fm, dict) and fm.get("slug"):
        kind = "detail"
    else:
        kind = "other"

    issues = list(fm_issues)
    issues += _check_common(fm, body, path, kind)
    if kind == "detail":
        issues += _check_detail(fm, body)

    warnings: list[str] = []
    size = path.stat().st_size
    if size > WARN_SIZE:
        warnings.append(f"파일 크기 {size} bytes > 권장 {WARN_SIZE} (soft warn)")

    return issues, kind, warnings


def main() -> int:
    total = 0
    failed = 0
    by_kind: dict[str, int] = {"outline": 0, "detail": 0, "other": 0}
    for md in sorted(DOCS.rglob("*.md")):
        if md.name == "README.md":
            continue
        # 메타·설계 문서는 학습 콘텐츠 검사 대상 아님
        if "superpowers" in md.parts:
            continue
        total += 1
        issues, kind, warnings = check_file(md)
        by_kind[kind] = by_kind.get(kind, 0) + 1
        rel = md.relative_to(ROOT).as_posix()
        if issues:
            failed += 1
            console.print(f"[red]✗[/] [{kind}] {rel}")
            for i in issues:
                console.print(f"    · {i}")
        else:
            console.print(f"[green]✓[/] [{kind}] {rel}")
        for w in warnings:
            console.print(f"    [yellow]⚠[/] {w}")

    console.print(
        f"\n총 {total} 파일 (outline {by_kind.get('outline', 0)}"
        f", detail {by_kind.get('detail', 0)}"
        f", other {by_kind.get('other', 0)}) — 실패 {failed}"
    )
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
