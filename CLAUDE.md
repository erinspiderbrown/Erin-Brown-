# TikTok editing: house rules

This repo holds the editing setup for the owner's TikTok sports/track videos. The tools are in `editor/` (see `editor/README.md`), and the house defaults are in `editor/style.json`.

## Hard rules
- **Talking head: no edits except the vintage dark-edge vignette (owner, Dec 5, 2026: "It seems like the quality is being lowered of my talking head videos … Don't put any type of editing unless it's just a vintage edit, making the outsides darker … don't edit the talking head videos, making them appear lower quality when the video is uploaded").**
  - Crop and downscale only (never enlarge), then the vignette. No grade, sharpen, denoise, glow, scan lines, punch-in zooms or shake on his face (`punches` are ignored by vivid.py/future.py). Captions may sit on top of it.
  - Colour: read and write BT.709 and tag the files (vivid.py/future.py do this); never convert his footage through BT.601, which shifts his skin tones.
  - Upload copy (`editor/social_cover.sh`): CRF 16, up to 20 Mbps, keeps the master's colour matrix. The old 6 Mbps cap was what made his face look soft after upload: on the marathon video it kept only ~61% of the face detail, vs ~95% now.
- **Length:** the final video is **at least 61 seconds** (1:01).
- **B-roll quality:** B-roll and photos must be **1080p or higher** on the short side. If something isn't, flag it to the owner and don't silently use it.
  - Never use sub-1080p footage full-screen.
  - **No upscaling, ever (owner, Dec 6, 2026, all videos, all chats: "don't upscale the talking head video or none of the videos. Keep it the exact same. Maybe throw a vintage edit on it. And really, as long as the videos are 1080 or close to 1080p, they don't need any upscaling. Bottom line. Because it makes the video quality look lowered").**
    - Never run `editor/upscale.py`, `upscale_fsrcnn.py` or any AI upscaler on the talking head, B-roll clips or photos. Use every source exactly as it is.
    - 1080p or close to it (e.g. 720p vertical, 1280x720) goes in the bottom half of the split as-is, with only the plain fit-to-slot scaling the renderer already does. Crop with the plan's `crop` key, not a pre-processed copy.
    - Footage far below that (e.g. 360p) is too soft for the split: leave it out and tell the owner, instead of upscaling it.
    - This replaces the Nov 23 upscale rules. The talking head gets only the vintage dark-edge vignette (below).
- **Full-screen B-roll covers the whole 9:16 frame.** No letterboxing, blurred fill or blank space. Use `focus` to keep the action in the crop.
- **Use the owner's original voice audio, untouched, on every video.** The default is `voice_chain: "original"`.
  - No EQ, no compression, no noise reduction: the owner said processing made his voice "weird / muffled" and "took the bass out".
  - **Never turn the voice down.** If the take is already at or above −14 LUFS, it passes through untouched: no gain and no limiter.
    - One exception: if the take peaks right at 0 dBFS, it gets the minimum static trim to a −0.5 dBFS peak (about 0.5 dB, below audibility). ffmpeg's AAC encoder squashes full-scale audio (quieter, with crunch on the loudest words), and this headroom keeps the encode clean.
  - If the take is quieter than −14 LUFS, it gets one static volume boost up to −14, plus a peak limiter only in that case.
  - Don't add voice processing back, or lower the voice, unless the owner asks for it.
