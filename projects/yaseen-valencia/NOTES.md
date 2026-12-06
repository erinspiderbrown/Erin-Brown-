# Yaseen Abdalla: 2:03:30 for 2nd at the Valencia Marathon (Dec 6, 2026)

**Title:** Yaseen Abdalla Ran 2:03:30… and Still Lost Valencia 🇸🇩 (51 chars)

This one has no talking head. The narration is ElevenLabs, with music and SFX. It's in FUTURE style (`editor/future.py`).
- **Top half:** a race-data HUD (`hud.py` → `work/hud.mov`).
  - Title, the 2nd-place card, his profile, the marathon log and the −8:11 drop.
  - A live race tracker from halfway to the finish, with 30/35/40 km splits, the last-2.2 km split and the top 3.
  - A "keep it real" facts board.
- **Bottom half:** race footage and photos; see CREDITS.md.
- **Tone:** neutral, as the owner asked ("no glazing"). The script says he was 19 s behind, that there was no course record, that the Sudanese record was his own, and that the US record doesn't apply. The finish board shows Deriba's PB next to Abdalla's NR.

## Voice and music
- **Voice:** "Erin Brown 2026" (`uBqzFhqGLj9GteaUaPDl`), eleven_v4, stability 0.45, similarity 0.85, `[calm] [relaxed] [Texas accent]` tags, dialect script (`script_sections.txt`).
  - Flow `HQnMQwEn8phReRZWRFzg`. Two takes per section; the picks were s01_b, s02_a, s03_b and s04_b (steadiest pace, every line said).
  - Joined with 1.5 s breaths, 2:16 of narration.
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
