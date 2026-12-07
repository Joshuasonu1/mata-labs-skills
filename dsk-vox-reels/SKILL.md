---
name: dsk-vox-reels
description: >-
  Produce VO-led Vox-newspaper investigative and political statement reels for Prof. Dasoju Sravan Kumar (DSK / BRS)
  in English, Urdu, or Telugu using Remotion, BRS brand colours (#162C46 Navy, #E90878 Pink, #FAF7F5 Paper),
  tactile crumpled newsprint cards, directional marker highlighter wipes, contoured speaker cutouts,
  the enlarged below-card DSK Live Speaker Bar, -14 LUFS broadcast audio mixes, and a 1s-refresh Live Production Board.
  Use whenever the user asks for a DSK / Sravan Sir VO explainer, Waqf/land/policy investigation reel,
  multilingual BRS statement reel, or "Vox newspaper" style reel for DSK.
---

# DSK Vox-Newspaper Reels (BRS Edition)

Approved reference implementation: `C:\Users\hello\.gemini\antigravity\scratch\dsk-aloor-waqf-reel` (*Hands Off Aloor Waqf Land*, English + Urdu `Master`, `30s Cutdown`, `Clean`, `.srt`, and `Cover.png`). Pair with `reel-production-core` and `polcomms-reels` for truth, attribution, and speech-cut rules. Detailed geometry and code recipes: [references/layout-and-pipeline.md](./references/layout-and-pipeline.md).

## 1. Brand & Vox-Newspaper Visual System (Approved Dec 2026)

- **Palette (BRS / Deeksha Diwas tokens)**:
  - Outer canvas: `#0D1C2E` deep Navy (`#EDE8E1` warm paper on quiet/sacred scenes) with a `28 px` `1px` woven grid (`rgba(255,140,194,0.07)`) and `28 px` inset `2px` BRS Pink frame (`rgba(233,8,120,0.48)`).
  - Primary Navy ink & cards: `#162C46` (`--navy-900`), elevated card `#1F3A59`.
  - Signature BRS Pink: `#E90878` (`--pink-500`), soft pink accent `#FF8CC2` (`--pink-300`), deep crimson-pink on paper `#B50059` (`--pink-700`).
  - Newsprint surface: `#EAE6DF` crumpled paper + `24 px` `#162C46` dot-grid; caption/plaque paper `#FAF7F5`.
  - Marker highlighter wipes: `rgba(255,224,66,0.88)` (Vox yellow — primary facts, figures, demands) and `rgba(255,140,194,0.82)` (BRS soft pink — alarm words & secondary callouts).

- **Vertical Hierarchy on `1080 × 1920` (Strict User-Approved Layout)**:
  1. **Main Vox `PaperCard` (`StageBox`)**: `x: 72..1008` (`w: 936 px`), `top: 148 px`, `height: 910 px` (`y: 148..1058 px`), `3.5px solid #E90878` border, deep shadow `0 24px 54px rgba(0,0,0,0.48)`.
  2. **Enlarged `DSKSpeakerBar` (ALWAYS directly UNDER the `PaperCard`, never above it)**: `x: 72..1008` (`w: 936 px`), `top: 1086 px`, **`height: 190 px`** (`y: 1086..1276 px`), `#0D1C2E` fill (`#FFFFFF` on cream scenes), `3.5px solid #E90878` border. Holds a **`154 × 154 px`** portrait on `#E90878` (`3.5px` white border), `#E90878` `BRS` pill (`21 px`) + `SPEAKING LIVE` / `OFFICIAL STATEMENT` (`22 px`), **`40 px` `Inter ExtraBold`** `Prof. Dasoju Sravan Kumar`, **`26 px` `Inter Bold`** `MLC · Bharat Rashtra Samithi`, and **7 voice-reactive equalizer bars** (`8 px` wide, up to `86 px` tall).
  3. **Lowered Burned-in VO Captions (`CaptionsOverlay`)**: `x: 60..1020`, **`top: 1336 px`**, `height: 205 px` (`60 px` clear gap below `DSKSpeakerBar`; `379 px` clear above bottom edge `1920` for WhatsApp & Instagram Reels UI).

- **Inside Each Vox Newspaper Card (`VoxKit.tsx`)**:
  - **Top-left `DateBadge`**: `#E90878` or `#162C46` tag (`Inter ExtraBold 21 px`, uppercase, `0.09em` tracking).
  - **Word-by-Word Kinetic Headlines**: `3 frames/word` upward snap (`translateY 22px -> 0`), followed by directional marker highlighter wipes (`backgroundSize: 0% 46% -> 100% 46%`, LTR for English, RTL for Urdu).
  - **`Masthead` + Trim-Paths Rule**: Italic Georgia source attribution (e.g., *Deccan Chronicle · Hyderabad*) with a `2.5px` `#162C46` horizontal line drawing toward the speaker (`18 frames`).
  - **Rising Contoured `SpeakerCutout` + `TrimArrow`**: High-contrast B&W cutout (`dsk_vox_bw.png`) on investigative beats and full-colour cutout (`dsk_vox_color.png`) on closing demands & covers, with a `4px` white inner rim + offset `(+8px, -7px)` `#E90878` silhouette rim, sliding up from the card bottom (`14 frames`) with an SVG `stroke-dashoffset` curved pink arrow pointing at DSK.
  - **Transitions & Camera**: Slow `1.00 -> 1.018` push-in per scene + `14deg` diagonal `#E90878` / `#FAF7F5` paper wipe across every scene cut (`13 frames`).

## 2. Typography & Multilingual Bidi Rules

- Bundle offline `.woff2` files in `public/fonts/` (`Anton`, `Inter` variable `latin` + `latin-ext` so `₹` `U+20B9` renders, and `Noto Nastaliq Urdu`). Never rely on live Google Fonts URLs during headless rendering.
- **English**: `Anton` ALL CAPS headlines (`72–138 px`, line-height `0.96–1.04`); `Inter ExtraBold 54 px` captions (`2–4 words` per card). Spell currency as `"₹50 lakh"` in captions (`"₹50L"` is fine in big stat tiles).
- **Urdu**: `Noto Nastaliq Urdu` RTL (`70–106 px` headlines, `54 px` captions, `line-height: 1.82–1.90` so tall Nastaliq stacks never clip), `1–3 words` per caption card. Keep all figures in **Western digits** (`1,250.18`, `486`, `1,087`, `₹50`, `₹25`) and English acronyms (`TGIIC`) wrapped in `<span dir="ltr">` set in `Anton` / `Inter ExtraBold` so RTL bidi never flips `₹50` into `50₹`. Prefix `.srt` cues with `\u200F` (RLM) in UTF-8-SIG.
- **Sensitivity Rule**: Religious words (`Allah`, `Almighty Allah`, `Inshallah`, `Dargah`, `رحمۃ اللہ علیہ`) NEVER share a caption card or frame beat with alarm-red/pink styling or rubber stamps. Use a calm `#EDE8E1` / `#FAF7F5` cream scene with no stamps and dip music `-13 to -15 dB` on sacred phrasing.

## 3. End-to-End Production Workflow

1. **VO Script Handoff**: When the user asks for the transcript/VO script first, output a clean continuous plain-text read block (no slashes or scene headers) so they can record or generate the VO cleanly.
2. **Breath Cutting & Analytical Word Alignment (`tools/build_vo_edits.py` / `tools/build_en_pipeline.py`)**:
   - Transcribe raw VO with `faster-whisper` (`small`, `int8`, `word_timestamps=True`, domain `initial_prompt`).
   - Slice clause bounds using a `5 ms` RMS envelope (`-41 dBFS` threshold, `20 ms` head / `32 ms` tail, `12 ms` / `18 ms` cosine fades) to cut audible sighs/breaths while keeping 100% natural `1.0x` vocal pitch and speed.
   - Transform raw Whisper word timestamps analytically (`new_t = out_s + (raw_t - raw_s)`) so caption cards, stat-tile drops, stamps, map-pin jumps, and SFX cues lock to the edited voice with zero drift.
   - Clean isolated VO with `highpass=f=80,afftdn=nf=-38:nt=w,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2.5dB,alimiter=limit=0.501187` (peaks at `-6.0 dBFS`).
3. **Pre-Bake Textures & Cutouts for 3–5× Render Speed (`tools/bake_fast_vox_assets.py` & `tools/prep_dsk_portrait.py`)**:
   - **Mandatory performance rule**: Never put CSS `mixBlendMode: 'multiply'` / `'overlay'` or 5-pass `filter: drop-shadow(...)` chains inside per-frame Remotion components (drops Chromium to ~8 fps).
   - Pre-bake `public/tex/vox_paper_ready.jpg` (`#EAE6DF` + `56%` multiplied `paper_crumpled.jpg` + `24 px` dot-grid) and `public/media/dsk_vox_bw.png` + `dsk_vox_color.png` (white + offset `#E90878` contours + soft shadow) once in Python Pillow (`<1 s`). For baked-checkerboard studio portraits on white kurtas, use phase-independent `4 px` checkerboard step energy (`|I - roll(I, 4)|`) flood-filled from borders so white clothing is never eaten.
4. **Broadcast `-14.00 LUFS` Audio Mix (`tools/mix_audio.py`)**:
   - Layer VO + licensed tension strings bed (`envato_investigation.wav`, voice-ducked `~20 dB` under speech, crossfading to hopeful strings/piano `envato_piano_orchestra.wav` on constructive welfare scenes) + dry Shot-List foley cues (low boom on frame 1, tick per stat tile, subtle metallic coin chime on payout tile, door-slam on contradiction merge, rubber-stamp thuds, `1 s` clock ticks + riser into map jump, final hit on closing line).
   - Two-pass FFmpeg `loudnorm` measurement (`I=-14:TP=-1.5:LRA=11`) + exact linear gain + `192 kHz` oversampled true-peak `alimiter=limit=0.841` -> verify `-14.00 ± 0.1 LUFS`.
5. **Live Production Board (`board/server.py` + `board/index.html`)**:
   - Always start the live HTTP board (`1 s` auto-refresh, `Cache-Control: no-store`) showing overall progress ring, real-time FPS & ETA countdown, **9 clickable `1080×1920` scene screenshots** rendered upfront in parallel batches of 3 (`Promise.all`), pipeline task cards, and inline `<video>` players as each MP4 finishes.
6. **Standard Deliverable Package (`out/`)**:
   - `DSK_AloorWaqf_Reel_<Lang>_v1.mp4` (Master, captions burned in)
   - `DSK_AloorWaqf_Reel_<Lang>_30s_v1.mp4` (Cutdown: Scenes 1, 2 [drop `"This is not development"`], 3, 5, 9 + End Card, captions burned in)
   - `DSK_AloorWaqf_Reel_<Lang>_Clean_v1.mp4` (Clean master, no burned captions)
   - `DSK_AloorWaqf_Reel_<Lang>_v1.srt` & `..._30s_v1.srt`
   - `DSK_AloorWaqf_Reel_Cover_v1.png` & `..._<Lang>_Cover_v1.png` (`1080×1920` PNG, title + portrait safe inside middle `1080×1440`)
   - `CREDITS.md` (music/SFX/font licences + ready-to-post Instagram/Facebook, WhatsApp, and `<280 char` X copy).
