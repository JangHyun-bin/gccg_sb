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
    """base_dir 하위의 모든 .md 파일(단, README.md와 _outline.md 는 제외)을 찾아 메타 반환.
    세세항목 .md 의 새 frontmatter 키(대영역번호·중영역번호·세세번호·slug)가 있으면 같이 기록."""
    docs: list[dict] = []
    for p in sorted(base_dir.rglob("*.md")):
        if p.name == "README.md" or p.name == "_outline.md":
            continue
        fm = parse_frontmatter(p)
        size = p.stat().st_size
        entry = {
            "path": str(p.relative_to(DOCS).as_posix()),
            "title": fm.get("title", p.stem),
            "size": size,
            "slug": fm.get("slug"),
            "과목번호": fm.get("과목번호"),
            "대영역번호": fm.get("대영역번호"),
            "대영역": fm.get("대영역"),
            "중영역번호": fm.get("중영역번호"),
            "중영역": fm.get("중영역"),
            "세세번호": fm.get("세세번호"),
            "prev": fm.get("prev"),
            "next": fm.get("next"),
            "tags": fm.get("tags", []),
            "est_read_min": fm.get("est_read_min"),
            "status": fm.get("status"),
        }
        entry = {k: v for k, v in entry.items() if v is not None}
        docs.append(entry)
    return docs


def _group_details_by_area(docs: list[dict]) -> list[dict]:
    """세세항목 리스트를 대/중 영역으로 묶는다. frontmatter에 영역번호가 없는 항목은 '기타'로."""
    grouped: dict[tuple[int, str], dict] = {}
    misc: list[dict] = []
    for d in docs:
        if d.get("대영역번호") is None:
            misc.append(d)
            continue
        key = (d["대영역번호"], d.get("대영역", ""))
        if key not in grouped:
            grouped[key] = {
                "대영역번호": key[0],
                "대영역": key[1],
                "중영역": {},
            }
        jkey = (d.get("중영역번호", 0), d.get("중영역", ""))
        if jkey not in grouped[key]["중영역"]:
            grouped[key]["중영역"][jkey] = {
                "중영역번호": jkey[0],
                "중영역": jkey[1],
                "documents": [],
            }
        grouped[key]["중영역"][jkey]["documents"].append(d)

    result: list[dict] = []
    for (_, _), dae in sorted(grouped.items(), key=lambda kv: kv[0][0]):
        jung_list = []
        for (_, _), jung in sorted(dae["중영역"].items(), key=lambda kv: kv[0][0]):
            jung["documents"].sort(key=lambda d: d.get("세세번호", 0))
            jung_list.append(jung)
        result.append({"대영역번호": dae["대영역번호"], "대영역": dae["대영역"], "중영역": jung_list})
    if misc:
        result.append({"대영역번호": 0, "대영역": "기타", "중영역": [{"중영역번호": 0, "중영역": "", "documents": misc}]})
    return result


def build_subject_tree(subject_dir: Path) -> dict:
    """정처산기 같은 경우: 필기·실기 트랙별로 구성. 필기 하위는 과목 디렉토리로 중첩."""
    tracks: list[dict] = []
    for child in sorted(subject_dir.iterdir()):
        if not child.is_dir():
            continue
        track_name = nfc(child.name)

        # 필기 트랙: 자식 디렉토리가 과목. 각 과목의 세세항목 .md 들을 대/중영역으로 그룹.
        subject_subdirs = [c for c in sorted(child.iterdir()) if c.is_dir()]
        if subject_subdirs:
            subjects_in_track: list[dict] = []
            for sdir in subject_subdirs:
                sname = nfc(sdir.name)
                outline_path = sdir / "_outline.md"
                outline_entry = None
                if outline_path.exists():
                    outline_entry = {
                        "path": str(outline_path.relative_to(DOCS).as_posix()),
                        "size": outline_path.stat().st_size,
                        "frontmatter": parse_frontmatter(outline_path),
                    }
                docs = scan_documents(sdir)
                subjects_in_track.append(
                    {
                        "path": sname,
                        "display": sname,
                        "outline": outline_entry,
                        "areas": _group_details_by_area(docs),
                        "document_count": len(docs),
                    }
                )
            tracks.append(
                {
                    "path": track_name,
                    "display": track_name,
                    "subjects": subjects_in_track,
                }
            )
        else:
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
    jung = DOCS / nfc("정처산기")
    if jung.exists():
        for track_dir in sorted(jung.iterdir()):
            if not track_dir.is_dir():
                continue
            readme_lines.append(f"- **{nfc(track_dir.name)}**")
            # 중첩 과목 디렉토리
            subject_subdirs = [c for c in sorted(track_dir.iterdir()) if c.is_dir()]
            if subject_subdirs:
                for sdir in subject_subdirs:
                    sname = nfc(sdir.name)
                    outline = sdir / "_outline.md"
                    detail_count = sum(
                        1 for p in sdir.glob("*.md") if p.name != "_outline.md"
                    )
                    if outline.exists():
                        rel = outline.relative_to(DOCS).as_posix()
                        readme_lines.append(
                            f"  - [{sname}]({rel}) · 세세항목 {detail_count}개"
                        )
                    else:
                        readme_lines.append(f"  - {sname} · 세세항목 {detail_count}개")
            else:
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
