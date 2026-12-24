cd "$(dirname "$0")"; for n in k_blocks k_sixth k_london asafa_bow asafa_up bolt; do nice -n 5 python3 ../../editor/upscale_fsrcnn.py clips/$n.mp4 up/$n.mp4; echo "$n $?"; done; echo UPDONE
