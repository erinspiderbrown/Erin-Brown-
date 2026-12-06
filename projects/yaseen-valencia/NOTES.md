# Yaseen Abdalla: 2:03:30 for 2nd at the Valencia Marathon (Dec 6, 2026)

**Title:** Yaseen Abdalla Ran 2:03:30… and Still Lost Valencia 🇸🇩 (51 chars)

This one has no talking head. The narration is ElevenLabs, with music and SFX. It's in FUTURE style (`editor/future.py`).
- **Opener (owner, Dec 6, 2026):** no "check it out". It reads the result first (1st Deriba, 2nd Abdalla, 3rd Melak) over full-screen finish-line footage, then goes into him. The section-2 take was edited, not regenerated (ElevenLabs ran out of credits): the "First, who he is" opener and the US half-record line ("faster than the American record, but it don't count") were cut out of take s02_a to reduce the glazing. The US-record point still comes once, at the end.
- **Top half:** a race-data HUD (`hud.py` → `work/hud.mov`).
  - The results board (1st/2nd/3rd), his profile, the marathon log and the −8:11 drop.
  - A live race tracker from halfway to the finish, with 30/35/40 km splits, the last-2.2 km split and the top 3.
  - A "keep it real" facts board.
- **Bottom half and full-screen:** Valencia Noticias' vertical 1080×1920 finish footage, your two Instagram reels of Abdalla in the race, L'Équipe and Arkansas Athletics photos; see CREDITS.md.
  - Full-screen uses only the wide finish shots, which are sharp.
  - The news clip's zoomed close-ups are soft, so they stay in the split at native size, along with the 720×1280 reels.
  - Nothing is upscaled.
- **Tone:** neutral, as the owner asked ("no glazing"). The script says he was 19 s behind, that there was no course record, that the Sudanese record was his own, and that the US record doesn't apply. The finish board shows Deriba's PB next to Abdalla's NR.

## Voice and music
- **Voice:** "Erin Brown 2026" (`uBqzFhqGLj9GteaUaPDl`), eleven_v4, stability 0.45, similarity 0.85, `[calm] [relaxed] [Texas accent]` tags, dialect script (`script_sections.txt`).
  - Flow `HQnMQwEn8phReRZWRFzg`. Two takes per section (steadiest pace, every line said).
  - The final picks are the new results-first take for s01, the edited s02_a, s03_b and s04_b. Joined with 1.5 s breaths, that's 2:12 of narration and 2:15 of video.
  - `voice_chain` original: no polish, a static gain to −14 LUFS and a limiter.
- **Music:** ElevenLabs Music v2.5, instrumental, 140 s (take A, which builds through the race).
  - About 15 dB under the voice, with sidechain ducking under speech.
  - Fades in over 0.6 s and out over the last 2.5 s.
- **SFX:** FUTURE's synth set from `future.py`.

## Facts on screen (checked)
- **Valencia Marathon, Sun Dec 6, 2026:**
  1. Tesfaye Deriba (ETH), 2:03:11, a PB (previous best 2:04:13).
  2. Yaseen Abdalla (SUD), 2:03:30, a Sudanese record, improving his own 2:11:41 (Paris 2024) by 8:11.
  3. Nibret Melak (ETH), 2:03:40.
  - 4th: Feyisa Mulu, 2:04:39.
- **Splits:**
  - Halfway: 1:01:36, 42 s slower than course-record pace.
  - 30 km: 1:27:51, with four men left after the pacers dropped.
  - 35 km: Deriba and Melak 1:42:37; Abdalla 1:42:45 (+8 s).
  - 40 km: Deriba 1:57:00 (a 14:23 5 km from 35 to 40); Melak 1:57:05; Abdalla 1:57:16.
  - Last 2.195 km: Abdalla 6:14, Melak 6:35, Deriba 6:11. Deriba's is worked out from his official 40 km and finish times; I added it so the board doesn't make Abdalla look like the fastest closer when he wasn't.
- **Course record:** Sisay Lemma, 2:01:48 (2023). It still stands.
- **US records:** marathon, Conner Mantz 2:04:43; half marathon, Conner Mantz 59:17 (Houston, Jan 2025). Abdalla's 59:12 (Valencia Half, Oct 25, 2026, 8th, his debut, a Sudanese record) and his 2:03:30 can't count because he represents Sudan.
- **His other marathons:** Paris 2024 Olympics, 2:11:41, 33rd. Tokyo 2025 Worlds, 2:13:32, 21st.
- **Bio:** born Aug 13, 2001 (25); home town Lanham, Maryland. College: Texas, Tennessee, Arkansas.

## Where the script's wording differs
- **"One of the fastest marathon courses in the world":** you said "the fastest course in the world", which is debatable. The narration and the screen use "one of the fastest".
- **"Six weeks later":** Oct 25 to Dec 6 is six weeks exactly.
- **"The rabbits drop out" at 30 km:** that's from the race reports; the clock at 30 km is 1:27:51.
- **The last-2K split** in the narration is 2.2 km. The screen says "LAST 2.2 KM".

## Delivery and posts (Dec 6, 2026; auto-posted on all 4 platforms, using the social copy)
- **Exports:**
  - HQ: `exports/yaseen_valencia_tiktok_hq.mp4`, 2:15.5, 149 MB, SSIM 0.995, −13.9 LUFS, peak −2.7 dBFS
  - Social copy: `exports/yaseen_valencia_social.mp4` (the cover is the first 0.1 s)
  - Covers: `exports/thumbnails/yaseen_valencia_thumb.jpg` (3:4) and `_thumb_916.jpg`
- **Dropbox** /TikTok Exports/: the video and both covers, content hashes verified.
- **Caption credit line:** "Video: Valencia Noticias, L'Équipe. Photos: Arkansas Athletics." (on the Facebook reel; credits are also on screen).
- **YouTube Short** (@theerinbrowntv): https://www.youtube.com/watch?v=4cvAPKckZJM
- **Facebook Page** E.Diamondz reel: https://www.facebook.com/reel/1610206084459435/
- **Instagram trial reel** (@e.diamondz, SS_PERFORMANCE auto-share): https://www.instagram.com/reel/DgmwWlHTVaY/
- **TikTok** (Erin Spider Brown): https://www.tiktok.com/@erinspiderbrown/video/7716152260916415757 (Public, comments on)
