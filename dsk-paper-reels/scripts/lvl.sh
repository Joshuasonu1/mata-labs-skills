# lvl.sh prefix name : bring final to -14 LUFS and remux
F="C:/Users/hello/OneDrive/Desktop/DSK Medicover MindVault Reels/FINAL - Paper style/$2.mp4"
I=$(ffmpeg -hide_banner -i out/$1.wav -af ebur128=framelog=quiet -f null - 2>&1 | grep "I:" | awk '{print $2}'); G=$(python -c "print(round(-13.7-($I),2))")
ffmpeg -v error -y -i out/$1.wav -af "volume=${G}dB,alimiter=limit=0.82:level=0" -ar 48000 out/$1_L.wav
bash join.sh $1 out/$1_L.wav "$F"
