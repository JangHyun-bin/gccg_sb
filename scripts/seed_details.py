"""
정처산기 필기 3개 outline을 읽고, 각 세세항목에 대한 상세 교재 작성 task를 work/details/tasks.json으로 생성.

outline 구조:
    ### {대영역번호}. {대영역 제목}
    #### {중영역번호}. {중영역 제목}
    - {세세번호}. {세세항목 제목}
    - {세세번호}. {세세항목 제목}
    ...

출력 task 스키마:
    {
      "id": "1_1_1",
      "과목번호": 1, "과목": "정보시스템 기반 기술",
      "대영역번호": 1, "대영역": "응용 SW 기초 기술 활용",
      "중영역번호": 1, "중영역": "운영체제 기초 활용",
      "세세번호": 1, "title": "운영체제 개념",
      "slug": "1_1_1_운영체제_개념",
      "prev_id": null | "1_1_2",
      "next_id": "1_1_2",
      "siblings": ["1_1_1","1_1_2","1_1_3","1_1_4"],
      "output_path": "docs/정처산기/필기/01_정보시스템기반기술/1_1_1_운영체제_개념.md",
      "exists": false
    }
"""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "scripts" / "static_jeongcheosangi" / "필기"
WORK = ROOT / "work" / "details"
DOCS = ROOT / "docs" / "정처산기" / "필기"
console = Console()


SUBJECT_MAP = {
    "01_정보시스템기반기술": (1, "정보시스템 기반 기술"),
    "02_프로그래밍언어활용": (2, "프로그래밍언어 활용"),
    "03_데이터베이스활용": (3, "데이터베이스 활용"),
}


def _slugify(text: str) -> str:
    """제목 → 파일명 슬러그. 괄호·구분자를 공백으로 치환한 뒤 `_` 로 압축."""
    s = unicodedata.normalize("NFC", text.strip())
    # 괄호·구분자를 공백으로 (제거가 아님 — 인접 토큰이 붙어버리지 않도록)
    s = re.sub(r"[()\[\]{}\"'.!?,/:;·]", " ", s)
    # 하이픈은 유지
    # 중복 공백 압축 후 '_'
    s = re.sub(r"\s+", "_", s).strip("_")
    return s


def parse_outline(md_text: str) -> list[dict]:
    """outline .md 에서 세세항목 리스트 추출."""
    items: list[dict] = []
    current_dae: tuple[int, str] | None = None
    current_jung: tuple[int, str] | None = None

    for line in md_text.splitlines():
        stripped = line.rstrip()
        m_dae = re.match(r"^###\s+(\d+)\.\s+(.+)$", stripped)
        if m_dae:
            current_dae = (int(m_dae.group(1)), m_dae.group(2).strip())
            current_jung = None
            continue
        m_jung = re.match(r"^####\s+(\d+)\.\s+(.+)$", stripped)
        if m_jung:
            current_jung = (int(m_jung.group(1)), m_jung.group(2).strip())
            continue
        m_se = re.match(r"^\-\s+(\d+)\.\s+(.+)$", stripped)
        if m_se and current_dae and current_jung:
            se_no = int(m_se.group(1))
            title = m_se.group(2).strip()
            items.append(
                {
                    "대영역번호": current_dae[0],
                    "대영역": current_dae[1],
                    "중영역번호": current_jung[0],
                    "중영역": current_jung[1],
                    "세세번호": se_no,
                    "title": title,
                }
            )
    return items


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    all_tasks: list[dict] = []

    for dir_name_nfc, (subj_no, subj_name) in SUBJECT_MAP.items():
        # macOS 파일시스템은 때때로 NFD를 쓰고 때때로 NFC. 양쪽 정규화 후 비교.
        dir_path = None
        for p in STATIC.iterdir():
            if unicodedata.normalize("NFC", p.name) == unicodedata.normalize(
                "NFC", dir_name_nfc
            ):
                dir_path = p
                break
        if dir_path is None:
            console.print(f"[red]missing static dir: {dir_name_nfc}[/]")
            continue

        outline_path = dir_path / "_outline.md"
        if not outline_path.exists():
            console.print(f"[red]no _outline.md in {dir_path}[/]")
            continue

        items = parse_outline(outline_path.read_text(encoding="utf-8"))
        console.print(f"[cyan]{subj_name}[/] · {len(items)} 세세항목")

        subject_tasks: list[dict] = []
        for it in items:
            slug = f"{it['대영역번호']}_{it['중영역번호']}_{it['세세번호']}_{_slugify(it['title'])}"
            output_rel = f"docs/정처산기/필기/{dir_name_nfc}/{slug}.md"
            output_path_nfc = ROOT / output_rel
            # macOS FS는 NFD지만 Path.exists()는 양쪽 정규화 다 잡는다
            exists = output_path_nfc.exists()

            task = {
                "id": f"{subj_no}_{it['대영역번호']}_{it['중영역번호']}_{it['세세번호']}",
                "과목번호": subj_no,
                "과목": subj_name,
                "대영역번호": it["대영역번호"],
                "대영역": it["대영역"],
                "중영역번호": it["중영역번호"],
                "중영역": it["중영역"],
                "세세번호": it["세세번호"],
                "title": it["title"],
                "slug": slug,
                "output_path": output_rel,
                "exists": exists,
            }
            subject_tasks.append(task)

        # prev/next 링크: 같은 과목 안에서 순차
        for i, t in enumerate(subject_tasks):
            t["prev_id"] = subject_tasks[i - 1]["id"] if i > 0 else None
            t["next_id"] = (
                subject_tasks[i + 1]["id"] if i < len(subject_tasks) - 1 else None
            )
            t["prev_slug"] = subject_tasks[i - 1]["slug"] if i > 0 else None
            t["next_slug"] = (
                subject_tasks[i + 1]["slug"] if i < len(subject_tasks) - 1 else None
            )

        all_tasks.extend(subject_tasks)

    out = WORK / "tasks.json"
    out.write_text(json.dumps(all_tasks, ensure_ascii=False, indent=2), encoding="utf-8")

    pending = sum(1 for t in all_tasks if not t["exists"])
    console.print(
        f"[green]✓[/] {out.relative_to(ROOT)} — 총 {len(all_tasks)}개, pending {pending}"
    )


if __name__ == "__main__":
    main()
