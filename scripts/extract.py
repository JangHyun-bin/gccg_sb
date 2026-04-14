"""
Extract raw text from ref/ into work/raw/.

Three handlers:
  - 정처산기 PDF (텍스트 레이어 존재): pdftotext -layout
  - 독학사 교재 PDF (Microsoft Print to PDF → 텍스트가 이미지로 렌더링): PyMuPDF로 300 DPI 래스터화 + macOS Vision OCR (bbox 포함)
  - 4과정 HWP: hwp5html → BeautifulSoup으로 테이블 구조 직접 파싱 (rowspan 추적)
"""

from __future__ import annotations

import json
import subprocess
import tempfile
import warnings
from pathlib import Path

import fitz  # pymupdf
import pdfplumber
from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning
from ocrmac import ocrmac
from rich.console import Console

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "ref"
OUT = ROOT / "work" / "raw"
console = Console()

# 정처산기 파일은 파일명 prefix로 식별
JEONGCHEOSANGI_STEMS = {"1-20260414202530682"}


def pdf_meta(pdf: Path) -> dict:
    proc = subprocess.run(
        ["pdfinfo", "-enc", "UTF-8", str(pdf)], capture_output=True, text=True
    )
    meta: dict = {}
    for line in proc.stdout.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    return meta


def extract_jeongcheosangi(pdf: Path, out_dir: Path) -> None:
    out_txt = out_dir / f"{pdf.stem}.txt"
    subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), str(out_txt)],
        check=True,
    )


def _ocr_page_to_blocks(fitz_page, tmp_png: Path, page_w: float, page_h: float) -> list[dict]:
    pix = fitz_page.get_pixmap(dpi=300)
    pix.save(str(tmp_png))
    ocr_result = ocrmac.OCR(
        str(tmp_png), language_preference=["ko-KR", "en-US"]
    ).recognize()
    blocks: list[dict] = []
    for text, conf, bbox in ocr_result:
        nx, ny, nw, nh = bbox
        x_pt = nx * page_w
        w_pt = nw * page_w
        y_top = (1 - (ny + nh)) * page_h
        h_pt = nh * page_h
        blocks.append(
            {
                "text": text.strip(),
                "conf": round(float(conf), 3),
                "x": round(x_pt, 2),
                "y": round(y_top, 2),
                "w": round(w_pt, 2),
                "h": round(h_pt, 2),
            }
        )
    return blocks


