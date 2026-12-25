"""Validate generated standalone Sarung Atlas Blender deliverables."""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
EXPECTED = {
    "blend": BUILD / "Sarung-Atlas-Original.blend",
    "glb": BUILD / "Sarung-Atlas-Original.glb",
    "png": BUILD / "Sarung-Atlas-Original.png",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def validate_glb(path: Path) -> None:
    data = path.read_bytes()
    if len(data) < 20:
        fail("GLB is too small to contain a valid header and JSON chunk")
    magic, version, declared_length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2 or declared_length != len(data):
        fail("GLB header, version, or declared length is invalid")
    chunk_length, chunk_type = struct.unpack_from("<II", data, 12)
    if chunk_type != 0x4E4F534A or 20 + chunk_length > len(data):
        fail("GLB JSON chunk is missing or malformed")
    try:
        document = json.loads(data[20 : 20 + chunk_length].decode("utf-8").rstrip(" \x00"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"GLB JSON cannot be decoded: {exc}")
    meshes = document.get("meshes", [])
    nodes = document.get("nodes", [])
    if not meshes or not nodes:
        fail("GLB contains no exported mesh/node content")
    print(f"PASS GLB: {len(meshes)} meshes, {len(nodes)} nodes, {len(data)} bytes")


def validate_png(path: Path) -> None:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("preview is not a valid PNG")
    width, height = struct.unpack_from(">II", data, 16)
    if width < 256 or height < 256:
        fail(f"preview resolution is unexpectedly small: {width}x{height}")
    print(f"PASS PNG: {width}x{height}, {len(data)} bytes")


def main() -> None:
    missing = [str(path.relative_to(ROOT)) for path in EXPECTED.values() if not path.is_file()]
    if missing:
        fail("missing deliverables: " + ", ".join(missing))
    blend_size = EXPECTED["blend"].stat().st_size
    if blend_size < 10_000:
        fail(f"Blender scene is unexpectedly small: {blend_size} bytes")
    print(f"PASS BLEND: {blend_size} bytes")
    validate_glb(EXPECTED["glb"])
    validate_png(EXPECTED["png"])
    print("SUCCESS: all standalone 3D authoring outputs passed validation")


if __name__ == "__main__":
    main()
