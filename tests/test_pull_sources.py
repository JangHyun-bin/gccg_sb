"""scripts/pull_sources.py — catalog dispatch + raw 덤프."""
from pathlib import Path
from unittest.mock import patch

import pytest

import pull_sources
from schema import SourceEntry


def _make_catalog(tmp_root: Path, sources: list[SourceEntry]) -> Path:
    """카탈로그 yaml을 임시 위치에 작성."""
    cat_path = tmp_root / "cat.yaml"
    body = "test_topic:\n  meta:\n    depth_tier: L3\n    primary_focus: x\n  sources:\n"
    for s in sources:
        body += f"    - id: {s.id}\n      type: {s.type}\n"
        if s.url:
            body += f"      url: {s.url}\n"
    cat_path.write_text(body, encoding="utf-8")
    return cat_path


def test_pull_writes_one_file_per_source(tmp_path: Path):
    cat_path = _make_catalog(
        tmp_path,
        [
            SourceEntry(id="src_a", type="rfc", url="https://x/a"),
            SourceEntry(id="src_b", type="html_static", url="https://x/b"),
        ],
    )
    out_dir = tmp_path / "raw"

    fake_parsers = {
        "rfc": lambda entry, root: f"FAKE_RFC_TEXT for {entry.id}",
        "html_static": lambda entry, root: f"FAKE_HTML_TEXT for {entry.id}",
    }
    with patch.object(pull_sources, "PARSERS", fake_parsers):
        pull_sources.pull("test_topic", cat_path, out_dir, root=tmp_path)

    topic_dir = out_dir / "test_topic"
    assert (topic_dir / "src_a.txt").exists()
    assert (topic_dir / "src_b.txt").exists()
    a_text = (topic_dir / "src_a.txt").read_text(encoding="utf-8")
    assert "FAKE_RFC_TEXT for src_a" in a_text
    # 첫 줄에 메타 헤더
    assert a_text.startswith("# src_a |")


def test_pull_records_error_for_failing_parser(tmp_path: Path):
    cat_path = _make_catalog(
        tmp_path,
        [
            SourceEntry(id="ok_src", type="rfc", url="https://x/a"),
            SourceEntry(id="bad_src", type="html_static", url="https://x/b"),
        ],
    )
    out_dir = tmp_path / "raw"

    def boom(entry, root):
        raise RuntimeError("network down")

    fake_parsers = {
        "rfc": lambda entry, root: "OK",
        "html_static": boom,
    }
    with patch.object(pull_sources, "PARSERS", fake_parsers):
        pull_sources.pull("test_topic", cat_path, out_dir, root=tmp_path)

    bad_text = (out_dir / "test_topic" / "bad_src.txt").read_text(encoding="utf-8")
    assert "<ERROR:" in bad_text
    assert "network down" in bad_text
    # ok 소스는 정상 작성되었는지
    ok_text = (out_dir / "test_topic" / "ok_src.txt").read_text(encoding="utf-8")
    assert "OK" in ok_text


def test_pull_unknown_topic_raises(tmp_path: Path):
    cat_path = _make_catalog(tmp_path, [SourceEntry(id="x", type="rfc", url="https://x")])
    with pytest.raises(KeyError):
        pull_sources.pull("nonexistent_topic", cat_path, tmp_path / "raw", root=tmp_path)
