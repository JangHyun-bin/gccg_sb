"""Create docs symlink at viewer/src/content/docs.

On Windows, uses a junction via `mklink /J`. On Unix, uses a real symlink.
Idempotent: skips if the link target already resolves to docs/.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path


def _is_windows_junction(path: Path) -> bool:
    """Return True if path is a Windows junction (reparse point).

    `Path.is_symlink()` returns False for junctions on Python < 3.12, so
    we inspect the reparse-point attribute directly via GetFileAttributesW.
    """
    if os.name != "nt":
        return False
    try:
        import ctypes

        FILE_ATTRIBUTE_REPARSE_POINT = 0x400
        attrs = ctypes.windll.kernel32.GetFileAttributesW(str(path))
        if attrs == -1:  # INVALID_FILE_ATTRIBUTES
            return False
        return bool(attrs & FILE_ATTRIBUTE_REPARSE_POINT)
    except Exception:
        return False


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    docs = root / "docs"
    link = root / "viewer" / "src" / "content" / "docs"
    link.parent.mkdir(parents=True, exist_ok=True)

    if not docs.is_dir():
        print(f"ERROR: docs/ not found at {docs}", file=sys.stderr)
        return 1

    # Already correctly linked?
    if link.exists() or link.is_symlink():
        try:
            if link.resolve() == docs.resolve():
                print(f"OK: {link} already -> {docs}")
                return 0
        except OSError:
            pass

        # Stale link/dir — remove carefully
        if link.is_symlink() or link.is_file():
            link.unlink()
        elif os.name == "nt" and _is_windows_junction(link):
            # Windows junction (reparse point) — remove the junction itself,
            # NOT its contents. `os.rmdir` on a junction detaches it.
            os.rmdir(link)
        else:
            # Real directory (copy fallback from previous run).
            # Safety: refuse to rmtree anything that resolves outside viewer/.
            resolved = link.resolve()
            viewer_root = (root / "viewer").resolve()
            if viewer_root not in resolved.parents and resolved != viewer_root:
                print(
                    f"ERROR: refusing to rmtree {link} (resolves to {resolved}, outside viewer/)",
                    file=sys.stderr,
                )
                return 1
            shutil.rmtree(link)

    if os.name == "nt":
        # Windows junction (no admin required)
        result = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(docs)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(f"Junction creation failed: {result.stderr}", file=sys.stderr)
            print("Falling back to directory copy.", file=sys.stderr)
            shutil.copytree(docs, link)
        else:
            print(f"Junction created: {link} -> {docs}")
    else:
        link.symlink_to(docs.resolve(), target_is_directory=True)
        print(f"Symlink created: {link} -> {docs}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
