# Elsingi Kipruto: 13:08.74 in his season opener (Dec 6, 2026)

**Title:** Elsingi Kipruto Ran 13:08 Two Weeks After Winning NCAA XC 🇰🇪 (60 chars)

FUTURE style (`editor/future.py`), the second video in it after the marathon one:
- Face on top, B-roll on the bottom, a hard 50/50 split.
- Plain white pop-in captions.
- Full-screen takeovers on the owner's vertical photos.
- Stat pops for checked facts only.
- An end poll.
- Cover: the race photo as a glowing card (`cover/make_cover.py`).

## Sources
- `raw/talking_head.mov`: 4K, rotated to landscape, 1:14.0. Measured at −15.7 LUFS with a −4.3 dBFS peak, so **no clipping this time**.
  - Cropped 2430×2160 @ x=705 → 1080×960 (CRF 10).
  - Tightened to 1:05.1 (12 pauses cut).
  - Voice: trimmed to −24, then the polish chain, then a static gain to −14.0 LUFS with a limiter (it came in below −14). Peak −1.4 dBFS.
  - Face: untouched.
- `raw/clip1.mp4`: the owner's phone clip of the finish, **720×1280, which is under 1080**.
  - The 0–9.6 s range was cropped 720×640 above the burned-in "13:08.74 !!!! 😮😮" caption.
  - Real-ESRGAN upscaled it from the original to 1080×960 (blend 0.6). It's used in the split only.
- **Owner's photos:**
  - p1: 1206×2162, racing at BU
  - p2: 1206×1634, trophy portrait
  - p3: 1170×1740, results screenshot
  - p4: 1080×1350, TSR/BU champion graphic
  - All meet the 1080 rule. p1 and p2 were upscaled from the originals (blend 0.6) for the full-screen takeovers and checked at full size.
- **Online:** three 1920×1080 images from Louisville Athletics (gocards.com): an indoor race photo, the NCAA XC champion graphic and the regional graphic. They're used in the split and credited on screen.
- Dailymotion had no footage of him.

## Facts on screen (checked)
- **13:08.74**: he won the 5000m at the BU Sharon Colyear-Danville Season Opener, Sat **Dec 5, 2026**.
  - It's a PB (old PB 13:15.74) and a Louisville program record.
  - It's the **8th-fastest indoor 5000m in NCAA history** (Louisville, FloTrack).
- **The BU result:**
  - 2nd: Tayvon Kitchen (BYU), 13:11.15, so he won by **2.41 s**.
  - 3rd: Simeon Birnbaum (Oregon), 13:11.29.
  - 4th: Denis Kipngetich (Oklahoma State), 13:11.51.
- **NCAA DI XC champion**, Terre Haute, **Nov 21, 2026**: **28:27.7**, a course record. He won by **3.1 s** over Dismus Lokira (Alabama), 28:30.8.
- **NCAA indoor 5000m record:** Nico Young (NAU), **12:57.14**, Boston, Jan 26, 2024.
- **Age:** born Aug 19, 2005, so he's 21. He's a sophomore.

## Where the owner's wording differs
- **"Number eight fastest time in collegiate history in the 5K":** it's 8th on the **indoor** list. The stat says "indoor".
- **"Not even being the favorite":** it's shaky.
  - One preseason summary named him and Rocky Hansen as the two main favourites. Another preview called the race wide open.
  - He did lose twice this fall: 2nd at McNichols, and 3rd or 4th at Nuttycombe (sources differ).
  - Nothing on screen backs the claim; the captions keep his words.
- **"Win by a comfortable margin":** the margins were 3.1 s at NCAA XC and 2.41 s at BU, which is fair. Both are shown.
- **No meet or facility record:** Young's 12:57.14 was run at the same Boston venue.
- **Captions:**
  - "Elsinga Kiprudo" → "Elsingi Kipruto"
  - "applied building" → "at BU" (a best guess at an unclear phrase)
  - "13.08" → "13:08"

## Delivery and posts (Dec 6, 2026; auto-posted on all 4 platforms, using the social copy)
- **Exports:**
  - HQ: `exports/kipruto_1308_tiktok_hq.mp4`, 1:08.2, 127 MB, SSIM 0.990, −14.0 LUFS
  - Social copy: `exports/kipruto_1308_social.mp4` (the cover is the first 0.1 s)
  - Covers: `exports/thumbnails/kipruto_1308_thumb.jpg` (3:4) and `_thumb_916.jpg`
- **Dropbox** /TikTok Exports/: the video and both covers, content hashes verified.
- **YouTube Short** (@theerinbrowntv): https://www.youtube.com/watch?v=AGbsr8aTZKk
- **Instagram trial reel** (@e.diamondz, SS_PERFORMANCE auto-share): https://www.instagram.com/reel/DglpcYVh94Q/
- **Facebook Page** E.Diamondz reel: https://www.facebook.com/reel/1688740929319165/ (ready)
- **TikTok** (Erin Spider Brown): https://www.tiktok.com/@erinspiderbrown/video/7715992904476429581 (Public, comments on)
