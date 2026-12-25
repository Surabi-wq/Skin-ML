#!/usr/bin/env python3
"""Safe asset workspace for original Sarung Atlas art files.

This tool imports user-owned/original assets into a standalone workspace.
It never locates, writes to, or modifies Mobile Legends or another game client.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "asset-workspace"
IMPORTS = WORKSPACE / "imports"
ACTIVE = WORKSPACE / "active"
BACKUPS = WORKSPACE / "backups"
MAX_FILES = 10_000
MAX_TOTAL = 500 * 1024 * 1024
MAX_FILE = 100 * 1024 * 1024
ALLOWED = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".glb", ".gltf",
           ".blend", ".fbx", ".obj", ".mtl", ".wav", ".ogg", ".mp3", ".json",
           ".txt", ".md", ".ktx2", ".tga", ".exr"}
BLOCKED = {".apk", ".obb", ".unity3d", ".bundle", ".asset", ".so", ".dex"}


def safe_name(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip()).strip(".-_")
    if not value or value in {".", ".."}:
        raise ValueError("Nama paket tidak valid.")
    return value[:64]


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_relative(name: str) -> PurePosixPath:
    p = PurePosixPath(name.replace("\\", "/"))
    if p.is_absolute() or not p.parts or any(part in {"", ".", ".."} for part in p.parts):
        raise ValueError(f"Path arsip tidak aman: {name}")
    if ":" in p.parts[0]:
        raise ValueError(f"Path arsip tidak aman: {name}")
    return p


def check_asset(path: Path) -> None:
    suffix = path.suffix.lower()
    if suffix in BLOCKED:
        raise ValueError(f"Format tidak diizinkan dalam workspace mandiri: {path.name}")
    if suffix and suffix not in ALLOWED:
        raise ValueError(f"Ekstensi belum didukung: {path.name}")


def copy_folder(source: Path, destination: Path) -> int:
    count = 0
    total = 0
    for item in source.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Symlink ditolak: {item}")
        if item.is_dir():
            continue
        rel = item.relative_to(source)
        check_asset(item)
        size = item.stat().st_size
        count += 1
        total += size
        if count > MAX_FILES or total > MAX_TOTAL or size > MAX_FILE:
            raise ValueError("Batas jumlah/ukuran aset terlampaui.")
        target = destination / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)
    return count


def copy_zip(source: Path, destination: Path) -> int:
    count = 0
    total = 0
    with zipfile.ZipFile(source) as archive:
        infos = [i for i in archive.infolist() if not i.is_dir()]
        if len(infos) > MAX_FILES:
            raise ValueError("Arsip memiliki terlalu banyak berkas.")
        for info in infos:
            rel = validate_relative(info.filename)
            mode = (info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                raise ValueError(f"Symlink dalam ZIP ditolak: {info.filename}")
            target = destination.joinpath(*rel.parts)
            check_asset(target)
            if info.file_size > MAX_FILE:
                raise ValueError(f"Berkas terlalu besar: {info.filename}")
            total += info.file_size
            count += 1
            if total > MAX_TOTAL:
                raise ValueError("Ukuran total hasil ekstraksi melewati batas.")
            if target.exists():
                raise ValueError(f"Duplikasi path dalam ZIP: {info.filename}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(info) as src, target.open("wb") as dst:
                shutil.copyfileobj(src, dst)
    return count


def summarize(root: Path) -> dict:
    files = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        files.append({"path": path.relative_to(root).as_posix(),
                      "size": path.stat().st_size, "sha256": digest(path)})
    groups = {}
    for item in files:
        first = item["path"].split("/", 1)[0]
        groups[first] = groups.get(first, 0) + 1
    return {"file_count": len(files), "total_bytes": sum(x["size"] for x in files),
            "top_level_groups": groups, "files": files}


def import_package(source: Path, name: str) -> Path:
    name = safe_name(name)
    if not source.exists():
        raise FileNotFoundError(source)
    IMPORTS.mkdir(parents=True, exist_ok=True)
    final = IMPORTS / name
    if final.exists():
        raise FileExistsError(f"Paket {name} sudah ada; hapus/arsipkan secara manual dahulu.")
    with tempfile.TemporaryDirectory(prefix="sarung-atlas-stage-", dir=WORKSPACE if WORKSPACE.exists() else ROOT) as temp:
        stage = Path(temp) / "assets"
        stage.mkdir()
        if source.is_dir():
            count = copy_folder(source, stage)
        elif source.is_file() and source.suffix.lower() == ".zip":
            count = copy_zip(source, stage)
        else:
            raise ValueError("Sumber harus berupa folder atau ZIP.")
        if count == 0:
            raise ValueError("Tidak ditemukan berkas aset.")
        report = summarize(stage)
        report.update({"name": name, "imported_at": int(time.time()),
                       "source_name": source.name,
                       "scope": "standalone-original-assets-only"})
        (stage / "ASSET-MANIFEST.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        final.mkdir()
        shutil.move(str(stage), str(final / "assets"))
    return final


def activate(name: str) -> None:
    package = IMPORTS / safe_name(name) / "assets"
    if not package.is_dir():
        raise FileNotFoundError(f"Paket tidak ditemukan: {name}")
    WORKSPACE.mkdir(parents=True, exist_ok=True)
    if ACTIVE.exists():
        BACKUPS.mkdir(parents=True, exist_ok=True)
        backup = BACKUPS / f"active-{time.time_ns()}"
        shutil.copytree(ACTIVE, backup)
        print(f"Backup: {backup.relative_to(ROOT)}")
    staged = WORKSPACE / "active.next"
    if staged.exists():
        shutil.rmtree(staged)
    shutil.copytree(package, staged)
    if ACTIVE.exists():
        shutil.rmtree(ACTIVE)
    staged.rename(ACTIVE)
    print(f"Workspace aktif diperbarui dari paket: {name}")


def restore(backup_name: str | None) -> None:
    if not BACKUPS.is_dir():
        raise FileNotFoundError("Belum ada backup workspace.")
    candidates = sorted(p for p in BACKUPS.iterdir() if p.is_dir())
    selected = BACKUPS / safe_name(backup_name) if backup_name else (candidates[-1] if candidates else None)
    if selected is None or selected.is_symlink() or selected.resolve().parent != BACKUPS.resolve() or not selected.is_dir():
        raise FileNotFoundError("Backup yang diminta tidak ditemukan.")
    staged = WORKSPACE / "restore.next"
    if staged.exists():
        shutil.rmtree(staged)
    shutil.copytree(selected, staged)
    if ACTIVE.exists():
        shutil.rmtree(ACTIVE)
    staged.rename(ACTIVE)
    print(f"Workspace dipulihkan dari: {selected.name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Kelola aset orisinal Sarung Atlas di workspace mandiri.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_import = sub.add_parser("import", help="Impor folder atau ZIP aset orisinal.")
    p_import.add_argument("source", type=Path)
    p_import.add_argument("--name", required=True)
    p_preview = sub.add_parser("preview", help="Lihat inventaris paket impor.")
    p_preview.add_argument("name")
    p_activate = sub.add_parser("activate", help="Salin paket ke workspace aktif dengan backup.")
    p_activate.add_argument("name")
    p_restore = sub.add_parser("restore", help="Pulihkan backup workspace terakhir atau pilihan.")
    p_restore.add_argument("--backup")
    args = parser.parse_args()
    try:
        if args.command == "import":
            result = import_package(args.source.resolve(), args.name)
            print(f"Impor selesai: {result.relative_to(ROOT)}")
        elif args.command == "preview":
            package = IMPORTS / safe_name(args.name) / "assets"
            manifest = json.loads((package / "ASSET-MANIFEST.json").read_text(encoding="utf-8"))
            print(json.dumps({k: manifest[k] for k in ("name", "file_count", "total_bytes", "top_level_groups", "files")},
                             indent=2, ensure_ascii=False))
        elif args.command == "activate":
            activate(args.name)
        elif args.command == "restore":
            restore(args.backup)
        return 0
    except (OSError, ValueError, zipfile.BadZipFile, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
