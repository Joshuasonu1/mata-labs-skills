---
name: dsk-paper-reels
description: Make voice-over reels for Dr. Dasoju Sravan Kumar (DSK) in the "Paper" style sir liked on 27 Dec 2026 - warm crumpled paper, torn edges, black-and-white cut-outs with a pink outline, huge Anton numbers, yellow marker, navy caption band - from an AI or recorded voice file, in Telugu/Tenglish, English or Urdu. Use for any new DSK explainer or statement reel, or another language of an existing one.
---
# DSK Paper reels
Working folder with all pictures: `C:\Users\hello\Downloads\dsk mass reel\dsk_press_look` (work there; `scripts/` here is a backup). Grew out of the Aloor Waqf reel ([[dsk-vox-reels]]).

1. Time the voice: `alen.py` (forced alignment; run with flowforge-ai/backend/.venv python). Spoken numbers align badly because the model skips them; trust the words around them.
2. Copy `r2en.html`. One `scene(t)` per idea, then `tx` (word), `hl` (yellow marker), `slab` (slam label), `S` (cut-out/photo), `strap`. Every item lands on its spoken word. `MUTE=[a,b]` is the music stop at the rehook.
   Two languages with one layout: see `r1.js` + `r1te.html` / `r1en.html`.
3. `python st.py page.html _s.png 1,4,8...` draws a check sheet. Look for text under paper, labels left on the wrong photo, empty moments.
4. `bash mk.sh page.html prefix frames voice.wav "Name"` renders 30 fps in 3 parts (about 1 min) and builds sound: effects are placed from the movements, from the user's own sfx folder, plus the Investigation track. Then `bash lvl.sh prefix "Name"` sets about -14 LUFS.

Rules: "Dr. Dasoju Sravan Kumar", never Professor. No slash wipes, X marks or caption boxes. Photos when names are spoken, credited on screen. Source line with every number. Text between y 250 and 1520. Not the notebook look.

## Paper colour and Urdu (27 Dec 2026)
- Sir approved the GREY crumpled paper (`paper_grey.jpg`, from `vox_paper_ready.jpg`), not the light warm one. Compare the first still with the approved sheet before rendering.
- Urdu page: set `window.URDU=1` before `eng.js`. It mirrors the layout, uses Nastaliq at 0.65 size and keeps numbers left to right. Examples: `r1ur.html`, `r2ur.html`.
- Time Urdu voices with `alur.py` (romanised words). Keep Nastaliq lines about 220px apart and slabs narrow enough to miss faces.
- `#src` is a flex box: wrap two-line sources in one `<div>` or the credit runs into the date.

## Speaker banner and Telugu script (27 Dec 2026, chosen by the user)
- Every DSK reel: banner option C, `ban.css` + `ban.js` (DSK cut-out photo, name, role, live voice wave, whole video). Wave data: `python wvgen.py voice.wav wv_x.js`. Urdu flips it.
- Telugu versions use Telugu letters, never Roman. Headings Ramabhadra (ascent-override 100%, descent-override 75% or letters look cut), captions Nirmala UI Bold. Set `window.LANG='te'`.
- No separate name strap and no second big DSK photo; the closing scene shows the CM.
- `mkban.py` shows how a finished page is converted. Show a sample before redoing all videos.
- Never name a helper `wave.py`: it breaks `auto.py` (Python's own `wave` module).

## Lessons from Transfer Raj (2 Jan 2027)
- Working example with the navy template: `Downloads/dsk mass reel/dsk_transfer_raj` (`full.html`, `full2.html`, `HANDOVER - Transfer Raj.md`).
- When the voice says "Revanth Reddy", show his photo and hide DSK's banner photo and name. Never bring DSK's big photo in on "ముఖ్యమంత్రి గారు": he then looks like the CM. Hold the previous picture until the words end.
- Do not repeat the opening at the end. End on DSK full screen with name strap, and hold about 0.8 s after the last word so it does not sound cut.
- Props with no free photo: model in three.js (`prop2.html`), then print as a paper cut-out with `print_cut` from `cutp.py`.
- Render in 4 parts with `ren2.py`. Re-render only the part that changed, then join again.
- Check captions against the brief with a script, word for word. Level each voice line to -14 LUFS before joining.