def _split_block_across_columns(block: dict, col_x_bounds: list[float]) -> list[dict]:
    """
    block.x 범위가 여러 컬럼 경계를 가로지르면 공백-토큰 기반으로 분할한다.
    col_x_bounds: [col0_x0, col0_x1, col1_x0, col1_x1, ...]  ← 각 컬럼의 x 경계
    """
    bx0 = block["x"]
    bx1 = block["x"] + block["w"]
    text = block["text"]

    # 이 블록이 가로지르는 컬럼 목록
    col_ranges: list[tuple[float, float, int]] = []  # (x0, x1, col_index)
    for i in range(0, len(col_x_bounds), 2):
        x0, x1 = col_x_bounds[i], col_x_bounds[i + 1]
        if bx1 > x0 and bx0 < x1:
            col_ranges.append((max(bx0, x0), min(bx1, x1), i // 2))

    if len(col_ranges) <= 1:
        return [block]

    # 토큰별 x 추정(균등 분포 가정)
    tokens = text.split()
    if not tokens:
        return [block]
    token_width = block["w"] / max(len(tokens), 1)
    buckets: dict[int, list[str]] = {}
    for idx, tok in enumerate(tokens):
        tok_cx = bx0 + (idx + 0.5) * token_width
        # 어느 col에 속하는지
        chosen = col_ranges[0][2]
        for (x0, x1, c_idx) in col_ranges:
            if x0 <= tok_cx <= x1:
                chosen = c_idx
                break
        buckets.setdefault(chosen, []).append(tok)

    out: list[dict] = []
    for c_idx, toks in sorted(buckets.items()):
        out.append(
            {
                "text": " ".join(toks),
                "conf": block["conf"],
                "x": col_x_bounds[c_idx * 2],
                "y": block["y"],
                "w": col_x_bounds[c_idx * 2 + 1] - col_x_bounds[c_idx * 2],
                "h": block["h"],
                "split": True,
            }
        )
    return out


def _map_blocks_to_grid(
    blocks: list[dict], curriculum_cells: list[list[list[float] | None]]
) -> tuple[list[list[str]], list[dict]]:
    """
    blocks: 전체 OCR 블록
    curriculum_cells: pdfplumber find_tables 결과. 2D (rows × cols), 각 셀은 [x0,y0,x1,y1] 또는 None(rowspan 확장)
    반환:
      grid: 각 (row, col) 셀에 매핑된 텍스트. 여러 줄이면 공백 조인.
      outside: 테이블 어느 셀에도 매핑 못 한 블록 (표 밖 — 메타 헤더 / 시험 문제 등)
    """
    if not curriculum_cells:
        return [], blocks

    # 첫 번째 row에서 컬럼 x 경계를 추출
    col_bounds_x: list[float] = []
    first_row = curriculum_cells[0]
    for cell in first_row:
        if cell is None:
            continue
        col_bounds_x.extend([cell[0], cell[2]])
    # 중복 제거하면서 순서 유지
    seen = set()
    cols_xy: list[float] = []
    for x in col_bounds_x:
        if x not in seen:
            seen.add(x)
            cols_xy.append(x)
    cols_xy.sort()
    # [x0, x1, x2, x3] → col 0=[x0,x1], col 1=[x1,x2], col 2=[x2,x3]
    col_x_pairs: list[float] = []
    for i in range(len(cols_xy) - 1):
        col_x_pairs.extend([cols_xy[i], cols_xy[i + 1]])

    # 테이블 전체 y 범위
    all_ys: list[float] = []
    for row in curriculum_cells:
        for cell in row:
            if cell is not None:
                all_ys.extend([cell[1], cell[3]])
    if not all_ys:
        return [], blocks
    table_y_top = min(all_ys)
    table_y_bottom = max(all_ys)

    # 블록을 컬럼 경계 가로지름에 따라 분할
    expanded: list[dict] = []
    for b in blocks:
        expanded.extend(_split_block_across_columns(b, col_x_pairs))

    grid: list[list[list[str]]] = [[[] for _ in row] for row in curriculum_cells]
    outside: list[dict] = []

    for b in expanded:
        cx = b["x"] + b["w"] / 2
        cy = b["y"] + b["h"] / 2
        # 테이블 영역 바깥이면 outside
        if cy < table_y_top or cy > table_y_bottom:
            outside.append(b)
            continue
        # row 찾기
        placed = False
        for r_idx, row in enumerate(curriculum_cells):
            for c_idx, cell in enumerate(row):
                if cell is None:
                    continue
                x0, y0, x1, y1 = cell
                if x0 <= cx <= x1 and y0 <= cy <= y1:
                    grid[r_idx][c_idx].append(b["text"])
                    placed = True
                    break
            if placed:
                break
        if not placed:
            outside.append(b)

    text_grid: list[list[str]] = [
        [" ".join(col).strip() for col in row] for row in grid
    ]
    return text_grid, outside


def extract_textbook_ocr(pdf: Path, out_dir: Path) -> None:
    """OCR + pdfplumber 테이블 셀 매핑으로 커리큘럼 grid를 복원한다."""
    doc = fitz.open(str(pdf))
    pl_doc = pdfplumber.open(str(pdf))
    pages_out: list[dict] = []
    with tempfile.TemporaryDirectory() as td:
        tmp_dir = Path(td)
        for i, fitz_page in enumerate(doc, start=1):
            pl_page = pl_doc.pages[i - 1]
            page_w = float(pl_page.width)
            page_h = float(pl_page.height)

            blocks = _ocr_page_to_blocks(
                fitz_page, tmp_dir / f"page_{i}.png", page_w, page_h
            )

            # 모든 테이블에 대해 매핑 후, row 0 텍스트가 "대 영 역 / 중 영 역 / 소 영 역" 헤더인
            # 테이블만 curriculum으로 채택. 헤더가 없는 테이블(예: 메타데이터 분야/과정/과목명 또는
            # 시험 문제 박스)은 그 내용을 outside_blocks로 반환해 본문 파싱에서 활용.
            tables = pl_page.find_tables()
            grid_cells: list[list[list[float] | None]] = []
            grid_text: list[list[str]] = []
            outside_pool: list[dict] = list(blocks)

            for t in tables:
                cell_rows: list[list[list[float] | None]] = []
                for row in t.rows:
                    cell_rows.append(
                        [
                            [round(c, 2) for c in cell] if cell is not None else None
                            for cell in row.cells
                        ]
                    )
                tg, _ = _map_blocks_to_grid(outside_pool, cell_rows)
                if not tg:
                    continue
                # 첫 행의 각 셀에 '대', '중', '소'가 하나씩 있는지로 판정.
                # OCR이 '대 영 역', '대영역', '중영역', '소영 역' 등 공백을 다양하게 내보내므로
                # 공백을 무시하고 '대' '중' '소' 문자만 확인.
                def _squish(s: str) -> str:
                    return "".join(s.split())
                row0 = [_squish(c) for c in tg[0]] if tg else []
                is_curriculum = (
                    len(row0) >= 3
                    and row0[0].startswith("대")
                    and row0[1].startswith("중")
                    and row0[2].startswith("소")
                )
                if is_curriculum and not grid_text:
                    grid_cells = cell_rows
                    grid_text = tg
                    # 이 테이블 안에 매핑된 블록은 outside_pool에서 제거
                    _, outside_pool = _map_blocks_to_grid(outside_pool, cell_rows)
                # 비-커리큘럼 테이블은 테이블 자체로는 안 쓰지만, 블록은 여전히 outside_pool에 남아 있음

            outside = outside_pool

            pages_out.append(
                {
                    "page": i,
                    "w": page_w,
                    "h": page_h,
                    "blocks": blocks,
                    "curriculum_cells": grid_cells,
                    "curriculum_text": grid_text,
                    "outside_blocks": outside,
                }
            )

    pl_doc.close()
    out_json = out_dir / f"{pdf.stem}.ocr.json"
    out_json.write_text(
        json.dumps(pages_out, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def _grid_from_table(table) -> list[list[str]]:
    """Expand rowspan/colspan into a flat grid where every cell in a merged region
    carries the same text. Makes curriculum tables trivially groupable downstream."""
    rows = table.find_all("tr")
    grid: list[list[str | None]] = []
    for r_idx, tr in enumerate(rows):
        while len(grid) <= r_idx:
            grid.append([])
        col = 0
        for cell in tr.find_all(["td", "th"]):
            while col < len(grid[r_idx]) and grid[r_idx][col] is not None:
                col += 1
            rowspan = int(cell.get("rowspan", "1") or "1")
            colspan = int(cell.get("colspan", "1") or "1")
            text = cell.get_text(" ", strip=True)
            for dr in range(rowspan):
                rr = r_idx + dr
                while len(grid) <= rr:
                    grid.append([])
                while len(grid[rr]) < col + colspan:
                    grid[rr].append(None)
                for dc in range(colspan):
                    if grid[rr][col + dc] is None:
                        grid[rr][col + dc] = text
            col += colspan
    width = max((len(r) for r in grid), default=0)
    return [[(c if c is not None else "") for c in (row + [None] * (width - len(row)))] for row in grid]


def _collect_paragraphs_after(table) -> list[str]:
    """Grab paragraph text that appears after this table until the next table."""
    out: list[str] = []
    for sib in table.next_siblings:
        name = getattr(sib, "name", None)
        if name == "table":
            break
        if name in (None, "br"):
            continue
        txt = sib.get_text(" ", strip=True) if hasattr(sib, "get_text") else str(sib).strip()
        if txt:
            out.append(txt)
    return out


def extract_hwp(hwp: Path, out_dir: Path) -> None:
    tmp_dir = out_dir / f"_{hwp.stem}_hwp5html"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["hwp5html", "--output", str(tmp_dir), str(hwp)],
        check=True,
    )
    index_html = tmp_dir / "index.xhtml"
    if not index_html.exists():
        cands = list(tmp_dir.glob("*.xhtml")) + list(tmp_dir.glob("*.html"))
        if not cands:
            raise FileNotFoundError(f"hwp5html produced no html in {tmp_dir}")
        index_html = cands[0]
    soup = BeautifulSoup(index_html.read_text(encoding="utf-8"), "lxml")

    tables = soup.find_all("table")
    meta_grid = _grid_from_table(tables[0]) if tables else []
    curriculum_grid = _grid_from_table(tables[1]) if len(tables) > 1 else []

    # body = 순서가 보존된 p/table 시퀀스. 본문 테이블이 어느 문단 사이에 들어가는지 유지해야
    # 시험 문제 5 (교착상태 표), 7 (사원 테이블) 같이 질문 중간에 표가 끼는 케이스가 정확히 복원된다.
    body: list[dict] = []
    if len(tables) > 1:
        curriculum_table = tables[1]
        for node in curriculum_table.find_all_next(["p", "table"]):
            if any(a.name == "table" for a in node.parents):
                continue
            if node.name == "p":
                txt = node.get_text(" ", strip=True)
                if txt:
                    body.append({"kind": "p", "text": txt})
            else:  # table
                body.append({"kind": "table", "grid": _grid_from_table(node)})

    # 이미지 이름 수집 (그림 placeholder용)
    images = [img.get("src", "") for img in soup.find_all("img")]

    out_json = out_dir / f"{hwp.stem}.hwp.json"
    out_json.write_text(
        json.dumps(
            {
                "meta_grid": meta_grid,
                "curriculum_grid": curriculum_grid,
                "body": body,
                "images": images,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    meta_all: dict[str, dict] = {}

    for pdf in sorted(REF.glob("*.pdf")):
        meta_all[pdf.name] = {"type": "pdf", **pdf_meta(pdf)}
        if pdf.stem in JEONGCHEOSANGI_STEMS:
            console.print(f"[bold cyan]정처산기[/] {pdf.name}")
            extract_jeongcheosangi(pdf, OUT)
        else:
            console.print(f"[bold yellow]교재 OCR[/] {pdf.name}")
            extract_textbook_ocr(pdf, OUT)

    for hwp in sorted(REF.glob("*.hwp")):
        console.print(f"[bold magenta]HWP[/] {hwp.name}")
        extract_hwp(hwp, OUT)
        meta_all[hwp.name] = {"type": "hwp"}

    (OUT / "_meta.json").write_text(
        json.dumps(meta_all, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    console.print(f"[green]done[/] → {OUT}")


if __name__ == "__main__":
    main()
