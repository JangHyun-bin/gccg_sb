"""
정처산기 출제기준은 5단계 계층(필기/실기 + 과목 + 주요/세부/세세)이 명확하지만 pdftotext 출력의
물리 레이아웃이 페이지마다 조금씩 달라 파싱이 취약하다. 대신 scripts/static_jeongcheosangi/ 에
수동 검증된 원본 .md 를 보관하고 이 스크립트가 docs/정처산기/ 로 복사한다.

Phase 2 변경: 필기 과목은 디렉토리 구조 (과목 디렉토리 + 내부 _outline.md).
복사 시 이미 생성된 세세항목 .md 파일들은 **보존**한다 (idempotent). _outline.md 와 _meta.json 만
덮어써서 outline 수정이 반영되도록 한다.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "scripts" / "static_jeongcheosangi"
DOCS = ROOT / "docs" / "정처산기"
console = Console()


def sync_dir(src: Path, dst: Path) -> None:
    """src 의 모든 파일을 dst 로 복사. dst의 기존 .md 파일(단 _outline.md 제외)은 보존."""
    dst.mkdir(parents=True, exist_ok=True)
    for entry in src.iterdir():
        if entry.is_dir():
            sync_dir(entry, dst / entry.name)
        else:
            target = dst / entry.name
            # _outline.md, _meta.json, 실기 아래 .md 는 항상 덮어쓰기
            shutil.copy2(entry, target)


def main() -> None:
    if not STATIC.exists():
        console.print(f"[red]no static source at {STATIC}[/]")
        return

    # _meta.json (과목 루트)
    meta_src = STATIC / "_meta.json"
    if meta_src.exists():
        DOCS.mkdir(parents=True, exist_ok=True)
        shutil.copy2(meta_src, DOCS / "_meta.json")

    # 필기 디렉토리: 과목별로 _outline.md만 sync. 그 외 세세항목 .md 파일은 보존.
    static_filgi = STATIC / "필기"
    if static_filgi.exists():
        docs_filgi = DOCS / "필기"
        docs_filgi.mkdir(parents=True, exist_ok=True)
        for subject_dir in sorted(static_filgi.iterdir()):
            if not subject_dir.is_dir():
                continue
            target_subject = docs_filgi / subject_dir.name
            target_subject.mkdir(parents=True, exist_ok=True)
            outline_src = subject_dir / "_outline.md"
            if outline_src.exists():
                shutil.copy2(outline_src, target_subject / "_outline.md")

    # 실기 디렉토리: 통째 sync (세세 .md 파일 없음)
    static_silgi = STATIC / "실기"
    if static_silgi.exists():
        docs_silgi = DOCS / "실기"
        docs_silgi.mkdir(parents=True, exist_ok=True)
        for entry in sorted(static_silgi.iterdir()):
            if entry.is_file():
                shutil.copy2(entry, docs_silgi / entry.name)

    console.print(f"[green]✓[/] {DOCS.relative_to(ROOT)} sync 완료")


if __name__ == "__main__":
    main()
