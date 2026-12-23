#!/bin/bash
# Renders every picture the film needs.  pictures.sh PYTHON OUTDIR SIZE SAMPLES [JOBS]     (SKY=path to the sky file).  Finished pictures are kept, so it can be stopped and started again.
P=$1 O=$2 W=$3 N=$4 J=${5:-1}; cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; C=$((W*3/4)); M=$((N*2/3))
grep -v '^$' <<LIST | xargs -P $J -I{} sh -c "$P -W ignore {} 2>&1 | grep -E '^done|Error|Traceback'"
micro.py membrane $O $W $N 320 145 66 30 14 6.3 2.9 1.3 .6 .28
plant.py $O $W $N 2.4 1.1 .5 .23 .105 .048 .022
micro.py skin $O $W $N 22 10 4.5 2.1 .95 .43 .2 .09 .04
micro.py cell $O $W $N 70 32 15 7
plant.py $O $C $M crane 0 44 ${STEP:-1}
micro.py chloro $O $W $N 9 4.2 1.9 .9
micro.py nucleus $O $W $N 90 40 18
earth.py $O $W $N 1.2 2.6 6 14 24
LIST
echo ALLDONE
