# TikTok editing: house rules

This repo holds the editing setup for the owner's TikTok sports/track videos. The tools are in `editor/` (see `editor/README.md`), and the house defaults are in `editor/style.json`.

## Hard rules
- **Length:** the final video is **at least 61 seconds** (1:01).
- **B-roll quality:** B-roll and photos must be **1080p or higher** on the short side. If something isn't, flag it to the owner and don't silently use it.
  - **No upscaling, ever** (owner, Dec 6, 2026, all videos, all chats; relayed from the "TikTok editing" chat and confirmed in this chat: "don't upscale the talking head video or none of the videos. Keep it the exact same. Maybe throw a vintage edit on it. And really, as long as the videos are 1080 or close to 1080p, they don't need any upscaling. Bottom line. Because it makes the video quality look lowered").
    - Never run `editor/enhance.py`, `upscale.py`, `upscale_fsrcnn.py` or any AI upscaler on the talking head, B-roll clips or photos. Use every source exactly as it is.
    - 1080p or close to it (e.g. 720×1280 vertical, 1280×720) goes in the bottom half of the split as-is, with only the renderer's plain fit-to-slot scaling. Crop with the plan's `crop` key, not a pre-processed copy.
    - Footage far below that (e.g. 360p) is left out, and the owner is told, instead of being upscaled.
    - Full-screen still needs sources that are sharp at native size (see the sharpness rule).
    - This replaces the Nov 23 upscale rules. The talking head gets only the dark-edge vignette.
- **Full-screen B-roll covers the whole 9:16 frame.** No letterboxing, blurred fill or blank space. Use `focus` to keep the action in the crop.
- **Use the owner's real voice with the approved light polish on every video.** The default is `voice_chain: "polish"` (owner, Nov 2026, after an A/B of his Felix/Tarmoh narration: "I like the way the voice sounds. Save that for all of my future videos").
  - The chain (in `build.py`): rumble filter below 60 Hz only, very gentle noise reduction (`afftdn nr=8`), soft de-ess, light 2:1 leveling. No EQ and no low cut: it measured *fuller* in the low end than the original.
  - **Hot phone takes** (owner, Nov 2026: "Why is the audio so loud of me talking and sound so echoed?"): his takes often come in around −10 LUFS and clip past 0 dBFS. `build.py` now repairs clipped peaks (`adeclip`) and trims the take to −24 LUFS *before* the polish, so the 2:1 compressor only touches peaks instead of squashing ~7 dB nonstop (which lifted the room echo). The static gain then brings it to −14. He approved this after the A/B in `projects/athlete-of-year/voice_before_after.mp3`. The render prints `voice input: … -> adeclip, volume before polish`.
  - Tell him when a take is clipping, and suggest recording a bit farther from the phone or in a softer room (rugs, curtains, a closet).
  - Don't make it stronger. Earlier, heavier processing (EQ, a 70 Hz+ high-pass, stronger noise reduction) made his voice "weird / muffled" and "took the bass out". Use `voice_chain: "original"` (untouched) only if he asks.
  - If you change anything in the voice path, send him a loudness-matched before/after (`projects/felix-tarmoh/voice_before_after.mp3` is the reference) before using it.
  - **Never turn the voice down below −14 LUFS.** A take that's already at or above −14 LUFS lands at −14 (the hot-take fix above); it's never made quieter than that.
    - One exception: if the take peaks right at 0 dBFS, it gets the minimum static trim to a −0.5 dBFS peak (about 0.5 dB, below audibility). ffmpeg's AAC encoder squashes full-scale audio (quieter, with crunch on the loudest words), and this headroom keeps the encode clean.
  - If the take is quieter than −14 LUFS, it gets one static volume boost up to −14, plus a peak limiter only in that case.
- **Full-screen shots must be sharp enough to monetize.** The owner rejected a soft opening shot.
  - A 16:9 1080p clip cropped to full-screen vertical gets enlarged about 1.8×, which looks soft. Don't use it full-screen.
  - Full-screen needs one of:
    - 4K landscape video (keep it at native 4K, don't downscale the intermediate)
    - vertical video at 1080×1920 or higher
    - a high-res photo (about 3000 px or more on the long side)
  - 1080p landscape clips go in the bottom half of the split only.
  - Check a full-resolution frame of every full-screen shot, especially the opening, before exporting.
- **Face look (owner, 18 Nov 2026): don't alter the talking head's quality at all.** He said: "besides the little darkened edges, don't alter the quality of the talking head video. It's already high quality and it doesn't need to be altered."
  - The only thing allowed on it is the dark-edge vignette (`vignette=PI/6`).
  - No sharpening (unsharp, cas), no denoise (hqdn3d), and no contrast, saturation, gamma or colour grade.
  - `build.py` drops any other filter put in `face_grade`.
  - This supersedes the older option-A cleanup (denoise, brighten, sharpen).
- **No filters or "looks" on the video** (owner, Nov 2026, on the Whelpton edit: "The filter that was put on this video is trash. Never do that again").
  - That edit used a custom `face_grade` (shadow-lifting curves, warm/cool colour shifts, a heavy off-centre vignette) plus `broll_grade: "cinematic"` (film colour grade).
  - Never use a custom `face_grade` or any `broll_grade` film look. Even if he asks for "cinematic", get cinematic from pacing, transitions, framing and photo push-ins, not a colour filter.
  - Only the vignette (see Face look above), which keeps his natural look.
- **B-roll shows the actual subject, never random people** (owner, Nov 2026, also on Whelpton).
  - Use footage and photos of the athlete being discussed: the owner's Dropbox clips first (he often adds the athlete's own training/lifting videos), then real photos of that athlete.
  - Photos of a star he name-checks (e.g. Usain Bolt) are fine.
  - No stock athletes, random meet/Olympic footage, other lifters or generic "sprinter" photos standing in for the subject. If there isn't enough, reuse the subject's clips with different framing and ask him for more.
  - If the subject's own footage shows numbers that contradict the script (e.g. lifts), show the real numbers and tell him.
- **Low-res clips of the subject:** flag them first (see 6b). Near-1080 clips go in the split as-is; far-below ones are left out. Never upscale (Dec 6 rule above).
- **Quality first** (owner, Nov 2026: "even the videos that were exported to Dropbox were very low quality … keep the quality really high"):
  - Intermediates: face crop and `tighten.py` at CRF 10 (24-bit audio); segments CRF 12; master `master_crf` 12 (style.json).
  - **Final export: x264 CRF 16, preset slow, no bitrate cap, audio copied** (`-c:v libx264 -crf 16 -preset slow -profile:v high -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart`). Big files go through Git LFS; don't squeeze to 100 MB or ~8 Mbps any more.
  - After changing the face source, clear the project's build cache (segments are cached by path, not content).
  - **Upload copy and colour (Dec 5, 2026):** the owner reported the talking head looking lower quality once uploaded (relayed from the "TikTok editing" chat; it matches the Face look rule).
    - Old cause: `social_cover.sh` capped the platform copy at 6 Mbps against his 36 Mbps take.
    - Now: CRF 16 with peaks up to 20 Mbps, keeping and tagging the master's colour matrix.
    - `future.py` and `vivid.py` read and write BT.709 and tag the output.
    - `punches` are ignored, so there are no punch-ins or shake on his face.
