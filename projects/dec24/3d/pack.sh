# frames (every 2nd rendered) -> 30 fps clips with motion interpolation for the in-between frames
cd "$(dirname "$0")"; mkdir -p ../gfx
for n in ${@:-medal board scale hurdles medals boardoff watches board97 case case2}; do
  cnt=$(ls fr/$n | wc -l); last=$(ls fr/$n | tail -1 | cut -d. -f1); 
  if [ $((10#$last + 1)) -eq $cnt ]; then R=30; V="null"; else R=15; V="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"; fi
  nice ffmpeg -v error -y -framerate $R -pattern_type glob -i "fr/$n/*.png" -vf "$V,tpad=stop_mode=clone:stop_duration=0.5,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -r 30 -c:v libx264 -crf 9 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 ../gfx/$n.mp4 &
  [ $(jobs -r | wc -l) -ge 3 ] && wait -n
done; wait
[ -f ../gfx/scale.mp4 ] && nice ffmpeg -v error -y -i ../gfx/scale.mp4 -vf "gblur=sigma=14,eq=brightness=-0.10:contrast=0.8" -c:v libx264 -crf 12 -colorspace bt709 -color_primaries bt709 -color_trc bt709 ../gfx/scale_dim.mp4
