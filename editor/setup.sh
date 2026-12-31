#!/usr/bin/env bash
# One-time setup: Python deps, fonts (Google Fonts / OFL), and the Mixkit SFX library (Mixkit Free License).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
pip install -q faster-whisper numpy "opencv-contrib-python-headless<5" "rembg[cpu]"
mkdir -p "$HERE/assets/models"
curl -sSfL -o "$HERE/assets/models/FSRCNN_x2.pb" https://raw.githubusercontent.com/Saafke/FSRCNN_Tensorflow/master/models/FSRCNN_x2.pb   # fast 2x upscaler (editor/upscale_fsrcnn.py)
mkdir -p "$HERE/assets/fonts" "$HERE/assets/sfx_raw" "$HERE/assets/sfx"
F="$HERE/assets/fonts"
curl -sSL -o "$F/Anton-Regular.ttf"      https://raw.githubusercontent.com/google/fonts/main/ofl/anton/Anton-Regular.ttf
curl -sSL -o "$F/BebasNeue-Regular.ttf"  https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/BebasNeue-Regular.ttf
curl -sSL -o "$F/Orbitron.ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/orbitron/Orbitron%5Bwght%5D.ttf"   # FUTURE captions (editor/future.py)
curl -sSL -o "$F/KumbhSans.ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/kumbhsans/KumbhSans%5BYOPQ,wght%5D.ttf"   # MANUAL captions (editor/manual.py)
curl -sSL -o "$F/IBMPlexMono-Medium.ttf" https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/IBMPlexMono-Medium.ttf   # FUTURE mono labels/credits
curl -sSL -o "$F/DelaGothicOne-Regular.ttf" https://raw.githubusercontent.com/google/fonts/main/ofl/delagothicone/DelaGothicOne-Regular.ttf   # VIVID (editor/vivid.py)
for w in Black ExtraBold; do
  curl -sSL -o "$F/Montserrat-$w.ttf" "https://raw.githubusercontent.com/JulietaUla/Montserrat/master/fonts/ttf/Montserrat-$w.ttf"
done
while read -r name id; do
  [ -z "$name" ] && continue
  curl -sSL -o "$HERE/assets/sfx_raw/$name.mp3" "https://assets.mixkit.co/active_storage/sfx/$id/$id-preview.mp3"
done < "$HERE/sfx_list.txt"
python3 "$HERE/prep_sfx.py" "$HERE/assets/sfx_raw" "$HERE/assets/sfx"
echo "setup done"
