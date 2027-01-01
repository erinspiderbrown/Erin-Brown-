cd "$(dirname "$0")"; python3 make_plan.py shots > work/shots.txt; cd 3d
sort -k4 -n -r ../work/shots.txt | xargs -P4 -L1 sh -c 'SUB=3 T0=$1 node ../../../editor/three3d/render3d.js $0.mjs 1080 $2 $3 out/$4.mp4 >out/$4.log 2>&1; echo $4 $(date +%T)'
