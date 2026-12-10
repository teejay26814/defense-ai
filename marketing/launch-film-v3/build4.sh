set -e
cd "$(dirname "$0")"
FILM=film4.html DUR=56 Q=94 node render4.js 1920 1080 frL 30 > logL.txt 2>&1 &
FILM=film4.html DUR=56 Q=94 node render4.js 1080 1920 frP 30 > logP.txt 2>&1 &
wait
ffmpeg -nostdin -v error -y -i audio/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 audio/mix_ln.wav
ffmpeg -nostdin -v error -y -framerate 30 -i frL/%05d.jpg -i audio/mix_ln.wav -vf "unsharp=3:3:0.3" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 256k -shortest academia-scribes-the-question-16x9.mp4
ffmpeg -nostdin -v error -y -framerate 30 -i frP/%05d.jpg -i audio/mix_ln.wav -vf "unsharp=3:3:0.3" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 256k -shortest academia-scribes-the-question-9x16.mp4
echo DONE
