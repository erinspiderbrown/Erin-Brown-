# Prime Michael Johnson in Today's Super Spikes: Could He Break 43?

**Title (TikTok / YouTube):** Prime Michael Johnson in Today's Super Spikes: Could He Break 43?
**Length:** 5:39, so it's #5minuteplus on TikTok. On YouTube it's a regular video uploaded **private**, which the owner then switches to **Members**.

## Build
- **Voice:** clone voice C (`vo_c/`, approved by the owner on Dec 15, 2026). `assemble.py` builds the voice timeline at −14 LUFS per part, adds music beds (`music/`) at −30 LUFS ducked under the voice, and outputs `work/audio_final.wav` at −14 LUFS.
- **3D scenes:** `3d/*.mjs` hold the scenes; `cues.py` writes their cue times to `3d/cues.json`; `3d/render_all.sh` renders them to `3d/out/`.
- **Top half:** `build_top.py` builds `work/top.mov` from the 3D scenes plus sharp photos, which are only ever downscaled. It also uses the 1080-wide Barcelona '92 photo, which needs no scaling.
- **Plan:** `make_plan.py` writes `plan.json`, then `python3 ../../editor/future.py plan.json` renders the edit.
- **Footage:** the Atlanta 1996 race footage is 960x720 SD, so it only goes in the bottom half with plain fit-to-slot scaling. Nothing was upscaled, and SD never goes full-screen.
- **Full-screen shots:** only sharp vertical photos (Johnson at the 2024 Laureus Awards, Bolt in Brussels 2013, van Niekerk in Brussels 2015).

## Fact fix in the approved VO
- **Part 6a:** the VO originally said 19.22 would be "da third fastest time ever". On the all-time list (Bolt 19.19, Blake 19.26, Bolt 19.30, Lyles 19.31), 19.22 would rank second, so that line was wrong.
- **Fix:** "Dat's da third fastest time ever" was cut out of the audio. The line now reads "…puts him 'round nineteen twenty-two. Faster than Lyles." No new generation was needed.

## On-screen facts (all from research.md)
- 19.32 (Atlanta, 1 Aug 1996), 0.34 off his own 19.66 from the trials; second 100 m in 9.20; gold Nike spikes "≈3 oz each" (Nike's claim); hamstring injury, missed the 4×400.
- 43.18 in Seville (26 Aug 1999): splits 11.10 / 10.12 / 10.44 / 11.52; broke Reynolds' 43.29 (1988); he was 31.
- Lyles' 19.31 (Eugene 2022): the board read 19.32, then 19.31; Johnson was on the mic for the BBC.
- 43.49 Olympic record (Atlanta); Bolt's 19.30 (2008) beat the 19.32 by 0.02, 12 years later; 30.85 for 300 m in 2000 was a world best at the time.
- Mason et al., PeerJ 2023, comparing times before and after super spikes:
  - men's 200 m: 0.40–0.54% faster (top 100), 0.95% (top 20);
  - women: up to 1.5%;
  - men's 400 m: no significant change.
- 400 m all-time: van Niekerk 43.03 (2016, before super spikes), Johnson 43.18, Reynolds 43.29, Ogazi 43.38 (2026), Kebinatshipi 43.39 (2026).
- **"OUR MATH · NOT A PREDICTION"** (labelled on screen):
  - 19.32 −0.5% = 19.22
  - 19.32 −0.95% = 19.14
  - 43.18 −0.5% = 42.96, which would be the first ever sub-43
- **Stat card "200 + 400 · same Olympics · Atlanta 1996 · the only man ever":** Johnson is still the only man to win both at the same Games. (Women who have done it: Brisco-Hooks 1984, Pérec 1996.)

## Interpretations to tell the owner
- **Seville 1999 (3a–3b):** there's no usable footage of the 43.18. The bottom half shows his Atlanta 1996 400, and the on-screen credit says so.
- **Kebinatshipi:** the photos and footage are from Tokyo 2025, where he won in 43.53. His 43.39 was run in Budapest in 2026.
- **"Sub 46" (5a):** his own PB claim is not shown on screen.
