# I Ranked Every Track Event By How Bad It Hurts
Status: owner approved the script and style Dec 28, 2026 ("Yes"). Built and posted Dec 28 (see the end).
Title: **I Ranked Every Track Event By How Bad It Hurts**
Caption hashtags: include #5minuteplus (5:02).
Format: ranking (#10 to #1), 100% full-screen, no split, not a documentary. Berian (`projects/boris-berian/`) is parked.

## Checked facts
- Triple jump step: 15.2x body weight, 7 national-level jumpers (Perttunen 2000, PMID 10855682). 160 lb x 15 = 2,400 lb.
- Paris 100 m: Lyles 9.784, Thompson 9.789 (see the Lyles project).
- Lyles 200 m Paris: 19.70, bronze, Covid, left in a wheelchair (PBS, NBC, ABC).
- Peak lactate, 58 U20 men, separate groups per event: 100 11.05, 200 14.42, 400 18.27, 400H 16.25, 800 15.53, 1500 14.71, 3000SC 11.87, 5000 8.65 mmol/L (Gupta 2021, PMID 33848978).
- Same 8 runners, both races: 400 flat 18.84 vs 400H 16.14 (Gupta 1999, PMID 10776485). Flat was also run faster (51.65 vs 58.27 s).
- Lactate shows how hard the race taxed the body; it is not a direct pain score. The ranking is his opinion.
- Farah fell on lap 10 of the Rio 10,000 and won, 27:05.17.
- Ingebrigtsen, Paris 1500: 54.9 at 400 m, "at least two seconds too fast", 4th in 3:28.24.
- Steeplechase: 28 barriers + 7 water jumps. Girma (WR 7:52.11) fell on the last lap in Paris, hit his head, stretcher; later reported in good shape. Reports conflict on whether he lost consciousness, so the script doesn't say it.
- Hawkins, 2018 Commonwealth marathon: collapsed while leading. Lead (41 s to ~2 min) and distance left (1.5 miles to 2 km) vary by outlet.
- Rudisha 1:40.91: 49.28 first lap. 800 m VO2 fell 24% in the final part, 5 runners (Thomas 2005, PMID 15795810).
- Warholm, Tokyo: "The lactic acid is just crazy, I couldn't feel my legs."
- Dos Santos 45.80, Zurich, Aug 27, 2026 (World Athletics lists it as the WR).
- Van Niekerk, Beijing 2015: 43.48, stretcher, hospital, no lap of honour, released that evening.

## Style sample (Dec 27, 2026)
`exports/rank_style_sample.mp4`, 34 s: old 400m voice, existing clips and photos, no new spend. Built with `sample_plan.py` + `editor/rank.py`.
Photo credits: Eric Salard (CC BY-SA 2.0); jenaragon94, Paul Rowlett, Indigo Nolan (CC BY 2.0); Filip Bossuyt (CC BY 4.0).

## Build (Dec 28, 2026)
- `procvo_c.py` -> `vo_c/parts` -> `assemble.py` -> `make_plan.py` -> `python3 ../../editor/rank.py plan.json`. Preview every shot first: `python3 tools/frames.py work/pv_`.
- About 200 full-screen shots, average 1.5 s; nothing in a split.
- Wording changed after he read the script, so every line passed the accent gate: 00a, 02a (Kishane Thompson's name is no longer said; his time is on screen), 03a (two sentences longer, to get past 5:00), 06a, 06c, and 09a ("Under my four hundred video").
- Stand-in pictures: the Farah, Warholm and Rudisha photos aren't all from the race he names (Farah is London 2012, Warholm is Budapest 2023 and Zurich 2026, one Rudisha photo is Heusden 2010). The Girma, van Niekerk, Lyles and Hawkins medical moments use stock paramedic/hospital clips. No photo shows Girma.
- 28 + 7 counts the barriers and water jumps of a 3000 m steeplechase. The recap bars are the Gupta 2021 averages; the 5K bar shows 8.65 rounded to 8.7.

## Export
- 5:01.7, 1080x1920, 30 fps, -14.0 LUFS, peak -2.7 dBFS; no black or frozen frames.
- Dropbox `/TikTok Exports/pain_ranking_tiktok.mp4`: full-quality copy (132 MB, CRF 24, SSIM about 0.98), content_hash verified. The GitHub copy is smaller (97 MB, SSIM about 0.97).
- For upload, build from `out/pain_ranking_master.mp4` with his cover (`editor/social_cover.sh`).

## Posted (Dec 28, 2026 UTC)
- Owner: "Post that last video on Facebook and TikTok". No cover had been sent, so it went up without one. Not on Instagram or YouTube.
- TikTok (Erin Spider Brown): vidIQ post 1b59e42c-b824-40f9-84f5-c346402f7032, uploaded from the master, public.
- Facebook Page E.Diamondz: https://www.facebook.com/reel/1746277413763376/
