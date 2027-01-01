# Trackflation: Is Your PR Still Fast? (Dec 30, 2026)
Status (Dec 30, later): owner deleted the TikTok: "the information was inaccurate. It didn't have the fastest people right. Nor the fastest time. The fastest mile time was like 350 something. It was talking about 405. Do better research." Facebook stays up at his word. Cause: v3 ranked Texas state-meet SEED marks as if they were the fastest marks. v4 (SCRIPT.md) uses the national lists; waiting for his OK before recording.
Old status: v3 script approved Dec 30 ("Yes"), voice cloned, built. Owner: "Post it on TikTok and Facebook when it's done." Picked by owner from 4 pitches ("3").
Title: Trackflation: Is Your PR Still Fast?
Posted Dec 30, 2026: TikTok "Erin Spider Brown" https://www.tiktok.com/@erinspiderbrown/video/7725096031334976798 and Facebook https://www.facebook.com/reel/1530748985619131/ . Not on YouTube or Instagram.
The GitHub export is a 93 MB copy (SSIM 0.962 to the master); the posted and Dropbox copy is the 436 MB one.
Length 7:16. Cover: `exports/thumbnails/trackflation_thumb.jpg` (Joshua Shelton, Pearland, 2026 Texas state meet).

## Method
Seed marks of the state-meet qualifiers, biggest class: 2010 5A (8 per event) vs 2026 6A (9 per event; top 8 used for averages). `tools/compare_texas.py`.
Seeds, not finals: the 2026 sprint finals had +4.0 / +4.6 wind, so final times are not used. Seed lists don't show wind.
- 2010: uiltexas.org historical archive, 2010_tf_5A_qualifiers.htm
- 2026: uiltexas.org 2026_TF_Qualifiers_6A.pdf; results UIL2026_alldivisions_fullresults.pdf

| Event (boys) | best 2010 | best 2026 | avg top 8 | faster | 2026 seeds ahead of 2010 #1 |
|---|---|---|---|---|---|
| 400 | 47.57 | 45.21 | 48.24 > 46.53 | 3.55% | 7 of 9 |
| 4x100 | 40.93 | 39.97 | 41.54 > 40.31 | 2.98% | 7 of 9 (8th 40.94) |
| 200 | 20.92 | 20.27 | 21.53 > 20.93 | 2.78% | 3 |
| 100 | 10.44 | 10.13 | 10.71 > 10.42 | 2.75% | 4 |
| 800 | 1:52.19 | 1:50.79 | 1:55.37 > 1:52.32 | 2.64% | 3 (slowest 2026 seed 1:53.36) |
| 3200 | 9:01.00 | 8:45.14 | 9:16.1 > 9:02.6 | 2.41% | 3 |
| 300H (not in script) | 37.00 | 35.55 | 37.55 > 36.65 | 2.40% | 6 |
| 4x400 | 3:15.77 | 3:08.98 | 3:17.1 > 3:12.6 | 2.29% | 9 of 9 |
| 1600 | 4:13.49 | 4:05.04 | 4:16.4 > 4:11.3 | 1.98% | 5 |
| 110H | 13.67 | 13.43 | 14.06 > 13.82 | 1.72% | 2 |
Girls 1600: 4:55.61 > 4:46.40, avg 13.3 s faster (4.36%), 6 ahead.
Field, best seed 2010 vs 2026: HJ 7-0 / 6-11; PV 16-3 / 16-0; TJ 50-4.5 / 50-2.25; LJ 24-3 / 25-0; shot 64-9.25 / 61-3; discus 185-6 / 177-9. The averages of the top 8 rose in HJ, PV and TJ; the script only talks about the best seed. Field percentages (distance) are not comparable with running ones, so field goes last by "did the best mark move".

## Other facts
- US HS boys under 4:00: 4 through 2010 (Ryun, Danielson, Liquori, Webb), 35 now, 5 new in 2026. Wikipedia list, table counted.
- Boys sub-1:55 in the 800: 305 in 2019, 834 in 2026 (MileSplit, Paul Snyder, June 5, 2026).
- Camden Capehart, Winnsboro, 3A state: 10.02 (+1.9). London 2012 "A" standards: 100 10.18, 400 45.30 (Wikipedia).
- 2010 400 seed #6: Bralon Taplin, 48.52; 7th in the Rio 2016 Olympic 400 final, 44.45, for Grenada. Name on screen only.
- Freshman in the 2026 3200: 9th grader listed with a 9:13.06 seed.
- Owner (Dec 30): "Don't talk about me in this video or my personal best." No PR, no personal lines, no photos of him.
- 47.0 in the 400: ahead of 2010's best seed (47.57); in 2026 seven seeds were faster (7th 46.86, 8th 48.14).
- "Better coaches / phones" is his opinion, not a stat.

