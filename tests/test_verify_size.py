"""verify.py 파일 크기 정책 회귀 테스트.

POC 변경: 80KB 하드캡 제거 → 500KB soft warn.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from verify import check_file  # noqa: E402

VALID_FRONTMATTER = """---
title: x
subject: 정처산기
source: ref/x.pdf
---

## 학습 목표

- foo
- bar

"""


def _make_md(tmp_path: Path, body_chars: int) -> Path:
    p = tmp_path / "doc.md"
    p.write_text(VALID_FRONTMATTER + ("가" * body_chars), encoding="utf-8")
    return p


def test_100kb_file_does_not_fail_size_check(tmp_path: Path) -> None:
    """80KB 캡이 제거되어 100KB 파일도 size 항목으로 실패하지 않아야 한다."""
    p = _make_md(tmp_path, 50_000)  # 한글 1자=3byte → 약 150KB
    issues, kind, warnings = check_file(p)
    assert all("크기" not in i and "size" not in i.lower() for i in issues), (
        f"size 관련 issue가 failure에 포함됨: {issues}"
    )


def test_above_warn_threshold_emits_warning(tmp_path: Path) -> None:
    """500KB(WARN_SIZE) 초과 시 warning 리스트에 항목이 추가돼야 한다."""
    p = _make_md(tmp_path, 200_000)  # 약 600KB
    issues, kind, warnings = check_file(p)
    assert any("크기" in w or "권장" in w for w in warnings), (
        f"size warning이 누락됨: warnings={warnings}"
    )


def test_below_warn_threshold_no_warning(tmp_path: Path) -> None:
    """100KB(WARN_SIZE 미만)는 warning 없음."""
    p = _make_md(tmp_path, 30_000)  # 약 90KB
    issues, kind, warnings = check_file(p)
    assert all("크기" not in w for w in warnings), (
        f"불필요한 size warning: {warnings}"
    )
