PY=/tmp/claude-0/s/375676565483/scratchpad/b3d/bin/python
cd /home/user/Erin-Brown-/projects/dec24/3d
for s in case hurdles watches medal; do echo "== $s"; S0=$(date +%s); $PY scenes.py $s 1080 1920 0.1 fr/t_$s 12 1 2>&1 | grep -E "FRAME|Error"; echo "total $(( $(date +%s)-S0 ))"; done
