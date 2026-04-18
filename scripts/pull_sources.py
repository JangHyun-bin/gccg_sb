"""주제 slug + 카탈로그 → 모든 소스 파서 dispatch + raw 덤프.

CLI:
    uv run python scripts/pull_sources.py 1_1_1_운영체제_개념
    uv run python scripts/pull_sources.py 1_1_1_운영체제_개념 --catalog work/sources_catalog.yaml
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import typer
from rich.console import Console

from parsers import PARSERS
from schema import SourceEntry, load_catalog

ROOT = Path(__file__).resolve().parent.parent
console = Console()
DEFAULT_CATALOG = ROOT / "work" / "sources_catalog.yaml"
DEFAULT_OUT = ROOT / "work" / "raw_sources"


def _header(entry: SourceEntry) -> str:
    target = entry.ref or entry.url or entry.term or "?"
    fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"# {entry.id} | {entry.type} | {target} | {fetched}\n"


def pull(topic_slug: str, catalog_path: Path, out_dir: Path, root: Path) -> None:
    """주제 slug에 해당하는 소스들을 모두 fetch해 out_dir/<topic_slug>/<id>.txt 로 저장."""
    catalog = load_catalog(catalog_path)
    if topic_slug not in catalog.topics:
        raise KeyError(f"topic 미존재: {topic_slug}. 카탈로그 보유: {list(catalog.topics)}")

    topic = catalog.topics[topic_slug]
    topic_dir = out_dir / topic_slug
    topic_dir.mkdir(parents=True, exist_ok=True)

    for entry in topic.sources:
        target_file = topic_dir / f"{entry.id}.txt"
        parser = PARSERS.get(entry.type)
        if parser is None:
            target_file.write_text(
                _header(entry) + f"<ERROR: 파서 미등록 type={entry.type}>\n",
                encoding="utf-8",
            )
            console.print(f"[red]✗[/] {entry.id}: 파서 미등록")
            continue
        try:
            text = parser(entry, root)
            target_file.write_text(_header(entry) + text, encoding="utf-8")
            console.print(
                f"[green]✓[/] {entry.id} → {target_file.relative_to(root)} ({len(text)}자)"
            )
        except (KeyboardInterrupt, SystemExit):
            raise
        except Exception as e:
            target_file.write_text(
                _header(entry) + f"<ERROR: {type(e).__name__}: {e}>\n",
                encoding="utf-8",
            )
            console.print(f"[red]✗[/] {entry.id}: {type(e).__name__}: {e}")


app = typer.Typer(add_completion=False)


@app.command()
def main(
    topic: str = typer.Argument(..., help="topic slug (예: 1_1_1_운영체제_개념)"),
    catalog: Path = typer.Option(DEFAULT_CATALOG, help="카탈로그 yaml 경로"),
    out: Path = typer.Option(DEFAULT_OUT, help="출력 디렉토리"),
) -> None:
    pull(topic, catalog, out, root=ROOT)


if __name__ == "__main__":
    app()
