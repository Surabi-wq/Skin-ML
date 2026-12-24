# Skin-ML — Sarung Atlas

**Sarung Atlas — Penjaga Samudra Nusantara** is an original fan-made visual skin concept delivered as a responsive HTML showcase with a lightweight Canvas 2D skill-effect simulator.

## Features
- Four selectable scenes: Basic Attack, Skill 1, Skill 2, and Ultimate.
- Layered cyan/gold energy rings, batik-inspired geometry, fabric-like ribbons, linked energy chains, shockwaves, impact bursts, and particles.
- Low / Balanced / High quality presets and reduced-motion control.
- Replay, keyboard shortcuts (1–4), and tap-to-trigger arena.
- Portable standalone HTML package with ZIP builder.
- No third-party JavaScript runtime dependencies and no application build step.

## Run locally
Open `index.html` in a modern browser. For reliable ES module support, serve the folder with a static server:
```sh
python3 -m http.server 8080
```
Visit `http://localhost:8080`.

## Build distributable ZIP
Requires Python 3:
```sh
python3 tools/build_package.py
```
Output: `dist/Sarung-Atlas-HTML.zip`.

## Install into an HTML website
See [INSTALL.md](INSTALL.md). The ZIP contains the full directory structure and an HTML entry point.

## Controls
- Select a skill card or press 1–4.
- Tap/click the preview arena to trigger at the selected position.
- Choose **Hemat / HP kentang** for the lowest particle budget.
- Enable **Kurangi gerakan** for less intense motion.

## Technical notes
- Canvas backing resolution is capped to reduce mobile fill-rate cost.
- Particle count is capped per quality preset; expired objects are removed.
- Animation pauses when the document is hidden.
- ZIP generation validates archive integrity and records SHA-256 checksums.
- Visuals are illustrative simulations, not extracted game assets. This is not a Mobile Legends client mod or game-skin installer and does not promise compatibility with the game client.

## Project status
Version 0.2.0 prototype. Browser execution, Android device performance, and target FPS must be validated on actual devices before making performance guarantees. GitHub Actions validates JavaScript syntax and builds a downloadable ZIP artifact.
