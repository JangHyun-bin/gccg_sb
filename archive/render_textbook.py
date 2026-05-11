"""
독학사 3과정 교재 8종 (work/normalized/*.ocr.json, curriculum grid) → docs/독학사/3단계/{과목}/출제기준.md

각 페이지는 cell-mapped 커리큘럼 grid를 이미 갖고 있어서, render_hwp와 유사한 방식으로
대영역 → 중영역 → 소영역 트리를 조립한다. 차이점: OCR grid는 rowspan 확장 자리가 빈 칸이라
빈 셀일 때는 직전 값(current_*)을 그대로 유지해야 한다.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml
from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
NORM = ROOT / "work" / "normalized"
DOCS = ROOT / "docs"
console = Console()

LEVEL = "3단계"
TRACK = "전공심화(3과정)"
MAJOR = "컴퓨터공학"


# ---------------- Curriculum tree ----------------


@dataclass
class SoNode:
    text: str


@dataclass
class JungNode:
    text: str
    sos: list[SoNode] = field(default_factory=list)


@dataclass
class DaeNode:
    text: str
    jungs: list[JungNode] = field(default_factory=list)


def is_header_row(row: list[str]) -> bool:
    """'대 영 역 / 중 영 역 / 소 영 역' (공백 변형 포함) 헤더 감지"""
    if len(row) < 3:
        return False
    def squish(s: str) -> str:
        return "".join(s.split())
    r = [squish(c) for c in row]
    return r[0].startswith("대") and r[1].startswith("중") and r[2].startswith("소") and len(r[0]) <= 5


def merge_pages(pages: list[dict]) -> list[list[str]]:
    """모든 페이지의 curriculum grid를 이어붙인다. 헤더 행과 빈 행은 제외."""
    out: list[list[str]] = []
    for p in pages:
        grid = p.get("curriculum", [])
        for row in grid:
            if is_header_row(row):
                continue
            if all(not c.strip() for c in row):
                continue
            out.append(row)
    return out


def merge_wrapped_dae(rows: list[list[str]]) -> list[list[str]]:
    """대영역이 페이지 경계에 걸려 "10. 소프트웨어 유지보" + "수"로 분할된 경우, 직전 대영역에 이어 붙인다.
    단, 이어붙이기는 숫자 패턴이 없는 짧은 텍스트("수", "계")만 적용.
    """
    if not rows:
        return rows
    out: list[list[str]] = []
    last_dae_idx: int | None = None  # out 인덱스 중 가장 최근 '대영역 있는 행'의 위치

    for row in rows:
        dae, jung, so = row[0].strip(), row[1].strip(), row[2].strip()

        # 대영역 단독 이어쓰기: dae가 있고 번호로 시작하지 않으며 2글자 이하이면 직전 대영역 이어쓰기
        if dae and not re.match(r"^\s*\d+\.", dae) and len(dae) <= 3 and last_dae_idx is not None:
            out[last_dae_idx][0] = (out[last_dae_idx][0] + dae).strip()
            # 이 행의 중영역/소영역은 새 row로 추가하되 대영역은 비워둠
            new_row = ["", jung, so]
            if any(new_row):
                out.append(new_row)
            continue

        out.append(list(row))
        if dae and re.match(r"^\s*\d+\.", dae):
            last_dae_idx = len(out) - 1

    return out


def build_tree(rows: list[list[str]]) -> list[DaeNode]:
    tree: list[DaeNode] = []
    current_dae: DaeNode | None = None
    current_jung: JungNode | None = None

    for row in rows:
        if len(row) < 3:
            row = row + [""] * (3 - len(row))
        dae, jung, so = row[0].strip(), row[1].strip(), row[2].strip()

        if dae:
            # "1. 소프트웨어 공학 소개" 같은 대영역. 직전 current_dae와 같으면 재사용.
            if current_dae is None or current_dae.text != dae:
                current_dae = DaeNode(text=dae)
                tree.append(current_dae)
                current_jung = None  # 새 대영역이면 중영역도 리셋

        if current_dae is None:
            # 트리 시작 전(대영역이 아직 없는 상태)에 중/소만 있는 케이스 → 대영역 "0. 개요"로 임시 수용
            current_dae = DaeNode(text="0. 개요")
            tree.append(current_dae)

        if jung:
            if current_jung is None or current_jung.text != jung:
                current_jung = JungNode(text=jung)
                current_dae.jungs.append(current_jung)

        if so:
            if current_jung is None:
                # 중영역 없이 소영역만: 가명의 중영역에 담음
                current_jung = JungNode(text="(기타)")
                current_dae.jungs.append(current_jung)
            current_jung.sos.append(SoNode(text=so))

    # 빈 임시 노드 정리
    cleaned: list[DaeNode] = []
    for d in tree:
        if d.text == "0. 개요" and not d.jungs:
            continue
        cleaned.append(d)
    return cleaned


# ---------------- Questions parsing ----------------


def _clean(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+\)", ")", s)
    # [정답], [ 정답 ], [정답」 → **[정답]** (이미 볼드 처리된 것은 그대로 유지)
    if "**[정답]**" not in s:
        s = re.sub(r"\[\s*정답\s*[\]」]", "**[정답]**", s)
    return s


def _looks_like_question_page(page: dict) -> bool:
    for b in page.get("outside_blocks", []):
        t = b.get("text", "")
        if "시험" in t and "문제" in t:
            return True
    for row in page.get("curriculum", []):
        for c in row:
            if "시험" in c and "문제" in c:
                return True
    return False


def _collect_question_blocks(pages: list[dict]) -> list[dict]:
    """
    '시험 문제 예시' 가 처음 등장한 페이지 이후로, outside_blocks 만 모은다.
    curriculum grid는 커리큘럼 영역이라 섞지 않는다 (섞이면 문제 번호가 뒤엉킴).
    동일 y 블록들을 x 순으로 join 하여 "문장 단위"로 병합한다 (3-column layout 복원).
    """
    start_page: int | None = None
    for p in pages:
        if _looks_like_question_page(p):
            start_page = p["page"]
            break
    if start_page is None:
        return []

    merged_lines: list[dict] = []
    for p in pages:
        if p["page"] < start_page:
            continue
        blocks = list(p.get("outside_blocks", []))
        blocks.sort(key=lambda b: (round(b["y"]), b["x"]))
        # 같은 y (소수 1단위) 그룹으로 묶기
        from itertools import groupby

        def y_key(b: dict) -> int:
            return round(b["y"] / 3)  # 3pt 단위로 라운딩 → 같은 줄의 블록들이 묶임

        for _, group in groupby(blocks, key=y_key):
            group_list = sorted(group, key=lambda b: b["x"])
            text = " ".join(b["text"].strip() for b in group_list if b["text"].strip())
            if not text:
                continue
            merged_lines.append(
                {
                    "text": text,
                    "x": group_list[0]["x"],
                    "y": group_list[0]["y"],
                    "page": p["page"],
                }
            )
    return merged_lines


_CIRCLE_MAP = {"1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤"}


def _coerce_choices(s: str) -> str:
    """OCR이 '①' 을 'l', 'L', '1 ' 등으로 오인식한 경우 복원.
    - 문장 시작에서 'l ' / 'L ' → '① '
    - 문장 시작에서 '<n> ' 다음 한글/영문 시작 → '①~⑤ '
    - 문장 중간 '② ...' 뒤에 '3 ... 4 ...' 패턴이면 마찬가지로 치환
    """
    # 문장 시작
    s = re.sub(r"^[lL](?=\s+[가-힣A-Za-z])", "①", s)
    m = re.match(r"^(\d)\s+(?=[가-힣A-Za-z])", s)
    if m and m.group(1) in _CIRCLE_MAP:
        s = _CIRCLE_MAP[m.group(1)] + s[len(m.group(0)) - 1 :]

    # 중간에 섞인 "② ..." 앞에 "1 ..." 가 있거나, "③" 뒤에 "4 ..."
    # 간단히: 원문자 주변에 같은 번호의 맨-숫자도 함께 있으면 원문자로 통일
    def repl(match: re.Match) -> str:
        d = match.group(1)
        return _CIRCLE_MAP.get(d, match.group(0))

    if "②" in s or "③" in s or "④" in s:
        s = re.sub(r"(?<![가-힣\d])(\d)\s+(?=[가-힣A-Za-z])", repl, s)
    return s


def render_questions_md(blocks: list[dict]) -> str:
    if not blocks:
        return ""
    lines: list[str] = ["## 시험 문제 예시", ""]
    has_section = False
    seen_q_num: set[int] = set()

    for b in blocks:
        s = _clean(b.get("text", ""))
        if not s:
            continue
        if "시험" in s and "문제" in s and "예시" in s:
            continue

        # 문제 번호 감지: "숫자. 텍스트"
        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        if m and not re.match(r"^[①②③④⑤]", s):
            n = int(m.group(1))
            rest = m.group(2).strip()
            if 1 <= n <= 30 and n not in seen_q_num:
                if has_section:
                    lines.append("")
                lines.append(f"### 문제 {n}")
                lines.append("")
                if rest:
                    lines.append(_coerce_choices(rest))
                seen_q_num.add(n)
                has_section = True
                continue

        if not has_section:
            continue

        s = _coerce_choices(s)

        # 정답 블록
        if s.startswith("**[정답]**") or "**[정답]**" in s:
            if lines and lines[-1] != "":
                lines.append("")
            lines.append(s)
        # 선택지 ①②③④
        elif re.match(r"^[①②③④⑤]", s):
            if lines and lines[-1] != "" and not re.match(r"^[①②③④⑤]", lines[-1]):
                lines.append("")
            lines.append(s)
        else:
            lines.append(s)
    return "\n".join(lines).rstrip() + "\n"


# ---------------- Render ----------------


def render_curriculum_md(tree: list[DaeNode]) -> str:
    lines: list[str] = ["## 출제 범위", ""]
    for dae in tree:
        lines.append(f"### {dae.text}")
        lines.append("")
        for jung in dae.jungs:
            lines.append(f"#### {jung.text}")
            if jung.sos:
                for so in jung.sos:
                    lines.append(f"- {so.text}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_one(ocr_json: Path) -> None:
    pages = json.loads(ocr_json.read_text(encoding="utf-8"))
    subject = unicodedata.normalize("NFC", ocr_json.name).removesuffix(".ocr.json")

    rows = merge_pages(pages)
    rows = merge_wrapped_dae(rows)
    tree = build_tree(rows)

    question_blocks = _collect_question_blocks(pages)
    curriculum_md = render_curriculum_md(tree)
    questions_md = render_questions_md(question_blocks)

    frontmatter = {
        "title": subject,
        "subject": "독학사",
        "level": LEVEL,
        "track": TRACK,
        "major": MAJOR,
        "source": {"file": f"ref/{subject}.pdf"},
        "updated_at": str(date.today()),
        "tags": ["독학사", LEVEL, subject],
    }
    fm = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False).strip()

    out_dir = DOCS / "독학사" / LEVEL / subject
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "출제기준.md"
    parts = [f"---\n{fm}\n---\n", curriculum_md]
    if questions_md:
        parts.append(questions_md)
    out_path.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")

    meta = {
        "subject": subject,
        "level": LEVEL,
        "track": TRACK,
        "source": f"ref/{subject}.pdf",
        "대영역_수": len(tree),
        "중영역_수": sum(len(d.jungs) for d in tree),
        "소영역_수": sum(len(j.sos) for d in tree for j in d.jungs),
    }
    (out_dir / "_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    console.print(
        f"[green]✓[/] {out_path.relative_to(ROOT)}  "
        f"({meta['대영역_수']} 대 / {meta['중영역_수']} 중 / {meta['소영역_수']} 소)"
    )


def main() -> None:
    for jp in sorted(NORM.iterdir()):
        if not jp.name.endswith(".ocr.json"):
            continue
        render_one(jp)


if __name__ == "__main__":
    main()
