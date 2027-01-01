# Track's Secret Blood List Got Leaked. Only 1 of These 6 Got Caught
Title: **Track's Secret Blood List Got Leaked. Only 1 of These 6 Got Caught**
Caption hashtags: include #5minuteplus (5:33). YouTube, if used: private first, then members-only.
Status: v3 rebuilt Dec 28, 2026 after "the whole video is wrong"; not posted (see the end).
Format: countdown (#6 to #1), RANK style, 100% full-screen, cloned voice C.

## Owner's notes while it was being made
- Highlight Jakob's brother, Norway's parent-permission rule, and the dad coaching the brothers (parts 09-11).
- "Don't pronounce any of the names with any accents": every part with a drifting name was re-recorded with plain American respellings and checked with `tools/namegate.py`.
- "I also don't want all that random stock footage of women and random people": no stock clips with strangers. Lab clips show tubes, machines and gloved hands only.

## v3 angle (owner, Dec 28, 2026)
"It's trying to make these guys seem innocent when they're clearly on this list for a reason." Script: `SCRIPT_v3.md`; exact words read: `parts_yt.py`.
- Leads with what the experts wrote and his opinion of it. No "never been banned" lines. It never states "he doped" as fact except Kiprop (EPO, 4 years), and never says "levels elevated": the leaked sheets show expert opinions, not blood numbers.
- Kept because leaving them out would be false: Farah's later sheet says "Now flagged as Normal"; the judges found no evidence Salazar gave his runners banned drugs; Jager says he never took anything; Diack appealed and died first.
- Norway: the rule covers under 18s, not U20s.
- Changed from the approved script: the blood explainer (part B) uses an earlier recorded wording, because every take of the new wording failed the voice check. Lost line: "he looked at everything else it could be and still picked doping".

## Checked facts
Sources for every line are in `RESEARCH.md`. On-screen labels: London + Rio (Farah's 5K/10K golds), April 2016 follow-up sheet, Tokyo + Paris (Hassan), Rio 2016 8:04.28 (Jager silver), Oct 2019 (Norway), 1 liter vs 50 mL (Salazar case), Feb 29, 2020 (Trials marathon), 2011/2013/2015 (Kiprop), Sept 2018 (Kenya blood lab), 2011 study up to 12 weeks, Russia cases from 2011, Sept 2020 4 years with 2 suspended (Diack).
The sheets are redrawn from the leaked images the owner sent; other athletes' rows are blurred. The Parker email quote is word for word from the 2019 ruling.

## Picture notes
- Photos aren't always from the race he mentions: Farah is London 2012, Hassan is Stanford 2019 / Budapest 2023 / Paris 2024, Henrik is Bislett 2026, Shobukhova is London 2012.
- `Heat1500mMenOGRio2016_01` is Manangoi, not Kiprop: not used.

## Rebuild
`parts_yt.py` -> `procvo_yt.py` (picks in `voice_yt/picks.json`) -> `assemble.py` -> `make_plan.py` (reads `shots.txt`) -> `python3 ../../editor/rank.py plan.json`; preview with `python3 tools/frames.py work/pv_`; `tools/credits_md.py` writes CREDITS.md.

## Export (v3)
- 5:33, 1080x1920, 30 fps, -14.0 LUFS, peak -2.2 dBFS; no black or frozen frames.
- `exports/passport_leak_tiktok.mp4` (92 MB, SSIM 0.978-0.987, just under the 0.98 target on one stretch). Best copy, with the owner's cover: Dropbox `/TikTok Exports/passport_leak_v2_tiktok.mp4` (235 MB, content_hash verified) = vidIQ upload 1c73b737-3706-4c2a-94de-69fae8e6b590. Post that one.

## Posted: v1 only (Dec 28, 2026 UTC)
- With the owner's own cover (`exports/thumbnails/passport_leak_thumb_owner.png`) as the first 0.1 s. Not on Instagram or YouTube.
- TikTok (Erin Spider Brown): vidIQ post 6d5e3705-1ca4-42b9-a107-2b6634c0e0be, public.
- Facebook Page E.Diamondz: https://www.facebook.com/reel/2240359846871631/

## Voice redo (Dec 28, 2026)
- Owner took the TikTok down: Sifan and Jakob were said wrong, and the voice did not match his YouTube chat. The Facebook reel still has the old voice.
- New voice uses the YouTube recipe (see CLAUDE.md). Sample for his OK: `voice_yt/sample_youtube_voice.mp3` (raw take `voice_yt/raw/01_t4.mp3`). ElevenLabs flow Q7kX5QGYL8utMeFzQfdx, node "yt S1".

## Posted: v3 (Dec 28, 2026 UTC, owner approved)
- TikTok: https://www.tiktok.com/@erinspiderbrown/video/7724343847236406542 (vidIQ post 2466dc0b-def0-4572-9b44-f6a064924b5e)
- Facebook reel id 1055940700882424: https://www.facebook.com/reel/1055940700882424/
- Caption: title + #trackandfield #track #running #mofarah #5minuteplus. Not on YouTube or Instagram.
- v1 Facebook reel 2240359846871631 deleted the same day (owner approved).
