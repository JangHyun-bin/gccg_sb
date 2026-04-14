"""
docs/ 의 모든 .md 파일을 검증한다.
- frontmatter 필수 키: title, subject, source
- 헤딩 깊이 ≤ 4
- YAML 파싱 에러 없음
- fenced code block 닫힘
- 파일 크기 상한: 80 KB (모바일 친화)
- $...$ / $$...$$ KaTeX 수식 닫힘 (간단 검사)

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

MAX_SIZE = 80 * 1024


def check_file(path: Path) -> list[str]:
    issues: list[str] = []
    raw = path.read_text(encoding="utf-8")

    # frontmatter parsing
    fm: dict = {}
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        if end < 0:
            issues.append("frontmatter: 닫는 --- 없음")
        else:
            try:
                fm = yaml.safe_load(raw[3:end]) or {}
            except yaml.YAMLError as e:
                issues.append(f"frontmatter: YAML 파싱 실패 ({e})")
    else:
        issues.append("frontmatter: 시작 --- 없음")

    for key in ("title", "subject"):
        if not fm.get(key):
            issues.append(f"frontmatter 필수 키 누락: {key}")
    if not isinstance(fm.get("source"), (dict, str)):
        issues.append("frontmatter source 없음 또는 잘못된 타입")

    body_start = raw.find("\n---", 3)
    body = raw[body_start + 4 :] if body_start >= 0 else raw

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

    # KaTeX: $$는 짝수, $는 코드 블록 밖에서 짝수
    # 단순 검사 (false positive 가능)
    stripped = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    stripped = re.sub(r"`[^`\n]+`", "", stripped)
    dollar_pairs = stripped.count("$$")
    if dollar_pairs % 2 != 0:
        issues.append("$$ (display math) 짝이 맞지 않음")
    # $ (inline) — $$ 를 먼저 제거 후 카운트
    no_display = stripped.replace("$$", "")
    inline_dollars = no_display.count("$")
    if inline_dollars % 2 != 0:
        issues.append("$ (inline math) 짝이 맞지 않음")

    # 파일 크기
    size = path.stat().st_size
    if size > MAX_SIZE:
        issues.append(f"파일 크기 {size} bytes > 상한 {MAX_SIZE}")

    return issues


def main() -> int:
    total = 0
    failed = 0
    for md in sorted(DOCS.rglob("*.md")):
        if md.name == "README.md":
            continue
        total += 1
        issues = check_file(md)
        rel = md.relative_to(ROOT).as_posix()
        if issues:
            failed += 1
            console.print(f"[red]✗[/] {rel}")
            for i in issues:
                console.print(f"    · {i}")
        else:
            console.print(f"[green]✓[/] {rel}")

    console.print(f"\n총 {total} 파일 중 {failed} 실패")
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
