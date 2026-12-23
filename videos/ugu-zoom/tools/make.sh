#!/bin/bash
# make.sh PYTHON PICTURES OUT.mp4 WIDTH    joins everything: four parts drawn side by side, then the sound
set -e; P=$1 I=$2 O=$3 W=$4; cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; D=$(mktemp -d); J=(); $P sound.py $D/s.wav & J+=($!)
for i in 0 1 2 3; do $P film.py $I $D/$i.mp4 $W --part $i 4 & J+=($!); done; for j in "${J[@]}"; do wait $j || { echo "a part FAILED"; exit 1; }; done; for i in 0 1 2 3; do echo "file $D/$i.mp4"; done > $D/l
ffmpeg -y -v error -f concat -safe 0 -i $D/l -i $D/s.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.2 -ar 48000 -shortest -movflags +faststart $O; rm -r $D; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $O
