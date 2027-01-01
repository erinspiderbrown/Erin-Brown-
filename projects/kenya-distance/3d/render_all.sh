#!/bin/bash
# render every 3D scene at its full window length (from cues.json) to 3d/out/<name>.mp4
cd "$(dirname "$0")/.."
for n in $(python3 -c "import json;print(' '.join(json.load(open('3d/cues.json'))))"); do
  d=$(python3 -c "import json,math;print(math.ceil(json.load(open('3d/cues.json'))['$n']['dur']+0.5))")
  [ -s 3d/out/$n.mp4 ] && [ "$1" != "-f" ] && continue
  THREE_DIR=/home/user/Erin-Brown-/editor/three3d node /home/user/Erin-Brown-/editor/three3d/render3d.js 3d/$n.mjs 1080 1920 $d 3d/out/$n.mp4 > 3d/out/$n.log 2>&1 && echo "OK $n" || echo "FAIL $n"
done
