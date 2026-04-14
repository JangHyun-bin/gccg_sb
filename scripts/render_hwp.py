"""
Render 4과정 HWP JSON → docs/독학사/4단계/{과목}/출제기준.md

각 HWP는 동일한 구조:
  - meta_grid     : 분야/과정/과목명
  - curriculum_grid: 대영역/중영역/소영역 (rowspan 확장 완료)
  - body_paragraphs: 시험 문제 예시 (① ② ③ ④, [정답])
  - body_tables    : 본문 내 보조 테이블
  - images         : bindata/*.wmf 참조 (뷰어에서는 placeholder로 표시)
"""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import date
from pathlib import Path

import yaml
from rich.console import Console


def nfd(s: str) -> str:
    return unicodedata.normalize("NFD", s)

ROOT = Path(__file__).resolve().parent.parent
NORM = ROOT / "work" / "normalized"
DOCS = ROOT / "docs"
REF = ROOT / "ref"
console = Console()


def slug_subject(name: str) -> str:
    # macOS FS uses NFD; normalize to NFC so prefix strip works with NFC literals.
    nfc_name = unicodedata.normalize("NFC", name)
    return nfc_name.removeprefix("4과정_")


def group_curriculum(grid: list[list[str]]) -> list[dict]:
    """
    grid[0]은 헤더. 이후 각 행은 _grid_from_table의 rowspan 확장 결과라서
    대영역/중영역은 같은 값이 반복된다. 같은 대영역 → 같은 중영역으로 그룹화.
    """
    rows = grid[1:] if grid and "대 영" in (grid[0][0] or "") else grid

    result: list[dict] = []
    # (대영역, 중영역) 키로 중영역 엔트리 찾기
    dae_map: dict[str, dict] = {}
    for row in rows:
        if len(row) < 3:
            row = row + [""] * (3 - len(row))
        dae = row[0].strip()
        jung = row[1].strip()
        so = row[2].strip()
        if not dae:
            continue
        if dae not in dae_map:
            entry = {"대영역": dae, "중영역": []}
            dae_map[dae] = entry
            result.append(entry)
        parent = dae_map[dae]
        if jung:
            if parent["중영역"] and parent["중영역"][-1]["제목"] == jung:
                jung_entry = parent["중영역"][-1]
            else:
                jung_entry = {"제목": jung, "소영역": []}
                parent["중영역"].append(jung_entry)
            if so and so != jung:
                jung_entry["소영역"].append(so)
    return result


def fix_so_numbering(items: list[str]) -> list[str]:
    """HWP에서 흔한 오타/이슈 수정:
       1) '1 데이터 독립성'처럼 점이 빠진 번호 → '1. 데이터 독립성'
       2) 첫 항목이 번호가 아예 없고 두 번째부터 '2.'로 시작하면 '1.' 추가
       예: ['트리의 이해', '2. 이진 트리'] → ['1. 트리의 이해', '2. 이진 트리']
    """
    if not items:
        return items

    def add_dot(s: str) -> str:
        # '1 foo' → '1. foo' (단, '1.'이나 '1)' 이미 있으면 유지)
        return re.sub(r"^(\d+)(\s+)", r"\1.\2", s)

    fixed = [add_dot(s) for s in items]

    def starts_with_num(s: str) -> bool:
        return bool(re.match(r"^\s*\d+[.)]", s))

    if not starts_with_num(fixed[0]) and len(fixed) > 1 and starts_with_num(fixed[1]):
        fixed = [f"1. {fixed[0]}"] + fixed[1:]
    return fixed


def render_curriculum(tree: list[dict]) -> str:
    lines: list[str] = ["## 출제 범위", ""]
    for dae in tree:
        lines.append(f"### {dae['대영역']}")
        lines.append("")
        for jung in dae["중영역"]:
            lines.append(f"#### {jung['제목']}")
            if jung["소영역"]:
                items = fix_so_numbering(jung["소영역"])
                for so in items:
                    lines.append(f"- {so}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _clean_sentence(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    # 괄호 내부 공백 정리: "( text )" → "(text)"
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+\)", ")", s)
    # "[ 정답 ]" → "**[정답]**"
    s = re.sub(r"\[\s*정답\s*\]", "**[정답]**", s)
    return s


def _table_to_gfm(grid: list[list[str]]) -> list[str]:
    if not grid:
        return []
    if len(grid) == 1 and len(grid[0]) == 1:
        return [f"> {grid[0][0]}", ""]
    width = max(len(r) for r in grid)
    header = grid[0] + [""] * (width - len(grid[0]))
    out = ["| " + " | ".join(h or " " for h in header) + " |"]
    out.append("| " + " | ".join(["---"] * width) + " |")
    for row in grid[1:]:
        padded = row + [""] * (width - len(row))
        out.append("| " + " | ".join(c or " " for c in padded) + " |")
    out.append("")
    return out


