"""
정처산기 출제기준은 5단계 계층(필기/실기 + 과목 + 주요/세부/세세)이 명확하지만 pdftotext 출력의
물리 레이아웃이 페이지마다 조금씩 달라 파싱이 취약하다. 대신 scripts/static_jeongcheosangi/ 에
수동 검증된 원본 .md 를 보관하고 이 스크립트가 docs/정처산기/ 로 복사한다.

이 접근의 장점:
  - 사람 눈으로 한 번 검수된 결과가 재현 가능하게 저장됨
  - pdftotext 출력 포맷 변화에 취약한 파싱을 피함
  - 다른 파이프라인 단계와 동일한 `make` 타겟으로 재생성 가능
"""

from __future__ import annotations

import shutil
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "scripts" / "static_jeongcheosangi"
DOCS = ROOT / "docs" / "정처산기"
console = Console()


def main() -> None:
    if not STATIC.exists():
        console.print(f"[red]no static source at {STATIC}[/]")
        return
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(STATIC, DOCS)
    console.print(f"[green]✓[/] {DOCS.relative_to(ROOT)} 복사 완료")


if __name__ == "__main__":
    main()
