#!/usr/bin/env python3
"""Static integrity checks for the Sarung Atlas standalone HTML project."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "index.html").read_text(encoding="utf-8")
metadata = json.loads((ROOT / "skin-package.json").read_text(encoding="utf-8"))

required = [
    "styles.css",
    "assets/atlas-mark.svg",
    "js/main.js",
    "js/effects.js",
    "INSTALL.md",
    "tools/build_package.py",
]
for relative in required:
    if not (ROOT / relative).is_file():
        raise SystemExit(f"Missing required project file: {relative}")

for relative in re.findall(r'(?:src|href)="([^"]+)"', html):
    if relative.startswith(("http://", "https://", "#", "mailto:")):
        continue
    if not (ROOT / relative).exists():
        raise SystemExit(f"Broken local HTML reference: {relative}")

if metadata.get("entry") != "index.html":
    raise SystemExit("Package entry must be index.html")
if metadata.get("packageType") != "standalone-html-showcase":
    raise SystemExit("Unexpected package type")
if metadata.get("gameClientCompatibility") is not False:
    raise SystemExit("Game-client compatibility must not be claimed")

print("Project integrity checks passed.")
