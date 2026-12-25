# Sarung Atlas — Asset Workspace

This workflow adapts the useful, general engineering pattern found in file-based skin-script managers—import, normalize, inspect, stage, back up, activate, and restore—but confines all writes to this repository's **standalone original-asset workspace**.

It is not an MLBB skin installer. It does not access `Android/data`, `com.mobile.legends`, `dragon2017`, Shizuku, game bundles, APKs, OBBs, or protected client files. No compatibility with Mobile Legends is claimed.

## Requirements

- Python 3.10+
- Original or properly licensed asset files that you are authorized to use
- ZIP or folder input

## Workflow

1. **Import** — copy a folder or ZIP into `asset-workspace/imports/<name>/assets`.
2. **Validate** — reject path traversal, symlinks, unsupported/proprietary game package extensions, oversized archives, and excessive file counts. Each accepted file receives a SHA-256 digest.
3. **Preview** — inspect a manifest containing file names, sizes, hashes, and top-level groups.
4. **Activate** — stage a complete copy into `asset-workspace/active`. If an active workspace already exists, make a timestamped backup first.
5. **Restore** — restore the latest backup, or name a backup folder explicitly.

## Commands

```sh
# Import a folder or ZIP containing original art/audio/model files
python3 tools/asset_workspace.py import ./my-original-assets.zip --name atlas-concept

# Preview inventory and SHA-256 hashes
python3 tools/asset_workspace.py preview atlas-concept

# Activate into the standalone project workspace (not a game directory)
python3 tools/asset_workspace.py activate atlas-concept

# Restore the most recent previous workspace
python3 tools/asset_workspace.py restore

# Restore a specific backup
python3 tools/asset_workspace.py restore --backup active-1730000000
```

## Accepted file formats

Common authoring/media formats are accepted: PNG/JPEG/WebP/GIF/SVG, GLB/GLTF/BLEND/FBX/OBJ/MTL, WAV/OGG/MP3, JSON/TXT/MD, KTX2/TGA/EXR. APK, OBB, Unity bundle, shared library, DEX, and unknown extensions are rejected. Limits: 10,000 files, 100 MiB per file, 500 MiB total expanded data.

## Safety and recovery

- ZIP entries are checked for absolute paths, parent traversal, drive prefixes, and symlinks.
- Import is staged in a temporary directory and only promoted after validation.
- Existing imported package names are never overwritten.
- Activation backs up the previous active workspace before replacement.
- The tool only operates below `asset-workspace/`; it has no configurable external destination.
- Backups are local copies; keep an additional copy if the source assets are important.

## Limitations

This is a local command-line authoring workflow, not an Android application and not an installer. The current web showcase does not load arbitrary imported models/audio automatically. Import and preview are inventory operations; model rendering requires Blender or another compatible authoring/viewing tool.
