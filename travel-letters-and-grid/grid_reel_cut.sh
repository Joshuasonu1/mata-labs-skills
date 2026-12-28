J=~/OneDrive/Desktop/"Japan Osmo"
c(){ f=$(ls "$J"/DJI_*_00$2_D.MP4); ffmpeg -v error -y -hwaccel auto -ss $3 -t $4 -i "$f" -an -filter_complex "[0:v:0]setpts=(PTS-STARTPTS)*$5,fps=30,scale=1080:1920:flags=bicubic,$6,colorbalance=rs=-0.04:bs=0.05:rm=0.03:bm=-0.03:rh=0.06:gh=0.015:bh=-0.07,format=gbrp,split[a][b];[b]scale=270:480,curves=all='0/0 0.6/0 1/1',gblur=sigma=7,scale=1080:1920[g];[a][g]blend=all_mode=screen:all_opacity=0.35,vignette=angle=PI/6,format=yuv420p[o]" -map "[o]" -c:v libx264 -preset ultrafast -crf 12 -g 15 s/$1.mp4 </dev/null; }
S="curves=all='0/0 0.12/0.13 0.45/0.52 0.8/0.84 1/0.98',eq=saturation=1.2"; W="curves=all='0/0 0.12/0.09 0.5/0.49 0.85/0.8 1/0.95',eq=saturation=1.13"; K="curves=all='0/0 0.2/0.1 0.5/0.45 0.85/0.87 1/1',eq=saturation=1.18"
case $1 in
1) c 01 19 18.6 6.6 1 "$S"; c 02 21 11 5.5 1 "$W"; c 03 23 7.5 5.5 1 "$K";;
2) c 04 24 0.3 4.1 1.33 "$W"; c 05 25 5.2 3.7 1.48 "$W"; c 06 26 0 4.7 1.17 "$W";;
3) c 07 26 11 5.5 1 "$W"; c 08 27 0 3.8 1.45 "$W"; c 09 28 22.8 5.5 1 "$S";;
4) c 10 31 0 3.9 1.41 "$W"; c 11 30 2 5.5 1 "$S"; c 12 19 25.4 6.4 1 "$S";;
esac