- **Full-screen shots must be sharp enough to monetize.** The owner rejected a soft opening shot.
  - A 16:9 1080p clip cropped to full-screen vertical gets enlarged about 1.8×, which looks soft. Don't use it full-screen.
  - Full-screen needs one of:
    - 4K landscape video (keep it at native 4K, don't downscale the intermediate)
    - vertical video at 1080×1920 or higher
    - a high-res photo (about 3000 px or more on the long side)
  - 1080p landscape clips go in the bottom half of the split only.
  - Check a full-resolution frame of every full-screen shot, especially the opening, before exporting.
- **Export:** 1080×1920, 30 fps. Loudness is −14 LUFS, or louder if the owner's take is already louder (see above). Save finished edits to `exports/` and push them so the owner can download from GitHub. Keep them under 100 MB: re-encode the video with `-crf 20 -preset slow`, or with a two-pass encode at about 6–9 Mbps if that's still too big. Copy the audio (`-c:a copy`; the build writes 256k AAC) so the voice is never re-compressed.

## Style
(Older notes. Where they differ from the current house style, MANUAL below, MANUAL wins.)
- **Layout:** talking head on top, B-roll on the bottom most of the time, switching to full-screen B-roll for big moments.
- **Face look (owner, Nov 18, 2026): don't alter the talking head's quality at all.** It's already high quality. The only thing allowed on it is the dark-edge vignette (`face_grade: "vignette=PI/6"`): no sharpening/unsharp, no denoise, no contrast, saturation or colour grade. `build.py` drops any other filter put in `face_grade`. (He first disliked the reddish look from the old contrast and saturation grade, then on Nov 18 said the unsharp should not have been added either.)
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
  - **Epic mode** (`"transition_style": "epic"`, opt-in only): split B-roll swaps rotate through swipe, zoom, glitch and whip-up/down on the bottom half. It's not the default; the default is the Yohan Blake / Tebogo mix below.
  - Keep them varied, never the same transition twice in a row. Motion blur peaks briefly at the cut so both shots stay sharp.
- **Captions:** word-by-word, all caps, Montserrat Black, sitting on the seam. Highlights alternate red `#E8231E` and yellow `#FFE11A`.
- **No big text that just repeats the captions** (owner, 25 Nov 2026, after the Yaseen Abdalla video: "I don't like on the videos where the subtitles are there and then they put like big subtitles just replicating the same subtitles on the screen. Take away that for all future videos"; repeated 1 Dec 2026 after the IShowSpeed passport and December-peak videos still had them: "Put in the new editing style for these videos into all the TikTok editing chats").
  - The word-by-word captions are the only text that says what he's saying. No `slam` or `keyword` whose text is his words at that moment, or a paraphrase of them (e.g. "BE FULLY AFRICAN", "CRABS IN A BUCKET", "SEASON OVER", "NO BUSINESS", "IT'S OVER", "TAG THEM BELOW", "JUST SHOW UP").
  - Big on-screen text must add something the captions don't: a checked number, a result, a date, a place or a name (`board`, `data` counter/bars, `pin`, `stopwatch`, `calendar`, `flow` of real steps, `podcast` badge, the end `poll`).
  - This overrides the `slam`/`keyword` density in the Yohan Blake format below: fill those beats with data graphics, B-roll changes, full-screen cuts and punch-in zooms instead. A `slam` is only for a checked fact ("4TH PLACE", "20.79"), never for his line.
  - Before rendering, read every `slam`/`keyword` in the plan against the transcript and delete any that echo it.
  - Applies to v2 FX titles and cards too (`title_card`, `parallax`/`freeze_pop` titles, `result_card` events): a card's big text must be a name, checked number, date or result, not his line (e.g. not "230 LB CLEAN" over him saying it; "BORN 2006" over "she's like 20" is fine).
- **Sound effects: few, quiet, spaced out.** The owner dislikes random loud sounds mid-sentence. `build.py` and the `style.json` defaults enforce this:
  - **Off:** `graphic_sfx: false`, so graphics and animations make no sound (no stamp thuds, pops, ticks or clicks).
  - **Off:** `hit_sfx: false`, so there are no bass hits. `"hit": true` on a segment only picks the flash/shake transition.
  - **Off:** `extra_sfx_on: false`. Risers and long cinematic hits are banned outright (`BANNED_SFX`), in any video.
  - **Kept:** a quiet airy whoosh on cuts into and out of full-screen (`whoosh_level` 0.24), with small pitch variation. B-roll swaps inside the split are silent.
  - **Spaced out:** at least `sfx_min_gap` (3 s) between sound moments, and never the same sound file twice in a row.
  - The render prints the kept sound list (`SFX: …`). Check it.
  - Don't turn any of these back on unless the owner asks.
  - (History: the owner first found every-cut whooshes repetitive, then found graphic and impact sounds loud and random, and risers too loud and drawn out.)
- **Numbers and stats** get animated data graphics (`type: "data"`: counter, compare, bars, line, ring); they're silent by default. Run `suggest_data.py` on the transcript to find every number.
- **Things being talked about** get motion graphics (`type: "motion"`):
  - `stamp`: e.g. "FRAUD?"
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
  - `neon`: glowing neon sign that flickers on (`text` with `|` for line breaks, `sub`, `icon`: bolt/plus/question/flame/check/arrow, `color`, `color2`, `frame`)
  - `raceplan`: a 400 m lap where a strategy's zones (`zones` of `from`/`to` metres, `label`, `color`) fill in as a runner dot goes round; the time stays "?" until `reveal`
  - `engage`: social action buttons (`items` of `icon` like/comment/repost/share/save plus `label`) light up on the spoken word (`times`), each with a "+1"; no counts are shown
  - `scoreboard`: clean LED stadium scoreboard (`title`, `clock`, `rows` of `place`, `name`, `team`, `time`; `hi` row glows). Use it to recreate a blurry real scoreboard, with the real times only.
  - `battery`: neon batteries draining (`rows` of `label`, `to` 0–1, `color`, `end` text). Illustrative only, never a measured value.
- **Never invent data.** Don't fake stats or poll percentages. If a value is interpreted (e.g. "23 mid" → 23.5), say so to the owner.
- **Punch-in zooms** on the talking head for emphasis (`zooms`).
- **Animation clips are a standing request for future videos.** Plan short animated clips that illustrate what's being said, alongside the motion graphics. Examples: an animated track, a running-figure loop, a stopwatch or a globe spin.
  - Before each edit, list the animation moments you'd add and ask the owner to supply clips, or offer to generate them.
  - AI generation costs credits and the owner doesn't want an "AI look", so get approval first.
  - As of Nov 2026 the owner's Higgsfield account is on the free plan with 10 credits. Its 1080p models need the Basic plan or higher, and the only clips 10 credits cover are 720p, which breaks the 1080p rule. Until that changes, hand-build animations as `motion` graphics.
  - Clips go in as `type: "clip"` overlays: keyed with `key: "green"`/`"black"`, as alpha video, or full-frame as a B-roll segment.

## Voice and scripts: sound like him, not like AI (owner, Dec 12, 2026)
Viewers commented that the 5-minute Bolt super-spikes script "sounded AI" and "didn't really sound like" him. **Read `editor/VOICE_STYLE.md` before writing any script, hook or line he will say, and before any voice-clone generation.** It's built from 17.7K words of his real takes plus his YouTube videos.
- Preferred: he records the narration himself (the original-voice rules above then apply). Use the clone only when he asks for it, and only on a script he has read.
- **Clone-voice scripts: use the YouTube documentary chat's voice "C" exactly (owner, Dec 12, 2026, MJ video: the plain-English v4_turbo clone "sounds robotic … AI … too proper. Go pull from the YouTube editing chat … and use that exact voice and style").** Write the clone script like the YouTube docs (erinspiderbrown/youtube- `projects/sydney-mclaughlin/parts.json`, `roy-martin/parts_v2.json`): short parts of 1–3 sentences, his dialect spelled out ("da/dat/dey/dis/den", dropped g's, dropped "is/are", "ain't", "gon'", "'bout"), numbers as words, full name once then the first name, no "y'all"/"bruh", no hype words, place names on screen instead of in the voice. This replaces the earlier no-dialect/no-tag rule for the clone; scripts HE reads keep normal spelling (VOICE_STYLE.md).

