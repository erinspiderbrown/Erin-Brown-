#!/bin/bash
# film-camera finish for the 3D clips: fine moving grain and a soft lens vignette, so they sit with the real photos
cd "$(dirname "$0")/.."; mkdir -p 3d/graded
for f in 3d/out/s*.mp4; do n=$(basename $f); [ -s 3d/graded/$n ] && continue
  ffmpeg -v error -y -i $f -vf "noise=c0s=9:c0f=t+u:c1s=3:c2s=3,vignette=PI/5" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 3d/graded/$n && echo graded $n; done
