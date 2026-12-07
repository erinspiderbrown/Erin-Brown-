# Marcelo Mantecon dives to win Nike Cross Nationals 2026 (owner's take, Dec 7, 2026)

**Title:** Marcelo Mantecon Dove to Win NXN by 0.018… Is That Cheating? (59 chars)

FUTURE style (`editor/future.py`): the owner's face on top (untouched apart from the vignette), B-roll on the bottom, a hard 50/50 split, plain white pop-in captions, checked stat pops and an end poll. Cover: the owner's race photo as a glowing card over the blurred dive photo (`cover/make_cover.py`).

## Sources
- `raw/talking_head.mov`: 4K, rotated to landscape, 1:27.7. Measured at −14.7 LUFS with a −4.2 dBFS peak, so **no clipping**.
  - Cropped 2430×2160 @ x=745 → 1080×960 (CRF 10).
  - Tightened to 1:23.3 (12 pauses cut).
  - Voice (`voice.py`): trimmed to −24, then the polish chain, then a static gain to −14.0 LUFS with a limiter. Peak −1.5 dBFS.
- `raw/clip_doc.mp4`: NXN/Nike's "The Rising Field" broadcast highlight, 900×720 (720 on the short side). It's used in the split as-is, with only the plain fit-to-slot scaling, and covers the race, the dive and the podium.
- `raw/clip_dad.mp4`: phone clip of him hugging his dad, 720×1280, in the split. The burned-in captions are framed out.
- **Owner's photos (1206 px wide):** the dive at the tape (1206×808), racing next to Hassan and Van Meerten (1206×1664), and the podium (1206×1542).
  - They're used in the split only. Under the sharpness rule, full-screen needs about 3000 px, so this video has **no full-screen takeovers**: nothing on hand was sharp enough.
- **Online:** the post-race interview with Hassan and McGovern from NXN's YouTube (1920×1080, `r5qfrNyBv5Y`, imported through vidIQ for free), cropped to Hassan, in the split.
- Dailymotion had nothing from this race.
- Nothing is upscaled.

## Facts on screen (checked)
- **Nike Cross Nationals 2026:** Glendoveer Golf Course, Portland, Sat **Dec 5, 2026** (MileSplit, LetsRun).
  1. Marcelo Mantecon, Belen Jesuit (FL), racing as Miami Havana, senior: **14:32.3**, a meet record.
  2. Abdinasir "Abdi" Hassan, Northfield (CO), junior: 14:32.3, **0.018 s** behind (timing feed 14:32.22 vs 14:32.24).
  3. Jack McGovern, Rockhurst (MO), junior: 14:40.0.
- **Old meet record:** 14:44.5, Aaron Sahlman (Newbury Park, CA), 2022. MileSplit says the top 5 all broke it.
- **Splits (MileSplit):** Hassan was 2nd at 1K and **1st at 3K (8:51.8) and 4K (11:46.3)**. Both ran the last 1K in 2:46.0.
- **Mantecon:** 4th at NXN 2025 as a junior. The NXN broadcast says no boy had ever run NXN five times before him.
  - A fan post on X lists his placings as 68th in 8th grade, 23rd as a freshman, 15th as a sophomore, 4th as a junior and 1st as a senior. Only the 4th and the 1st are confirmed by MileSplit, so only those go on screen.
- **The finish:** the broadcast says the line first showed Hassan winning, then the result was adjusted to Mantecon after the photo finish.

## Where the owner's wording differs
- **"He was winning the whole time, damn near":** Hassan led at 3K and 4K. The stat at "Abdi Hassan" shows that.
- **"Showed up in eighth grade… nowhere near the front":** this fits the broadcast's "fifth appearance". The 68th place comes from a fan post and isn't confirmed, so it isn't on screen.
- **"He broke the record out there too" (Hassan):** correct. Both ran 14:32.3, under the old 14:44.5.
- **"No rules broken":** no report mentions any protest or DQ. The result stood after the photo finish.
- **Captions:**
  - "Mantican" → "Mantecon"
  - "dies for the line" → "dives for the line"
  - "this is best finish" → "this is his best finish"

## Delivery and posts (Dec 7, 2026; auto-posted on all 4 platforms, using the social copy)
- **Exports:**
  - HQ: `exports/nxn_mantecon_tiktok_hq.mp4`, 1:26.2, 187 MB, SSIM 0.989, −14.0 LUFS, peak −4.0 dBFS
  - Social copy: `exports/nxn_mantecon_social.mp4` (the cover is the first 0.1 s)
  - Covers: `exports/thumbnails/nxn_mantecon_thumb.jpg` (3:4) and `_thumb_916.jpg`
- **Dropbox** /TikTok Exports/: the video and both covers, content hashes verified.
- **Instagram trial reel** (@e.diamondz, SS_PERFORMANCE auto-share): https://www.instagram.com/reel/Dgp4NbYhHf9/
- **Facebook Page** E.Diamondz reel: https://www.facebook.com/reel/2103678223624120/ (ready, no copyright matches)
- **YouTube Short** (@theerinbrowntv): https://www.youtube.com/watch?v=6CTj3RBnpTw
- **TikTok** (Erin Spider Brown): https://www.tiktok.com/@erinspiderbrown/video/7716609264659336462 (Public, comments on)
