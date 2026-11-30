---
name: torn-paper-cutout
description: Make photos and graphics look like real printed cut-outs with a rough white torn-paper border (the Vox look), in After Effects or in code (Remotion/SVG). Use when someone asks for the Vox style, torn paper edges, cut-out photos, a scrapbook/collage look, "make it feel real / less digital", or a white border around a photo or portrait.
---

# Torn-paper cut-out (the Vox border)

## When To Use This
Any time a photo, portrait, document or clipping sits on a background in an explainer or documentary-style video and should read as a real object (evidence) rather than a digital graphic (opinion).

## The Method
1. Cut the subject out (masked portrait, clipping, document). For the classic look, make it black and white.
2. Build a white border around the cut-out's shape:
   - After Effects, on the cut-out layer, in this order: Fill (white, nudged slightly off-white) -> Simple Choker (Choke Matte about -100, to push the edge out) -> Roughen Edges (Spiky: Border ~72, Edge Sharpness 10, Fractal Influence ~0.96, Scale ~380, Stretch ~-4.4, Complexity 1) -> a second Roughen Edges (Roughen: Border ~4, Edge Sharpness 1, Fractal Influence 1, Scale 10, Complexity 2) -> CC Composite (Transfer Mode: In Front, RGB Only) to put the original image back on top of the white shape.
   - The first Roughen gives the big, cut-by-hand shape; the second adds fine torn fibres at the edge. Stack more if needed and scale them to taste.
3. Add paper texture on top: a texture image (any fabric or paper scan) with Hue/Saturation set to Saturation -100 and Lightness about +23, blend mode Hard Light, with an alpha track matte to the cut-out so it only sits on the object.
4. Check against the background: toggle the border off and on. It should lift the object off the background and pull the eye to it; if it doesn't, the border is too thin or too clean.

## Rules
- The border is white (paper), never black. Black separates, but only white turns the graphic into a printed object.
- The edge must be rough. A clean border does almost nothing; the torn edge is the part that matters most.
- Keep the white slightly off-white so it reads as paper, not as a digital stroke.
- Fonts, colours and a 12 fps stutter are surface style; without the torn border the piece still looks digital.
- Use it for things a person could print and hold: photos, clippings, documents, portraits.

## Examples
- A B&W portrait on a dark grid background: the off-white torn border lifts it so it reads as a photo cut from a newspaper.
- Same image, side by side, with and without a torn edge: the torn version feels older, more real, more like evidence.
- In code (suggestion added by Claude, not from the video): in Remotion/SVG, dilate the cut-out alpha (feMorphology), roughen it with feTurbulence + feDisplacementMap at two scales (one large, one fine), fill it off-white, draw the photo on top, and blend a desaturated paper texture with hard-light. The SDOT kit's TornPaper is the rectangular version of this.

## Mistakes To Avoid
- Copying fonts, colours and stutter while skipping the edge.
- A clean, uniform stroke instead of a torn edge.
- A black border.
- Pure #FFFFFF that looks like a UI stroke.
- Texture spilling outside the cut-out (no track matte).

## Source
"Why does every Vox graphic have a torn border?", Flat Pack FX (YouTube, Decoding Vox series), https://youtu.be/NunIxSHQSZg. Read 30 Nov 2026 from the transcript and frames.
