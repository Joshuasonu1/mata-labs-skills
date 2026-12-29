---
name: scroll-3d-website
description: Build a cinematic scroll-driven 3D landing page (one camera path through steps, glowing 3D logo, orbiting reels, film strip, playing phone, step guide) as a plain folder that opens by double-click. Use for "3D website", "UI like Kage", or a landing page for FlowForge, SDOT, DSK or MATA Labs.
---
# Scroll 3D website
Approved example: Desktop `FlowForge Website` (29 Dec 2026). Copy that folder; `template/` holds the code without pictures, font or library.
- Files: index.html (copy + layout), assets/world.js (scene), assets/frames.js (pictures as base64, made by pack.py), three.min.js r149 (global build), inter.woff2.
- Pictures must be base64: images and video loaded from file:// cannot be used in WebGL.
- Camera path is the `K` array (step, position, look, sideways shift). One section per step.
- Glow is a hand-written bloom pass; the mirror floor is a second render with root.scale.y=-1. Keep floor depthWrite false or glows get a hard edge.
- Never drop pixel ratio below the screen's own (up to 1.25): it reads as blurry. Cut particles instead.
- Nothing may float behind the text (`safe()` measures it). No text-shadow inside overflow:hidden words: it draws boxes.
- Test with tour.mjs (edit the file path inside) at 1440x810, 911x770, 390x844, 360x640. Give parallel runs different ports.
- UX must-haves: clear button words, step guide on all sizes, pause motion, reduced motion, both approve and send back, an ending with real links.
- Never edit the live app for this; keep the site in its own folder.
