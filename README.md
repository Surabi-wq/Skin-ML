# Skin-ML — Sarung Atlas

**Sarung Atlas — Penjaga Samudra Nusantara** is an original fan-made visual skin concept delivered as a responsive, installable web showcase with a lightweight Canvas 2D skill-effect simulator.

## Version 0.3.0
- Four selectable effects: Basic Attack, Skill 1, Skill 2, and Ultimate.
- Layered cyan/gold energy rings, batik-inspired geometry, fabric-like ribbons, linked energy chains, shockwaves, impact bursts, and particles.
- Low / Balanced / High quality presets and reduced-motion control.
- Replay, keyboard shortcuts (1–4), and tap-to-trigger arena.
- Progressive Web App manifest and service worker for install-to-home-screen and offline shell caching after the first successful visit.
- Portable ZIP package with SHA-256 checksums and structural validation.

## Run locally
Requires Python 3:
```sh
python3 -m http.server 8080
```
Open `http://localhost:8080`. Service workers work on HTTPS or localhost; opening index.html directly using file:// does not enable PWA installation/offline caching.

## Install on Android
1. Publish the complete folder to an HTTPS website, or run it on localhost for development.
2. Open the website in Chrome and wait until the page loads once.
3. Open Chrome's ⋮ menu and choose **Install app** or **Add to Home screen** (wording depends on browser/version).
4. Confirm. Launch **Sarung Atlas** from the home screen. After the first successful load, the cached app shell can open offline.
5. Reconnect to the internet when you want the browser to check for a newer version.

## Install on iPhone/iPad
1. Open the HTTPS website in Safari.
2. Tap Share, then **Add to Home Screen**.
3. Confirm the name and tap Add. Offline behavior depends on iOS version and browser cache policy.

## Controls
- Select a skill card or press 1–4.
- Tap/click the preview arena to trigger at the selected position.
- Choose **Hemat / HP kentang** for the lowest particle budget.
- Enable **Kurangi gerakan** for less intense motion.

## Package ZIP
Requires Python 3:
```sh
python3 tools/build_package.py
```
Output: `dist/Sarung-Atlas-HTML.zip`. Extract the ZIP and host the complete `Sarung-Atlas` folder over HTTPS to enable PWA installation. The ZIP itself is not an Android APK.

## Technical notes
- Canvas backing resolution is capped to reduce mobile fill-rate cost.
- Particle count is capped per quality preset; expired objects are removed.
- Animation pauses when the document is hidden.
- Service worker caches the local app shell; navigation is network-first with an offline fallback.
- Package generation validates archive integrity and records SHA-256 checksums.
- Visuals are illustrative simulations, not extracted game assets. This is not a Mobile Legends client mod or game-skin installer and does not promise compatibility with the game client.

## Validation
Run `npm run check`, `npm run validate`, and `npm run package`. A real browser/device installation and offline test must still be performed on a target device before claiming device-level QA.
## Original asset workspace
A separate Python workflow is available for importing and managing original, user-owned art/audio/model assets without touching any game client:

```sh
python3 tools/asset_workspace.py import ./my-original-assets.zip --name atlas-concept
python3 tools/asset_workspace.py preview atlas-concept
python3 tools/asset_workspace.py activate atlas-concept
python3 tools/asset_workspace.py restore
```

It validates ZIP paths and file types, records SHA-256 hashes, stages activation, backs up the previous workspace, and supports restore. See [docs/ASSET_WORKSPACE.md](docs/ASSET_WORKSPACE.md). It is not an MLBB installer and has no access to game directories.
