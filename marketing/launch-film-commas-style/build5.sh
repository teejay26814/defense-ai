set -e
cd "$(dirname "$0")"
FILM=film5.html DUR=38.5 Q=94 node render5.js 1920 1080 frL 30 > logL.txt 2>&1 &
FILM=film5.html DUR=38.5 Q=94 node render5.js 1080 1920 frP 30 > logP.txt 2>&1 &
wait
for o in L:16x9 P:9x16; do d=${o%%:*}; n=${o##*:}
ffmpeg -nostdin -v error -y -framerate 30 -i fr$d/%05d.jpg -i audio/mix_ln.wav -vf "unsharp=3:3:0.3" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 256k -shortest academia-scribes-launch-commas-style-$n.mp4; done
echo DONE
