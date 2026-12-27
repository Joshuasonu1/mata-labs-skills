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
