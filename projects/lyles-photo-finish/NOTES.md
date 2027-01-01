# Lyles' 0.005 photo finish: 5-minute faceless TikTok (voice C, PHONE style)

**Title:** Noah Lyles Thought He Lost… Then the Photo Finish Said 0.005

TikTok caption: `Noah Lyles Thought He Lost… Then the Photo Finish Said 0.005 #noahlyles #kishanethompson #trackandfield #olympics #5minuteplus`
Credit line: "Photos: Wikimedia Commons (CC BY / CC BY-SA). Clips: news sources credited on screen."

## Build
`procvo_c.py` (voice-C parts) → `assemble.py` (voice + 4 real soundbites + music beds at −30 LUFS, ducked) → `gfx.py` (10 phone cards)
→ `build_top.py` → `make_plan.py` → `python3 ../../editor/phone.py plan.json`. Length 5:12.6, about 64% full-screen.

## Voice
- Voice C: Erin Brown Real, eleven_v4, stability 0.35, similarity 0.95, the "normal energy" tag. 35 parts.
- Every kept span passes `accent_gate.py` (`vo_c/gate_parts.log`).
- Parts that kept failing the gate were reworded with the same facts: 1a, 2c, 4b, 5a, 6a (split into 6a + 6a2), 8b, 8d. The final wording is in `parts_c.json`.
- Generated speed is kept (no atempo). Gaps are exactly 0.55 s, or 0.95 s between sections.

## Real soundbites (TikTok footage rights)
- After 1a: Lyles, beIN SPORTS USA (dm_x93im3y 10.40–20.12): "I did think that Kishane had that … respect deserves respect."
- After 1b: Thompson, beIN SPORTS MENA (dm_x93ihxe 47.90–57.10): "he came to me and said, hey man, I think you got it … I'm not even sure."
- After 2a: Lyles, IOC/Reuters presser (dm_x93iu96 137.86–144.66): "I didn't do this against a slow crowd or a field…"
- After 6a2: Lyles, beIN SPORTS MENA (dm_x93ihxe 6.30–30.42): lanes 4 and 7, "something said I need to lean", Ralph Mann's prediction.

## Facts on screen (all from research.md)
- Paris final, Aug 4, 2024, wind +1.0: full result 9.79 (.784) … 9.91.
- Spread from 1st to 8th of 0.12 s, the smallest in an Olympic or World 100m final (WA report).
- Reaction times for all eight (WA / T&FN).
- Places: Lyles last at 40 m (LetsRun), 7th at 50 m, Thompson leading at 50 m and 90 m (T&FN). The track card's gaps are **illustrative**, and it says so on screen.
- TR 18.2 torso rule text.
- OMEGA Scan'O'Vision Ultimate: "up to" 40,000 images per second (its maximum; the rate used in this race isn't published, as the card says).
- 0.005 s ≈ 5–6 cm ≈ 2 inches: **my own estimate** (speed × 0.005), labelled "Estimate" on screen.
- Ties: Barshim and Tamberi, 2.37, Aug 1, 2021. Phelps, le Clos and Cseh, 51.14, Rio 2016.
- Felix and Tarmoh, 11.068, June 23, 2012: run-off set for July 2, Tarmoh withdrew.
- Tokyo 2025 Worlds: Seville 9.77, Thompson 9.82, Lyles 9.89. Thompson PB 9.75, Kingston, June 27, 2025.

## Where the wording differs from the record
- "He had da slowest reaction in da field": Lyles' 0.178 was **joint** slowest with Tebogo. The card says "joint slowest".
- "Kishane foot crossed first": that's from the overhead image (NZ Herald, TIME). Only the torso counts.
- "a camera … can take up to forty thousand pictures a second": that's the camera's maximum, as he says ("can").

## Pictures to note
- `wc_felix_trials2008.jpg` (8c) is the 2008 Trials, not 2012. It's used as a general Felix photo.
- Card backgrounds use blurred Commons photos: Stade de France (Rmpb, CC BY-SA 4.0), Kalevan Kisat finish (Tuomas Vitikainen, CC BY-SA 4.0), Ricoh 1964 camera (Morio, CC BY-SA 3.0) and Felix 2021 (jenaragon94, CC BY 2.0). These are also credited in CREDITS.md.

## Export
- `exports/lyles_photo_finish_tiktok.mp4`: 5:12.5, 1080×1920, 30 fps, CRF 23 slow, 86 MB, SSIM 0.986 vs the master, −14.1 LUFS, audio copied.
- The repo's Git LFS budget is used up, so the CRF 20 `_hq` copy (137 MB, SSIM 0.989) is kept locally only, in `out/`.
- Dropbox: `/TikTok Exports/lyles_photo_finish_tiktok.mp4`, content_hash verified.
- The 86 MB file is also under Instagram's 100 MB cap.

## Posting
- Cover: `cover/make_cover.py`, a line-scan photo-finish design made at the owner's request ("make a … cinematic cover"). Saved as `exports/thumbnails/lyles_photo_finish_thumb*.jpg`.
- Upload copies with the cover as the first frame: `out/lyles_social_tiktok.mp4` (CRF 16, 357 MB) and `exports/lyles_photo_finish_social.mp4` (CRF 24, 92 MB).
- The owner asked for **TikTok and Facebook only** (Dec 24, 2026). Instagram and YouTube were not posted.
- TikTok "Erin Spider Brown", public, comments on: vidIQ post 5b492af1-fd62-4c17-a13e-044f3d82f6fe, status completed.
- Facebook Page E.Diamondz: reel video_id 3775693522585907, PUBLISHED.
