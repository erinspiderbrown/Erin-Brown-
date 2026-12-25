# Elastic sprinters (FUTURE style)

**Title:** Buff Sprinters Get Rolled… Why the Fastest Men Are Elastic ⚡

## Build
- Take: `raw/take.mov` (4K, 129.5 s) → crop → `tighten.py` → 114.07 s (34 pauses cut).
- Voice: −16.9 LUFS → one static +2.9 dB boost + peak limiter → −14.0 LUFS, −1.3 dBFS peak. No EQ/compression/NR.
- Render: `python3 ../../editor/future.py plan.json`.
- 3D/charts: `gfx/scenes.html` (three.js 0.160, rendered frame by frame in Playwright):
  spring (elastic energy), barbell (lift fast), track55 (60 m lane, legs go at 55 m), weights (3D bar chart), range (sub-10/20/44).
  Re-render: symlink `gfx/three` → `node_modules/three`, serve the repo root on :8765, run the `rend.js` driver.
- `future.py` gained `nograde: true` per shot so rendered graphics skip the B-roll grade/scanlines.

## Facts on screen (checked)
- **0.086 s**: Usain Bolt's ground contact at max velocity (12.14 m/s), Čoh et al. 2018, *Kinesiology* 50(2):172–180 (Zagreb 2011 race).
- **Listed weights (chart):** Wayde van Niekerk 154 lb (70 kg), Christian Coleman 159 lb (72 kg, 2016 listing), Noah Lyles 170 lb (ESPN 2024), Letsile Tebogo 170 lb (77 kg, Tilastopaja). Labelled "listed weight"; listings come from different years.
- **Van Niekerk: first man ever sub-10 / sub-20 / sub-44** (World Athletics report, Mar 12 2016; Guinness). Since matched by Fred Kerley and Michael Norman, so the graphic says "FIRST EVER", not "only".
- Cover: 400 m world record 43.03 (Rio 2016).

## Where the wording differs from the record
- "Buff guys never amount to anything": opinion. Exceptions: Usain Bolt (listed 207 lb, 6'5") and Fred Kerley (205 lb) are heavy but tall.
- "150 pounds, 5'10"": the owner's target build, not a stat. Van Niekerk (154 lb, 6'0") is the closest elite example in the chart.
- No figure was found for Gout Gout that sources agree on, so he's left off the chart.

## Delivered (Dec 10, 2026)
- Export: `exports/elastic_sprinters_tiktok_hq.mp4` (114.1 s, 1080×1920/30, SSIM 0.991 vs master, −14.0 LUFS, −2.2 dBFS peak). Upload copy with cover: `exports/elastic_sprinters_upload_hq.mp4`.
- Dropbox `/TikTok Exports/`: video, thumb, 3:4 thumb; content_hash verified (3f37bea1…c40d, 32173df9…1141, 521d2b34…dcd9). The video went through an upload session: DROPBOX_SAVE_URL returned `invalid_url` for every video link today.
- YouTube Short: https://www.youtube.com/watch?v=rnKPwURQOYs
- Facebook Page reel: video_id 1705277338002994
- TikTok (public): https://www.tiktok.com/@erinspiderbrown/video/7717514684307344670
- Instagram trial reel (MANUAL): https://www.instagram.com/reel/DgwNSxjqngJ/
