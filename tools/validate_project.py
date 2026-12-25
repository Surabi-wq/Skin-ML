#!/usr/bin/env python3
"""Static integrity and PWA metadata checks for Sarung Atlas."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "index.html").read_text(encoding="utf-8")
metadata = json.loads((ROOT / "skin-package.json").read_text(encoding="utf-8"))
package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
web_manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))

required = [
    "styles.css",
    "assets/atlas-mark.svg",
    "assets/sarung-atlas-icon.svg",
    "assets/sarung-atlas-192.png",
    "assets/sarung-atlas-512.png",
    "js/main.js",
    "js/effects.js",
    "manifest.webmanifest",
    "service-worker.js",
    "INSTALL.md",
    "tools/build_package.py",
    "tools/asset_workspace.py",
    "docs/ASSET_WORKSPACE.md",
    "tests/test_asset_workspace.py",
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
if metadata.get("packageType") != "standalone-html-pwa":
    raise SystemExit("Unexpected package type")
if metadata.get("gameClientCompatibility") is not False:
    raise SystemExit("Game-client compatibility must not be claimed")
if metadata.get("version") != package.get("version"):
    raise SystemExit("Version mismatch between skin-package.json and package.json")
if web_manifest.get("short_name") != "Sarung Atlas":
    raise SystemExit("PWA short_name mismatch")
if "./service-worker.js" not in (ROOT / "js/main.js").read_text(encoding="utf-8"):
    raise SystemExit("Service worker registration is missing")

icon_sizes = {icon.get("sizes") for icon in web_manifest.get("icons", [])}
if not {"192x192", "512x512"}.issubset(icon_sizes):
    raise SystemExit("PWA manifest must declare 192x192 and 512x512 icons")
for icon in web_manifest.get("icons", []):
    icon_path = ROOT / icon["src"]
    if not icon_path.is_file():
        raise SystemExit(f"Missing PWA icon: {icon['src']}")

print(f"Project integrity checks passed (Sarung Atlas v{package['version']}).")
