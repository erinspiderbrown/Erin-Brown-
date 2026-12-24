cd "$(dirname "$0")"; until grep -q SCALE2DONE 3d/queue2.log; do timeout 5 tail -f /dev/null; done
mv 3d/fr/scale 3d/fr/scale_v1 && mv 3d/fr/scale2 3d/fr/scale
bash 3d/pack.sh; python3 make_plan.py; python3 render.py plan.json
ffmpeg -v error -y -i out/gold_vs_record.mp4 -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart ../../exports/gold_vs_record_tiktok.mp4
echo FINALDONE
