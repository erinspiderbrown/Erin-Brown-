# Prime Flo-Jo in Today's Super Spikes: Could She Run 10.4?

**Title (TikTok / YouTube):** Prime Flo-Jo in Today's Super Spikes: Could She Run 10.4?
**Length:** about 5:35, so it's #5minuteplus on TikTok. On YouTube it's a regular video uploaded **private**, which the owner then switches to **Members**.

## Build
- **Voice:** clone voice C at the owner's Dec 15 "normal energy" setting (he picked test 4 in `voice_test/`; MJ's "laid-back" tag plus the 0.94 slowdown "sounded like I was moaning"). Generated speed kept: no atempo, no pause stretching. Every picked take passes `accent_gate.py`. Parts that kept failing were reworded or split (1a/1a2, 2c/2c2, 3a2, 3c, 5c). `procvo_c.py` cuts the v4 repeats in silence.
- **Audio:** `assemble.py` builds the voice timeline at −14 LUFS per part, adds music beds (`music/`, the owner's ElevenLabs tracks) at −30 LUFS ducked under the voice, and outputs `work/audio_final.wav` at −14 LUFS.
- **3D scenes:** `3d/*.mjs` hold the scenes; `cues.py` writes their cue times to `3d/cues.json`; `3d/render_all.sh` renders them.

## On-screen facts (all from research.md)
- 100 m WR 10.49 (US Olympic Trials QF, Indianapolis, 16 Jul 1988, wind 0.0); 200 m WR 21.34 (Seoul final, 29 Sep 1988, +1.3); 21.56 WR in the semi the same day.
- Season bests 1987 → 1988: 10.96 → 10.49 (−0.47), 21.96 → 21.34 (−0.62).
- Seoul 1988: gold 100, 200, 4×100; silver 4×400 (her split 48.08). 1984: 200 m silver.
- Trials wind, 16 Jul 1988: her QF 0.0, next QF 0.0, the one after +5.0; men's triple jump on the next runway at about the same time +4.3 / +5.2. Next day's final: 10.61 (+1.2, legal).
- Physicist Jonas Mureika's model: ~10.72 in normal wind (an estimate, not official; shown as "MODEL ESTIMATE").
- Never failed a drug test; random out-of-competition testing began in 1989, after she retired. Died 21 Sep 1998, aged 38.
- All-time 100: Griffith-Joyner 10.49, Thompson-Herah 10.54 (2021), Fraser-Pryce 10.60 (2021), Jefferson-Wooden 10.61 (2025). Adaejah Hodge's 10.63 (Jun 2026) is left off: she is back from a doping ban.
- All-time 200: Griffith-Joyner 21.34, Jackson 21.41 (2023), Jefferson-Wooden 21.47 (Budapest, 13 Sep 2026, −0.6 headwind), Alfred 21.51 (Monaco, 10 Jul 2026).
- Mason et al., PeerJ 2023: women's 100 −0.90% (top 100) / −1.10% (top 20); women's 200 −0.88% / −1.17%; men's 200 −0.40–0.54% (top 100).
- **"OUR MATH · NOT A PREDICTION"** (labelled on screen): 10.49 → 10.40 / 10.37; 21.34 → 21.15 / 21.09; wind-legal 10.61 → 10.49; model 10.72 → 10.60.

## Interpretations to tell the owner
- "Ten-four" = 10.40 (0.90% off 10.49); "twenty-one-one" = 21.09–21.15.
- "Almost half a second" = 0.47 (10.96 → 10.49); "six tenths" = 0.62.
- "Women's two hundred, same thing" = 0.88% vs 0.90% for the 100.
- "Men's hundred record fell 'bout a dozen times since den" is AP's count (2024).
- Gabby Thomas (AP, 2024): "With the technology and the way our competitors are running? Absolutely." The VO paraphrases it.
- Gwen Torrence (2022): "The fact that it was zero wind reading is questionable, but you can't erase history." Al Joyner (AP, 2024): breaking her records "would be like losing a best friend".

## Posted (Dec 16, 2026, with the owner's own cover: exports/thumbnails/flojo_super_spikes_thumb_owner.png)
- TikTok: https://www.tiktok.com/@erinspiderbrown/video/7719701089771080973
- YouTube (private, owner to switch to Members; 16:9 thumbnail pending from owner): https://www.youtube.com/watch?v=j0dZcKlmWig
- Instagram trial reel (SS_PERFORMANCE): https://www.instagram.com/reel/Dg_X_QRBw-y/
- Facebook Page reel: video id 2690657894727727
