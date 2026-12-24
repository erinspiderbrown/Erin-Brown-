# renders every 2nd frame first (15 fps), later passes fill the odd frames; resumable
cd "$(dirname "$0")"; PY=/tmp/claude-0/s/375676565483/scratchpad/b3d/bin/python
while read n s w h sec spp; do echo "== $n $(date +%T)"; $PY scenes.py $s $w $h $sec fr/$n $spp 2 2>&1 | grep -E "FRAME|Error" ; done <<L
case case 1080 1920 4.3 12
watches watches 1080 1920 4.1 12
scale scale 1080 960 5.0 14
medal medal 1080 1920 2.2 14
board board 1080 1920 1.5 12
hurdles hurdles 1080 1920 1.8 12
case2 case2 1080 1920 3.4 12
medals medals 1080 960 2.8 12
board97 board97 1080 960 3.2 12
boardoff boardoff 1080 960 2.8 12
L
echo ALLDONE
