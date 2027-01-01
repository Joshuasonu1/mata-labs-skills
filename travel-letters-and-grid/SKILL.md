---
name: travel-letters-and-grid
description: Make personal travel Instagram posts from raw footage - a beat-synced reel where a place name fills with clips letter by letter then flies into fast cuts, and carousel videos where a thin grid draws over the photo and flickering squares reveal the next slide. Also fixes raw Insta360 .insv dual-fisheye clips. Use for travel reels, "2026 in 30 seconds" style, grid flicker carousel, or cutting a reel to a given song.
---
# Travel letters reel + grid carousel
Work on copies; source folders are read-only. Scripts here are worked examples: change clip names, word and paths.

## Beat-synced reel (letters_reel.py, beat_grid.py)
1. Convert the user's song to mono 22050 wav. Find the drop from kick peaks (<150 Hz), then `python beat_grid.py m.wav <from> <to>` prints beat length, first beat, BPM.
2. Count everything in beats: B(k)=round(k*period*30). Letters on beats 0,2,4,6,8, hold, zoom beats 14-16, full screen exactly on the drop (beat 16), then 1-beat and half-beat cuts, 8-beat ending with title and fade.
3. Start the song at drop - 16*period. Letter clips play in blended slow motion so none freezes; check each clip is long enough.
4. Verify: re-run beat_grid on the final audio and compare cut frames with kicks (aim under 1 frame, 33 ms).

## Grid carousel (grid_carousel.py)
`python grid_carousel.py A B|- out.mp4 seed` (names without .mp4, 1188x1486, 10 s+). 1080x1350, 10 s: clean 2.3 s, lines surface slowly with the TV look to about 6 s, then right-side squares flicker to the next slide. Last slide has no grid.

## Insta360 .insv
Lens halves are rotated. Fix before v360:
`split[a][b];[a]crop=iw/2:ih:0:0,transpose=1[l];[b]crop=iw/2:ih:iw/2:0,transpose=2[r];[l][r]hstack,v360=dfisheye:flat:ih_fov=204:iv_fov=204:...`
Trim to the steady part.

## Gotchas
- Never add `-map 0:v:0` next to a filter_complex output: the raw video becomes the first stream.
- Avoid children's faces and private moments by default.

## Grid reel, all clips of one place (grid_reel.py, 28 Dec 2026)
Feedback on the carousel: lines must NOT be drawn from the top or the side. They surface slowly from low to higher transparency in soft patches, with a TV look (small colour split, soft glow, slow bright band, faint scan lines), so the viewer wonders if they were always there. Then the flicker starts with one or two squares and spreads. Use this look for any new grid piece.
- `grid_reel_cut.sh` makes graded 1080x1920 shots s/01.mp4...; each must cover previous flicker + clean + fade + flicker frames, or it freezes.
- `python grid_reel.py 0 0 t.jpg check` shows one change; then render ranges in parallel and concat.

## 360 clips to steady vertical shots + four styles (1 Jan 2027, Japan reel)
- `eq360.py`: pipes an .insv as equirect frames; `flat()` crops a 1080x1920 view at any yaw/pitch/roll. `shots360_render.py`: keyframed yaw per shot, tracks shake on small frames, then corrects yaw/pitch/roll. hfov 58-70 looks natural.
- `four_styles_reel.py`: one shot library, four edits: Film Diary (Garamond italic, grain, light leaks, film date), Cinema (4:5 in black, yellow English + Japanese subtitles), Bold (Bebas, whip cuts, colour split, kanji), Scrapbook (taped prints, stamp). `python four_styles_reel.py <1-4> test` draws a sample strip; check that before a full render. Rename the files back to eq.py / shots.py when reusing (they import each other).
- Run at most TWO renders at once: three or more ran out of memory and left short clips without a clear error. Always count frames of every shot before joining.
- Look at every shot with people at larger size; family may appear in a "scenery" shot.
