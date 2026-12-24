# Skin-ML — Sarung Atlas

**Sarung Atlas — Penjaga Samudra Nusantara** is an original fan-made visual skin concept presented as a responsive HTML showcase with a lightweight Canvas 2D skill-effect simulator.

## Features
- Four selectable effect scenes: Basic Attack, Skill 1, Skill 2, and Ultimate.
- Layered cyan/gold energy rings, batik-inspired geometry, ribbon trails, impact bursts, and particles.
- Low / Balanced / High quality presets.
- Reduced-motion option, replay button, keyboard shortcuts (1–4), and tap-to-trigger canvas.
- Responsive layout and no build step or third-party JavaScript dependency.

## Run
Open `index.html` in a modern browser. For best module support, serve the folder with a static server, for example:
```sh
python3 -m http.server 8080
```
Then visit `http://localhost:8080`.

## Controls
- Select a skill card or press 1–4.
- Tap/click the preview arena to trigger at the selected position.
- Choose **Hemat / HP kentang** for the lowest particle budget.
- Enable **Kurangi gerakan** for less intense motion.

## Technical notes
- Canvas backing resolution is capped to reduce fill-rate cost on mobile.
- Particle count is capped per quality preset and expired objects are removed.
- Animation pauses when the document is hidden.
- Visuals are illustrative simulations; they are not extracted game assets and do not modify Mobile Legends files or promise compatibility with its client.

## Project status
Initial interactive prototype. Validate on target Android devices before treating any FPS target as guaranteed.
