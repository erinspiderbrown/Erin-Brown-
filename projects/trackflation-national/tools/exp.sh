M=../out/trackflation_v2_master.mp4; O="-c:v libx264 -preset medium -b:v 1450k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -i $M $O -pass 1 -an -f null /dev/null && ffmpeg -v error -y -i $M $O -pass 2 -c:a copy -movflags +faststart ../../../exports/trackflation_v2.mp4
ls -l ../../../exports/trackflation_v2.mp4
ffmpeg -hide_banner -i ../../../exports/trackflation_v2.mp4 -i $M -lavfi "[0:v]select='not(mod(n,10))'[a];[1:v]select='not(mod(n,10))'[b];[a][b]ssim" -f null - 2>&1 | grep SSIM
