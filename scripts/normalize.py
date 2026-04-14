"""
Normalize work/raw/ → work/normalized/.

- 정처산기 pdftotext: strip page headers, collapse whitespace → .txt
- 교재 OCR JSON: extract.py가 이미 cell-grid 매핑을 해 둠. 여기서는 텍스트 공백 정리 + OCR 오타 보정만 적용.
- HWP JSON: 공백/제어문자 정리만.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "work" / "raw"
OUT = ROOT / "work" / "normalized"
console = Console()

# OCR 결과에서 반복되는 오타 — 각 교재에 공통으로 등장하므로 여기서 한 번에 수정.
OCR_FIXES: dict[str, str] = {
    "녹력추정": "노력추정",
    "녹력 추정": "노력 추정",
    "목델": "모델",
    "상용자": "사용자",
    "암키텍처": "아키텍처",
    "윰김보수": "유지보수",
    "유지보 수": "유지보수",
    "UNL": "UML",
    "ULN": "UML",
    "트랜 잭션": "트랜잭션",
    "소프트웨어 공학 소 개": "소프트웨어 공학 소개",
    "소프트웨어 개발 프 로세스": "소프트웨어 개발 프로세스",
    "소프트웨어 프 로젝트": "소프트웨어 프로젝트",
}


def apply_ocr_fixes(s: str) -> str:
    for bad, good in OCR_FIXES.items():
        s = s.replace(bad, good)
    return s


def _clean_cell(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u200b", "")
    s = re.sub(r"\s+", " ", s).strip()
    s = apply_ocr_fixes(s)
    return s


def normalize_ocr(json_path: Path) -> list[dict]:
    pages = json.loads(json_path.read_text(encoding="utf-8"))
    out: list[dict] = []
    for p in pages:
        grid = [[_clean_cell(c) for c in row] for row in p.get("curriculum_text", [])]
        outside = [
            {**b, "text": _clean_cell(b.get("text", ""))}
            for b in p.get("outside_blocks", [])
            if _clean_cell(b.get("text", ""))
        ]
        out.append(
            {
                "page": p["page"],
                "w": p["w"],
                "h": p["h"],
                "curriculum": grid,
                "outside_blocks": outside,
            }
        )
    return out


def normalize_jeongcheosangi(txt_path: Path) -> str:
    raw = txt_path.read_text(encoding="utf-8")
    # trailing spaces 제거, 빈 줄 3연속 이상은 2줄로 압축
    lines = [ln.rstrip() for ln in raw.splitlines()]
    out: list[str] = []
    blank = 0
    for ln in lines:
        if not ln.strip():
            blank += 1
            if blank >= 3:
                continue
        else:
            blank = 0
        out.append(ln)
    return "\n".join(out) + "\n"


def _clean_text(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u200b", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def normalize_hwp_json(jp: Path) -> dict:
    data = json.loads(jp.read_text(encoding="utf-8"))
    body_out: list[dict] = []
    for item in data.get("body", []):
        if item.get("kind") == "p":
            t = _clean_text(item.get("text", ""))
            if t:
                body_out.append({"kind": "p", "text": t})
        elif item.get("kind") == "table":
            grid = item.get("grid", [])
            cleaned_grid = [[_clean_text(c) for c in row] for row in grid]
            body_out.append({"kind": "table", "grid": cleaned_grid})
    data["body"] = body_out
    return data


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # 정처산기 txt
    for txt in RAW.glob("*.txt"):
        if "ocr" in txt.stem:
            continue
        console.print(f"[cyan]정처산기[/] {txt.name}")
        clean = normalize_jeongcheosangi(txt)
        (OUT / txt.name).write_text(clean, encoding="utf-8")

    # 교재 OCR json
    for jp in sorted(RAW.iterdir()):
        if not jp.name.endswith(".ocr.json"):
            continue
        console.print(f"[yellow]교재[/] {jp.name}")
        pages = normalize_ocr(jp)
        stem = jp.name.removesuffix(".ocr.json")
        (OUT / f"{stem}.ocr.json").write_text(
            json.dumps(pages, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    # HWP structured json
    for jp in sorted(RAW.glob("*.hwp.json")):
        console.print(f"[magenta]HWP[/] {jp.name}")
        clean = normalize_hwp_json(jp)
        (OUT / jp.name).write_text(
            json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    console.print(f"[green]done[/] → {OUT}")


if __name__ == "__main__":
    main()
