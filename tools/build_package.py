#!/usr/bin/env python3
"""Build and verify a portable ZIP of the Sarung Atlas offline-ready web app."""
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
    "manifest.webmanifest",
    "service-worker.js",
    "skin-package.json",
    "INSTALL.md",
    "README.md",
    "assets/atlas-mark.svg",
    "assets/sarung-atlas-icon.svg",
    "assets/sarung-atlas-192.png",
    "assets/sarung-atlas-512.png",
    "js/main.js",
    "js/effects.js",
]


def main() -> None:
    package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    metadata = json.loads((ROOT / "skin-package.json").read_text(encoding="utf-8"))
    version = package["version"]
    if metadata.get("version") != version:
        raise SystemExit("Version mismatch between package.json and skin-package.json")

    missing = [name for name in INCLUDE if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Missing package files: " + ", ".join(missing))

    DIST.mkdir(parents=True, exist_ok=True)
    manifest = {
        "name": "Sarung Atlas",
        "version": version,
        "entry": "index.html",
        "format": "standalone-html-pwa",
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
        required_entries = {f"Sarung-Atlas/{name}" for name in INCLUDE}
        if not required_entries.issubset(names):
            raise SystemExit("One or more required package entries are missing")

    print(f"Created: {OUTPUT}")
    print(f"Version: {version}")
    print(f"Size: {OUTPUT.stat().st_size} bytes")
    print(f"Entries: {len(INCLUDE) + 1}")


if __name__ == "__main__":
    main()
