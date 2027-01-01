#!/bin/bash
# Social upload copy with the cover thumbnail as the first 3 frames (0.1 s), so TikTok / Instagram
# pick it as the cover (neither upload API takes a custom cover image).
# usage: social_cover.sh <master.mp4> <thumb.jpg> <out.mp4> [max video bitrate, default 20000k]
# CRF and PRESET env vars override the quality (default 16) and x264 preset (default slow).
# Owner, Dec 5, 2026: the talking head looked lower quality once uploaded. The old copy was capped at 6 Mbps
# (vs his 36 Mbps take) and lost skin/texture detail before the platforms re-compressed it again. Now it is
# near-master quality: CRF 16, peaks up to 20 Mbps (an 80 s video is ~150-200 MB, under Instagram's 299 MB).
# Phone-safe H.264: High@4.1, 2 s keyframes. Colour: keeps the master's matrix (BT.709 from vivid/future.py,
# BT.601 from the old build.py) and tags it, so players don't shift skin tones. Audio copied untouched,
# offset by 0.1 s to stay in sync.
set -e
IN="$1"; TH="$2"; OUT="$3"; BR="${4:-20000k}"
CS=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_space -of csv=p=0 "$IN")
if [ "$CS" = "bt709" ]; then M=bt709; TAGS="-colorspace bt709 -color_primaries bt709 -color_trc bt709"
else M=bt601; TAGS="-colorspace bt470bg"; fi
V="-crf ${CRF:-16} -maxrate $BR -bufsize $(( ${BR%k} * 2 ))k -profile:v high -level:v 4.1 -g 60 $TAGS -color_range tv"
ffmpeg -v error -y -loop 1 -framerate 30 -t 0.1 -i "$TH" -i "$IN" -itsoffset 0.1 -i "$IN" \
  -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase:out_color_matrix=$M:out_range=tv,crop=1080:1920,setsar=1,format=yuv420p[c];[1:v]format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 2:a -c:v libx264 -preset ${PRESET:-slow} $V -r 30 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT"
