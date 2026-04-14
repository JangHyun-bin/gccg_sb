"""
docs/ 전체 트리를 스캔해서 뷰어용 index.json + 상위 README.md 를 생성한다.
index.json schema:
{
  "generated_at": "2026-04-14",
  "subjects": [
    {
      "path": "정처산기",
      "display": "정처산기 (정보처리산업기사)",
      "tracks": [
        {
          "path": "필기",
          "display": "필기",
          "documents": [
            {"path": "필기/01_정보시스템기반기술.md", "title": "정보시스템 기반 기술", "size": 1234, "frontmatter": {...}},
            ...
          ]
        },
        ...
      ]
    },
    ...
  ]
}
"""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import date
from pathlib import Path

import yaml
from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
console = Console()


def parse_frontmatter(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---"):
        return {}
    end = raw.find("\n---", 3)
    if end < 0:
        return {}
    return yaml.safe_load(raw[3:end]) or {}


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def scan_documents(base_dir: Path) -> list[dict]:
    """base_dir 하위의 모든 .md 파일(단, _*.md 와 README.md 제외)을 찾아 메타 반환"""
    docs: list[dict] = []
    for p in sorted(base_dir.rglob("*.md")):
        if p.name.startswith("_") or p.name == "README.md":
            continue
        fm = parse_frontmatter(p)
        size = p.stat().st_size
        docs.append(
            {
                "path": str(p.relative_to(DOCS).as_posix()),
                "title": fm.get("title", p.stem),
                "frontmatter": fm,
                "size": size,
            }
        )
    return docs


def build_subject_tree(subject_dir: Path) -> dict:
    # track subdirs: 필기/실기/3단계/4단계 등
    tracks: list[dict] = []
    for child in sorted(subject_dir.iterdir()):
        if not child.is_dir():
            continue
        track_name = nfc(child.name)
        docs = scan_documents(child)
        if not docs:
            continue
        tracks.append(
            {
                "path": track_name,
                "display": track_name,
                "documents": docs,
                "document_count": len(docs),
            }
        )
    return {"tracks": tracks}


def main() -> None:
    subjects: list[dict] = []
    # 정처산기
    jung_dir = DOCS / nfc("정처산기")
    if jung_dir.exists():
        meta_path = jung_dir / "_meta.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        tree = build_subject_tree(jung_dir)
        subjects.append(
            {
                "path": "정처산기",
                "display": meta.get("full_name", "정처산기"),
                "meta": meta,
                **tree,
            }
        )

    # 독학사
    dh_dir = DOCS / nfc("독학사")
    if dh_dir.exists():
        # levels: 3단계, 4단계
        level_entries: list[dict] = []
        for level_dir in sorted(dh_dir.iterdir()):
            if not level_dir.is_dir():
                continue
            level = nfc(level_dir.name)
            subjects_in_level: list[dict] = []
            for sdir in sorted(level_dir.iterdir()):
                if not sdir.is_dir():
                    continue
                sname = nfc(sdir.name)
                smeta_path = sdir / "_meta.json"
                smeta = (
                    json.loads(smeta_path.read_text(encoding="utf-8"))
                    if smeta_path.exists()
                    else {}
                )
                docs = scan_documents(sdir)
                subjects_in_level.append(
                    {
                        "path": sname,
                        "display": sname,
                        "meta": smeta,
                        "documents": docs,
                    }
                )
            level_entries.append(
                {
                    "path": level,
                    "display": level,
                    "subjects": subjects_in_level,
                }
            )
        subjects.append(
            {
                "path": "독학사",
                "display": "독학사 컴퓨터공학",
                "levels": level_entries,
            }
        )

    index = {
        "generated_at": str(date.today()),
        "subjects": subjects,
    }
    out = DOCS / "index.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")

    # README.md: 상위 네비게이션
    readme_lines = [
        "# 시험 자료 컬렉션",
        "",
        "정처산기(정보처리산업기사)와 독학사 컴퓨터공학 3·4단계 시험 자료를 파싱해 Markdown으로 구조화한 결과.",
        "",
        "- 원본: `ref/` (PDF, HWP)",
        "- 파이프라인: `scripts/` (extract → normalize → render → build_index → verify)",
        "- 뷰어 진입점: `docs/index.json`",
        "",
        "## 수록 현황",
        "",
    ]

    # 정처산기
    readme_lines.append("### 정처산기 (정보처리산업기사)")
    readme_lines.append("")
    if (DOCS / nfc("정처산기")).exists():
        for track_dir in sorted((DOCS / nfc("정처산기")).iterdir()):
            if track_dir.is_dir():
                readme_lines.append(f"- **{nfc(track_dir.name)}**")
                for p in sorted(track_dir.glob("*.md")):
                    fm = parse_frontmatter(p)
                    title = fm.get("title", p.stem)
                    rel = p.relative_to(DOCS).as_posix()
                    readme_lines.append(f"  - [{title}]({rel})")
    readme_lines.append("")

    # 독학사
    readme_lines.append("### 독학사 컴퓨터공학")
    readme_lines.append("")
    if (DOCS / nfc("독학사")).exists():
        for level_dir in sorted((DOCS / nfc("독학사")).iterdir()):
            if not level_dir.is_dir():
                continue
            readme_lines.append(f"- **{nfc(level_dir.name)}**")
            for sdir in sorted(level_dir.iterdir()):
                if not sdir.is_dir():
                    continue
                sname = nfc(sdir.name)
                main_md = sdir / "출제기준.md"
                if main_md.exists():
                    rel = main_md.relative_to(DOCS).as_posix()
                    readme_lines.append(f"  - [{sname}]({rel})")
    readme_lines.append("")

    (DOCS / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")

    total_docs = sum(
        1 for _ in DOCS.rglob("*.md") if not _.name.startswith("_") and _.name != "README.md"
    )
    console.print(
        f"[green]✓[/] docs/index.json + README.md 생성 · 문서 {total_docs}개"
    )


if __name__ == "__main__":
    main()
