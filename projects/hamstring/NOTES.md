# Hamstring tears: how I came back in 4 weeks (owner's take, Dec 9, 2026)

**Title:** Tore My Hamstring 10m From the Line… Back Racing in 4 Weeks (59 chars)

FUTURE style (`editor/future.py`), 5:02, cinematic: the owner's face on top, untouched apart from the vignette. The B-roll is mostly **native-resolution 3D holograms** rendered for this video, plus the real Derek Redmond footage.

## Sources
- `raw/talking_head.mov`: 4K HEVC, rotated, 5:05.7. Measured at −19.1 LUFS with a −4.3 dBFS peak, so **no clipping**.
  - Cropped 2430×2160 @ x=745 → 1080×960 (CRF 10).
  - Tightened to 4:58.5 (12 pauses cut; `tighten.py` now cuts frame-exactly in one low-memory pass).
  - Voice (`voice.py`): trimmed to −24, then the polish chain, then a static gain to −14.2 LUFS. Peak −1.5 dBFS.
- **3D B-roll** (`broll/r3d/`, 23 clips): rendered at their final size, 1080×1920 for full-screen and 1080×960 for the split.
  - Tool: a three.js + Playwright renderer. The source is in the session scratchpad and is described in CREDITS.
  - Anatomy: BodyParts3D meshes (CC BY-SA). It shows the hamstring muscles, the grade 1/2/3 tears, a proximal avulsion, the stretch during a sprint stride, and the fatigue readout.
  - Also: a 150 m rep with the pull at 140 m, the accel ladder (5 m ×5 → 10 m → 50 m → 100 m), a slow jog, the comeback timeline (week 0 → week 3 → week 4), the effort gauge, and a fibre rebuild.
- **Derek Redmond, Barcelona 1992** (Dailymotion `x91tl38`, 808×1440 vertical): used in the split as-is, cropped above the burned-in French captions.
- **Searched and found nothing usable:** Dailymotion turned up interviews and low-res clips. Other hamstring-injury race footage is on YouTube only (it can't be downloaded from the cloud).
- Nothing is upscaled.

## Facts on screen (checked)
- **Grades:**
  - Grade 1: a strain, with a few fibres damaged.
  - Grade 2: a partial tear.
  - Grade 3: a complete tear.
  - Source: Physiopedia, "Hamstring Muscle Strain".
- **Proximal avulsion:** the hamstring tendon pulls off the ischial tuberosity (the "sit bone"). This is what "falls off the bone" means.
- **Return time for grade 2:** "3–8 WKS", the typical range in sports-medicine guides (Physiopedia and others). Sources vary, and some say 4–8.
- **Recurrence:** "24%", from 14 of 58 athletes with grade II strains who re-injured in a cohort study (BJSM).
- **Derek Redmond:** tore his hamstring in the 400 m semi-final at the Barcelona Olympics, Aug 3, 1992. His father Jim helped him finish.
- **The stretch at top speed:** the hamstrings are longest when the leg reaches forward late in the swing phase. That is when most sprint strains happen. It's shown in the 3D stride, with no number on screen.

## Where the owner's wording differs or is unverified
- **"Grades one through 20":** there are 3 grades. The 3D shot shows 1, 2 and 3.
- **"Back within two, three weeks":** his own comeback was about 3–4 weeks. The typical range for grade 2 is 3–8 weeks, and that stat is shown so the video doesn't overpromise.
- **10.35 / 20.70 PRs:** these are his own numbers and couldn't be checked online, so they're only in the captions, not as a stat.
- **Slow jogs make it "forever doomed":** this is his opinion. Guidelines do use progressive sprinting in rehab, but recurrence has many causes. The poll asks the audience.
- **Captions fixed:**
  - "Aaron" → "Erin"
  - "excels" → "accels"
  - "grade too" → "grade 2"
  - "meeting" → "meet"
  - "10, 35 and 100" → "10.35 in 100"
- **His YouTube "Erin Brown hamstring recovery" video:** not found in his channel's RSS feed (only the last 15 uploads), so it isn't used. If he sends it, it can go in.

## Delivery and posts (Dec 9, 2026; auto-posted on all 4 platforms, using the social copy)
- **Exports:**
  - HQ: `exports/hamstring_tiktok_hq.mp4`, 5:02, 389 MB, SSIM 0.994, −14.2 LUFS, peak −2.5 dBFS
  - Social copy: `exports/hamstring_social.mp4`, 256 MB, max 7.2 Mbps so it stays under the 299 MB upload cap (the cover is the first 0.1 s)
  - Covers: `exports/thumbnails/hamstring_thumb.jpg` (3:4) and `_thumb_916.jpg`
- **Dropbox** /TikTok Exports/: both covers delivered, content hashes verified.
  - **The video is NOT in Dropbox yet.** `DROPBOX_SAVE_URL` now answers "invalid URL" for every GitHub LFS media link, including the NXN one that worked on Dec 7.
  - Download it from GitHub, or it can go through a Dropbox upload session later.
- **YouTube** (@theerinbrowntv): https://www.youtube.com/watch?v=bqN_0X59O0o
  - At 5:02 it's a regular video, not a Short (Shorts max out at 3:00).
- **Instagram trial reel** (@e.diamondz, SS_PERFORMANCE auto-share): https://www.instagram.com/reel/DgtxiE4tsqz/
- **Facebook Page** E.Diamondz reel: https://www.facebook.com/reel/1190337583556237/ (ready, no copyright matches)
- **TikTok** (Erin Spider Brown): delivered through vidIQ, but no link was returned.
