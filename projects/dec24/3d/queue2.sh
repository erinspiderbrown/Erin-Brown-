cd "$(dirname "$0")"; until grep -q ALLDONE queue.log; do timeout 10 tail -f /dev/null; done
/tmp/claude-0/s/375676565483/scratchpad/b3d/bin/python scenes.py scale 1080 960 5.0 fr/scale2 14 2 2>&1 | grep -E "FRAME|Error"; echo SCALE2DONE
