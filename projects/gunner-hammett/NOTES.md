# Gunner Hammett TikTok (FUTURE style)

**Title (YouTube Shorts):** Gunner Hammett Is 14… and Already Chasing Quincy Wilson

**Cover:** `exports/thumbnails/gunner_hammett_thumb.jpg` (3:4) and `gunner_hammett_thumb_916.jpg` (9:16): owner photo 3 as a glowing card, "AGE 14 · 500 M / 1:04.97".

**Export:** `exports/gunner_hammett_tiktok_hq.mp4` (1080×1920, 30 fps, CRF 16) and `gunner_hammett_tiktok_social.mp4` (cover as the first 0.1 s).

## Build
- Voice: `voice.py` (house polish chain + hot-take fix, −14 LUFS). Face: 4K take cropped to 1080×960, CRF 10; `tighten.py` cut 12 pauses (91.1 s → 86.75 s).
- Plan: `make_plan.py` → `plan.json` → `python3 ../../editor/future.py plan.json`.
- 3D: `editor/holo3d` scenes `race500` (indoor 500 m, Hammett vs Wilson's December mark) and `ghost800` (8th-grade/age-14 800 m marks of Miller, Lutkenhaus, Hammett). Both are labelled MODELLED · NOT RACE DATA (even splits, not real race data).
- `editor/future.py` now takes `crop` on photos as well as video, and `nograde` per shot (used on the finished 3D renders).

## Facts on screen (all checked; sources in `broll/facts.md`)
- Lutkenhaus 1:53.59 as an 8th grader (Nike Outdoor Nationals 2023).
- Hammett 1:54.45 as an 8th grader (NB Nationals Outdoor, June 2026, championship race).
- 500 m: 1st, Virginia Beach HS Opener, Dec 12, 2026, Virginia Beach Sports Center, 1:04.97 (2nd Colten Smith 1:05.27, 3rd Isaac Richardson 1:05.39). #1 US freshman (US #1 overall: Khaleek Evans 1:04.01).
- Quincy Wilson 1:00.22, 500 m US HS record (Feb 28, 2026).
- Hammett 2:00.69 at age 12 (NB Nationals, June 2024); 600 m 1:23.98, 13-year-old age-group world best (VA Showcase, Jan 2026); 400 m PB 50.14 (NB Nationals 2026).
- Brandon Miller: 1:51.23 at 14 (AAU JO, Aug 3, 2016); PB 1:42.19 (London DL, July 18, 2026); 2025 best 1:43.14.

## Where the script differs from the record (tell the owner)
- **Wilson's 1:04.94 is unconfirmed.** It only appears in the Runnnsphere graphic ("age group record in December"). Likely his Dec 2022 freshman opener, but those results are paywalled. On screen it's credited "PER RUNNNSPHERE".
- **B. Miller didn't run 1:49 in middle school.** His best at 14 was 1:51.23; his first 1:49 (1:49.87) came at 15, in high school.
- **"1:42 last year, 1:41":** Miller's 2025 best was 1:43.14. He ran 1:42.19 in 2026 and has never run 1:41.
- **Lutkenhaus's "middle-school record"** isn't an official record; 1:53.59 is his 8th-grade best.
- The 1:54.45 came in the high-school championship race at NB Nationals, while he was in 8th grade.

## Media flags
- No free footage or photos of Gunner exist beyond the owner's. The meet clip is 720×900 (split only). Owner photos are 1206 px wide with burned-in graphics, so they're used as crops in the split only.
- A clean, high-res photo of Gunner (no overlay) would make a better cover.
- Wanted footage list: `broll/footage_wanted.md`.

## Posts
- YouTube Short (public): https://www.youtube.com/watch?v=aZiKJ0fV3F0
- TikTok: https://www.tiktok.com/@erinspiderbrown/video/7719376119052373261
- Facebook Page reel: https://www.facebook.com/reel/1879485333401697/
- Instagram trial reel: prepared (container 18655808818012738), NOT published. On hold after the owner's Dec 15 request (relayed from the "TikTok editing" chat) to supply his own covers before posting.
- Dropbox: `/TikTok Exports/gunner_hammett_tiktok_hq.mp4` and both covers, hashes checked.
