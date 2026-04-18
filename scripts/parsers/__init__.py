"""파서 5종 registry. pull_sources.py가 entry.type 으로 dispatch."""
from __future__ import annotations

from typing import TYPE_CHECKING, Callable

from parsers import gfg, html_static, pdf, rfc, tta

if TYPE_CHECKING:
    from pathlib import Path

    from schema import SourceEntry

PARSERS: dict[str, Callable[["SourceEntry", "Path"], str]] = {
    "pdf": pdf.parse,
    "rfc": rfc.parse,
    "html_static": html_static.parse,
    "tta": tta.parse,
    "gfg": gfg.parse,
}
