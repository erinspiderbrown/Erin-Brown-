# Cam Myers racing again in December (Dec 3, 2026)

**Title:** Cam Myers Just Won the Diamond League… Why Is He Racing in December? 🤔 (66 chars)

**First video in the v2 cinematic style for this chat** (owner chose it on Dec 1):
- Effect shots from `editor/cinefx.py` via `fx.json`:
  - parallax intro
  - 2026 season results card
  - Commonwealth silver parallax
  - last-race card
  - "December 11" title card
  - "LA 2028" title card
- A split screen whenever he's on camera, with no full-screen talking head and no punch-ins on his face.
- Cine captions: white phrases, with names and dates in gold Anton.
- Mostly hard cuts, with a whip, zoom or glitch at the act changes. No flash.
- No stickers. The only graphic is the closing poll.
- **No B-roll colour grade:** v2 calls for one, but the "no filters/looks" hard rule (Whelpton) wins. Only the effect shots carry cinefx's light built-in grade and grain.
- `build.py` gained the ported v2 cine captions (`caption_style: "cine"`) and `nograde` segments (no push/punch on finished effect shots).
- Cover: magazine-poster layout from the v2 rules (`cover/`, Playwright).

## Sources
- `raw/talking_head.mov`: 4K landscape (rotated), 1:15.5. **Hot take: −8.1 LUFS, peak +0.8 dBFS (clipping).** The hot-take fix repaired it (`adeclip`, trim, −14). Tell him: record a bit farther from the phone.
  - Cropped 2430×2160 @ x=705 → 1440×1280 (CRF 10).
  - Tightened to 1:11.9 (9 pauses cut). Final 1:13.1: HQ export 321 MB (SSIM 0.986, −14.0 LUFS). Social upload copy `exports/cam_myers_social.mp4` (cover as the first 0.1 s, CRF 17, 12 Mbps cap, 112 MB) because the platforms cap uploads at 299 MB.
  - Face: vignette only.
- **Owner's photos:** all about 1206 px wide, so all are under 1080 on at least one side or too small for full-screen. Upscaled from the originals with `enhance.py` (blend 0.6).
  - p1: Zátopek:10 poster. Shown in the framed layout (whole poster in a band, flag and Brussels photos above and below) so its text isn't cropped.
  - p2, p3: Brussels DL Final with Koech
  - p4: Commonwealth Games mile with Cheruiyot
  - p5: with the Australian flag and his silver medal
  - The cover cut-out uses p5 at its native size.

## Facts on screen (checked)
- **Born 9 June 2006**, so he's 20.
- **2026 season:**
  - Paris Diamond League 1500m: 1st in 3:28.00, an Oceanian record (Jun 28).
  - Prefontaine Classic Bowerman Mile: 1st in 3:46.06 (Jul 4).
  - Commonwealth Games, Glasgow, mile: **silver** in 3:55.26 (Aug 1). Kerr won gold; Cheruiyot was 3rd.
  - Diamond League Final, Brussels, 1500m: 1st in 3:30.14, ahead of Koech (3:30.18) (Sep 4).
- **Last race of 2026:** Ultimate Championship, Budapest, 1500m. 2nd in 3:29.68, behind Josh Kerr (3:29.35), on Sep 13.
- **Zátopek:10:** Friday 11 December 2026, Lakeside Stadium, Melbourne. His event isn't confirmed, so the cards show only the date and meet.
- **What's next:** World Championships in Beijing (Sep 2027), then LA 2028.

## Where the owner's wording differs
- **"Wasn't with all that early running / shows up March–April":** he races early. He ran US indoors every January–February (won the 2026 Wanamaker Mile). He also ran Zátopek in December 2024 (3000m win) and the Australian XC trial in November 2025. His big Australian outdoor openers are in March–April.
- **"Season ended a month or two ago":** his last race was Sep 13, about 2.5–3 months ago.
- **"Stress fractures":** none reported. His known setbacks are blackouts (put down to dehydration), illness before Tokyo 2025, and a medical withdrawal from World XC in Jan 2026. Nothing on screen claims an injury.
- **"Periodization":** no interview of his about it was found. That's the owner's read.
- Captions are censored: sh*t. "Getting rated" → "getting ready".

## Posts (Dec 3, 2026; auto-post, Instagram auto-share)
- YouTube Short (@theerinbrowntv): https://www.youtube.com/watch?v=c6AbOHCSB5o
- Instagram trial reel (@e.diamondz, SS_PERFORMANCE): https://www.instagram.com/reel/DgeEmWnPRtz/
- Facebook Page E.Diamondz reel: https://www.facebook.com/reel/1885605029224734/
- TikTok (Erin Spider Brown): vidIQ publication 6f181207-21b4-4280-89f6-6eb0cc939246 (Public, comments on). Processing when this was written.
- All four used the social copy `exports/cam_myers_social.mp4`.
- Dropbox /TikTok Exports/: HQ video + both covers, content hashes verified.
