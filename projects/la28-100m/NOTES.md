# LA28 women's 100m: three rounds in one day (voice C, 5:50 cinematic)

**Title:** Women Run 3 Rounds of the 100m in ONE Day at the LA 2028 Olympics 😳
- Alt 1: LA28 Put the Women's 100m on Night One… All 3 Rounds in ONE Day
- Alt 2: Julien Alfred vs Sha'Carri vs Melissa: 3 Rounds, 1 Day, LA 2028

**Caption (approved by the owner, Dec 14):** Women Run 3 Rounds of the 100m in ONE Day at the LA 2028 Olympics 😳 #5minuteplus #LA28 #trackandfield #100m #olympics
- Cover-photo credit line (CC BY / BY-SA need it): Cover photos: Quejaytee (CC BY-SA 4.0), jenaragon94 (CC BY 2.0), Quintin Soloviev (CC BY 4.0) via Wikimedia Commons

**Export:** `exports/la28_womens_100m_hq.mp4` (5:48.7, 1080×1920 30 fps, −14.3 LUFS, CRF 20 slow, Git LFS). Covers: `exports/thumbnails/la28_womens_100m_thumb{,_3x4,_youtube_16x9}.jpg` (Alfred hero, Sha'Carri ring, Coliseum backdrop; `cover/cover.py`).
**Posted Dec 14, 2026 ~15:55 UTC (owner: "Post in 5 hours"):** YouTube (private, members switch pending) https://www.youtube.com/watch?v=82R6d_CchPs · Facebook Page reel video 1641899567156038 · TikTok "Erin Spider Brown" delivered (public) · Instagram trial reel https://www.instagram.com/reel/Dg702jvhPtz/
**YouTube (5+ min rule):** regular video (not a Short), uploaded PRIVATE with the 16:9 thumbnail; the owner switches it to Members in YouTube Studio.

## Build
- Voice C (owner's YouTube-chat clone): `parts.json` → `vo/` (all takes pass `accent_gate.py`) → `assemble.py` (voice, captions, music beds M1–M6 at −30 LUFS ducked, mix −14 LUFS).
- Top half: procedural three.js scenes in `3d/` (Coliseum fly-in, 1928→2028 timeline, Paris/Tokyo vs LA calendar, men vs women days, SoFi swap + 13 days of track, prime-time clocks, contenders board), rendered with `editor/three3d/render3d.js`, plus real race footage → `build_top.py`.
- Bottom half + full-screen takeovers: `make_plan.py` → `plan.json` → `editor/future.py`.
- Full-screen shots: 3D Coliseum rendered natively at 1080×1920, vertical SoFi clip (1080×1920, stadium only, from 13.5 s), vertical Essence clip (1080×1920). No landscape footage is used full-screen.

## Facts on screen (all in research.md)
- Day 1 Sat 15 July 2028, all three women's 100m rounds that day (World Athletics, 12 Nov 2025). Men: semis + final Sun 16 July.
- NBC ET times, subject to change: semis 8:43 pm (said "around 8:40"), final 10:45 pm ET = 7:45 pm in LA.
- Every Olympic women's 100m 1928–2024 ran over at least two days (Olympedia). Tokyo 2021: R1 Fri 30 Jul, semi+final Sat 31 Jul. Paris 2024: R1 Fri 2 Aug, semi 7:50 pm + final 9:20 pm Sat 3 Aug (local).
- Athletics runs the whole Games for the first time: 13 days, 15–30 July. SoFi hosts the Opening Ceremony and swimming → track week 1.
- Alfred 10.72 Paris gold (St Lucia's first Olympic medal); Jefferson-Wooden 10.61 Tokyo 2025 (100/200/4x100), 10.62 Budapest 2026; Richardson Paris silver (10.87 on screen); OR 10.61 Thompson-Herah, Tokyo 2021; Ashford 10.97 OR, LA 1984; Flo-Jo 10.49 WR, 16 July 1988; Coliseum 1932/1984/2028, capacity ~77,500.
- Quote attribution: the "visibility without fairness" letter came from Alfred's agent Henry Rolle (the voice says "her agent"). The "three hundreds in one day" line is from LA28's Janet Evans quoting athletes.

## Wording vs the approved script
- 7b "Well, here go da spotlight. Openin' day of da Olympics, in America" was dropped: it failed the voice gate on 13 takes. "First night" is already said in 1a and 6a.
- 4b, 8b2 reworded slightly, and 8b2 split into 8b2 + 8b3, so each take passes the gate. Same meaning.

## Frame-check fixes (Dec 14)
- The beIN Alfred clip (x93gljq) is an Opta text-panel package ("History Maker", "Amazing Alfred"): removed everywhere; replaced with Diario AS Paris parade footage (cropped clear of the broadcast scoreboxes at 856×760, FSRCNN-upscaled from the original to 1712×1520) and race footage.
- SoFi full-screen moved off the journalist's face/name banner.
- 3D timeline label "1928 → 2028 · 100 YEARS" moved to the top so it no longer collides with captions.
- future.py now closes finished shot decoders (the 102-shot render was OOM-killed).
