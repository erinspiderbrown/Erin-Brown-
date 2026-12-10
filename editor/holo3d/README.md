# holo3d: 3D hologram B-roll renderer (FUTURE style)

three.js scenes rendered frame by frame in headless Chromium (SwiftShader WebGL) through Playwright and piped to ffmpeg. Each clip is rendered at its final size: 1080×1920 for full-screen, 1080×960 for the split. Since nothing is enlarged, full-screen is allowed under the sharpness rule. First used on `projects/hamstring`.

## Setup
The page expects this layout under one served root:
- `/r3d/index.html`
- `/three/package/`: `npm pack three@0.160.0`, untarred
- `/bp3d/mesh/<part>_0.obj`: BodyParts3D OBJ meshes (DBCLS, CC BY-SA 2.1 JP), named as in `PARTS` in `index.html`
- `/fonts/`: Orbitron, IBM Plex Mono and Montserrat Black

Serve the root with `python3 -m http.server 8765 --bind 127.0.0.1`.

## Usage
- One clip: `node render.js '{"scene":"orbit","w":1080,"h":1920,"dur":10}' out.mp4`
- Stills: `node render.js '<json>' st/x.png 1,2.5` writes stills at those times.
- `jobs.txt` holds one `name|json` per line; render them all with `xargs -P 3`.

## Scenes
| Scene | Shows |
|---|---|
| `orbit` | Hamstring scan with labels (`labels:0` hides them) |
| `grades` | Grade 1/2/3 tears (`segdur`, `only`) |
| `avulsion` | Proximal avulsion |
| `stretch` | Sprint stride with a hamstring-length meter |
| `fatigue` | Fatigue readout |
| `fibers` | Fast-twitch fibres rebuilding |
| `track150` | 150 m rep with the pull at 140 m (`nopull`, `jog`) |
| `accels` | Accel ladder 5/10/50/100 m (`steps`) |
| `days` | Grid of days |
| `gauge` | Effort dial |
| `timeline` | Week 0 → week 4 |
| `medals` | Nine Olympic gold medals popping in, grouped by Games (Carl Lewis video) |
| `goldbars` | Most Olympic track & field golds, 3D bars with "TIED" |
| `draft` | 1984 NFL / NBA draft cards (`only`: `nfl`/`nba`; `note`, `noteAt`) |
| `value` | Franchise values (Forbes 2026) |
| `resume` | Four career-number pillars |

Full-screen scenes can set `vo` (a view offset in px) to lift the content clear of the FUTURE caption band at y≈1480. `fitD(w, h)` gives the camera distance that fits a w×h world box in the frame.