def render_questions(body: list[dict], images: list[str]) -> str:
    """
    body: [{"kind":"p","text":"..."}|{"kind":"table","grid":[[...]]}, ...]
    순서를 보존하면서 "1. 질문" 패턴이 나올 때 ### 문제 N 섹션을 시작.
    선택지/정답 사이에 빈 줄을 넣어 KaTeX/GFM 렌더러에서 깔끔하게 표시되도록 한다.
    """
    if not body:
        return ""
    lines: list[str] = ["## 시험 문제 예시", ""]
    has_section = False

    def is_choice(s: str) -> bool:
        return bool(re.match(r"^[①②③④⑤]", s))

    def is_answer(s: str) -> bool:
        return s.startswith("**[정답]**")

    for item in body:
        if item["kind"] == "p":
            s = _clean_sentence(item["text"])
            if s == "시험 문제 예시":
                continue
            m = re.match(r"^(\d+)\.\s*(.*)$", s)
            if m:
                if has_section:
                    lines.append("")
                lines.append(f"### 문제 {m.group(1)}")
                lines.append("")
                rest = m.group(2).strip()
                if rest:
                    lines.append(rest)
                has_section = True
                continue
            if not has_section:
                continue
            # 질문 본문 → 선택지 사이에 빈 줄, 정답 앞에도 빈 줄
            if is_answer(s):
                if lines and lines[-1] != "":
                    lines.append("")
                lines.append(s)
            elif is_choice(s):
                if lines and lines[-1] != "" and not is_choice(lines[-1]):
                    lines.append("")
                lines.append(s)
            else:
                lines.append(s)
        elif item["kind"] == "table":
            if not has_section:
                continue
            if lines and lines[-1] != "":
                lines.append("")
            lines.extend(_table_to_gfm(item["grid"]))

    if images:
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("### 그림 자료")
        lines.append("")
        for img in images:
            lines.append(f"- `{img}` (원본 HWP에 포함된 그림, 뷰어 단계에서 렌더링 예정)")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_one(hwp_json: Path) -> None:
    data = json.loads(hwp_json.read_text(encoding="utf-8"))
    stem = hwp_json.stem.removesuffix(".hwp")  # '4과정_데이터베이스'
    subject = slug_subject(stem)               # '데이터베이스'

    source_file = f"ref/{stem}.hwp"
    tree = group_curriculum(data.get("curriculum_grid", []))

    frontmatter = {
        "title": f"{subject} 출제기준",
        "subject": "독학사",
        "level": "4단계",
        "track": "학위취득종합(4과정)",
        "major": "컴퓨터공학",
        "source": {"file": source_file},
        "updated_at": str(date.today()),
        "tags": ["독학사", "4단계", subject],
    }
    fm = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False).strip()

    curriculum_md = render_curriculum(tree)
    questions_md = render_questions(data.get("body", []), data.get("images", []))

    out_dir = DOCS / "독학사" / "4단계" / subject
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "출제기준.md"
    out_path.write_text(
        f"---\n{fm}\n---\n\n{curriculum_md}\n{questions_md}".rstrip() + "\n",
        encoding="utf-8",
    )

    meta = {
        "subject": subject,
        "level": "4단계",
        "track": "학위취득종합(4과정)",
        "source": source_file,
        "대영역_수": len(tree),
        "중영역_수": sum(len(d["중영역"]) for d in tree),
        "소영역_수": sum(len(j["소영역"]) for d in tree for j in d["중영역"]),
        "예제_문제_수": sum(
            1
            for it in data.get("body", [])
            if it.get("kind") == "p" and re.match(r"^\d+\.\s", it.get("text", ""))
        ),
    }
    (out_dir / "_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    console.print(f"[green]✓[/] {out_path.relative_to(ROOT)}  ({meta['대영역_수']} 대 / {meta['중영역_수']} 중 / {meta['소영역_수']} 소 / {meta['예제_문제_수']} 문제)")


def main() -> None:
    # macOS uses NFD for on-disk filenames; glob matching on NFC literals fails.
    prefix = nfd("4과정_")
    candidates = sorted(
        p for p in NORM.iterdir() if p.name.startswith(prefix) and p.name.endswith(".hwp.json")
    )
    if not candidates:
        console.print(f"[red]no HWP JSON found under {NORM}[/]")
        return
    for jp in candidates:
        render_one(jp)


if __name__ == "__main__":
    main()
