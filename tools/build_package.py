#!/usr/bin/env python3
"""Build a portable ZIP of the standalone Sarung Atlas HTML showcase."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
OUTPUT = DIST / "Sarung-Atlas-HTML.zip"
INCLUDE = [
    "index.html",
    "styles.css",
    "skin-package.json",
    "INSTALL.md",
    "README.md",
    "assets/atlas-mark.svg",
    "js/main.js",
    "js/effects.js",
]


def main() -> None:
    missing = [name for name in INCLUDE if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Missing package files: " + ", ".join(missing))

    DIST.mkdir(parents=True, exist_ok=True)
    manifest = {
        "name": "Sarung Atlas",
        "version": "0.2.0",
        "entry": "index.html",
        "format": "standalone-html",
        "files": {},
    }

    for name in INCLUDE:
        payload = (ROOT / name).read_bytes()
        manifest["files"][name] = {
            "size": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }

    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in INCLUDE:
            archive.write(ROOT / name, f"Sarung-Atlas/{name}")
        archive.writestr(
            "Sarung-Atlas/PACKAGE-MANIFEST.json",
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        )

    with ZipFile(OUTPUT, "r") as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"ZIP integrity check failed at {bad}")
        names = archive.namelist()
        if "Sarung-Atlas/index.html" not in names:
            raise SystemExit("ZIP entry point missing")

    print(f"Created: {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size} bytes")
    print(f"Entries: {len(INCLUDE) + 1}")


if __name__ == "__main__":
    main()
