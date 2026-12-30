#!/bin/bash
# sample.sh STEP "CLIP:A:B ..." : small pictures every STEP frames
printf '%s\n' $2 | xargs -P3 -I{} bash -c 'IFS=: read c a b <<< "{}"; f=$(seq -s, $a '$1' $b); ./shot.sh $c $f 270 1 .25 > log_s_${c}_$a.txt 2>&1'
