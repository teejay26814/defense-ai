#!/bin/bash
# shot.sh CLIP FRAMES WIDTH SAMPLES ESC : plates and finished pictures, no Blender -> k/CLIP/q####.jpg
D=/tmp/claude-0/s/858827397796/scratchpad/d25/cliff; cd $D; P=/root/.2-5d-skill/venv/bin/python; export NODE_PATH=/opt/node22/lib/node_modules; W=wf/$1_${2//,/_}
if [ "$3" != 0 ]; then $P dump2.py story $1 $2 $W && node set2.cjs $W ../../collage/t/node_modules/three/build pf/$1 $3 $4 $2 && $P -c "
import cv2,numpy as np
for q in '$2'.split(','): i=cv2.imread(f'pf/$1/zr{int(q):04d}.png').astype(np.uint16); cv2.imwrite(f'pf/$1/z{int(q):04d}.png',i[...,2]*256+i[...,1])" || exit 1; fi
cd /root/.2-5d-skill/engine/motor; $P compoe.py $D/story $1 $2 $5 $D/pf $D/kf 1 2>&1 | grep -v ontconfig