- **Export:** 1080×1920, 30 fps. Loudness is −14 LUFS, or louder if the owner's take is already louder (see above). Save finished edits to `exports/` and push them so the owner can download from GitHub. (Superseded: the old "under 100 MB, CRF 20 / 6–9 Mbps" export; see Quality first above.) Copy the audio (`-c:a copy`; the build writes 256k AAC) so the voice is never re-compressed.

## Style
(Older notes. Where they differ from the current house style, MANUAL below, MANUAL wins.)
- **Openers and tone (owner, Dec 6, 2026, all videos):** "Don't start with check it out. Just jump straight into it ... This video is somewhat glazing. Just started off with something like reading the race results."
  - No warm-up line ("Aight, so check it out", "lemme tell y'all", "y'all ain't ready"). The first words are the story.
  - Race videos open by reading the result: 1st, 2nd and 3rd with their times, then go into the subject.
  - Stay neutral, with no glazing. Say what happened, the losses and caveats included, and don't hype the subject.
- **Layout:** talking head on top, B-roll on the bottom most of the time, switching to full-screen B-roll for big moments.
- **Seam:** a clear separation between the face and the B-roll, but soft: `seam_style: "soft"` gives a clean edge with a soft shadow band and a faint 2 px hairline.
  - The face must **not** blend or dissolve into the B-roll; the owner rejected `"blend"`.
  - No bold or colored divider line either; the owner rejected the red line.
- **Transitions: viral-style, on every video** (`editor/transitions.py`; auto-picked by `choose_transitions` in `build.py`):
  - **Into full-screen:** rotate zoom-through, whip-pan (left/up) and spin.
  - **`hit` segments:** flash or camera shake.
  - **Out of full-screen:** whip-down, zoom, whip-right or glitch.
  - **Full → full:** whip or glitch.
  - **B-roll swaps inside the split:** a bottom-half swipe with motion blur; the owner's face never moves.
  - **Overrides:** force one per segment with `"transition": "whip:left" | "zoom" | "spin" | "glitch" | "flash" | "shake" | "swipe:right" | "cut"`. Set `split_swipes: false` for plain cuts in the split.
  - Keep them varied, never the same transition twice in a row. Motion blur peaks briefly at the cut so both shots stay sharp.
- **Captions:** word-by-word, all caps, Montserrat Black, sitting on the seam. Highlights alternate red `#E8231E` and yellow `#FFE11A`.
- **Sound effects: few, quiet, spaced out.** The owner dislikes random loud sounds mid-sentence. `build.py` and the `style.json` defaults enforce this:
  - **Off:** `graphic_sfx: false`, so graphics and animations make no sound (no thuds, pops, ticks or clicks).
  - **Off:** `hit_sfx: false`, so there are no bass hits. `"hit": true` on a segment only picks the flash/shake transition.
  - **Off:** `extra_sfx_on: false`. Risers and long cinematic hits are banned outright (`BANNED_SFX`), in any video.
  - **Kept:** a quiet airy whoosh on cuts into and out of full-screen (`whoosh_level` 0.24), with small pitch variation. B-roll swaps inside the split are silent.
  - **Spaced out:** at least `sfx_min_gap` (3 s) between sound moments, and never the same sound file twice in a row.
  - The render prints the kept sound list (`SFX: …`). Check it.
  - Don't turn any of these back on unless the owner asks.
  - (History: the owner first found every-cut whooshes repetitive, then found graphic and impact sounds loud and random, and risers too loud and drawn out.)
- **Numbers and stats** get animated data graphics (`type: "data"`: counter, compare, bars, line, ring); they're silent by default. Run `suggest_data.py` on the transcript to find every number.
- **No big text that just repeats the captions** (owner, 25 Nov 2026, after the Yaseen Abdalla video, which is the last one made this way: "I don't like on the videos where the subtitles are there and then they put like big subtitles just replicating the same subtitles on the screen. Take away that for all future videos").
  - No `slam` or `keyword` whose text is the words he's saying at that moment (e.g. "BE FULLY AFRICAN", "CRABS IN A BUCKET", "GOOFY", "BORN IN THE USA").
  - Big on-screen text must add something the captions don't: a checked number, a result, a place or a name (`board`, `data`, `pin`, `stopwatch`, `poll`, `podcast` badge, etc.).
  - This overrides the `slam`/`keyword` density in the Jane and Yohan Blake formats below: fill those beats with data graphics, B-roll changes and punch-in zooms instead.
  - Reconfirmed by the owner on 1 Dec 2026 for every chat. The word-by-word captions are the only text that says what he's saying, so there's no paraphrase either ("SEASON OVER", "IT'S OVER"). A `slam` is only for a checked fact ("4TH PLACE").
  - Before rendering, read every `slam`/`keyword` in the plan against the transcript and delete any that echo it.
- **Things being talked about** get motion graphics (`type: "motion"`):
  - `slam`: kinetic punch text with a yellow marker bar on the key word (`hi`), e.g. "BIGGEST LIE". This replaces `stamp` (owner, Nov 2026: the red stamps are "too cliche"); the build turns any `stamp` into a `slam` unless a plan sets `stamps: true`.
  - `keyword`
  - `pin`: a place
  - `calendar`: months or seasons
  - `stopwatch`: race times
  - `wind`
  - `spotlight`: circle and arrow on a person in full-screen footage
  - `poll`: comment-bait ending
  - `padlock`: paywall
  - `subscription`: streaming screen swapping services, ending on "subscription required"
  - `tv`: TV switching on
  - `flow`: three-step icon chain; set `times` to land each step on the word
  - `bubbles`: generic reaction chat bubbles. These are illustrative, never presented as real quotes.
  - `usmap`: states light up on a US map in time with the voice; `cross` puts a red X on a state
  - `birthday`: cake with number candles and confetti
  - `podcast`: mic badge with a live waveform naming who's talking, for guest podcast clips
  - `board`: records board; rows of `event`, `value` and optional `tag`, with `times` landing each row on the word
  - `track`: one lap of a track with a clock counting to `value` (open 400 times)
