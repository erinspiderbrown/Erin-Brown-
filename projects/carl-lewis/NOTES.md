# Carl Lewis: "the full package" (Dec 2026)

**Title:** Carl Lewis Got Drafted by the Cowboys AND the Bulls… Without Playing

## Edit
- FUTURE house style (`editor/future.py`); plan from `plan_builder.py`.
- Talking head: 4K HEVC take, cropped to the 1080×960 top half, dead air cut by `tighten.py` (175.1 s → 169.3 s).
  - Voice: −16.1 LUFS in, peak −4.0 dBFS (no clipping), `polish` chain → −14.1 LUFS.
- Captions: "y 'all" merged to "y'all"; "own track performances" → "only track performances" (Whisper mishear).

### B-roll
- **Brut, "The Story of Carl Lewis"** (vertical 1080×1920). Used in the split, cropped [0,300,1080,960] so its logo and burned-in captions stay out.
- **1991 Tokyo Worlds 100 m (9.86 WR) broadcast** (960×720), used in the split.
  - This is the only race footage of the record. It's 720 lines, so it went in at the renderer's plain fit-to-slot scale with no upscaling (house rule).
- **NBC Palm Springs "Olympic Moment"** (720p), cropped clear of the ticker and logos.
- **The Star interview** (720p), used for the TV/interview beats.
- **Full-screen photos** (Wikimedia Commons, ≥ 2,000 px on the short side; see CREDITS.md):
  - Lewis with the Army Golden Knights
  - AT&T Stadium
  - the 1984 UPI photo of Jordan and Olajuwon (the 1984 draft class)
- **Not used:** three more Lewis photos (1984 trials ×2, 2011). Wikimedia rate-limited this session's IP (HTTP 429) for over 40 minutes. `plan_builder.py` uses them automatically if they're dropped into `broll/img/`.
- **3D (holo3d, rendered natively at 1080×1920 / 1080×960, so they're sharp full-screen):**
  - nine Olympic gold medals by Games
  - Olympic T&F golds leaderboard
  - 1984 NFL and NBA draft cards
  - franchise values
  - the career file

## Facts on screen (checked)
- **9 Olympic golds:**
  - 1984: 100, 200, long jump, 4×100
  - 1988: 100, long jump
  - 1992: long jump, 4×100
  - 1996: long jump
- **Leaderboard (IOC count):** Lewis 9, Paavo Nurmi 9, Usain Bolt 8, Ray Ewry 8, Allyson Felix 7.
- **8 world titles:**
  - 1983: 100, LJ, 4×100
  - 1987: 100 (after Ben Johnson's DQ), LJ, 4×100
  - 1991: 100, 4×100
- **9.86** 100 m world record, Tokyo, 25 Aug 1991.
- **Long jump:** 4 straight Olympic golds (1984–96).
- **Drafts:**
  - 1984 NFL Draft: Dallas Cowboys, round 12, pick 334, as a wide receiver from Houston (Pro Football Reference; one paper listed #333).
  - 1984 NBA Draft: Chicago Bulls, round 10, pick 208. In the same draft the Bulls took Michael Jordan 3rd overall.
- **Forbes 2026 valuations:**
  - Cowboys $17B: most valuable team in sports, #1 for the 20th straight year.
  - Warriors $13.5B: NBA #1.
  - Real Madrid $9.5B: soccer #1.

## Where the owner's wording differs from the record
- **"More Olympic gold medals than any other track and field athlete":** Lewis is **tied** for the most with Paavo Nurmi (9 each). His other line, "none of them have more", is accurate. The leaderboard graphic shows the tie.
- **"Linking with guys like Tupac":** I couldn't verify a Tupac connection, so nothing on screen shows it. It stays only in his captions.
- **"Million dollar checks for a race in the 80s" / "lifetime deals":** no checked figures, so no numbers on screen.
- **The drafts:** Lewis himself called them "ceremonial picks", and the Bulls pick was in the 10th round. The video says "drafted", which is true.

## Delivery (Dec 10, 2026)
- **Exports:** `exports/carl_lewis_tiktok_hq.mp4` (2:53, CRF 16, SSIM 0.991 vs the master, −14.1 LUFS) and `exports/carl_lewis_social.mp4` (cover as the first frame).
- **Covers:** `exports/thumbnails/carl_lewis_thumb.jpg` (3:4) and `carl_lewis_thumb_916.jpg` (9:16).
- **YouTube Short:** https://www.youtube.com/watch?v=pe8GLeUiROY
- **Instagram trial reel** (SS_PERFORMANCE): https://www.instagram.com/reel/DgwO2sDBBpz/
- **Facebook Page reel:** https://www.facebook.com/reel/1936523110564037/ (copyright check clear; still processing at the time of writing)
- **TikTok:** delivered by vidIQ; no post URL returned.
- **Dropbox `/TikTok Exports/`:**
  - Both covers saved, `content_hash` verified.
  - The video failed: DROPBOX_SAVE_URL returns `invalid_url` for the GitHub LFS URL and for a Google Cloud Storage URL alike (the same failure as on the hamstring video).
