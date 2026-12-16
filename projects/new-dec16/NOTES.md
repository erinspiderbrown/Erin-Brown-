# They Flipped My Porta Potty at a Cross Country Meet… With Me Inside

Title (TikTok caption / YouTube): **They Flipped My Porta Potty at a Cross Country Meet… With Me Inside** (68 chars).

## Build
- Talking head `raw/take.mov` (4K, BT.709): crop + downscale to 1080x960, vignette only. Voice untouched (−13.2 LUFS, peak −3.5 dBFS). Tightened 6:40 → 6:19 (56 pauses).
- Guest punchline `raw/interview.mov` (owner's clip, 634x580) joined at the end in the top slot, +3.8 dB to match his loudness. **Below 720p**: it's enlarged ~1.7x to fill the top half and looks soft. Flagged to the owner.
- Captions: re-transcribed after tightening (word timing exact). Fixed Southlake, Neanderthal, Norbuck Park. Swears masked by future.py; the n-word masked as N****.
- `python3 gfx.py && python3 make_plan.py && python3 ../../editor/future.py plan.json`.
- Full-screen: only the 4K World XC hill (Bathurst) at "notorious, monstrous hill" and "mega hill". Everything else is bottom half.
- Owner photos (Roosevelt XC, 960x720 / 720x960) go in the bottom half as-is; photo3 (540x960) is too small and isn't used.

## Facts on screen
- Norbuck Park: Dallas city park, established 1929, 100.9 acres (Dallas Parks); named for Northwest Highway + Buckner Blvd (Lake Highlands Advocate, single source).
- Schools named are the ones he names (Southlake Carroll, DeSoto) plus his own school, Dallas Roosevelt.
- No B-roll of the actual incident exists; porta-potty tip-over clips are other incidents (storm/wind), used illustratively.

## Not posted yet
Per the owner's relayed Dec 15 rule (unconfirmed in this chat): wait for his own cover before posting. 6:37 long, so it's a regular YouTube video, not a Short.

## Export
- `exports/norbuck_porta_potty_tiktok_hq.mp4` (LFS, 400 MB, CRF 20, SSIM 0.984 vs master, −13.3 LUFS, 6:37).

## Posted (Dec 16, 2026), with the owner's own cover ("PORTA POTTY FIGHT")
- TikTok: https://www.tiktok.com/@erinspiderbrown/video/7719905040751774989
- YouTube (regular video, 6:37, uploaded **private** pending the members-only decision): https://www.youtube.com/watch?v=wXSn5Vkc8pI
- Facebook Page reel: video id 4645907482287621
- Instagram trial reel (SS_PERFORMANCE): https://www.instagram.com/reel/DhA2GD3Bnk0/ (~100 MB copy (1.75 Mbps two-pass) because vidIQ caps Instagram at 100 MB)