- **Never invent data.** Don't fake stats or poll percentages. If a value is interpreted (e.g. "23 mid" → 23.5), say so to the owner.
- **Punch-in zooms** on the talking head for emphasis (`zooms`).
- **Animation clips are a standing request for future videos.** Plan short animated clips that illustrate what's being said, alongside the motion graphics. Examples: an animated track, a running-figure loop, a stopwatch or a globe spin.
  - Before each edit, list the animation moments you'd add and ask the owner to supply clips, or offer to generate them.
  - AI generation costs credits and the owner doesn't want an "AI look", so get approval first.
  - As of Nov 2026 the owner's Higgsfield account is on the free plan with 10 credits. Its 1080p models need the Basic plan or higher, and the only clips 10 credits cover are 720p, which breaks the 1080p rule. Until that changes, hand-build animations as `motion` graphics.
  - Clips go in as `type: "clip"` overlays: keyed with `key: "green"`/`"black"`, as alpha video, or full-frame as a B-roll segment.

## Current house style (owner, Dec 31, 2026): MANUAL (`editor/manual.py`)
**The primary editing style for every TikTok, in every TikTok editing chat.** It copies the videos the owner used to cut by hand (reference: tiktok.com/@erinspiderbrown/video/7699342145890651422). Owner, Dec 31, 2026, in the "TikTok editing 4" chat: "This is how my TikTok videos used to be edited when I would manually do them. I wanna go back to this style and this look. How they're edited now it's too AI looking, like it's putting sources on the screen. You can just tell those made by Claude … make the split screen more even like how you been doing, but other than that, make it more like this", then "Save this in all the TikTok chats". Relayed to this chat by that session and confirmed by the owner here (he picked MANUAL for the Athing Mu video, Dec 31, 2026). `editor/manual.py` comes from branch `claude/friendly-thompson-g86ri2`, commit 6e83984; example plan `projects/dec24/plan_manual.py` on that branch.
It replaces PHONE and everything below it, and overrides the Style section wherever they differ (captions, graphics, transitions, sound, credits). Plans can pre-crop any source with `crop: [x,y,w,h]` (drop burned-in captions and other creators' text). The hard rules (length, voice, talking head, no upscaling, sharp full-screen shots, export), fact-checking, titles, covers and posting still apply.
- **Nothing on screen except the footage and the captions.** No source credits, stats, labels, name tags, cards, article screenshots with design around them, polls, 3D models, motion graphics, HUD, grade or scan lines. Credits go in `CREDITS.md` and, where the licence needs it, the post caption; never on the video. A broadcast's own graphics inside real footage are fine; crop out other creators' captions and watermarks.
- **Layout:** talking head on top, footage below, an exact 50/50 hard split. Full-screen footage for stretches of a few seconds or more (his reference is about a quarter full-screen). Full-screen still needs sharp sources.
- **Captions:** three words at a time, all caps, Kumbh Sans 850 at 86 px, white with a black outline; the word being spoken turns yellow (#FFF000). No pop, bounce, glow or bigger key words. They sit just above the split and stay at that height on full-screen shots.
- **B-roll:** real footage and real photos of the subject, his own clips first. Hold one clip for 3–10 s or longer instead of cutting every beat. Photos are held still.
- **Transitions: high-quality, movie-style, on every video** (owner, Dec 31, 2026, for this chat and every TikTok chat: "incorporate transitions, high quality transitions, movie style transitions, sound effects that's not too repetitive, and transition noises"). This replaces MANUAL's original "plain hard cuts".
  - `manual.py` auto-picks them (`pick_transitions`) for any shot without a `trans`. Into full-screen: zoom-through, whip-pan (either direction) or film burn/light leak. Out of it: whip, camera flash, zoom or glitch. Full → full: whip, glitch, burn or flash. Inside the split, every other B-roll swap is a bottom-half `swipe` with motion blur (the face never moves); the rest are plain cuts. Plus one or two dotted wipes (`trans: "dots"`).
  - Never the same transition twice in a row. Motion blur peaks at the cut so both shots stay sharp. Force one with `"trans": "whip" | "whipl" | "zoom" | "flash" | "burn" | "glitch" | "swipe" | "dots" | "cut"`, or set `auto_trans: false`.
- **Sound:** his voice plus **transition noises** under the transitions (same Dec 31 instruction). Each transition gets a matching sound (whooshes for whips, a vacuum/speed whoosh for zooms, a shutter for flashes, airy wind for burns and swipes, a short digital tick for glitches), quiet under the voice (levels 0.16–0.26), with slight pitch and level variation. Never the same file twice in a row, least-recently used first, at least `sfx_gap` (1.6 s) apart; plain cuts are silent. No music, no risers, no impacts mid-sentence. The render prints the `SFX:` list; check it.
- Run: `python3 editor/manual.py plan.json` (plan keys in its docstring). Fonts: `editor/setup.sh` downloads Kumbh Sans.

## Previous house style (Dec 23–31, 2026, replaced by MANUAL): PHONE (`editor/phone.py`)
**No longer the default.** It was the primary style from Dec 23, 2026 (owner, after rejecting the FUTURE cut as "look[s] Claude asf. Do something different": "Much better editing save that style and just make it where a lot of the B roll comes out of the split screen and covers the full screen for future videos save this style in all my TikTok chats"). It replaces FUTURE. All hard rules, fact-checking, voice, no-caption-echo, posting and cover rules still apply. First video: `projects/new-dec23/` (Oregon / Kidali) on branch `claude/intelligent-goodall-ncqu05`; its cards (`projects/new-dec23/gfx2.py`) and cover script were copied here. Relayed to this chat on Dec 23, 2026 by the "TikTok editing 2" session and checked against that branch (commit b9289f6).
- Same plan format as FUTURE/VIVID, run with `python3 editor/phone.py plan.json`. Talking head top half (untouched except the vignette), hard 50/50 split.
- **Lots of full-screen B-roll (owner, Dec 23):** B-roll should often break out of the split and take over the whole frame (`"full": true`), not just at act turns. Aim for roughly 40–50% of the runtime full-screen, swapping between split and full every few shots. Full-screen still needs sharp sources (vertical ≥1080×1920, 4K, or a photo ≥3000 px): go find more of them, and render cards at 1080×1920 so they can go full-screen too. Lower-res photos/clips stay in the split. Captions drop to the lower third on full-screen shots; keep card content clear of y≈1380–1560.
- **No "Claude look":** no dark navy grid, cyan corner brackets, glowing Orbitron/mono HUD text, scan lines or colour grade. B-roll is shown as-is.
- **Cards look like real phone screens/objects**, light and native: Notes app list, iOS-style widget, Stopwatch app, Calendar month/event list, a printout with yellow highlighter and red marker circle, a red track with runner dots. Inter font (system `/usr/share/fonts/opentype/inter/`), small grey "Source: …" line. Checked facts only.
- **Cuts:** hard cuts with a short punch-settle zoom on the new B-roll (the face never moves). No scan/pixel/holo transitions.
- **Captions:** plain white words that pop in, Inter Display Black, mixed case (not ALL CAPS), thin black outline; key words slightly bigger.
- **Sound:** only a soft air swish into/out of full-screen, ≥4 s apart; everything else silent.
- **Credits:** small plain white Inter text, top-right of the B-roll, no underline.
- **Cover:** wordless; the subject cut out at native scale with a white rim over a real-object prop from the story (e.g. the marked-up printout) on a blurred photo, with grain (`projects/new-dec23/cover/make_cover.py`).

## Previous house style (Dec 5–23, 2026, replaced by PHONE): FUTURE (`editor/future.py`)
**This is the primary editing style for every TikTok** (owner, Dec 5, 2026, in the "TikTok editing" chat: "move this editing style to the primary editing style for these TikTok videos, push it into every chat"; confirmed directly in this chat with "Yes" after being told what it changes).
- **Replaces v2 cinematic** (below) as the default. The fact-checking, voice, no-upscale, sharpness, posting, title, NOTES and no-caption-echo rules still apply.
- **Background:** he rejected VIVID after one video ("Revert back to the original or do something futuristic") and approved the FUTURE test: "I like it. I feel like the overlay on the bottom shouldn't be as much. Don't make the transition noises too repetitive. Find other B-roll footage online that's relevant … that can sometime even take over the full screen."
- **Reference:** the first video is Anthony Ellis's marathon one (`exports/marathon_ban_tiktok_hq.mp4` on branch `claude/beautiful-maxwell-p138pb`). Its plan is `projects/marathon/plan.json`, and the full plan format is in the docstring of `editor/future.py` (shared with `vivid.py`).
- **Run it:** `python3 editor/future.py plan.json`.
- **Layout:** the talking head fills the top half (a 1080×960 intermediate) and the B-roll the bottom half. The split is exactly 50/50 with a hard edge: no band and no line.
- **Captions** (owner, Dec 5, 2026, relayed from the "TikTok editing 4" chat: "just make it regular white words that's popping up versus the futuristic colors and it glitching. I don't like that. That's doing too much"; "make them a bit smaller where they fit the full screen, because some of those are going outside of the frame"; to apply in every chat):
  - They sit on the lower part of his shot and never cross the split.
  - Plain white Montserrat Black, with a thin black outline and a soft drop shadow. Each word pops in with a quick scale-up.
  - Key words are only slightly bigger and stay white.
  - No decode or glitch, no glow, no coloured or gradient fill.
  - Sizes: 58/68 px in the split, 52/60 px on full-screen shots. A line is scaled down to fit 920 px so it never leaves the frame.
- **Bottom overlay, kept light:**
  - A gentle cool grade (colour 0.9, faint blue shadows) on the B-roll only, with very faint scan lines and small thin cyan corner brackets.
  - No REC timer or other HUD clutter.
  - The owner approved this cool B-roll look as part of FUTURE; it's the one exception to "no filters or looks". The face is still untouched except the vignette.
- **Transitions:** scan line, pixel dissolve and hologram flicker, with plain cuts mixed in.
- **Sound effects:** for FUTURE videos this replaces the whoosh-only rule.
  - The synth set: sweep, data chirp, holo pad, glass ping, air swish and low pulse, chosen per transition.
  - Never the same sound twice in a row, at least 4 s apart, and every third split transition silent.
  - Keep them quiet under the voice, and never put risers or impacts mid-sentence.
- **Voice:** `future.py` uses the face file's audio as-is. Run the take through the house `polish` chain and the hot-take fix (build.py's voice path, −14 LUFS) before building the 1080×960 face file, and check the loudness afterwards.
- **Full-screen takeovers:** a shot with `"full": true` fills the whole frame.
  - Only for a sharp vertical video or a high-res photo (the sharpness rule still applies).
  - Captions drop to the lower third and stats move up.
  - `"crop": [x,y,w,h]` pre-crops a source, e.g. to drop burned-in news captions.
- **B-roll:** find real, relevant footage online for what he talks about.
  - Sources: Dailymotion news clips (search API + yt-dlp, best height) and Wikimedia Commons photos. It must show the actual subject (the B-roll subject rule).
  - Credit sources on screen (a small mono credit, top-right of the B-roll) and in `CREDITS.md`.
- **Stats:** a plain white number in the caption type (no decode or glow) with a mono label and sub-line, low on the B-roll half and off faces, fitted to width. Checked facts only, and never text that repeats his captions.
- **Cover:** the subject's photo as a glowing card (or a clean cut-out) over the blurred scene photo, with an Orbitron headline (`projects/marathon/cover/make_cover.py`).
- **Fresh machine:** `setup.sh` fetches Orbitron (still used by the cover) and IBM Plex Mono. VIVID (`editor/vivid.py`) was rejected and is kept for reference only.

## Previous default editing method (superseded by FUTURE, Dec 5, 2026): the v2 cinematic style (owner chose it for this chat on 1 Dec 2026)
The owner said viewers called the old edits "regular Claude editing" with "stickers slapping on the screen" and asked to go "higher and more complex". He approved the Gift Bright test (`projects/gift-bright/`, `exports/gift_bright_v2style_test_hq.mp4`) and chose this style for the next video. **Use it for every video unless he asks for the old one.** It overrides the sticker-density and split-screen parts of the Yohan Blake method below; the fact-checking, story-arc, sound and voice rules still apply.
- **Layout (owner, Nov 17, 2026):** full-screen B-roll, FX shots and cards for the big moments. **Whenever it's back on the talking head, it's a split:** face on top, a high-quality photo or video underneath. No full-screen talking head (the `"face"` segment type exists but isn't used). Near-1080 footage stays in the split as-is (never upscaled); render FX of it at `"frame": [1080, 960]` in `fx.json`.
- **FX shots** (`editor/cinefx.py`, driven by a project `fx.json`; each renders a finished 1080×1920 clip used as a `"nograde": true` full segment):
  - `freeze_pop`: the action freezes, the athlete is cut out with a white outline and glow, the background darkens and drifts, and the name/time sits above or behind them, with a gold sub-line.
  - `text_behind`: per-frame cutout, so a big title sits behind the moving athlete.
  - `parallax`: 2.5D push on a photo (athlete layer and background move separately); `subj_scale` < 1 leaves room for a title above the head.
  - `ramp`: real time into motion-interpolated slow motion.
  - `map_africa` (or similar maps): countries light up on the spoken word.
  - `progression`: numbers card (e.g. age 14 → age 15), times count **up**.
  - Keep titles clear of the head (check a frame); titles go above or behind the subject, never hidden.
- **No stickers:** no stamp/keyword/board/poll graphics by default (`"graphics": []`).
- **Captions:** `"caption_style": "cine"`: clean white Montserrat ExtraBold phrases that build word by word; key words (names, places, times, the punchline) in `caption_emph` punch in bigger in Anton gold (`caption_accent` `#FFC83D`). Lower third on full-screen shots, on the seam in the split; `cap_y` per segment moves them off on-screen labels.
- **Grade:** B-roll gets `broll_grade` (gentle contrast, warm highs, cool shadows, light vignette, **light** grain only: heavy grain turns to mush after TikTok's re-encode). The owner's face is never touched beyond the vignette: no unsharp, no grade (see Face look).
- **Transitions:** set per segment, mostly hard `cut`s, with a whip, zoom or glitch at act changes. No flash on every full-screen cut (`"flash": false`).
- **Sound:** the voice is untouched. Only a couple of quiet hits (via `meme_sfx`), on the freeze frames.
- **Adopted here on 1 Dec 2026:** the owner chose "Switch to v2 cinematic" for this chat. `editor/cinefx.py` and `editor/social_cover.sh` were copied from branch `claude/intelligent-goodall-ncqu05`.
  - Its `build.py` support (`caption_style: "cine"`, `nograde` segments, `broll_grade`, per-segment transitions, `flash: false`) still has to be ported from that branch. Do this on the next video and test it on that render.
  - Keep this branch's own tools while porting: `enhance.py` (upscale blend), `freeze.py` and the voice chain.
  - The no-repeated-captions rule above still applies to every FX title and card. Checked-fact boards and the end poll stay allowed when they add a number, date or result.
  - Covers: the magazine-poster style from that branch replaces the photo + red-bubble cover for new videos.

## Previous reference format (superseded by v2 above): the Jane Hedengren edit
**Start every new TikTok from this one** (owner, 15 Nov 2026: "I like the way that was edited. We're going to save that format and continue to grow from there").
- **Files:**
  - Plan: `projects/jane-hedengren/plan.json`, generated by `plan_builder.py`.
  - Notes: `NOTES.md`; also `CREDITS.md` and `footage_wanted.md`.
  - Export: `exports/jane_hedengren_tiktok_hq.mp4`.
  - Cover: `exports/thumbnails/jane_hedengren_thumb*.jpg`, made with the `thumb_short/` tool.
- **What it is:** the Yohan Blake method below, applied to a ~1:10 hot take.
  - **Freeze-frame pop-outs** introduce each person: the subject with a yellow glow, the rival with a red glow.
  - **Full-screen** at about 5 turns (hook, rival, the twist, "top runner now", payoff), with `hit` on the 2–3 biggest.
  - **`slam`s** on the punchlines.
  - **`board`s** for the evidence: results top 3, records, the season so far.
  - A **`poll`** ending.
  - Auto-picked viral transitions.
  - The `polish` voice chain with the hot-take fix.
  - Default face cleanup only, **no filter**.
  - Real photos of the actual athletes (Commons), and every number checked.
  - The NOTES list where his wording differs from the record.
  - CRF 16 HQ export.
- **Growing from it:** keep this structure and density. Change one thing at a time when he asks, and record each change here so the format keeps evolving from Jane, not from older edits.

## Default editing method: the Yohan Blake edit
**This is the default way to edit every TikTok from now on.** The owner called `exports/yohan_blake_tiktok.mp4` "perfect" and "probably the best video". Its plan is `projects/yohan-blake/plan.json` and its notes are in `projects/yohan-blake/NOTES.md`. Copy its structure, pacing, graphics and transitions unless the owner asks for something different.
- **Graphics and transitions:** the owner said both were "on point". Keep the same mix and density:
  - The auto-picked viral transitions, with no per-segment overrides.
  - A graphic on almost every beat (keywords, slams, boards, bars, counters, a poll).
  - **No name tags** (owner, Nov 2026: "those little red name tag[s] at the bottom, I don't like that. Let's exclude those"). The build skips `name` graphics unless a plan sets `name_tags: true`. Introduce a person with a **freeze-frame pop-out** instead (`editor/freeze.py`): the shot freezes with a flash, the background drops dark and desaturated, and the athlete pops out with a white edge and glow. Use it as a full-screen segment (see `FRZ()` in `projects/bright/plan_builder.py`); `pick` selects the athlete when several are in frame (choose a frame where they're clear of others).
  - Don't thin them out or swap in new styles without asking.
- **Pull relevant historical media online whenever the owner's footage doesn't cover the story.** That means photos of the athletes, races and moments being discussed. Use it even when he sends B-roll, if a moment he talks about isn't covered. See "When the owner sends only a talking head" below for sources and rules.
- **Story arc:** build the edit as an argument with a payoff.
  1. **Hook (0–15 s):** the subject full-screen (freeze pop-out on their first mention), the claim as a `keyword` ("ALWAYS 2ND TO BOLT?"), a `slam` on the punchline ("BIGGEST LIE"), and `bubbles` for "what people say online".
  2. **Context:** what's true about the subject, shown as data (an all-time `board`, a `pin` for where it happened, a `slam` for the twist, e.g. "NOT A CHAMPIONSHIP").
  3. **Turn:** cut to full-screen on the key fact, with a `data` counter.
  4. **The real story:** a freeze pop-out for each new person, then a `board` listing the evidence, one row landing on each spoken item (`times`).
  5. **Callback:** full-screen with the claim slammed again ("WRONG ERA?" → "LIE").
  6. **Proof:** actual results for each event the owner names (`bars` with real times, the subject's place in the name), with a slam on each verdict ("4TH PLACE", "4TH AGAIN").
  7. **Ending:** `poll` on the core question ("BORN IN THE WRONG ERA? YES / NO").
- **Pacing:**
  - A graphic on almost every beat, about every 3–5 s.
  - A new B-roll shot every 4–7 s.
  - Full-screen at each act turn (4–5 per video), with `hit` on the two biggest.
  - Punch-in zooms on the owner's rhetorical questions ("Where was he?").
- **Facts on screen:** the owner's claims are backed by real, checked numbers: official times and places, all-time ranks. Never invent data. List every added fact in the project NOTES, and tell the owner where his wording differs from the record.
- **When the owner sends only a talking head:**
  - Pull B-roll from Wikimedia Commons: freely licensed photos of the athletes and races, ≥2800 px.
    - Search by category and by file name.
    - Download slowly, because Commons rate-limits.
    - Bake in EXIF orientation, and cap photos at 3200 px for render speed.
  - Write `CREDITS.md` (CC BY / CC BY-SA need a caption credit) and tell the owner the caption line.
  - YouTube race footage can't be downloaded from the cloud session (bot check; don't try to get around it). List the official uploads in `footage_wanted.md` so the owner can send them; they'd go in the bottom half.
  - Full-screen photos must be vertical or large enough to crop to 9:16 sharply. A wide landscape photo crops to an awkward slice, so use it in the split only.
- **Graphic layout limits (learned on this edit):**
  - `board` rows: keep `event` to about 20 characters, and only use `tag` on short rows, or the value gets clipped.
  - `bars`: at most 4 rows in the split. For 5+ results, use a `board` (rows like "5 · YOHAN BLAKE", with a `tag`).
  - Check a frame after each data graphic lands, plus the full-screen shots, before exporting.

## Converting one of the owner's YouTube videos to a TikTok (learned on Felix/Tarmoh, Nov 2026)
- Source = his original video file (he shares it via Dropbox). Keep his real voice (`polish` chain), the same plot order, ≤ 7:00: cut channel plugs, repeated commentary and long closing morals (`projects/felix-tarmoh/cut_voice.py`).
- Keep the interview/soundbite clips that are inside his video (they're the strongest moments).
- **More vertical, full-screen visuals** (owner: "more vertical images and videos should have been included", while keeping it high quality). On Felix/Tarmoh almost every shot was his 1080p footage in the framed middle band; that read as too boxed-in.
  - Aim for roughly half the runtime full-screen, alternating with the framed band every ~5–8 s.
  - Full-screen still has to be sharp: high-res photos (≥ 3000 px long side, from Commons), vertical video, or 4K. His 1080p landscape footage stays in the framed band.
  - Put the full-screen shots on the big beats (hook, each act turn, verdicts) and on every new person.
- Rebuild his YouTube thumbnail as the TikTok cover (step 8).

## ElevenLabs narration (when the owner asks for his AI voice instead of a talking head)
**This is the owner's DEFAULT VOICE for all his YouTube and TikTok videos** (approved Nov 2026: "I like that one. Set that as the default voice"). Always use this recipe. Don't improvise the model, settings or format. The owner asked "why can't you be consistent with the voices?", so match this exactly every time.
- **Approved results:**
  - The Jon Drummond YouTube voiceover.
  - The final Asafa Powell video (`exports/asafa_powell_tiktok_hq.mp4`, Asafa v3).
- **Reference flows** (read a node with `creative_get_flow_node` if in doubt):
  - "Jon Drummond documentary voiceover" (`EwtCtvyEoktyTmEPgx7r`), nodes labelled "V4 0x … (natural, consistent)".
  - "Asafa Powell voiceover (Drummond recipe)" (`W4Hc1NpmegUzmpwft2jt`), with its script in `projects/asafa-powell/script_v4_sections.txt`.
- **Assembly** (as on Asafa v3):
  - Generate 2 takes per section.
  - Transcribe them and keep the take that stays in dialect, says every line and doesn't rush its first seconds.
  - Join sections with about 1.5 s of breath.
  - If the video must reach a length, lengthen about 15 of the longest in-section pauses by about 0.4 s.
- **Mix:** set `voice_chain: "original"` in the plan for ElevenLabs narration. The clone was approved as generated (Drummond, Asafa v3); the `polish` default is for his real recordings.
- **Voice:** "Erin Brown 2026" (`voice_id` `uBqzFhqGLj9GteaUaPDl`), the new default (owner, Dec 6, 2026, after an A/B against "Erin Brown Real"). The old clone `dk6cvd5UilZRrcpZ7dNK` no longer resolves. Don't pass `output_format` to eleven_v4 (it's rejected).
- **Model and settings:** `eleven_v4`, `voice_settings` `{"stability": 0.45, "similarity": 0.85}`. Nothing else.
- **Tags:** every paragraph starts with `[calm] [relaxed] [Texas accent]`. Put `[pause]` before big beats.
- **Spelling:** write it the way he talks, in his urban Texas dialect:
  - "'Cause", "nah, mane", "damn near a hour", "they was", "4 by 1"
  - dropped g's: "leavin'", "standin'", "lookin'"
  - phonetic name spellings where needed ("Drummund")
- **Length:** seven-ish short sections of about 900–1,900 characters, each its own node. That keeps the delivery steady, where one long take speeds up.
- **Pace check:** the approved Drummond read runs about **164 wpm, steady from the first second**, with pauses averaging about 0.6 s. Measure each take, and reject any whose first 30 s is noticeably faster than the rest.
Learned on the Asafa Powell video (Nov 2026); details in `projects/asafa-powell/NOTES.md`:
- **Asafa v1:** `eleven_v4`, default settings, no tags, dialect script. It was "really decent", but **too fast at the beginning** (182 wpm in the first 30 s).
- **What he rejected:**
  - A proper, newscaster-style script: "doesn't sound like how I would talk".
  - An enthusiastic, "too proper" open.
  - `eleven_multilingual_v2` with stability 0.75 and style 0 (Asafa v2): he called it "horrible". Don't use that model or those settings for him.
- **Script:** write it in his **urban Texas dialect**, modelled on his real transcripts (Klan, Yohan Blake, Drummond, 200m):
  - phrases like "he ain't even make it to the final", "Where he finish? Fifth.", "Make it make sense", "they was", "4x1", "worlds"
  - times said the track way ("nine seventy-four")
  - keep it conversational and calm, not performed
- **Words the voice mangles:** "Mane" came out as "May-nay", and "fr" came out as "far". Avoid them, or check every take's transcript and cut them.
- **Limits:** ElevenLabs takes at most 5,000 characters per generation, so split long scripts at a section break. Transcribe every take and keep the one that stays in dialect; some takes drift ("how *are* you", "*Meh*").

## Workflow
1. **Get the files.** Files over 30 MB come as Dropbox links.
   - Share links (`/scl/fi/...`): download with `?dl=1`.
   - Transfer links (`/transfer/...`): run `node editor/fetch_dropbox_transfer.js <url> <dir>`. You get a zip; unzip it into its own folder.
   - **Guest soundbites:** when the owner references someone's interview or podcast, cut the guest's best 15–25 s into the A-roll right after the owner introduces them. The guest's footage takes the top "speaker" slot, in the same 1440×1280 framing with any on-screen banners cropped off. Match its loudness to the owner's voice, and merge the guest's captions into the timeline. See `projects/flotrack-masai/`.
2. **Transcribe** with `transcribe.py … medium.en`, then fix names and numbers by hand (check bibs and graphics).
3. **Crop** the talking head to the top-half framing (1440×1280 intermediate), then run `tighten.py` to cut dead air. Check the result is still at least 61 s.
4. **Write `plan.json`** in the MANUAL format (docstring of `editor/manual.py`): 1080×960 face, `words`, `shots`. (PHONE/FUTURE plans use the format in `editor/future.py`; the older Jane Hedengren / Yohan Blake plans are for `build.py`.)
5. **Render** with `python3 editor/manual.py plan.json` (MANUAL, the current house style; `phone.py`/`future.py`/`build.py` for older styles), check sample frames, then export to `exports/` and push.
6. **Deliver to the owner's Dropbox** too: save every finished export to `/TikTok Exports/` in his Dropbox. He's connected it through the Composio connector (account "Erin Brown Track & Field").
   - Files over about 150 MB can't go through `DROPBOX_UPLOAD_FILE`. Use `DROPBOX_SAVE_URL` with the file's GitHub LFS URL (`https://media.githubusercontent.com/media/<owner>/<repo>/<branch>/exports/<file>`), so Dropbox fetches it server-side.
   - Check the returned `content_hash` against the local file (SHA-256 of the per-4 MB-block SHA-256s) before telling the owner it's there.
   - He can also put raw footage in his Dropbox and name the folder; read it from there instead of asking for share links.
6b. **When to post (owner, Jan 1, 2027):** "automatically post them when you're done when I agree with the thumbnails. Or if you just make the thumbnails a high quality photo of what I'm talking about, I don't have to come in and manually approve."
   - If the cover is one high-quality real photo of the subject / what he's talking about (little to no words, no collage: his Jan 1 note on the Athing Mu cover), post on all four platforms as soon as the video is done, without asking.
   - Any other kind of cover: show it to him first, and post as soon as he OKs it.
   **Post every finished video on all four platforms** (owner, 1 Dec 2026, answering in this chat: "Post + always auto-post"; it matches his Nov 17 and Nov 24 instructions to other chats).
   - TikTok "Erin Spider Brown" (`_000ssAV0cJxYmcJ0XSxwm8rgS87rI5_tVPx`): `PUBLIC_TO_EVERYONE`, comments on, `musicUsageConfirmed: true`. Post now even if vidIQ suggests a later pacing time.
   - YouTube Short, Instagram trial reel (SS_PERFORMANCE: auto-shares to followers when it performs), and the Facebook Page reel (check `FACEBOOK_LIST_PAGE_REELS` for a duplicate first). All the details are below.
   - Upload the `editor/social_cover.sh` copy (cover as the first 0.1 s) where a platform takes no cover image.
   - This supersedes the older "the owner posts TikTok himself" note below.
   - Via vidIQ (`vidiq_video_upload` → `vidiq_social_post_draft_create` + `vidiq_social_post_publish`; `vidiq_instagram_publish_reel` for the trial reel).
   - **TikTok:** (superseded) an older note said not to API-post TikTok because of re-compression. The owner has since asked for TikTok posts on every video (Dec 1 and Dec 3, 2026), so post it with the rest.
   - **YouTube Short:** "The Erin Brown" (@theerinbrowntv, `UCiMHg3V2Q414zFIjb8PyTcg`), public, category 17 (Sports), `#Shorts` in the description, the video title as the YouTube title.
   - **Instagram trial reel:** @e.diamondz (`29211548525143718`), `trialParams.graduationStrategy: SS_PERFORMANCE` (owner, 3 Dec 2026: auto-share to followers when it performs; replaces MANUAL).
     - Instagram refuses videos over 100 MB (104,857,600 bytes). For a bigger export, make an IG copy from the social copy at CRF ~19 (maxrate 9M, BT.709 tags, audio copied), check SSIM ≥ 0.99, and use it for Instagram and the Facebook reel.
   - **Facebook Page "E.Diamondz"** (id `506309812910570`, the Page linked to @e.diamondz): post every finished video there too, with the same caption as the Instagram reel.
     - Use the Composio Facebook connector, connected 17 Nov 2026: `FACEBOOK_CREATE_VIDEO_POST` with `file_url` set to the export's GitHub LFS media URL. vidIQ has no Facebook Page connected.
     - Then check `FACEBOOK_GET_GRAPH_OBJECT` (fields `permalink_url,status`) until `video_status` is ready, and record the link.
     - Alternative that posts it as a Page **Reel** (used by the "TikTok editing 2" chat, confirmed working on the Whelpton video): `FACEBOOK_PUBLISH_PAGE_REEL` with `page_id` `506309812910570`, `file_url` = the export's direct URL (GitHub LFS media URL), `description` = title + hashtags, `video_state` `PUBLISHED`. It returns `video_id` with `upload_success`/`finish_success` true.
   - Caption: the title + one line + `#track #trackandfield` + topic tags. Never the "6starfiles" TikTok or the "GTA 6 Ernie" YouTube channel.
   - Record the post links in the project NOTES.
   - **Low-res sources:** tell him BEFORE the edit when any of his clips/photos are under 1080p (they look soft once enlarged) and ask for better versions or offer to find some.
7. **Write a title** for every video: a one-line, YouTube Shorts style hook (the owner asked for this on all of them).
   - **Standing rule (owner, Dec 15, 2026, all TikTok videos, all chats):** "be sure for the video to post a very interesting title to do well on YouTube Shorts, as well as a cover … do that for all of my TikTok videos and all the chats." Every video gets a scroll-stopping Shorts title AND a finished cover (step 8), and both are used when it's posted (the title on YouTube and in every caption; the cover as the upload cover / first 0.1 s).
   - Lead with a name people search plus the conflict or twist (e.g. "He Refused to Leave the Track… 11 Years Later, Track Banned Him").
   - **About 6 words max** (owner, Jan 1, 2027, after "Olympic Champ Athing Mu Is Pregnant… and Says She's Not Done": "That title is too long for YouTube. It should be around 6 words max"). E.g. "Pregnant Athing Mu Isn't Done Yet". One emoji at most.
   - No claim the video doesn't back up.
   - Put it at the top of the project's `NOTES.md` and give it to the owner with the finished video.
8. **Thumbnail for every video.**
   - **CURRENT STYLE (owner, 18 Nov 2026), which overrides everything below for short videos.** He made his own Shea Foster cover and said: "Use this thumbnail instead. Simple, high quality. And I want my thumbnails in the future to look like this."
     - Reference: `projects/shea-foster/owner_thumbnail.png` (also `exports/thumbnails/shea_foster_thumb_owner.jpg`, 1086×1448, 3:4).
     - **One real, sharp photo of the subject** fills the frame: a race/candid moment with the real background softly out of focus, and natural, warm, bright colour.
       - No cut-outs, no white outlines or glows, no photo cards, no caution tape, no headline text, no number boxes.
     - **One symbolic inset:** a circle with a thick red `#E8231E` border and a speech-bubble tail pointing at the subject's head.
       - Inside it, a sharp real photo of an object that tells the story: a judge's gavel for a ban, a stopwatch for a time, a syringe for doping, a measuring tape for a jump standard.
       - It sits top-right, over sky or background, never over a face.
     - **Simple and high quality:** sharp at full size, no screen grabs, the owner only if he supplies a HQ photo of himself.
     - Make 3:4 (1080×1440, his format) plus a 9:16 version for the upload cover (same layout, more background above and below).
     - The "designed graphic" layered style and the text-hook covers below are **superseded** for short videos. Keep them only for reference or if he asks.
   - Older guidance (superseded where it conflicts with the above). Style depended on length (owner, Nov 2026: "only want to use that [viral] style of thumbnail when I'm making the longer 5-minute plus documentary style videos"):
   - **5+ minute documentary-style videos:** the VIRAL thumbnail below.
   - **Shorter videos (TikToks under ~5 min):** a bright SHORT-FORM viral cover, NOT the dark cut-out style (owner, Nov 2026, on the Gift Bright cut-out: "That thumbnail is trash. It has no viral or virality in it").
     - Bright and saturated, never dark/moody grading. One 2–4 word hook in Anton, yellow `#FFE11A` with a thick black outline ("15 YEARS OLD", "HE'S ONLY 15").
     - The key number in a red `#E8231E` box with a white border ("10.28").
     - **Real photos with their real backgrounds, slightly blurred** (owner, 17 Nov 2026, on the LA28 cover: "Never use screen grab photos from videos when you make these thumbnails. I shouldn't be in the thumbnail unless it's a high quality image. Use real images with real backgrounds that are slightly blurred. But the green background is ridiculous.").
       - Use a sharp, high-res real photo of the athlete (Commons or his own photos), never a frame grabbed from a video.
       - Keep the photo's own background (stadium, track), blurred a little (depth-of-field look) so the athlete stands out sharp in front.
       - **No color-burst/rays backgrounds** (the green/purple burst is banned).
       - **The owner only goes in the cover if he supplies a high-quality photo of himself.** Never cut him out of his talking-head video.
       - **Make it a designed graphic, not a photo with text** (owner, 18 Nov 2026: "Make a more complex thumbnail. That looks too simple. It looks like no effort was put into making that. Make it a real graphic and do that for all of the thumbnails"). Every cover is layered:
         - The athlete cut out large (`rembg`, `u2net_human_seg` keeps raised arms), with a white edge, a warm rim glow and a drop shadow.
         - Behind them, their own real photo's background with the athlete painted out (no ghost) and blurred: `editor/cover_bg.py photo.jpg bg.jpg`.
         - 2–3 tilted white photo cards of the evidence (other athletes, the race, the moment), each with a short Anton caption carrying a checked fact ("MEN'S TJ: 7", "PARIS: WITHDREW"), and a red ring on the person in the card.
         - A two-line headline: a white kicker over a huge yellow word with a 3D extrude, plus a red ribbon sub-line.
         - A story graphic: caution tape ("BANNED · 4 YEARS", "CUT THE EVENT?"), a number badge ("8.30 M"), or an object drawn in SVG (an EPO vial).
         - Template: `projects/shea-foster/thumb_pro/` (`thumb.html` element types bg/subj/card/text/ribbon/tape/stamp/vial, `layouts.json`, `render.js`). Second example: `projects/cut-events/thumb_pro/`. Render 9:16 and 3:4.
       - This supersedes the older "huge face cut-out over a bright color burst" and "his face cut-out in a corner" options. Tool: `projects/cut-events/thumb_real/`.
     - Cover any burned-in captions/logos. Cut-outs at or below ~1.1× source size.
     - Tool: `projects/bright/thumb_short/` (`thumb.html`, `layouts.json`, `render.js`); render 9:16 and 3:4.
   - **VIRAL thumbnail, in the owner's YouTube-thumbnail style** (owner, Nov 2026: the plain cut-outs "aren't appeasing to an audience… they aren't viral thumbnails"; "look into the YouTube thumbnails and convert it into a TikTok thumbnail, high quality").
   - **Style (from his YouTube thumbnails, e.g. "Allyson Felix: Two-Faced or Ambitious?"):** black background, the subject's face big and close (cut out of a real, sharp photo, bust fading into black), a bold 2–4 word hook in Anton, stacked: lines in green `#8DF02A` with the key word huge in glowing white (e.g. "BIGGEST / SNAKE / IN TRACK?"), and a tilted white Polaroid inset showing the other person or the key moment.
   - If the owner already made a YouTube thumbnail for the story, rebuild THAT design (same words, colors, inset) at full resolution; never just upscale the 640×480 YouTube image.
   - **Tool:** `projects/felix-tarmoh/thumb_viral/` (`thumb.html` + `render.js`, Playwright at 2× then downscaled). Copy it per video and change the text, photos and layout numbers.
   - Make both: 9:16 (1080×1920, keep the key content inside the middle 1080×1440) and 3:4 (1080×1440, laid out separately).
   - For 5+ min documentaries, the cut-out style below is also the fallback when no hook text fits.
   - **Cut-out style (shorter videos):** Save `exports/thumbnails/<video>_thumb.jpg` (3:4, 1080×1440, the profile-grid cover) and `<video>_thumb_916.jpg` (9:16 upload cover), and deliver both to Dropbox with the video.
   - **Tool:** `editor/thumb_cutout.py spec.json`. Cut subjects out with `rembg` (`isnet-general-use`, local, no credits), then clean the mask (threshold alpha > 150 and feather) to drop semi-transparent leftovers.
   - **Look:** the key athlete(s) cut out of **real photos**, layered over a real, darkened and graded background tied to the story (a stadium or venue).
     - The main subject is big and front-and-center, with a white outline, a colored glow and a drop shadow.
     - The second person sits behind, with a contrasting glow color.
     - On busts, use `fade_bottom` and `soft_below` so the torso fades into the background and ragged clothing edges never show.
   - **Reference:** `projects/asafa-powell/thumb_spec.json` and `exports/thumbnails/asafa_powell_thumb.jpg` (Powell front, blue rim; Bolt behind, gold glow; the Bird's Nest at night).
   - **Text:** viral thumbnails carry the bold hook text (see above); plain cut-out fallbacks have none.
   - Real photos only: no AI-generated images, nothing that looks AI. Never enlarge a cut-out past about 1.1× its source. The background can be soft and graded.
   - Check at full size: faces sharp, no halos or torn edges, no heads or hands cut off, and both sizes composed.
- **Exports too big for GitHub's 100 MB limit at full quality** go through Git LFS (`exports/*_hq.mp4`). Measure SSIM against the master and keep it at 0.98 or higher, rather than squeezing under 100 MB and losing quality.

## Setup in a fresh session
Run `editor/setup.sh`. It installs faster-whisper and downloads the fonts and the Mixkit sound library into `editor/assets/`, which is gitignored. Node Playwright and Chromium render the graphics.
