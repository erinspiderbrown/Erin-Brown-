#!/bin/bash
# gate + whisper + name check for the given takes. check.sh TAG take ...
cd "$(dirname "$0")/.."; T=$1; shift; PY=/tmp/claude-0/s/294193898190/scratchpad/sbenv/bin/python; printf "voice_yt/raw/%s.mp3\n" "$@" | split -n r/3 -d - work/$T\_
for i in 00 01 02; do [ -s work/$T\_$i ] && $PY /home/user/erinspiderbrown/youtube-/tools/accent_gate.py $(cat work/$T\_$i) > work/$T\_$i.txt 2>/dev/null & done
python3 tools/wh.py $(printf "voice_yt/raw/%s.mp3 " "$@") > work/wh_$T.log 2>&1 & wait
cat work/$T\_*.txt | grep -E "^(PASS|FAIL)" | cut -c1-120 | sort -k2 | tee work/gate_$T.txt
$PY tools/namegate.py "$@" 2>/dev/null | tee work/names_$T.txt
