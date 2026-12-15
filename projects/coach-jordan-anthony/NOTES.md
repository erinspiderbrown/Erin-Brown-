# Coach says JJ can beat Jordan Anthony (follow-up, Dec 15, 2026)

**Title:** Coach Says He Can Beat Jordan Anthony… Then He Ran 6.83 & Lost
- Alt 1: He Ran 6.83 and Took 2nd… Now He's Beating the 6.41 World Champ? 😂
- Alt 2: "Don't You Ever Go Against This" – Jordan Anthony vs JJ, Part 2

**Caption:** Coach Says He Can Beat Jordan Anthony… Then He Ran 6.83 & Lost #jordananthony #trackandfield #60m #sprinter #trackcoach
Photos: L'Équipe · Video: HYPEBEAST · Results: World Athletics, MileSplit

Exports: `exports/coach_jordan_anthony_tiktok.mp4` (1:52, 88 MB, SSIM 0.984 vs master), upload copy with cover
`exports/coach_jordan_anthony_social_hq.mp4`, covers `exports/thumbnails/coach_jordan_anthony_thumb{,_3x4}.jpg`.

## Owner's order (Dec 15) and how it was cut
1. "Don't you ever go against this shit!" with the wizard image below in the split. The whole image is visible
   (contained, 1080x953 on a blurred fill of itself; no crop or zoom, so its top and bottom text both fit). Captions fitted to 920 px.
2. Vine boom right after "shit" (vidIQ sound library `boom-vine-01`, free), with a soft white flash on the image.
3. Coach: "I think you could beat Jordan Anthony" (top slot, FSRCNN-upscaled from the 720p original; bottom: L'Équipe photo of JA).
4. Netanyahu meme. **Not full-screen:** it's 576x394, and the 1080 rule keeps sub-1080 clips in the split, so it's in the
   top slot (upscaled from the original, checked at full res) with the coach clip under it.
5. Owner from "I might tell you a joke but I will never tell you a lie" on (pauses tightened; no pause is cut through a word).
6. At "like I said in my previous video": the Dec 12 TikTok (`jordan_anthony_jj_tiktok_hq.mp4` 95.35–100.78 s,
   "6.9, 6.8, 6.8 on a great day") full-screen with its own captions (new captions switched off there), tagged
   "FROM MY LAST VIDEO". The owner's repeat of the line (main 56.3–58.9) is dropped.
7. Owner from "He went out there and had a great day" to "Bottom line", then the WHO WINS THE 60? poll.

## Facts on screen (checked)
- Jordan Anthony 6.41, world indoor 60 m champion, Toruń 20 Mar 2026 (WL); USATF Indoors 1 Mar 2026: 6.45 1st, Bromell 6.47, Lyles 6.51.
- 2025–26 60 m list (owner's World Athletics screenshots): **6 races under 6.50** (6.47, 6.49, 6.43, 6.45, 6.43, 6.41).
  Owner said "about 5 times"; the card shows 6.
- Tyson Invitational, Fayetteville, 13 Feb 2026: 6.43. H2H vs Bromell 3–1 (from the Dec 12 project).
- J Johnson Jr's latest 60 m: owner's MileSplit screenshot (NYC Parks meet): 1 Noah Grant 6.77, **2 J Johnson Jr 6.83**,
  3 Dominic Inzerilla 6.91. The screenshot doesn't show the meet name/date, so the card says "NYC PARKS MEET · DEC 2026".
- Matchup card: 6.41 (gold) vs 6.83 (2nd), gap 0.42 s.

## Where the voiceover differs from the record (not put on screen)
- "6.43… faster than or equal to both of those guys' PRs": the World Athletics head-to-head shows Bromell ran 6.42 at
  Clemson in 2023, so 6.43 isn't faster than Bromell's best. No graphic makes that claim.
- "Before he ever raced him he went to Arkansas… ran 6.43": Bromell was in that Tyson race (6.53), per the same head-to-head.

## Build
`build_aroll.py` (A-roll + captions) → `make_wizard.py 3.43 4.2` → `make_plan.py` → `python3 gfx.py` → `upscale_broll.py`
(FSRCNN for every cropped 1080p/720p window) → `python3 ../../editor/future.py plan.json`.

## Posted (Dec 15, 2026, standing approval)
- TikTok "Erin Spider Brown": delivered, public (no URL returned)
- YouTube Short (public): https://www.youtube.com/watch?v=SlmZBZOm9sw
- Instagram @e.diamondz trial reel (SS_PERFORMANCE): https://www.instagram.com/reel/Dg9GJtgOlvR/
- Facebook Page E.Diamondz reel: video id 1173318095280522
- Dropbox /TikTok Exports/: coach_jordan_anthony_tiktok.mp4 + both thumbs (content_hash verified)
