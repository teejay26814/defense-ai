#!/bin/bash
# job.sh CLIP A B : one piece of the film, skipped when it is already finished
cd /tmp/claude-0/s/858827397796/scratchpad/d25/cliff; f=""; for q in $(seq $2 $3); do [ -s kf/$1/q$(printf %04d $q).jpg ] || f="$f,$q"; done; f=${f#,}; [ -z "$f" ] && exit 0
./shotf.sh $1 $f 720 12 1 > logf/$1_$2.txt 2>&1; echo "$1 $2 $(date +%T)" >> logf/done.txt; rm -rf wf/$1_*$3
