# join.sh prefix audio dest
printf "file '%s'\n" $1a.mp4 $1b.mp4 $1c.mp4 > $1.txt
ffmpeg -v error -y -f concat -safe 0 -i $1.txt -i "$2" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$3"
ffprobe -v error -select_streams v -count_packets -show_entries stream=width,height,nb_read_packets,duration -of csv=p=0 "$3"; ffmpeg -hide_banner -i "$3" -vf "scale=270:-2,blackdetect=d=0.05" -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E "black_start|I:|Peak:"
