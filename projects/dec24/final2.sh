cd "$(dirname "$0")"; /tmp/claude-0/s/375676565483/scratchpad/b3d/bin/python 3d/scenes.py board 1080 1920 1.5 3d/fr/board 12 1 >/dev/null 2>&1; ls 3d/fr/board | wc -l
bash 3d/pack.sh board; python3 make_plan.py; python3 render.py plan.json
ffmpeg -v error -y -i out/gold_vs_record.mp4 -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart ../../exports/gold_vs_record_tiktok.mp4
cd ../..; bash editor/social_cover.sh exports/gold_vs_record_tiktok.mp4 exports/thumbnails/gold_vs_record_thumb.jpg exports/gold_vs_record_social.mp4 10000k
echo FINAL2DONE
