# DSK Vox-Newspaper Layout Geometry & Pipeline Reference

Source project to clone for new reels:
`C:\Users\hello\.gemini\antigravity\scratch\dsk-aloor-waqf-reel`

## 1. Canvas & Component Coordinates (`1080 × 1920`, `30 fps`)

| Element | X / Width | Y / Height | Key Styling |
|---|---|---|---|
| `VoxBackdrop` | `0..1080` (`1080 px`) | `0..1920` (`1920 px`) | `#0D1C2E` (`#EDE8E1` on cream scene), `28 px` grid (`1px`), `28 px` inset `2px` `#E90878` frame (`48%` opacity) |
| `StageBox` / `PaperCard` | `x: 72`, `w: 936 px` | `top: 148`, `h: 910 px` (`148..1058`) | Pre-baked `vox_paper_ready.jpg`, `3.5px solid #E90878`, shadow `0 24px 54px rgba(0,0,0,0.48)` |
| `DSKSpeakerBar` | `x: 72`, `w: 936 px` | `top: 1086`, `h: 190 px` (`1086..1276`) | `#0D1C2E` (`#FFF` on cream), `3.5px solid #E90878`, `154×154` DSK portrait, `40 px` name, `26 px` MLC/BRS, 7 bars (`8 px` wide) |
| `CaptionsOverlay` | `x: 60`, `w: 960 px` | `top: 1336`, `h: 205 px` (`1336..1541`) | `rgba(13,28,46,0.94)` (`rgba(250,247,245,0.96)` on cream), `2.5px solid #E90878`, `54 px` font |
| `CoverGraphic` | `x: 68`, `w: 944 px` | `top: 260..1660` (`1400 px`) | Sits strictly inside middle `1080×1440` profile grid crop |

## 2. Reusable Scripts in `tools/`

- `tools/prep_dsk_portrait.py`: Removes baked 8×8 / 4×4 grey-white checkerboard backgrounds from white-kurta portraits using `4 px` spatial step energy (`|g - roll(g, 4)| > 6.2`) + neutral chroma + border flood-fill so white fabric stays 100% intact.
- `tools/bake_fast_vox_assets.py`: Pre-bakes `public/tex/vox_paper_ready.jpg` and `public/media/dsk_vox_bw.png` / `dsk_vox_color.png` (white inner stroke + `(+8, -7)` `#E90878` offset contour + drop shadow). Keeps 6-worker Remotion render throughput at `~23–25 fps`.
- `tools/analyze_vo.py` / `tools/analyze_vo_en.py`: Runs `faster-whisper` (`small`, `int8`, `word_timestamps=True`) + `-36 dBFS` quiet-interval detection.
- `tools/build_vo_edits.py` / `tools/build_en_pipeline.py`: Cuts sighs/breaths on zero-crossed cosine fades, outputs `-6.0 dBFS` processed VO stems (`vo_*_master.wav`, `vo_*_30s.wav`), generates `src/generated_data*.ts` with exact analytical word cues, and writes `.srt` files.
- `tools/mix_audio.py`: Builds `-14.00 LUFS` / `-1.50 dBTP` stereo `48 kHz` WAV masters with voice-activated ducking, Scene 6 sacred-phrase dip, Scene 8 hopeful bed crossfade, and Shot-List foley cues.
- `tools/render_all_reels.mjs`: Exports Cover PNGs, renders 9 beat stills in parallel batches of 3 to `out/paper/beat_1..9.png` while updating `board/tasks.json` and `board/beats.json`, then renders frames (`concurrency: 6`, `jpegQuality: 95`) and encodes H.264 MP4s (`-preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 256k -movflags +faststart`).
- `board/server.py` + `board/index.html`: Threaded Python HTTP live dashboard (default `127.0.0.1:8772`) polling `/status.json` every `1000 ms`, parsing `Rendered X/Y` from `build/render.log` to compute live FPS and remaining ETA.

## 3. Scene Vocabulary (9-Beat Courtroom Argument Structure)

1. **Hook**: Date badge + fast count-up (`0 -> 1,250.18`) with yellow marker wipe + rising B&W DSK cutout + Trim-Paths arrow + angled BRS-pink rubber stamp.
2. **The Land / Subject**: Framed aerial/archive photo inside top half of `PaperCard` (`1.00 -> 1.06` push-in) + kinetic headline below -> hard cut on punch word (`"land grab"` / `"لوٹ"`) to full indictment `PaperCard` with B&W DSK cutout.
3. **The Money / Numbers**: `2 × 2` tactile paper stat cards (`6px 8px 0 #162C46` hard offset shadow) dropping on each spoken figure; final payout card flips solid `#E90878` BRS Pink with white type + subtle metallic coin clink.
4. **The Contradiction**: Two tilted stacked `PaperCard`s (`-0.8deg` top `"IF ENCROACHERS"`, `+0.8deg` bottom `"IF LAWFUL"`) -> slam shut on merge cue into one full indictment `PaperCard` with DSK cutout + door-slam SFX.
5. **The Price**: Highlighted valuation plaque (`₹50 LAKH`) + DSK cutout + angled double-border `#E90878` `"CLEARANCE SALE"` / `"کلیئرنس سیل"` stamp + dry stamp thud.
6. **Sacred / Principle Beat**: Outer backdrop flips to warm paper `#EDE8E1` with calm `42%` architectural plate; `#162C46`-bordered `PaperCard`, slower `5 frames/word` centered kinetic headlines, zero stamps, music dipped `-14 dB`.
7. **The Timeline / Next Target**: Phase A — dark `#1F3A59` dossier inset with animated `11:48 PM` clock + missing-quorum boardroom schematic + pulsing `"QUORUM?"` badge (`1 s` clock ticks under). Phase B — tension riser into corridor schematic map where pin arcs from current site (`ALOOR`) to pulsing `#E90878` target (`RAIDURG?`).
8. **Constructive Alternative**: `2 × 2` `#162C46` blueprint cards (`6px 8px 0 #E90878` hard shadow) building on each spoken welfare item (`Schools`, `Hospitals`, `Skill Centres`, `Housing`) with bespoke geometric SVG line icons (never emojis); music crossfades to hopeful strings/piano.
9. **Final Demand + End Card**: Full-colour contoured DSK cutout (`dsk_vox_color.png`) + kinetic `"WITHDRAW THIS ILLEGAL RESOLUTION"` + solid `#E90878` trust plaque (`"WAQF LAND IS A TRUST. IT IS NOT FOR SALE."`) + source attribution holding `1.8–2.0 s` as music tail fades out.
