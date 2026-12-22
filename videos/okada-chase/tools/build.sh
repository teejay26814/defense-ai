#!/bin/bash
# build.sh SOURCE OUT WIDTH HEIGHT : cut out the second where the van drives over them (frames 48-76), hold her last look, add sound
set -e
ffmpeg -y -v error -i "$1" -i assets/mix.wav -filter_complex "[0:v]select='lt(n,48)+gte(n,77)',setpts=N/24/TB,tpad=stop_mode=clone:stop_duration=1.45,scale=$(($3*2)):-2:flags=lanczos,crop=$(($3*2)):$(($4*2)),zoompan=z='if(lt(on,212),1,1+0.12*pow(min((on-212)/20,1),0.6))':x='iw*0.62-(iw/zoom)*0.62':y='ih*0.40-(ih/zoom)*0.40':d=1:s=$3x$4:fps=24[v]" -map "[v]" -map 1:a -t 10.25 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