## Long-form #5MinutePlus videos (from the Bolt super-spikes chat, Dec 12, 2026)
The owner's 5:43 "Prime Usain Bolt in Today's Super Spikes: Could He Break 9.50?" (branch `claude/intelligent-goodall-ncqu05`, `projects/bolt-super-spikes/`) did well: about 32K views and 4.1K likes in its first 14 hours. Other chats' long ones: Dr. Phil story 237K, Abby Steiner 66K, Jane Hedengren 62K, Sydney McLaughlin 56K.
- **Format:** FUTURE style, 5–10 min. An argument with a payoff: a hook question in the first 5 s, real data (splits, studies, all-time lists), both sides, his verdict, an end poll.
- **Build:** `assemble.py` (voice + music beds) → `build_top.py` (custom 1080×960 top track when there's no talking head: 3D sims plus 1080p footage) → `make_plan.py` → `future.py`. Music beds are his ElevenLabs tracks at −30 LUFS, ducked under the voice.
- **Visuals:** real photos and footage of the people and races he talks about, not only 3D (owner: "Be sure to use real photos of the people and real videos of the people and races that I'm speaking about, not just 3D models the entire time"). 3D/data scenes for the numbers, labelled "MODELLED" when they're illustrations.
- **Layout: mostly full-screen (owner, Dec 17, 2026: "For these faceless videos, I prefer it to be more full screen versus split screen … if you have images that can't be translated in high quality full screen, then yeah, you can make it split screen, but I prefer majority of it to be full screen").** In faceless videos (no talking head), most of the runtime is full-screen 9:16: 3D/data scenes rendered at 1080×1920, vertical AI clips, high-res photos (~3000 px+ long side), 4K or vertical 1080×1920 footage. Use the split only for sources that can't go full-screen sharply (1080p landscape clips, smaller photos). The full-screen sharpness rules above still apply.
- **Voice clone (only if he chooses it): voice C.** ElevenLabs "Erin Brown Real" (`ytB8ZMjXry6NxKh7GC5Q`), `eleven_v4` (not v4_turbo), stability 0.35, similarity 0.95, tag `[casual Black Texas accent, talkin' to his boy, normal energy, into it, words run together, regular voice, not proper]` at the start of every part (owner, Dec 15, 2026, after the MJ video: "It sounded like I was moaning … I want calm, but not that calm"; he picked this "normal energy" tag over "laid-back" in a 4-way test, `projects/flojo-super-spikes/voice_test/4_normal_energy.mp3`. "Hyped/excited" tags fail the accent gate), 2 takes per part. Every take must PASS `accent_gate.py` (YouTube repo `tools/`, run in a venv with CPU torch 2.11 + torchaudio + speechbrain); reword/split parts that keep failing. Whisper-check every take, cut v4 repeats in silence (`safe_point`), keep the generated speed (**no** `atempo=0.94` and no `match_rhythm.py` pause-stretching: that slowdown made the MJ read drag), assemble with 0.55/0.95 s gaps. Example: `projects/mj-super-spikes/procvo_c.py`, `assemble_c.py`.
- **Posting:** `#5minuteplus` in the TikTok caption; YouTube as a regular video (no #Shorts).
- **No split screen, no documentaries (owner, Dec 27, 2026: "I don't want them split screen I want them full screen"; "I don't want these to be documentaries").** This replaces the split exception in the Layout rule above. Every shot in a faceless 5-minute video is full-screen; a source that isn't sharp full-screen is left out, not put in a split. Write them as rankings, "you vs…", or arguments with jokes, talking to the viewer, with the premise in sentence one. No athlete-biography or scandal storytelling. He asked for this after a study of @finnontrack: read `editor/FINNONTRACK_STUDY.md` before writing one.
- **Editing style for faceless 5-minute videos: RANK (`editor/rank.py`), approved (owner, Dec 27, 2026, on @finnontrack: "I like his style of editing"; Dec 28, "Yes" to building the full video in the sample's style).** Full-screen only, a new shot about every 1.5 s, #N title cards, slanted Bangers captions with the spoken word in yellow, numbers placed low so they never cover a face, data bars and recap lists, quiet swishes only. Each event or person gets their own real photos and footage; cartoon clips only a few times. Example: `projects/pain-ranking/make_plan.py`; preview every shot with its `tools/frames.py` before rendering. MANUAL (Dec 31, 2026) is the style for talking-head videos.
- **RANK must not look like @finnontrack (owner, Dec 28, 2026, on the passport-leak video: "I like it, but it damn near stole his exact editing style, from the font colors, the font … Kind of change it a little bit where it doesn't look identical to his content").** Keep the pace, full-screen shots and ranking format. Never use his look again: no Bangers or slanted comic font, no yellow spoken word, no giant yellow "#N" titles. Use an upright clean font (Inter Display Black), plain white captions that pop in, and numbers on a real object such as a race bib. This replaces the caption and title look in the RANK rule above.
- **No TV screens / video boards (owner, Dec 28, 2026, on the dumbest-losses video: "I don't like the whole TV screen thing … for the next one, go back to the original format. Just change like the text, fonts, make it white, and all of that").** Next RANK videos use the format of `projects/pain-ranking/` and `projects/passport-leak/`: footage and photos fill the whole frame. Never put a clip on a drawn screen, billboard, phone or frame (`projects/dumbest-losses/tools/board.py` is retired). Only the text changes: white, upright Inter Display Black, as in the rule above. A clip too low-res for full screen is left out; use sharp photos of that athlete or race instead. When picking a topic, check first that enough sharp full-screen footage and photos exist.
- **Names said the way he'd say them (owner, Dec 28, 2026: "don't have any weird name pronunciations. Pronounce all the names in my accent and how I would say them").** Keep spoken names few. If a name is hard to say, the voice says "this man" / "this lady" / "homegirl" and the name goes on screen. Respell every spoken name in plain American and check each one before it goes in.
- **Clone voice = the YouTube chat's recipe, exactly (owner, Dec 28, 2026: "with the voice use the exact same format as my YouTube chat, same speed, tempo, pronunciation, etc, this one of different").** This replaces the "normal energy" tag, the "no match_rhythm" rule and the short choppy lines above. Before any clone voice, `git fetch` the youtube- repo and copy the newest recipe from its latest branch's CLAUDE.md and newest `projects/*/parts.json`, `procvo.py`, `assemble_vo.py`. As of Dec 28: tag `[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper]`, parts of about 60-70 words in long flowing sentences, raw speed (about 235 words a minute while talking), then `match_rhythm.py` (pauses about 0.7 s), 0.55 s between parts and 0.95 s between sections.
- **Name pronunciations:** use the list in the YouTube repo's CLAUDE.md. Jakob = "YAH-kab" (write "Yakab"), Sifan = "see-FAHN" (write "See-fahn"), Hassan = "HUH-son" (write "Huh-son"; owner, Dec 28, 2026: "Sifan last name is pronounced Huh-son"). The passport-leak TikTok came down because the voice said "JAY-kub" and "SEE-fon". An accent check does not prove a name is said right, and Whisper writes the normal spelling either way: look up how each name is really said, and measure the sounds.
- **Names in his own accent (owner, Dec 28, 2026: "Don't pronounce any of the names with any accents that's not my original").** The clone drifts into foreign accents on foreign names. Respell them in plain American in the voice prompt ("See-fahn Huh-son", "Yakab Ingabritson"), keep the normal spelling in captions, and check every name with `projects/passport-leak/tools/namegate.py` (the margin must be positive).
- **No random stock people (owner, Dec 28, 2026: "I also don't want all that random stock footage of women and random people").** B-roll is the real athletes and people in the story, real places, and object close-ups (tubes, track, cash). No stock clips with strangers in them. Read the bib before using a race photo, and don't put an athlete who isn't accused under a doping line.
- **Doping videos take his side, not the benefit of the doubt (owner, Dec 28, 2026: "It's trying to make these guys seem innocent when they're clearly on this list for a reason").** Lead with what the documents say about them and his opinion of it. Don't repeat "never been banned" after each name; say it once, as part of the argument. Still never state "he doped" as a fact without a ban, and never invent blood values. Get his OK on the script before recording.
- **Noah Lyles: he is not a fan (owner, Dec 30, 2026, after the event-switch video defended Noah on the 4x4: "you have to stop speaking so positively about Noah. I built my fan base around not liking him, not being a fan of him, cheering against the winning runs, celebrating his losses, all of the above").** Applies to every script, caption, title and cover.
  - Write Noah from the rival fan's side: root against him, enjoy his losses, clown the talking and the celebrations, and give the credit to whoever beat him. When he won, the angle is how close it was, who should've had him, or being sick about it.
  - Never defend him, make excuses for him, call him great, or make him the good guy or the victim of the story. No praise lines like "he did his job" or "ain't his fault".
  - Facts stay true: real results and times, no invented losses, quotes or reasons. If a fact makes him look good and the video doesn't need it, leave it out; if it does need it, say it grudgingly. Don't leave out something that makes the line false.
  - The jokes are about his racing, his mouth and his antics, not his health, mental health or family.
  - Before showing a script, read every Noah line and ask: would a Noah fan be happy with this? If yes, rewrite it.
- **Scripts come from how he really talks (owner, Dec 30, 2026: "go study my videos, how I talk about myself, the lingo that I use, and incorporate that into the script so it won't seem robotic or AI").** Before writing any script, read several of his real takes (the `words_*.json` files and `projects/storytime/transcripts/`, never the clone videos' `captions.json`), not only `editor/VOICE_STYLE.md`. Use his lines and rhythm: long and-chained sentences, a harsh jab right after each fact, "mind you", "damn near", "rolled", "the real deal", "Good luck, Charlie".
- **Don't put his own story or personal best in a video unless he asks (owner, Dec 30, 2026, on Trackflation: "Don't talk about me in this video or my personal best").**
- **"Fastest" means the fastest anybody actually ran (owner, Dec 30, 2026, deleted the Trackflation TikTok: "the information was inaccurate. It didn't have the fastest people right. Nor the fastest time. The fastest mile time was like 350 something. It was talking about 405. Do better research").** Use national or world lists (Track & Field News, World Athletics) for any "best", "fastest" or "then vs now" claim, never one state's or one meet's entry marks. Check every headline mark against a second source, and before recording ask: would a track fan know a faster time or a bigger name than this? If yes, the script is wrong.
- **Check Finn before pitching any topic (owner, Dec 28, 2026: "check Finn's videos before you do this topic or any topic to make sure he haven't done any of these videos … there's other things track and field wise we can cover").** Page through all of @finnontrack's TikToks (`vidiq_tiktok_profile_videos`, following each page's `until`) and drop anything he has made or come close to. Don't pitch only sprints: distance, field events, relays, money and the business side count too.
- **No AI label on TikTok posts (owner, Dec 28, 2026: "when you post these videos on TikTok, do not label them AI").** Leave `isAiGenerated` unset on the TikTok draft. He was told that TikTok's rules ask for a label on realistic AI voices and that TikTok can add one or limit the video itself; it's his account and his call. If he or TikTok asks whether a video uses AI, answer truthfully.
- **Picking topics (owner, Dec 24, 2026: "I've covered these things"; "I prefer stuff from the last 20 years"):** only stories from roughly the last 20 years (2006 on), which also means HD footage exists. Before pitching anything, check it against his full YouTube upload list (`vidiq_user_videos`, title search on `UCiMHg3V2Q414zFIjb8PyTcg`), his recent TikToks and both repos' `projects/`, not only the project folders.

## 2-minute videos, Facebook first (owner, Dec 30, 2026)
Owner: "The 5-minute plus program ends on TikTok tomorrow. So we're going to start doing 2-minute videos instead of 5-minute videos. And we're going to put them on Facebook, really target the Facebook audience to grow there, and do multiple, maybe 5 per day."
- **Length:** about 2 minutes (roughly 1:45 to 2:15), replacing the 5-minute format. No `#5minuteplus`. Every other rule for faceless videos above still applies: full-screen, RANK look, his lingo, checked facts, no documentaries, the Noah rule.
- **Volume:** aim for up to 5 a day. Research, script and check them as a batch.
- **Page:** E.Diamondz (`506309812910570`), 42,850 followers on Dec 30, 2026, daily views up from about 9K to 58K during December.
- **What his page's last 200 reels show (Oct 31 to Dec 30, 2026):**
  - Winners are one famous name plus a fall, a fight or money: Mary Cain 85K, Allyson Felix 75K, Roy Martin 71K, Asafa Powell 66K, broke Olympic champions 56K, prime Michael Johnson in super spikes 53K, Tyrese Cooper 47K, lane ranking 42K.
  - Names from the 80s to the 2000s do well on Facebook.
  - Weak: news recaps, how-to tips, little-known names, East Germany clips (under 700).
  - December medians: 1,323 views for 75-150 s reels, 2,568 for reels over 5 minutes. Topic matters more than length, so give 2-minute videos the big-name stories.
- **Voice cost:** clone credits can't carry 5 a day. Check `account_get_usage` before planning a batch; his own recordings cost nothing and are the preferred voice anyway.
- **Meta originality (March 2026):** pages that mostly post other people's clips or photos with only minor changes can lose recommendations and monetization. The argument, voice and graphics have to be his.

## Current house style (owner, Dec 31, 2026): MANUAL (`editor/manual.py`)
**This is the primary editing style for every TikTok.** It copies the videos the owner used to cut by hand (reference he sent: tiktok.com/@erinspiderbrown/video/7699342145890651422): "This is how my TikTok videos used to be edited when I would manually do them. I wanna go back to this style and this look. How they're edited now it's too AI looking, like it's putting sources on the screen. You can just tell those made by Claude … make the split screen more even like how you been doing, but other than that, make it more like this."
It replaces PHONE, FUTURE and everything below it, and it overrides the Style section above wherever they differ (captions, graphics, transitions, sound, credits). The hard rules (length, voice, talking head, sharp full-screen shots, export), fact-checking, covers and posting still apply. First video: `projects/dec24/plan_manual.py`.
- **Nothing on screen except the footage and the captions.** No source credits, stats, labels, name tags, cards, article screenshots with design around them, polls, 3D models, motion graphics, HUD, grade or scan lines. Credits go in `CREDITS.md` and, where the licence needs it, the post caption; never on the video. A broadcast's own graphics inside real footage are fine; crop out other creators' captions and watermarks.
- **Layout:** talking head on top, footage below, an exact 50/50 hard split (his old videos were uneven; he wants it even). Full-screen footage for stretches of a few seconds or more (his reference is about a quarter full-screen).
- **Captions:** three words at a time, all caps, rounded geometric bold (Kumbh Sans 850, 86 px), white with a black outline; the word being spoken turns yellow (#FFF000). No pop, bounce, glow or bigger key words. They sit just above the split and never touch it, and stay at that same height on full-screen shots.
- **B-roll:** real footage and real photos, his own clips first. Let shots breathe: hold one clip for 3-10 s or longer instead of cutting every beat. Photos are held still.
- **Transitions: high-quality, movie-style, on every video** (owner, Dec 31, 2026, in the "TikTok editing 3" chat, for every TikTok chat: "incorporate transitions, high quality transitions, movie style transitions, sound effects that's not too repetitive, and transition noises"). This replaces MANUAL's original "plain hard cuts".
  - `manual.py` auto-picks them (`pick_transitions`) for any shot without a `trans`. Into full-screen: zoom-through, whip-pan (either direction) or film burn/light leak. Out of it: whip, camera flash, zoom or glitch. Full → full: whip, glitch, burn or flash. Inside the split, every other B-roll swap is a bottom-half `swipe` with motion blur (the face never moves); the rest are plain cuts. Plus one or two dotted wipes (`trans: "dots"`).
  - Never the same transition twice in a row. Motion blur peaks at the cut so both shots stay sharp. Force one with `"trans": "whip" | "whipl" | "zoom" | "flash" | "burn" | "glitch" | "swipe" | "dots" | "cut"`, or set `auto_trans: false`.
- **Sound:** his voice plus **transition noises** under the transitions (same Dec 31 instruction). Each transition gets a matching sound (whooshes for whips, a vacuum/speed whoosh for zooms, a shutter for flashes, airy wind for burns and swipes, a short digital tick for glitches), quiet under the voice (levels 0.16–0.26), with slight pitch and level variation. Never the same file twice in a row, least-recently used first, at least `sfx_gap` (1.6 s) apart; plain cuts are silent. No music, no risers, no impacts mid-sentence. The render prints the `SFX:` list; check it.
- Run: `python3 editor/manual.py plan.json` (plan keys in its docstring).
- Plans can pre-crop any source with `crop: [x,y,w,h]` (drop burned-in captions and other creators' text).
- **Scope in this copy:** the MANUAL layout needs his talking head. Faceless videos stay full-screen only (Dec 27 rule). Whether they also take MANUAL's yellow spoken word and drop number cards and data bars is not settled: his Dec 28 RANK rule says no yellow spoken word. The Dec 31 movie-style transitions and transition noises apply to faceless videos too ("all of the videos in my TikTok chats"). Ask him before changing the faceless look.

### Approved for channel/growth videos: 3D graphics version (owner, Jan 1, 2027: "I love the way that video was edited")
He asked for a "high quality, futuristic style video. Cinematic edits and transitions … great graphics and on-screen video graphics, including my TikTok account, my YouTube channel, my growth, put on-screen graphs". Use this look when he asks for that kind of video; MANUAL stays the default for the others.
- Example: `projects/promo-growth/` (`3d/*.mjs` three.js scenes, `make_plan.py`, `render_shots.sh`, then `editor/manual.py`).
- Exact 50/50 split with his face on top, about half the runtime full-screen 3D, one scene per phrase, each landing on the spoken word. Black studio with real platform colours and gold; no HUD, brackets or scan lines.
- Real numbers only, each with its source in NOTES.md. MANUAL captions, lower on full-screen shots (`cap_full_y`). Movie transitions with quiet, varied sounds.

## Previous house style (Dec 23–31, 2026, replaced Dec 31): PHONE (`editor/phone.py`)
**No longer the default.** It was the primary editing style for every TikTok, in every TikTok editing chat (owner, Dec 23, 2026, after rejecting the FUTURE cut as "look[s] Claude asf. Do something different": "Much better editing save that style and just make it where a lot of the B roll comes out of the split screen and covers the full screen for future videos save this style in all my TikTok chats"). It replaces FUTURE. All hard rules, fact-checking, voice, no-caption-echo, posting and cover rules still apply. First video: `projects/new-dec23/` (Oregon / Kidali); cards in `projects/new-dec23/gfx2.py`.
- Same plan format as FUTURE/VIVID, run with `python3 editor/phone.py plan.json`. Talking head top half (untouched except the vignette), hard 50/50 split.
- **Lots of full-screen B-roll (owner, Dec 23):** B-roll should often break out of the split and take over the whole frame (`"full": true`), not just at act turns. Aim for roughly 40–50% of the runtime full-screen, swapping between split and full every few shots. Full-screen still needs sharp sources (vertical ≥1080×1920, 4K, or a photo ≥3000 px): go find more of them, and render cards at 1080×1920 so they can go full-screen too. Lower-res photos/clips stay in the split. Captions drop to the lower third on full-screen shots; keep card content clear of y≈1380–1560.
- **No "Claude look":** no dark navy grid, cyan corner brackets, glowing Orbitron/mono HUD text, scan lines or colour grade. B-roll is shown as-is.
- **Cards look like real phone screens/objects**, light and native: Notes app list, iOS-style widget, Stopwatch app, Calendar month/event list, a printout with yellow highlighter and red marker circle, a red track with runner dots. Inter font (system `/usr/share/fonts/opentype/inter/`), small grey "Source: …" line. Checked facts only.
- **Cuts:** hard cuts with a short punch-settle zoom on the new B-roll (the face never moves). No scan/pixel/holo transitions.
- **Captions:** plain white words that pop in, Inter Display Black, mixed case (not ALL CAPS), thin black outline; key words slightly bigger.
- **Sound:** only a soft air swish into/out of full-screen, ≥4 s apart; everything else silent.
- **Credits:** small plain white Inter text, top-right of the B-roll, no underline.
- **Cover:** wordless; the subject cut out at native scale with a white rim over a real-object prop from the story (e.g. the marked-up printout) on a blurred photo, with grain (`projects/new-dec23/cover/make_cover.py`).

## Previous house style (Dec 5–23, 2026, replaced Dec 23): FUTURE (`editor/future.py`)
Was the primary style until PHONE replaced it on Dec 23. **It was the primary editing style for every TikTok, in every TikTok editing chat** (owner, Dec 5, 2026: "move this editing style to the primary editing style for these TikTok videos, push it into every chat"). It replaces VIVID, v2 cinematic and Yohan Blake as the default; their fact-checking, voice, posting and no-caption-echo rules still apply.
The owner rejected VIVID after one video ("I don't like the editing style. Revert back to the original or do something futuristic"), picked "Futuristic (new)", and approved the test: "I like it. I feel like the overlay on the bottom shouldn't be as much. Don't make the transition noises too repetitive. Find other B-roll footage online that's relevant … that can sometime even take over the full screen." First video: `projects/marathon/`.
- Same plan format and layout as VIVID (talking head top half, B-roll bottom half, exact hard split, captions on the lower part of his shot), run with `python3 editor/future.py plan.json`.
- **Captions (owner, Dec 5, 2026: "just make it regular white words that's popping up versus the futuristic colors and it glitching. I don't like that. That's doing too much"; "make them a bit smaller where they fit the full screen, because some of those are going outside of the frame"):** plain white Montserrat Black with a thin black outline and soft drop shadow, each word pops in (quick scale-up), key words only slightly bigger and still white. No decode/glitch, no glow, no coloured or gradient fill. Sizes 58/68 px in the split, 52/60 px on full-screen shots; a line is scaled down to fit 920 px so it never leaves the frame. Applies to every chat.
- **Bottom overlay kept light:** gentle cool grade (colour 0.9, faint blue shadows), very faint scan lines, thin small cyan corner brackets only. No REC timer or other HUD clutter.
- **Transitions:** scan line, pixel dissolve, hologram flicker (plain cuts mixed in).
- **SFX:** synth set (sweep, data chirp, holo pad, glass ping, air swish, low pulse), chosen per transition, never the same sound twice in a row, at least 4 s apart, every third split transition silent.
- **Full-screen takeovers:** a shot with `"full": true` fills the frame (sharp vertical video or high-res photo only); captions drop to the lower third, stats move up. `"crop": [x,y,w,h]` pre-crops a source (e.g. to drop burned-in news captions).
- **B-roll:** find real, relevant footage online for what he talks about: news clips from Dailymotion (search API + yt-dlp, best height), Wikimedia Commons photos. Credit sources on screen (small mono credit, top-right of the B-roll) and in CREDITS.md.
- **Stats:** plain white number (same caption type, no decode/glow) with mono label/sub-line, low on the B-roll half (off faces), checked facts only; fitted to width.
- **Cover:** subject photo as a glowing card (or clean cut-out) over the blurred scene photo, Orbitron headline (`projects/marathon/cover/make_cover.py`).

## Previous house style (Dec 4–5, 2026, rejected Dec 5): VIVID (`editor/vivid.py`)
The owner said viewers call his edits "Claude edits": the fonts, colours, transitions and text boxes all look generic ("the orange color, the text box below, all that looks Claude made"). He rejected three mock-up looks (track broadcast, cut-and-paste zine, 16mm doc), kept "the talking head covers the full top", asked for "vibrant colors, edits, transitions, sound effects", then: "the split … not precise" and "the captions in the middle … I want them … at the top [half], at the bottom [of it], not merging in between the split screen". First video in this style: `projects/indoor-200/`.
- **Layout:** talking head full-width on the top half (1080×960 intermediate), B-roll on the bottom half; an exact 50/50 split with a hard edge: no shadow band, no line, nothing crossing it.
- **Captions:** no boxes, no orange theme. Dela Gothic One, 2–3 words, each word pops in with a bounce, white with a black outline and a hard coloured shadow that rotates per phrase (cyan #00E5FF, magenta #FF2D95, lime #B6FF00, sun #FFD600, violet #8C52FF). Key words bigger with a pink→orange→yellow fill. They sit on the lower part of the talking head and never cross the split.
- **B-roll:** saturated (+32% colour, +10% contrast), slow push on photos. Lower-res clips (close to 1080p) stay in the bottom half as-is, never upscaled.
- **Transitions:** rotate colour slice (pink/cyan/lime bands sweep), RGB glitch punch-zoom, light streak; a plain cut now and then. Never the same twice in a row.
- **Sound:** original synthesized SFX on each transition (whoosh / glitch zap / shimmer) and a soft pop on stat pops and the poll, at least 2.5 s apart, under the voice. No stock library sounds.
- **Graphics:** stat pops (big gradient number + small white label, no box) on the B-roll half for checked numbers only; small credit with a gradient underline; end poll in the same type. Still no big text repeating the captions.
- **Face:** untouched except the vignette; quick punch-ins with a tiny settle shake on big lines.
- **Cover:** his/the subject's real photo, cut-out with a white rim and pink/cyan hard shadows over the blurred photo, Dela Gothic headline + gradient number (`projects/indoor-200/cover/make_cover.py`).
- Setup on a fresh machine: `pip install faster-whisper "opencv-contrib-python-headless<5" "rembg[cpu]"`, Dela Gothic One font (setup.sh), FSRCNN model (setup.sh). (No upscaling: see the Dec 6 hard rule.)
- The v2 cinematic and Yohan Blake sections below are previous styles; their fact-checking, voice, posting and story rules still apply.

## Previous default editing method (from Nov 17, 2026): the v2 cinematic style
**No longer the default; MANUAL above is.** Every TikTok chat used this style (owner, Dec 1, 2026: "apply this editing style to all of my TikTok chats"; the first "TikTok editing" chat had kept the Yohan Blake style and switched on Dec 1).
The owner said viewers called the old edits "regular Claude editing" with "stickers slapping on the screen" and asked to go "higher and more complex". He approved the Gift Bright test (`projects/gift-bright/`, `exports/gift_bright_v2style_test_hq.mp4`) and chose this style for the next video. It overrides the sticker-density and split-screen parts of the Yohan Blake method below; the fact-checking, story-arc, sound and voice rules still apply.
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
- **Watermarks:** remove burned-in repost text from clips (`delogo`) before using them.

## Previous default editing method: the Yohan Blake edit
**No longer the default; MANUAL above is.** The owner reconfirmed this on Nov 6, 2026: every TikTok should match the Tebogo vs Lyles edit (`exports/tebogo_lyles_tiktok.mp4`, built in this style) unless he asks for something different.
- **No neon theme.** The owner rejected the neon look from the 30-second test and Breaking 21 edits: no `neon`/`battery` graphics, no neon caption colors, no per-video "epic" transition or sound overrides. Use the house red/yellow captions and this style's graphics. The owner called `exports/yohan_blake_tiktok.mp4` "perfect" and "probably the best video". Its plan is `projects/yohan-blake/plan.json` and its notes are in `projects/yohan-blake/NOTES.md`. Copy its structure, pacing, graphics and transitions unless the owner asks for something different.
- **Graphics and transitions:** the owner said both were "on point". Keep the same mix and density:
  - The auto-picked viral transitions, with no per-segment overrides.
  - A graphic on almost every beat (keywords, stamps, boards, bars, counters, a poll).
  - **No name tags.** The owner rejected the red-box `name` graphic (Nov 11, 2026) for every video; `name_tags: false` in `style.json` makes `build.py` skip them. Introduce a person with a `keyword`, the captions, or the `podcast` mic badge for a guest clip.
  - Don't thin them out or swap in new styles without asking.
- **Footage rights (owner, Nov 12, 2026):** for TikTok edits, use the real footage: broadcast race clips, news packages, interviews and athlete profiles, cut in as B-roll and soundbites. Don't use it in anything made for YouTube; YouTube versions need licensed or the owner's own footage. Credit the sources in `CREDITS.md`.
  - Where to get it from the cloud session: Dailymotion mirrors a lot of athlete profiles and interviews (search its API, download with yt-dlp), and some news sites embed downloadable video (NBC News, Fox News, ABC13).
  - YouTube, FloTrack and MileSplit block downloads here. Don't try to get around that; list those clips in `footage_wanted.md` for the owner to drop in Dropbox.
- **Pull relevant historical media online whenever the owner's footage doesn't cover the story.** That means photos of the athletes, races and moments being discussed. Use it even when he sends B-roll, if a moment he talks about isn't covered. See "When the owner sends only a talking head" below for sources and rules.
- **Story arc:** build the edit as an argument with a payoff.
  1. **Hook (0–15 s):** the subject full-screen, the claim as a `keyword` ("ALWAYS 2ND TO BOLT?"), a `stamp` on the punchline ("BIGGEST LIE"), and `bubbles` for "what people say online".
  2. **Context:** what's true about the subject, shown as data (an all-time `board`, a `pin` for where it happened, a `stamp` for the twist, e.g. "NOT A CHAMPIONSHIP").
  3. **Turn:** cut to full-screen on the key fact, with a `data` counter.
  4. **The real story:** each new person introduced in the voice/captions (or a `keyword`), then a `board` listing the evidence, one row landing on each spoken item (`times`).
  5. **Callback:** full-screen with the claim stamped again ("WRONG ERA?" → "LIE").
  6. **Proof:** actual results for each event the owner names (`bars` with real times, the subject's place in the name), with a stamp on each verdict ("4TH PLACE", "4TH AGAIN").
  7. **Ending:** `poll` on the core question ("BORN IN THE WRONG ERA? YES / NO").
- **Pacing:**
  - A graphic on almost every beat, about every 3–5 s.
  - A new B-roll shot every 4–7 s.
  - Full-screen at each act turn (4–5 per video), with `hit` on the two biggest.
  - Punch-in zooms on the owner's rhetorical questions ("Where was he?").
- **Facts on screen:** the owner's claims are backed by real, checked numbers: official times and places, all-time ranks. Never invent data. List every added fact in the project NOTES, and tell the owner where his wording differs from the record.
- **When the owner sends only a talking head:**
  - Pull B-roll from Wikimedia Commons: freely licensed photos of the athletes and races, ≥2800 px.
  - Generic scene B-roll (stadiums, passports, cash, indoor tracks) can come from Pexels through `vidiq_find_broll` (1 credit; vertical 1080×1920+ files work full-screen). Avoid Olympic race footage (IOC rights).
    - Search by category and by file name.
    - Download slowly, because Commons rate-limits. When upload.wikimedia.org returns 429, fetch the API's `iiurlwidth=1920` thumb from the Composio workbench and pull it down via `upload_local_file`.
    - Bake in EXIF orientation, and cap photos at 3200 px for render speed.
  - Write `CREDITS.md` (CC BY / CC BY-SA need a caption credit) and tell the owner the caption line.
  - YouTube race footage can't be downloaded from the cloud session (bot check; don't try to get around it). List the official uploads in `footage_wanted.md` so the owner can send them; they'd go in the bottom half.
  - Full-screen photos must be vertical or large enough to crop to 9:16 sharply. A wide landscape photo crops to an awkward slice, so use it in the split only.
- **Graphic layout limits (learned on this edit):**
  - `board` rows: keep `event` to about 20 characters, and only use `tag` on short rows, or the value gets clipped.
  - `bars`: at most 4 rows in the split. For 5+ results, use a `board` (rows like "5 · YOHAN BLAKE", with a `tag`).
  - Check a frame after each data graphic lands, plus the full-screen shots, before exporting.

## Workflow
1. **Get the files.** Files over 30 MB come as Dropbox links.
   - Share links (`/scl/fi/...`): download with `?dl=1`.
   - Transfer links (`/transfer/...`): run `node editor/fetch_dropbox_transfer.js <url> <dir>`. You get a zip; unzip it into its own folder.
   - **Guest soundbites:** when the owner references someone's interview or podcast, cut the guest's best 15–25 s into the A-roll right after the owner introduces them. The guest's footage takes the top "speaker" slot, in the same 1440×1280 framing with any on-screen banners cropped off. Match its loudness to the owner's voice, and merge the guest's captions into the timeline. See `projects/flotrack-masai/`.
2. **Transcribe** with `transcribe.py … medium.en`, then fix names and numbers by hand (check bibs and graphics).
3. **Crop** the talking head to the top-half framing (1440×1280 intermediate), then run `tighten.py` to cut dead air. Check the result is still at least 61 s.
4. **Write `plan.json`** in the MANUAL format for talking-head videos (docstring of `editor/manual.py`; example `projects/dec24/plan_manual.py` on branch `claude/friendly-thompson-g86ri2`): 1080×960 face, words, `shots`. Faceless videos use `editor/rank.py`.
5. **Render** with `python3 editor/manual.py plan.json` (faceless: `editor/rank.py`), check sample frames, then export to `exports/` and push.
6. **Deliver to the owner's Dropbox** too: save every finished export to `/TikTok Exports/` in his Dropbox. He's connected it through the Composio connector (account "Erin Brown Track & Field").
   - Files over about 150 MB can't go through `DROPBOX_UPLOAD_FILE`. Use `DROPBOX_SAVE_URL` with the file's GitHub LFS URL (`https://media.githubusercontent.com/media/<owner>/<repo>/<branch>/exports/<file>`), so Dropbox fetches it server-side.
   - Check the returned `content_hash` against the local file (SHA-256 of the per-4 MB-block SHA-256s) before telling the owner it's there.
   - He can also put raw footage in his Dropbox and name the folder; read it from there instead of asking for share links.
7. **Write a title** for every video: a one-line, YouTube Shorts style hook (the owner asked for this on all of them).
   - Lead with a name people search plus the conflict or twist (e.g. "He Refused to Leave the Track… 11 Years Later, Track Banned Him").
   - **About 6 words max** (owner, Jan 1, 2027, after "Olympic Champ Athing Mu Is Pregnant… and Says She's Not Done": "That title is too long for YouTube. It should be around 6 words max"). E.g. "Pregnant Athing Mu Isn't Done Yet". One emoji at most.
   - No claim the video doesn't back up.
   - Put it at the top of the project's `NOTES.md` and give it to the owner with the finished video.
7-0. **When to post (owner, Jan 1, 2027, in the "TikTok editing 3" chat, for every TikTok chat; replaces the wait-for-his-cover rule in 7a):** "automatically post them when you're done when I agree with the thumbnails. Or if you just make the thumbnails a high quality photo of what I'm talking about, I don't have to come in and manually approve."
   - Cover is one sharp, high-quality real photo of the subject, with little or no text and no collage: post as soon as the video is done and checked, without asking. Make this the default cover.
   - Any other cover (collage, graphic, headline): show it to him first and post once he OKs it.
   - This covers posting only. Clone-voice scripts still need his OK before recording.
   - Where to post: all four platforms, unless he has named fewer for that video or batch (the 2-minute Facebook batch: see that section).
7a. **Covers: the owner makes them himself (superseded Jan 1, 2027 by the rule above; owner, Dec 15, 2026, for all TikTok videos in all chats: "I don't like any of these covers … allow me to make them myself … Let me know when the videos are done being made, so I can upload the covers before you post them").**
   - When a video is finished and checked, tell him it's done (with the export link) and **wait for his cover before posting anywhere.** Don't make or use your own cover unless he asks.
   - Build the upload copies with his cover (`editor/social_cover.sh`, and his 16:9 thumbnail for YouTube), then post. This pauses the auto-post approvals below until his cover arrives.
7b. **Send it to the owner's TikTok and Instagram** (set up Nov 12, 2026) through the vidIQ connector, once he approves the video:
   - **Track videos** (every chat) go to the TikTok account **"Erin Spider Brown"** (`platformAccountId` `_000ssAV0cJxYmcJ0XSxwm8rgS87rI5_tVPx`).
   - **GTA videos** (the GTA chat) go to TikTok **"6starfiles"** (`_000q3uBIYM4vO1HWm18pq2_3BVJbWI6uGec`). Never mix the two.
   - **Cover thumbnail on every upload (owner, Nov 12, 2026):** neither upload API takes a cover image, so build the upload copy with `editor/social_cover.sh <export> <thumb.jpg> <out> [bitrate]`. It puts the 9:16 cover as the first 0.1 s, which TikTok and Instagram use as the cover; the audio is copied untouched. Upload that copy, not the bare export.
   - **Track videos also go to Instagram @e.diamondz as a Trial Reel** (`vidiq_instagram_publish_reel`, account `29211548525143718`, `trialParams.graduationStrategy: "SS_PERFORMANCE"`, so Instagram shares it to followers automatically when it performs; no AI label; owner confirmed Dec 3, 2026, replacing MANUAL). Instagram refused a video over 100 MB on Jan 1, 2027, so for a bigger export make an IG copy under 100 MB (CRF ~19, audio copied, SSIM ≥ 0.99). Older note: Instagram takes at most 299 MB and 15 min, so upload a ~5 Mbps copy if the export is bigger.
   - **YouTube Shorts too (owner, Nov 13, 2026):** every TikTok video also goes to his main YouTube channel **The Erin Brown** (`UCiMHg3V2Q414zFIjb8PyTcg`) as a Short, using **the TikTok cut as-is**, news footage included. He chose this over the stock-only YouTube versions after being told about the copyright-claim risk; this overrides the "not for YouTube" line in Footage rights. Title = the video title + " #Shorts", category 17 (Sports). Ask him the privacy (he chose public for the NIL Short).
   - **Facebook Page too:** API-posted Instagram reels don't trigger Instagram's auto-share to Facebook, and trial reels go to non-followers only, so every Instagram video is also posted straight to his Facebook Page **E.Diamondz** (id `506309812910570`). vidIQ has no Facebook Page connected; post through the Composio facebook connection (account "Erin EDiamondz Brown") with `FACEBOOK_PUBLISH_PAGE_REEL` (`page_id`, `file_url` = the export's public GitHub LFS/raw URL, `description` = title plus hashtags, `video_state: PUBLISHED`). Before posting, check `FACEBOOK_LIST_PAGE_REELS` for a reel of the same length, so the same video isn't posted twice (another chat had to delete 6 duplicates on Nov 17).
   - Upload the export with `vidiq_video_upload` (`localFile` for files over 299 MB), then `vidiq_social_post_draft_create`. The caption is the title plus a few hashtags.
   - **#5minuteplus (owner, Dec 12, 2026: "when I post any video that's 5 minutes or longer on TikTok, be sure to include the hashtag #5minuteplus"):** every TikTok caption for a video of 5:00 or longer includes `#5minuteplus`. Put it on the other platforms' captions too unless he says otherwise. Over 3:00, the YouTube upload is a regular video, not a Short: drop "#Shorts".
   - **5+ minute videos go to YouTube members-only, with a high-quality 16:9 thumbnail (owner, Dec 12, 2026, relayed from another chat; confirmed here Dec 15, 2026 on the Michael Johnson video: "It should go on members only on YouTube").** Upload to **The Erin Brown** as a regular video (no #Shorts) with a 1280×720+ custom thumbnail built to the cover quality bar in step 8. The upload APIs only offer public / unlisted / private, so upload it **private** (never public), then tell the owner to switch Visibility to **Members** in YouTube Studio; don't call it members-only until he has. TikTok, Instagram and Facebook still post publicly as usual.
   - Owner's settings: `privacyLevel: PUBLIC_TO_EVERYONE` (**public**; owner, Nov 13, 2026: "make sure when you post the videos on TikTok that they're public and not private"), `allowComment: true`, `musicUsageConfirmed: true` (he accepted TikTok's terms).
   - **Standing approval (owner, Nov 17, 2026): "post it to TikTok, YouTube Shorts, Instagram trial reels, as well as Facebook. And do that for every TikTok that you create."** Once a video is finished and checked, post it to all four without asking again: TikTok public, YouTube Short public, Instagram trial reel (SS_PERFORMANCE), Facebook Page. Use the title plus hashtags as the caption, and send him the links. If he has asked to review a video first, wait for that.
   - **Reconfirmed (owner, Nov 24, 2026): "When a video is done, post automatically. You don't have to ask for my permission anymore. Just go ahead and post on all platforms."** Never stop to ask before posting a finished video. Post right away: if vidIQ suggests a later TikTok time for pacing, ignore it and post now (he asked for "right now" when one was scheduled on Nov 18).
   - Check `vidiq_social_post_status` until it's `completed`.
8. **Cover thumbnail (superseded Dec 15, 2026: the owner now makes his own covers; see 7a).**
   - **Current thumbnail standard (owner, Dec 31, 2026, overrides the other cover notes, including the Dec 18 one below, where they differ): `exports/thumbnails/reference/fence_jump_owner_thumb.png`.** He made it himself: "These are how I want my thumbnails to look. High quality, enhanced, clear, etc. … Not that blurry slop you be making."
     - **One photo is now the default (owner, Jan 1, 2027, on the Athing Mu cover: "should not be a collage. It should be a high quality photo of her with little to no words on the screen").** Use the collage below only when he asks for it or OKs it; the sharpness rules apply to both.
     - Clean photo collage: 2-3 real photos of the actual moment, edge to edge, split by thin white lines (two side by side on top, one wide below). Full 9:16.
     - Everything crisp and clear: enhanced photos with sharp faces, bibs and fabric, natural bright colour. No blurred or darkened backdrops, no cut-outs with glow, no waxy upscales, no blurred bars above and below.
     - Red circle plus a bold red arrow with a white outline on the key moment. No headline text.
     - Small web photos (about 1200 px) must be properly enhanced first. A plain resize or `upscale.py` alone looked soft or waxy. If they can't be made clear, tell him and ask for his own thumbnail or better photos; don't ship a blurry one.
     - If he sends his own thumbnail, use it as the cover unchanged.
     - Applies when Claude makes the cover (7a still applies). "Enhanced" is for cover photos only: the no-upscaling rule for the video itself stays. Never change a real person's face, body or what they were doing.
   - **Dec 18, 2026: the poster template below reads as AI to him** (Kenya cover: "Those words look AI. That formatting look AI. That red and yellow color scheme … looks AI"). If he asks for a cover, copy his own covers instead (`exports/thumbnails/flojo_super_spikes_thumb_owner.png`): one full-bleed real photo with the athlete in the real scene (no cut-out on a dark background), a short two-line question (white line, one warm-yellow line, heavy italic sans, soft shadow) in open space beside the subject, and nothing else. No kicker, slab, quote line, rule, glow or grain. Only if he asks you to make one, build it in the style of the covers the owner currently uses (he sent examples on Nov 10, 2026, and rejected a split close-up and a plain photo with Anton text).
   - **Format:** 9:16, 1080×1920 JPG, saved to `exports/thumbnails/<video>_thumb.jpg`. Also save a 3:4 grid crop (`_thumb_3x4.jpg`), with everything important inside it. Deliver both to Dropbox with the video.
   - **Photos (owner, Nov 18, 2026):** official, high-quality photos of the athletes in the story only, e.g. press photos from the news articles (their lead images, at the largest size the site serves) or race photos he sends. **No screen grabs from videos, and never the owner himself.** Make it a designed graphic, not a plain photo.
   - **Design (owner, Nov 18, 2026: "the font sucks, the coloring sucks… make it eye-catching and high quality"):** magazine-poster layout, typeset in HTML and rendered with Playwright (see `projects/eat-some-food/cover/`). That means a cinematic grade with film grain, a small tracked kicker, a giant condensed headline *behind* the cut-out athlete, a clean skewed red slab for the key fact, and a gold quote line. No clip-art arrows or brush swipes on these.
   - **Background:** one sharp, full-bleed real photo (no AI images). The subject is cut out (rembg `u2net_human_seg`) and graded punchy, and the background is slightly blurred and darkened.
   - **Headline:** a big, bold, slanted headline in Montserrat Black: a white line over a yellow-gradient line, black stroke, drop shadow, with a tapered red brush swipe under it (e.g. "THE NEXT / BOLT?", "NO ARMS / NO LIMITS").
   - **Extras when they help the story:** a circle inset with a white/red ring and glow, a short red label tag, and a curved red arrow with a white outline pointing at the subject.
   - **Checks:** photos at native resolution, never enlarged. Faces, hands and gestures must not be cut off or covered.
   - **Example:** `projects/matthew-boling/thumbnail.py`.
- **Exports too big for GitHub's 100 MB limit at full quality** go through Git LFS (`exports/*_hq.mp4`). Measure SSIM against the master and keep it at 0.98 or higher, rather than squeezing under 100 MB and losing quality.

## Setup in a fresh session
Run `editor/setup.sh`. It installs faster-whisper and downloads the fonts and the Mixkit sound library into `editor/assets/`, which is gitignored. Node Playwright and Chromium render the graphics.
