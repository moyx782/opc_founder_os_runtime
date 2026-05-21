from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
OUT = DIST / "opc-founder-os-runtime.zip"
EXCLUDES = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "dist", "opc-workspaces"}
EXCLUDE_SUFFIXES = (".egg-info",)

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for path in ROOT.rglob("*"):
        if any(part in EXCLUDES for part in path.parts):
            continue
        if any(part.endswith(EXCLUDE_SUFFIXES) for part in path.parts):
            continue
        if path.is_file():
            z.write(path, path.relative_to(ROOT))
print(OUT)
