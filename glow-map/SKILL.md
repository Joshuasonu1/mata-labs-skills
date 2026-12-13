---
name: glow-map
description: Make a vertical 1080x1920 satellite-map flyover reel in Remotion - dive from high altitude into a place, neon outline draws around it with a counting area figure, then it turns red and a route runs to a second landmark with the straight-line distance. Use for "map animation", "glow map", "highlight this area on a map", location/land/lake/project reels like the Dubai real-estate map videos.
---

# Glow map flyover (11s, 30fps, silent)

## Inputs
A place that has an outline in OpenStreetMap (lake, park, district, campus) and one landmark (name, lat, lon).

## Steps
1. Copy `template/` to `<project>/animation-lab/<date>_<place>/`. Edit `config.json`.
2. Hand to a **worker**: `npm install`, `node scripts/fetch.mjs` (writes `public/` tiles and `src/meta.json`), one still each at frames 105, 250, 300.
3. Look at the stills yourself: labels, route line and big numbers must not overlap.
4. Render: `npm run render` (out/glow-map.mp4).
5. Send to a **checker** (overlaps including mid-fade, blank tiles, spelling) before showing.

## Rules
- Imagery is Sentinel-2 cloudless 2016 by EOX (CC BY 4.0) and outlines are OpenStreetMap (ODbL). Credit both wherever the video is posted. Do not swap in Google Maps/Earth screenshots.
- Numbers come from the outline, so check them against an official figure before stating them as fact (Hussain Sagar: outline gives 4.56 sq km, commonly quoted is larger).
- Stay at city level. A zoom out to India needs official boundaries, which this imagery-only template does not draw.
- Imagery is about 10 m per pixel: soft on anything smaller than about 1 km.
- Camera auto-scales to the outline and distance; tuned for places 1-6 km wide within about 15 km of the landmark.

## What makes the look
Tilted CSS 3D plane (image + SVG together), outline drawn with stroke-dash, blurred stroke under a sharp one for glow, screen-blend fill, upright labels projected with the same camera maths, heavy white Montserrat numbers, haze at the horizon, white flash on the dive.
