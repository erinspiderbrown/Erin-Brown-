cd "$(dirname "$0")"; bash 3d/pack.sh medal board hurdles scale
for n in medals boardoff board97; do ffmpeg -v error -y -f lavfi -i "color=0x181818:s=1080x960:r=30:d=6" -vf "drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf:text='3D shot still rendering':fontcolor=white:fontsize=52:x=(w-tw)/2:y=(h-th)/2" -pix_fmt yuv420p gfx/$n.mp4; done
if [ $(ls 3d/fr/case2 | wc -l) -ge 48 ]; then bash 3d/pack.sh case2; fi
python3 make_plan.py; python3 -c "
import json; p=json.load(open('plan.json')); p['output']='out/preview_raw.mp4'; json.dump(p,open('plan_draft.json','w'))"
python3 render.py plan_draft.json && ffmpeg -v error -y -i out/preview_raw.mp4 -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags +faststart out/gold_vs_record_PREVIEW.mp4; echo PREVIEWDONE