## Voice rewrite (v3, Dec 30)
Owner: "go study my videos, how I talk about myself, the lingo that I use, and incorporate that into the script so it won't seem robotic or AI." Read 73 of his real takes (29K words, clone videos left out). What went in: mind you (27 uses), damn / damn near, rolled, the real deal, "it's ridiculous", "a hell of a", "he ain't no junior, he ain't no senior" and "that boy different" (Dewagan video), "Good luck, Charlie", "man", "now", "it was" for "there was", dropped is/are, long and-chained sentences, a jab right after each fact. No stories about him.
New facts: girls 1600 in 2010 had one seed under 5:00 (4:55.61, next 5:00.05); all nine 2026 seeds are under 4:58. Freshman is Avinash Dewagan, 9:13.06 seed. The 2010 4x1 best (40.93) slots 8th in 2026 (8th seed 40.94). "Every school got four fast kids", "history teacher" and the hallway picture are jokes.

## Build (Dec 30)
- Voice: clone, YouTube-chat recipe. Final takes in `voice_yt/picks.json`; every picked piece passes the accent gate.
- Added on screen (not spoken): the seed marks, names and averages above, Cooper Lutkenhaus 1:42.27 at 16, Shadow Creek 3:08.98, Cypress Springs 39.97, Caden Leonard 8:45.14, Joshua Shelton (45.21), and the 2010 vs 2026 list with the percentages from the table.
- B-roll photos show high school athletes from other states and years too (Arcadia 2019, Marist, Belen, Pella and others); only the named people are captioned. Ryan Crouser stands in for the throws, Bolt London 2012 for the Olympic standard. No Noah Lyles, no photos of the owner.
- Photo credits (on screen too): Imagn Images / SI, AP Photo, Defender Network, Atlanta Journal-Constitution, Texas A&M Athletics, Santeri Viinamaki CC BY-SA 4.0; Pexels clips. Full list `broll/credits.json`.

## v4 research: national lists (this replaces the Texas seed data for anything called "fastest")
Main source: Track & Field News high school lists. 2010 boys (Jack Shepard, verified by 11/16/2010), 2026 boys absolute top 25 (Jack Shepard, November 2026), 2010 girls, 2026 girls absolute top 25. Numbers and ranking: `tools/compare_national.py` (ranked by the 10th-best mark in 2010 vs 2026, wind-legal).
- https://trackandfieldnews.com/high-school-boys-list-2010/
- https://trackandfieldnews.com/article/2026-high-school-boys-absolute-top-25-lists/
- https://trackandfieldnews.com/high-school-girls-list-2010/
- https://trackandfieldnews.com/article/2026-high-school-girls-absolute-top-25-lists/
Second sources: Spencer 3:57.24 (RunBlogRun, BroBible, Wikipedia); Taylor 9.94 and 19.75 at Prefontaine (USATF, ESPN, NBC); DeLeon 44.47 over Wilson 44.62 (LetsRun, NBC, USATF); 35 sub-4 boys, 4 by 2010, 5 new in 2026 (Wikipedia list, page states 35).
- 2010 No. 1 in 2026: mile 4:04.38, 100 10.34 (altitude), 200 20.82, 4x100 40.66 = outside the top 25; 110H 13.46 = outside the top 10 (10th 13.45); 400 45.90 = 9th; two mile 8:44.06 = 6th; 800 1:48.20 = 4th; 4x400 3:08.42 = 2nd; high jump 7-4 1/4 = tied; shot 72-10 1/2 and long jump 25-10 3/4 = still 1st.
- Some two mile and mile marks on the lists are converted from 3200/3000/1500 by T&FN. Post-graduation summer marks count, as T&FN counts them.
- Cooper Lutkenhaus is not on the T&FN list (pro). 2026 best 1:42.08, Oslo, June 10, age 17.
- Taylor's high school 100 record is 9.92 (2025); 9.94 is his 2026 best. Don't call 9.94 the record.
- WRONG in v3, don't reuse: "best mile 4:05", throws went backwards, triple jump and pole vault down.
