# How to Run the Indoor 200 (The 4-Phase Race Model)

**Title:** How to Run the Indoor 200 (The 4-Phase Race Model)
**Caption:** How to Run the Indoor 200 (The 4-Phase Race Model) #track #trackandfield #200m #indoortrack #sprinter

Remix of the Break-21 video ("How to Break 21 Seconds in the 200 (The Race Model Nobody Teaches)", YouTube Short nCtqR-Iqg4w),
re-edited in the FUTURE style with indoor footage and new indoor race-model graphics. Owner's request (Dec 18, 2026): "repurpose
this video ... edit it a little bit different, add some slightly different things, maybe some different models, and name it how
to run the indoor 200."

## How it was built
- Source: the posted export `exports/break21_200_tiktok.mp4` (commit d1e11b3). The original raw talking head is no longer
  available (it came through an expired transfer link), so the face track is the **top 935 rows of that export, uncropped and
  unscaled**, plus a 25-row mirror pad to fill the 1080x960 slot (old captions started at y~940, so they are cut off).
  Old punch-ins on his face (3, from the first edit) are baked in.
- Voice: the export's audio, untouched (-13.2 LUFS, above -14, so no gain or limiter). It already carries the first edit's few
  quiet whooshes at its full-screen cuts, so the new renderer adds no sound at those cuts (`sfx: false`).
- Captions: `projects/break-21-200/words_final.json` (commit d44db5c), same timing.
- The first edit's 4 full-screen spans (0-5.2, 36.2-41.6, 63.3-66.3, 119.5-124.8 s; no face in the top half there) are covered
  by new full-screen shots: his 1080x1920 indoor clip (hook) and three full-screen model cards.

## New "models" (gfx.py; ovals are schematic, not to scale)
- ONE LAP: the indoor 200 is one lap, 2 turns + 2 straights, run in lanes all the way.
- FOUR PHASES: drive / chill / re-accelerate / home, landing on his words, coloured on an indoor oval.
- INDOOR 400 vs 200 (full): same four phases, 400 = 2 laps, 200 = 1 lap.
- THE INDOOR 200 MODEL (full).
- OUTDOOR vs INDOOR: outdoor 200 = 1 turn + 1 straight; indoor 200 = 2 turns + 2 straights.
- THE DRIVE: his 35 / 40 / 50 m, then his ~45 m.
- CHILL -> RE-ACCELERATE: **adaptation, flag to owner** - he says "the relay exchange zone ... coming off the curve" (an outdoor
  4x100 cue). The card shows that as the OUTDOOR CUE and gives the indoor equivalent as "COMING OFF TURN 2".
- THE RESULTS: his indoor 200s. HOME STRAIGHT: front-side mechanics. ALL OUT FROM THE GUN (full): the no-plan race, illustrative.

## Facts on screen (checked)
- 20.68 indoor 200 PB, Albuquerque, Feb 14 2025 (World Athletics).
- 20.79, The Podium, Spokane, Dec 9 2023 (TFRRS).
- Indoor 200 m is run in lanes throughout (World Athletics indoor rules).
- No other numbers are added; 35/40/45/50 m are his own words.

## B-roll
- Owner's Dropbox `/Indoor 200`: `Video Mar 03 2025` (1080x1920, full-screen hook + nothing enlarged), `Video Mar 02 2025`
  (720x1280, bottom half), 3 photos (2160x1440, 1440x1800, 1728x2160; bottom half only, all <3000 px so never full-screen).
- Left out: `Video Dec 15 2024` (444x782) and `Video Apr 03 2025` (628x360): too far below 1080p.
- Sun Belt Sports, 2016 Sun Belt Indoor Championships men's and women's 200 m finals (Dailymotion, 1280x720, timing bar cropped
  off), bottom half only. See CREDITS.md.

## Cover
`cover/make_cover.py`: wordless. Him (Mar 2025 indoor race photo, native scale) cut out mid-stride over a glowing indoor oval in
the video's four phase colours; blurred indoor-track background (his other indoor photo). A seated spectator between his torso
and arm was removed from the cut-out.

## Posted (Dec 18, 2026)
- YouTube Short (public): https://www.youtube.com/watch?v=nNHNnn77VaY
- Instagram trial reel (SS_PERFORMANCE): https://www.instagram.com/reel/DhEfUVYBvsM/
- Facebook Page reel: video id 1481481657464789
- TikTok (Erin Spider Brown, public): delivered via vidIQ (no URL returned)
- Dropbox `/TikTok Exports/`: indoor200_tiktok.mp4, indoor200_thumb.jpg, indoor200_thumb_3x4.jpg (content hashes match)
