cd "$(dirname "$0")"; until grep -q SCALE2DONE 3d/queue2.log; do timeout 5 tail -f /dev/null; done
mv 3d/fr/scale 3d/fr/scale_v1 && mv 3d/fr/scale2 3d/fr/scale
PY=/tmp/claude-0/s/375676565483/scratchpad/b3d/bin/python     # true 30 fps (fill the odd frames) for the fast shots
while read n w h sec spp; do $PY 3d/scenes.py $n $w $h $sec 3d/fr/$n $spp 1 2>&1 </dev/null | grep -E "Error" | grep -v CUEW; echo "filled $n $(date +%T)"; done <<L
medal 1080 1920 2.2 14
board 1080 1920 1.5 12
hurdles 1080 1920 1.8 12
medals 1080 960 2.8 12
L
bash 3d/pack.sh; python3 make_plan.py; python3 render.py plan.json
ffmpeg -v error -y -i out/gold_vs_record.mp4 -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart ../../exports/gold_vs_record_tiktok.mp4
echo FINALDONE
