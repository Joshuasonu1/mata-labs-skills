# mk.sh page prefix frames voice outname
n=$3; a=$((n/3)); b=$((2*n/3))
python full.py $1 0 $a $2a.mp4 & python full.py $1 $a $b $2b.mp4 & python full.py $1 $b $n $2c.mp4 & python auto.py $1 $4 $2 & wait
bash join.sh $2 out/$2.wav "C:/Users/hello/OneDrive/Desktop/DSK Medicover MindVault Reels/FINAL - Paper style/$5.mp4"
