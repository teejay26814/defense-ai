#!/bin/bash
# rough.sh WIDTH SAMPLES ESC "CLIP:FRAME ..." : several stills, 4 at a time
printf '%s\n' $4 | xargs -P4 -I{} bash -c 'x={}; ./shotf.sh ${x%%:*} ${x##*:} '"$1 $2 $3"' > log_${x%%:*}_${x##*:}.txt 2>&1 || tail -5 log_${x%%:*}_${x##*:}.txt'
