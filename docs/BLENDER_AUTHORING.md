# Sarung Atlas — Blender authoring prototype

This folder contains an original, standalone 3D art prototype inspired by Nusantara ceremonial textiles and ocean-guardian motifs. It is deliberately independent of Mobile Legends assets and does not patch, inject, replace, or install files into a game client.

## Requirements
- Blender 4.2+ (the script uses the Eevee Next renderer and glTF exporter)
- No third-party Python packages

## Generate
From the repository root:

```sh
blender --background --python tools/blender/generate_sarung_atlas.py
```

Generated files:
- `build/Sarung-Atlas-Original.blend` — editable Blender scene
- `build/Sarung-Atlas-Original.glb` — portable glTF binary for compatible 3D viewers/engines
- `build/Sarung-Atlas-Original.png` — render output path (render separately with Blender's `-b build/Sarung-Atlas-Original.blend -o //build/Sarung-Atlas-Original -f 1`)

## Current prototype scope
- Procedural stylized sea-guardian body assembled from original primitives
- Indigo sarong wrap with raised turquoise geometric/batik-inspired ornaments
- Gold sash, armor accents, crown fins and ceremonial tide-spear
- Camera, stage and three-area-light presentation scene
- Editable materials and named objects

## Known limitations
This is an early blockout/visual prototype, not a production character. It does not yet include a deforming humanoid armature, skin weights, polished UV texture maps, animation clips, LODs, or mobile performance profiling. Blender execution and GLB export must be run in an installed Blender environment before treating generated binaries as validated. The model is not a Mobile Legends-compatible skin package. Any in-game integration would require an official, authorized import pipeline and permission from the game publisher.
