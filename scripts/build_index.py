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


def _discover_subjects() -> list[tuple[str, dict]]:
    """docs/ 의 1차 하위 디렉토리 중 _meta.json 이 있는 것 = 자격 컬렉션.

    매니페스트 기반 일반화: 새 자격 추가 시 docs/<자격명>/_meta.json + 콘텐츠만
    더하면 자동으로 index.json·README 에 반영된다.
    """
    out: list[tuple[str, dict]] = []
    for s_dir in sorted(DOCS.iterdir()):
        if not s_dir.is_dir():
            continue
        meta_path = s_dir / "_meta.json"
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        out.append((nfc(s_dir.name), meta))
    return out


def main() -> None:
    subjects: list[dict] = []
    discovered = _discover_subjects()

    for name, meta in discovered:
        s_dir = DOCS / name
        tree = build_subject_tree(s_dir)
        subjects.append(
            {
                "path": name,
                "display": meta.get("full_name", name),
                "meta": meta,
                **tree,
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
        "정보처리기사·정보처리산업기사 학습 자료를 LLM(Claude Sonnet 4.6)으로 생성·구조화한 결과.",
        "",
        "- 파이프라인: `../scripts/` (extract → normalize → render → build_index → verify)",
        "- 뷰어 진입점: `index.json`",
        "- 웹 뷰어: <https://gccg-sb.vercel.app>",
        "- 라이선스: [CC BY-NC-SA 4.0](../LICENSE-CONTENT) — LLM 생성 학습 보조 자료",
        "",
        "## 수록 현황",
        "",
    ]

    for name, meta in discovered:
        full_name = meta.get("full_name", name)
        readme_lines.append(f"### {name} ({full_name})")
        readme_lines.append("")
        s_dir = DOCS / name
        for track_dir in sorted(s_dir.iterdir()):
            if not track_dir.is_dir():
                continue
            readme_lines.append(f"- **{nfc(track_dir.name)}**")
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

    (DOCS / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")

    total_docs = sum(
        1 for _ in DOCS.rglob("*.md") if not _.name.startswith("_") and _.name != "README.md"
    )
    console.print(
        f"[green]✓[/] docs/index.json + README.md 생성 · 문서 {total_docs}개"
    )


if __name__ == "__main__":
    main()
