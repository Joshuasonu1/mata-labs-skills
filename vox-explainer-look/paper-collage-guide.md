# Vox-style paper cutout animation: design and animation guide (from the user, 30 Nov 2026)

## Creative direction
Vox-inspired explanatory journalism: paper cutout animation, layered editorial illustration, collage storytelling, 2.5D parallax, documentary explanation, animated maps, photographs, labels and type. It must feel like a professional documentary explainer: never a children's cartoon or a PowerPoint.

## Paper aesthetic
The whole scene is a handcrafted editorial paper collage on a large paper canvas: textured paper backgrounds; cutout photographs with slightly imperfect edges; torn-paper transitions; layered paper illustrations; paper strips and annotation labels; newspaper clippings and printed photos; hand-cut shapes and illustrated objects; subtle paper shadows; slightly rough, organic edges.

## Layers and 2.5D depth
Build every scene from independent layers and animate them separately:
1. background paper texture
2. secondary illustrations and patterns
3. main photograph or subject cutout
4. supporting objects and map elements
5. labels, headlines and typography
6. foreground paper strips and annotations
Use slow push-ins, sideways moves, parallax, perspective shifts, layered zoom transitions, subtle rotation and float. Avoid excessive 3D.

## Animation techniques
- Paper reveal: sheets slide in to reveal information.
- Cutout reveal: photos appear as if cut from print and placed on the canvas.
- Torn paper transition: a torn edge reveals the next scene.
- Paper layer movement: elements slide, rotate and overlap.
- Push and pull: camera moves create depth between foreground and background.
- Typography reveal: masks, slides and paper-strip reveals.
- Map construction: maps build progressively from paper shapes, labels, borders and markers.
- Collage assembly: photos, illustrations and text assemble into one composition.

## Typography
Bold condensed headlines; clean sans-serif supporting text; large numerical highlights; newspaper-style captions; small annotation labels; underlines, circles and arrows for emphasis. Always readable and balanced.

## Colour and texture
Warm off-white paper, beige and cream, charcoal black, muted red, dark blue, mustard yellow, desaturated photo colour. Realistic paper grain, subtle print imperfections, natural shadows. Do not overdo texture or make it look dirty.

## Storytelling structure
1. Introduce the subject with a strong visual.
2. Reveal context through paper layers.
3. Bring in supporting photos and illustrations.
4. Animate the data, maps or statistics.
5. Explain connections with arrows, labels and diagrams.
6. End on a clear visual conclusion.
Visuals follow the narration; no decorative animation.

## Technical quality
1080x1920, 9:16 vertical (user, 30 Nov 2026: every video is 9:16; compose layers, camera moves and type for a vertical frame); smooth 24 or 30 fps; natural easing; consistent shadows and light; high-quality paper textures; clean masks and compositing; professional SFX: paper rustle, page turns, soft impacts, slides, whooshes.

## Do / Don't
DO: make every scene a physical paper collage; use layers for depth; combine photography with illustration; purposeful camera moves; make information easy to understand; keep one consistent editorial language.
DON'T: generic cartoons; random floating icons; excessive transitions; PowerPoint-style animation; flat everything; heavy 3D; plain text on a blank background.

## Goal
A premium paper-based documentary animation: handcrafted magazine collage + animated newspaper illustration + documentary photography + sophisticated 2.5D motion. Priorities: storytelling, clarity, paper texture, layered composition, cinematic movement.

## Texture recipe (studied frame by frame from "Here's how Vox make their articles stand out", Denys Zhylin, 30 Nov 2026)
- Base sheet: cool off-white (#ECEBE6), not cream; a faint paper scan multiplied on top (~30 %).
- Security-paper lines: fine wavy horizontal guilloche lines across the whole sheet, ~13 px apart, grey, ~20 % opacity.
- Folds: one vertical and one horizontal crease (thin dark line + light highlight beside it), like a sheet folded in quarters.
- Ghost article: a huge, faded serif article set behind everything (~4 % opacity, slightly blurred, rotated ~-5 deg). It is texture, never readable content.
- Dust and specks: a few dozen tiny dark dots; a soft diagonal light band across the sheet; a gentle inner vignette.
- Ink: big black display type gets print misregistration (red offset left, cyan offset right, 2 px) and slight speckle.
- Documents: high-contrast B&W, stacked-sheet edges, rough deckle border, on charcoal; zoom in and out; highlight only the line being read (yellow in Vox, SDOT orange for SDOT).
- Keep it subtle: textures sit under the content; if a texture becomes readable or busy, lower it.

## Alignment rules (user note, 30 Nov 2026: "don't forget alignment")
- One margin (60 px inside the card) for every left-aligned element, or the centre axis for hero objects. Nothing floats in between.
- Rotations of paper pieces stay small (0 to 2 deg, photos up to ~2 deg); no random tilts.
- Consistent vertical rhythm: stacked strips use the same gap; rows of cards share a top edge and equal spacing.
- Keep the caption band (centre ~y 780-900 in the SDOT card) clear of content, and keep every strip inside the card (check the right edge on long strips).
- Check a contact sheet of every beat for overflow, collisions and alignment before the full render.

## Texture recipe, part 2 (studied from "How to Add Paper Textures in Procreate", RetroSupply Co., 30 Nov 2026)
- Colour lives IN the paper: set colour fills to Multiply over the paper so fibres and flecks show through; never leave a perfectly flat digital fill.
- Ink fade: every solid ink area (strips, tiles, bars, numbers) gets tiny paper-coloured specks punched through and slightly gritty edges, as if the ink is worn.
- Keep texture as separate, adjustable layers: paper texture, "adjust texture" (fibres/mottle) and "ink fade". Dial each one's opacity; duplicate a layer to double its strength.
- Shading with halftone dots (small multiplied dots fading in from one side) instead of smooth gradients, used on the accent colour.
- A limited palette reads as authentic print (Vox: black + one accent; SDOT: navy + orange + charcoal on off-white).
- Finishing effects on Multiply: faint age/discolouration stains and a glue mark along one edge of the sheet.
- Check with the texture off and on: the "on" version must feel printed, not dirty.
- In code (SDOT paper kit, src/paper.tsx): InkFade (feTurbulence specks + mottle + fibre filters), Halftone (radial-gradient dot mask), stains + glue edge in Canvas.
