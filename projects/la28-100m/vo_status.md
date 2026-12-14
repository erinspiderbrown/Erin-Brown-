# Voice C status (LA28 women's 100m)

- Credits topped up by the owner (Dec 14); all 34 parts now have a take that PASSES `accent_gate.py` and reads clean in Whisper.
- Picks: `vo/picks.json`; processed parts (repeat-cut, atempo 0.94, match_rhythm): `vo/<label>.mp3`.
- Rewording vs the approved script (same meaning):
  - 4b, 8b2 reworded; 8b2 split into 8b2 + 8b3 so each take passes the gate.
  - 7b: the line "Well, here go da spotlight. Openin' day of da Olympics, in America" failed the voice gate on 13 takes
    (best 0.823 vs 0.825 threshold), so it was dropped. "First night" is already said in 1a and 6a; 7a ("...Da spotlight.")
    now runs straight into 7b2 ("And it's all on dem. You can't get no more visible than dat.").
- `assemble.py`: voice 5:50 (349.7 s), music beds M1–M6 (owner's ElevenLabs score from the Gabby Thomas project) at −30 LUFS, ducked,
  mix −14.2 LUFS / −0.8 dBTP. Captions: Whisper medium.en + name/number fixes (`SEQ` in assemble.py).
