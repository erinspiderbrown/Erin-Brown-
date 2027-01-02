#!/bin/bash
# render every 3D close-up in 3d/shots.txt (name, SHOT spec, seconds), 3 at a time, with 3-sample motion blur
cd "$(dirname "$0")/.."
while read n spec d; do
  [ -s 3d/out/$n.mp4 ] && continue
  ( SUB=3 SHOT="$spec" THREE_DIR=/home/user/Erin-Brown-/editor/three3d node /home/user/Erin-Brown-/editor/three3d/render3d.js 3d/stadium.mjs 1080 1920 $d 3d/out/$n.mp4 > 3d/out/$n.log 2>&1 && echo "OK $n" || echo "FAIL $n" ) &
  while [ $(jobs -r | wc -l) -ge 3 ]; do wait -n; done
done < 3d/shots.txt
wait; echo all done
