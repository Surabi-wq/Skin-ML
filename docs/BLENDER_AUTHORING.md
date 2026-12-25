# Sarung Atlas — Blender authoring prototype

This folder contains an original, standalone 3D art prototype inspired by Nusantara ceremonial textiles and ocean-guardian motifs. It is independent of Mobile Legends assets and does not patch, inject, replace, or install files into a game client.

## Requirements
- Blender 4.0+ (uses Eevee/Eevee Next and the built-in glTF exporter)
- No third-party Python packages

## Generate
From the repository root:

```sh
blender --background --python tools/blender/generate_sarung_atlas.py
```

Generated files:
- `build/Sarung-Atlas-Original.blend` — editable Blender scene
- `build/Sarung-Atlas-Original.glb` — portable glTF binary for compatible 3D viewers/engines
- `build/Sarung-Atlas-Original.png` — rendered 900 × 1100 preview

The script generates all three files in one Blender process. Run `python3 tools/validate_blender_build.py` to verify the file signatures, GLB structure, and preview dimensions.

## Current prototype scope
- Procedural stylized sea-guardian body assembled from original primitives
- Indigo sarong wrap with raised turquoise geometric/batik-inspired ornaments
- Gold sash, armor accents, crown fins and ceremonial tide-spear
- Camera, stage and studio lighting
- Editable materials and named objects

## Known limitations
This remains an early blockout/visual prototype, not a production character. It does not yet include a deforming humanoid armature, skin weights, polished UV texture maps, animation clips, LODs, or mobile performance profiling. Generated outputs are standalone art assets, not a Mobile Legends-compatible skin package. Any in-game integration would require an official, authorized import pipeline and permission from the game publisher.
