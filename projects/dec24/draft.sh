cd "$(dirname "$0")"; bash 3d/pack.sh watches
for n in medal board scale hurdles medals boardoff board97 case2; do [ -f gfx/$n.mp4 ] || ffmpeg -v error -y -f lavfi -i "color=0x202020:s=1080x1920:r=30:d=6" -pix_fmt yuv420p gfx/$n.mp4; done
python3 - <<'P'
import json; p=json.load(open('plan.json')); p['output']='out/draft.mp4'; json.dump(p,open('plan_draft.json','w'))
P
nice python3 render.py plan_draft.json; echo DRAFTDONE
