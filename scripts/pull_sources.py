"""주제 catalog_key + 카탈로그 → 모든 소스 파서 dispatch + raw 덤프.

CLI:
    uv run python scripts/pull_sources.py s1/1_2_4_TCP_UDP
    uv run python scripts/pull_sources.py 1_1_1_운영체제_개념  # POC 호환
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import typer
from rich.console import Console

from parsers import PARSERS
from schema import SourceEntry, load_catalog, load_library, resolve_catalog

ROOT = Path(__file__).resolve().parent.parent
console = Console()
DEFAULT_CATALOG = ROOT / "work" / "sources_catalog.yaml"
DEFAULT_LIBRARY = ROOT / "work" / "sources_library.yaml"
DEFAULT_OUT = ROOT / "work" / "raw_sources"


def _header(entry: SourceEntry) -> str:
    target = entry.ref or entry.url or entry.term or "?"
    fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"# {entry.id} | {entry.type} | {target} | {fetched}\n"


def pull(
    topic_key: str,
    catalog_path: Path,
    out_dir: Path,
    root: Path,
    library_path: Path | None = None,
) -> None:
    """catalog_key(s<X>/<slug>) 해당 소스들을 fetch해 out_dir/<key_safe>/<id>.txt 로 저장.

    Spec B 신형(use + library) / POC 평면(sources) 모두 지원.
    use 형식일 때 library_path 필수.
    """
    catalog = load_catalog(catalog_path)
    if topic_key not in catalog.topics:
        raise KeyError(f"topic 미존재: {topic_key}. 카탈로그 보유: {list(catalog.topics)}")

    topic = catalog.topics[topic_key]
    if topic.use:
        if library_path is None:
            raise ValueError(
                f"topic {topic_key!r}: use 형식 → library_path 필요"
            )
        library = load_library(library_path)
        sources = resolve_catalog(topic, library)
    else:
        sources = list(topic.sources)

    dir_name = topic_key.replace("/", "_")
    topic_dir = out_dir / dir_name
    topic_dir.mkdir(parents=True, exist_ok=True)

    for entry in sources:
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
    topic: str = typer.Argument(..., help="catalog_key (예: s1/1_2_4_TCP_UDP)"),
    catalog: Path = typer.Option(DEFAULT_CATALOG, help="카탈로그 yaml 경로"),
    library: Path = typer.Option(DEFAULT_LIBRARY, help="library yaml 경로"),
    out: Path = typer.Option(DEFAULT_OUT, help="출력 디렉토리"),
) -> None:
    pull(topic, catalog, out, root=ROOT, library_path=library)


if __name__ == "__main__":
    app()
